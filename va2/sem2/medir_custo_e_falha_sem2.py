"""Script reprodutível do sem2: mede tempo total, pico de RAM e caso de falha real (Falso Negativo).

Executa o motor local do Rastro Cognitivo (`projeto_rastro_cognitivo/extensao/src`) sobre o áudio
real `va2/tec/explicacao.mp4` (13,7 s) em duas passadas (cold start e aquecido) e testa o caso de
falha com ruído na faixa de voz humana (300–3400 Hz, SNR -7 dB, seed=7) simulando laboratório cheio.
"""

from __future__ import annotations

import io
import json
import os
import sys
import time
import urllib.request
import wave
from pathlib import Path

import av
import numpy as np
import psutil

REPO_ROOT = Path(__file__).resolve().parent.parent.parent
EXT_ROOT = REPO_ROOT / "projeto_rastro_cognitivo" / "extensao"
if str(EXT_ROOT) not in sys.path:
    sys.path.insert(0, str(EXT_ROOT))

from src.core.ast_analyzer import analyze_code_change
from src.core.evaluator import SemanticEvaluator
from src.core.hardware_profiler import select_edge_profile
from src.core.orchestrator import CognitiveTraceOrchestrator
from src.core.transcriber import LocalTranscriber, apply_pyav_patch


def check_ollama() -> tuple[bool, list[str]]:
    try:
        with urllib.request.urlopen("http://127.0.0.1:11434/api/tags", timeout=2) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            return True, [m.get("name", "") for m in data.get("models", [])]
    except Exception as exc:
        return False, [str(exc)]


def ollama_peak_mb() -> float:
    total = 0
    for proc in psutil.process_iter(["name", "memory_info"]):
        try:
            name = (proc.info.get("name") or "").lower()
            if "ollama" in name or "llama" in name:
                mi = proc.info.get("memory_info")
                if mi:
                    total += getattr(mi, "peak_wset", mi.rss)
        except Exception:
            pass
    return round(total / (1024 * 1024), 1)


def mem_snapshot() -> dict[str, float]:
    mi = psutil.Process(os.getpid()).memory_info()
    py_peak = getattr(mi, "peak_wset", mi.rss) / (1024 * 1024)
    oll_peak = ollama_peak_mb()
    return {
        "python_rss_mb": round(mi.rss / (1024 * 1024), 1),
        "python_peak_mb": round(py_peak, 1),
        "ollama_peak_mb": oll_peak,
        "combined_peak_gb": round((py_peak + oll_peak) / 1024.0, 2),
    }


def decode_audio(audio_path: Path) -> tuple[np.ndarray, int]:
    apply_pyav_patch()
    container = av.open(str(audio_path))
    resampler = av.audio.resampler.AudioResampler(format="s16", layout="mono", rate=16000)
    chunks = []
    for frame in container.decode(audio=0):
        for resampled in resampler.resample(frame):
            chunks.append(resampled.to_ndarray().reshape(-1))
    container.close()
    return np.concatenate(chunks).astype(np.float32) / 32768.0, 16000


