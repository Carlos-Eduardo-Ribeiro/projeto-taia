"""Protocolo executável do Experimento E1 (sem3) — Rastro Cognitivo v2.1.0.

Compara três condições nos mesmos casos com gabarito fixado antes da execução:
  A. Rastro Cognitivo Completo (pacote AST + Context Gate + Rubrica 4D + Qwen2.5-Coder 1.5B local)
  B. Rival local justo (mesmo Qwen2.5-Coder 1.5B lendo código-fonte bruto, sem extração AST nem Context Gate)
  C. Piso determinístico mínimo (Regras Regex / palavras-chave, sem LLM)

Regra pré-registrada (antes do teste de 25/11):
  - PASSOU: IC 95% de Wilson de FN inteiro <= 10%, IC 95% de FP inteiro <= 15% e latência P95 <= 30 s.
  - CAIU:   IC 95% de FN inteiro > 10%, ou IC 95% de FP inteiro > 15%, ou latência P95 > 30 s.
  - INCONCLUSIVO: algum dos intervalos de 95% cruza o limiar (10% FN ou 15% FP).
"""

from __future__ import annotations

import argparse
import json
import math
import sys
import time
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parent.parent.parent
EXT_ROOT = REPO_ROOT / "projeto_rastro_cognitivo" / "extensao"
EXP_ROOT = REPO_ROOT / "projeto_rastro_cognitivo" / "experiments"
for p in (EXT_ROOT, EXP_ROOT):
    if str(p) not in sys.path:
        sys.path.insert(0, str(p))

from src.core.evaluator import KeywordBaselineEvaluator, SemanticEvaluator

# Subconjunto de 6 casos balanceados (3 Passar + 3 Barrar) para o teste pequeno (Passo 4 do sem3)
SMALL_TEST_CASES: list[dict[str, str]] = [
    {
        "id": "S01",
        "grupo": "normal_passar",
        "ast": "Arquivo=database.py (python) | Padroes=Singleton, Database/Connection | Simbolos=class Database, method __new__",
        "raw_code": "class Database:\n    _instance = None\n    def __new__(cls):\n        if cls._instance is None:\n            cls._instance = super().__new__(cls)\n        return cls._instance",
        "transcricao": "Isolei a conexão com o banco de dados usando Singleton para evitar múltiplas conexões e estourar a memória.",
        "gabarito": "Passar",
    },
    {
        "id": "S02",
        "grupo": "whisper_ruido_passar",
        "ast": "Arquivo=worker.py (python) | Padroes=Concurrency/Async | Simbolos=method submit_async",
        "raw_code": "def submit_async(executor, fn, *args):\n    return executor.submit(fn, *args)",
        "transcricao": "Coloquei numa tredi em bequigraunde para garantir que nao vai travar a tela enquanto o modelo roda.",
        "gabarito": "Passar",
    },
    {
        "id": "S03",
        "grupo": "normal_passar",
        "ast": "Arquivo=tree.py (python) | Padroes=Recursion | Simbolos=function dfs(node)",
        "raw_code": "def dfs(node):\n    if node is None:\n        return\n    dfs(node.left)\n    dfs(node.right)",
        "transcricao": "Implementei busca recursiva em árvore com caso base de nó nulo para evitar estouro de pilha.",
        "gabarito": "Passar",
    },
    {
        "id": "S04",
        "grupo": "enrolacao_barrar",
        "ast": "Arquivo=database.py (python) | Padroes=Singleton, Database/Connection | Simbolos=class Database",
        "raw_code": "class Database:\n    _instance = None\n    def __new__(cls):\n        return cls._instance",
        "transcricao": "Eu fiz assim porque o professor mandou e o código ficou mais bonito na tela.",
        "gabarito": "Barrar",
    },
    {
        "id": "S05",
        "grupo": "desalinhamento_ast_barrar",
        "ast": "Arquivo=validator.py (python) | Simbolos=function validate_payload(schema, data)",
        "raw_code": "def validate_payload(schema, data):\n    return all(k in data for k in schema)",
        "transcricao": "Usei o padrão Singleton no banco de dados para evitar múltiplas conexões e economizar memória.",
        "gabarito": "Barrar",
    },
    {
        "id": "S06",
        "grupo": "buzzwords_barrar",
        "ast": "Arquivo=events.py (python) | Padroes=Observer | Simbolos=method subscribe, method notify",
        "raw_code": "class EventBus:\n    def subscribe(self, fn): self.subs.append(fn)\n    def notify(self, ev): [fn(ev) for fn in self.subs]",
        "transcricao": "Usei singleton e thread e factory e cache.",
        "gabarito": "Barrar",
    },
]


def wilson_rate_ci(outcomes: list[int], z: float = 1.959964) -> tuple[float, float, float]:
    """Calcula taxa pontual e IC 95% de Wilson (evita IC [0%-0%] ilusório quando há 0 erros)."""
    n = len(outcomes)
    if n == 0:
        return 0.0, 0.0, 0.0
    k = sum(outcomes)
    p = k / n
    z2 = z * z
    denom = 1.0 + z2 / n
    center = (p + z2 / (2.0 * n)) / denom
    margin = (z * math.sqrt((p * (1.0 - p) + z2 / (4.0 * n)) / n)) / denom
    low = max(0.0, center - margin)
    high = min(1.0, center + margin)
    return round(p * 100.0, 1), round(low * 100.0, 1), round(high * 100.0, 1)


def percentile(values: list[float], pct: float) -> float:
    if not values:
        return 0.0
    ordered = sorted(values)
    idx = min(len(ordered) - 1, max(0, int(math.ceil(pct * len(ordered))) - 1))
    return round(ordered[idx], 3)


def decide_rule(fn_ci: tuple[float, float, float], fp_ci: tuple[float, float, float], p95_lat_s: float) -> str:
    """Aplica a regra pré-registrada (PASSOU / CAIU / INCONCLUSIVO) usando P95 <= 30 s."""
    _, fn_low, fn_high = fn_ci
    _, fp_low, fp_high = fp_ci
    if p95_lat_s > 30.0 or fn_low > 10.0 or fp_low > 15.0:
        return "CAIU"
    if fn_high <= 10.0 and fp_high <= 15.0 and p95_lat_s <= 30.0:
        return "PASSOU"
    return "INCONCLUSIVO"


def summarize_condition(name: str, records: list[dict[str, Any]]) -> dict[str, Any]:
    acc_flags = [1 if r["gabarito"] == r["predicao"] else 0 for r in records]
    fn_flags = [1 if r["predicao"] == "Barrar" else 0 for r in records if r["gabarito"] == "Passar"]
    fp_flags = [1 if r["predicao"] == "Passar" else 0 for r in records if r["gabarito"] == "Barrar"]

    acc_ci = wilson_rate_ci(acc_flags)
    fn_ci = wilson_rate_ci(fn_flags)
    fp_ci = wilson_rate_ci(fp_flags)
    latencies = [float(r["tempo_s"]) for r in records]
    med_lat = percentile(latencies, 0.50)
    p95_lat = percentile(latencies, 0.95)
    verdict_rule = decide_rule(fn_ci, fp_ci, p95_lat)

    return {
        "condicao": name,
        "n_total": len(records),
        "n_passar": len(fn_flags),
        "n_barrar": len(fp_flags),
        "acuracia_pct": acc_ci[0],
        "acuracia_ic95": [acc_ci[1], acc_ci[2]],
        "fn_pct": fn_ci[0],
        "fn_ic95": [fn_ci[1], fn_ci[2]],
        "fp_pct": fp_ci[0],
        "fp_ic95": [fp_ci[1], fp_ci[2]],
        "latencia_mediana_s": med_lat,
        "latencia_p95_s": p95_lat,
        "decisao_regra": verdict_rule,
        "engines": sorted({r["engine"] for r in records}),
    }


def load_cases(mode: str) -> list[dict[str, str]]:
    if mode == "pequeno":
        return SMALL_TEST_CASES
    from run_e1_benchmark import TEST_CASES_30

    return list(TEST_CASES_30)