def pcm_to_wav_bytes(pcm: np.ndarray, sr: int = 16000) -> bytes:
    int16 = (np.clip(pcm, -1.0, 1.0) * 32767.0).astype(np.int16)
    buf = io.BytesIO()
    with wave.open(buf, "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(sr)
        wf.writeframes(int16.tobytes())
    return buf.getvalue()


def make_lab_speech_noise(length: int, sr: int = 16000, seed: int = 7) -> np.ndarray:
    """Ruído na faixa de voz humana (300–3400 Hz) simulando laboratório de informática cheio."""
    rng = np.random.default_rng(seed)
    white = rng.standard_normal(length).astype(np.float32)
    freqs = np.fft.rfftfreq(length, d=1.0 / sr)
    mask = ((freqs >= 300.0) & (freqs <= 3400.0)).astype(np.float32)
    band = np.fft.irfft(np.fft.rfft(white) * mask, n=length).astype(np.float32)
    band /= float(np.sqrt(np.mean(band ** 2)) + 1e-8)
    return band


def mix_snr(clean: np.ndarray, noise: np.ndarray, snr_db: float) -> np.ndarray:
    sig_rms = float(np.sqrt(np.mean(clean ** 2)) + 1e-8)
    target_noise = sig_rms / (10.0 ** (snr_db / 20.0))
    mixed = clean + noise * target_noise
    peak = float(np.max(np.abs(mixed)))
    return mixed * (0.98 / peak) if peak > 0.98 else mixed


def main() -> None:
    oll_ok, oll_models = check_ollama()
    profile = select_edge_profile()
    print(
        f"Máquina: {profile.snapshot.os_name} | CPU {profile.snapshot.cpu_physical_cores}c/"
        f"{profile.snapshot.cpu_logical_cores}t | RAM {profile.snapshot.ram_total_gb} GB | "
        f"Ollama={oll_ok} {oll_models}"
    )

    before_code = "class Database:\n    pass\n"
    after_code = (
        "class Database:\n"
        "    _instance = None\n\n"
        "    def __new__(cls):\n"
        "        if cls._instance is None:\n"
        "            cls._instance = super().__new__(cls)\n"
        "        return cls._instance\n"
    )
    t_ast = time.perf_counter()
    analysis = analyze_code_change("database.py", before_code, after_code)
    ast_ms = round((time.perf_counter() - t_ast) * 1000, 2)

    audio_path = REPO_ROOT / "va2" / "tec" / "explicacao.mp4"
    pcm, sr = decode_audio(audio_path)
    duration_s = round(len(pcm) / sr, 1)
    audio_bytes = audio_path.read_bytes()

    transcriber = LocalTranscriber(profile=profile, local_files_only=True, download_root=None)
    evaluator = SemanticEvaluator(model_name=profile.llm_model, prefer_ollama=oll_ok)
    orch = CognitiveTraceOrchestrator(
        profile=profile,
        transcriber=transcriber,
        evaluator=evaluator,
        prefer_ollama=oll_ok,
    )

    try:
        for idx in (1, 2):
            job = orch.submit_evaluation_async(
                student_id="sem2_medicao",
                language=analysis.language,
                structural_category=analysis.primary_category,
                ast_summary=analysis.ast_summary,
                complexity_delta=analysis.complexity_delta,
                ast_vocabulary=analysis.ast_vocabulary,
                audio_bytes=audio_bytes,
            )
            done = orch.wait_for_job(job.job_id, timeout_s=60.0)
            mem = mem_snapshot()
            ev = done.evaluation
            print(
                f"[Exec {idx}] áudio {duration_s} s · AST {ast_ms} ms · "
                f"total {done.latency_total_s:.2f} s (Whisper {done.latency_whisper_s:.2f} s + "
                f"LLM {done.latency_llm_s:.2f} s) · pico RAM {mem['combined_peak_gb']:.2f} GB "
                f"(Whisper {mem['python_peak_mb']} MB + Ollama {mem['ollama_peak_mb']} MB) · "
                f"{ev['verdict']} ({ev['overall_score']}/100) · {ev['engine_used']}"
            )

        noisy_wav = pcm_to_wav_bytes(mix_snr(pcm, make_lab_speech_noise(len(pcm), sr, seed=7), -7.0), sr)
        job_fn = orch.submit_evaluation_async(
            student_id="sem2_falha_ruido",
            language=analysis.language,
            structural_category=analysis.primary_category,
            ast_summary=analysis.ast_summary,
            complexity_delta=analysis.complexity_delta,
            ast_vocabulary=analysis.ast_vocabulary,
            audio_bytes=noisy_wav,
        )
        done_fn = orch.wait_for_job(job_fn.job_id, timeout_s=60.0)
        ev_fn = done_fn.evaluation
        print("\n=== CASO DE FALHA (RUÍDO DE LABORATÓRIO -7 dB) ===")
        print(f"Transcrição: {done_fn.transcription_preview}")
        print(f"Veredito: {ev_fn['verdict']} ({ev_fn['overall_score']}/100) | Motivo: {ev_fn['reason_code']}")
        print(f"Feedback: {ev_fn['feedback']}")
    finally:
        orch.shutdown()


if __name__ == "__main__":
    main()