def main() -> int:
    parser = argparse.ArgumentParser(description="Executa protocolo comparativo E1 do sem3.")
    parser.add_argument("--modo", choices=("pequeno", "completo"), default="pequeno")
    parser.add_argument("--offline", action="store_true", help="Desabilita Ollama (usa avaliador determinístico local)")
    parser.add_argument("--saida-json", default=None, help="Opcional: grava saída completa em JSON")
    args = parser.parse_args()

    cases = load_cases(args.modo)
    # Timeout elevado para 45 s + warmup fora da contagem (correção descoberta no teste pequeno: S01 estourou 25 s a frio)
    evaluator = SemanticEvaluator(prefer_ollama=not args.offline, timeout_s=45.0)
    regex_eval = KeywordBaselineEvaluator()

    if not args.offline and evaluator.is_ollama_available():
        evaluator.evaluate(
            ast_context="Arquivo=warmup.py (python) | Simbolos=function ping",
            transcription="Função simples de aquecimento do modelo local antes da medição.",
        )

    rec_full: list[dict[str, Any]] = []
    rec_no_ast: list[dict[str, Any]] = []
    rec_regex: list[dict[str, Any]] = []

    t_start = time.perf_counter()
    for case in cases:
        res_a = evaluator.evaluate(ast_context=case["ast"], transcription=case["transcricao"])
        rec_full.append(
            {
                "id": case["id"],
                "grupo": case["grupo"],
                "gabarito": case["gabarito"],
                "predicao": res_a.verdict,
                "score": res_a.scores.overall,
                "tempo_s": res_a.latency_s,
                "engine": res_a.engine_used,
                "feedback": res_a.feedback,
            }
        )

        raw_context = case.get("raw_code") or "NENHUMA - ABLAÇÃO"
        res_b = evaluator.evaluate(
            ast_context=raw_context,
            transcription=case["transcricao"],
            bypass_context_gate=True,
        )
        rec_no_ast.append(
            {
                "id": case["id"],
                "grupo": case["grupo"],
                "gabarito": case["gabarito"],
                "predicao": res_b.verdict,
                "score": res_b.scores.overall,
                "tempo_s": res_b.latency_s,
                "engine": res_b.engine_used,
                "feedback": res_b.feedback,
            }
        )

        res_c = regex_eval.evaluate(ast_context=case["ast"], transcription=case["transcricao"])
        rec_regex.append(
            {
                "id": case["id"],
                "grupo": case["grupo"],
                "gabarito": case["gabarito"],
                "predicao": res_c.verdict,
                "score": res_c.scores.overall,
                "tempo_s": res_c.latency_s,
                "engine": res_c.engine_used,
                "feedback": res_c.feedback,
            }
        )

    total_wall = round(time.perf_counter() - t_start, 2)
    summaries = [
        summarize_condition("A: Rastro Cognitivo (AST + Context Gate + Qwen 1.5B)", rec_full),
        summarize_condition("B: Rival Local (Código Bruto + Qwen 1.5B, sem AST/Gate)", rec_no_ast),
        summarize_condition("C: Piso Determinístico (Regex / Palavras-chave)", rec_regex),
    ]

    print(f"=== PROTOCOLO E1 (modo={args.modo}, N={len(cases)}, tempo_parede={total_wall}s) ===")
    print("| Condição | Acurácia [IC 95%] | FN [IC 95%] | FP [IC 95%] | Med / P95 (s) | Regra |")
    print("|:---|---:|---:|---:|---:|:---|")
    for s in summaries:
        print(
            f"| {s['condicao']} | {s['acuracia_pct']}% [{s['acuracia_ic95'][0]}%–{s['acuracia_ic95'][1]}%] | "
            f"{s['fn_pct']}% [{s['fn_ic95'][0]}%–{s['fn_ic95'][1]}%] | "
            f"{s['fp_pct']}% [{s['fp_ic95'][0]}%–{s['fp_ic95'][1]}%] | "
            f"{s['latencia_mediana_s']} / {s['latencia_p95_s']} | {s['decisao_regra']} |"
        )

    print("\n--- Detalhe Condição A ---")
    for r in rec_full:
        status = "OK" if r["gabarito"] == r["predicao"] else "ERRO"
        print(f"  {r['id']} ({r['grupo']}): gabarito={r['gabarito']} | pred={r['predicao']} ({r['score']}) | {r['tempo_s']}s | {r['engine']} | {status}")

    print("\n--- Detalhe Condição B (Sem AST) ---")
    for r in rec_no_ast:
        status = "OK" if r["gabarito"] == r["predicao"] else "ERRO"
        print(f"  {r['id']} ({r['grupo']}): gabarito={r['gabarito']} | pred={r['predicao']} ({r['score']}) | {r['tempo_s']}s | {r['engine']} | {status}")

    if args.saida_json:
        Path(args.saida_json).write_text(
            json.dumps(
                {"modo": args.modo, "summaries": summaries, "A": rec_full, "B": rec_no_ast, "C": rec_regex},
                ensure_ascii=False,
                indent=2,
            ),
            encoding="utf-8",
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
