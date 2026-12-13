"""Gera a Figura 2 do report-arena.tex: Evolução do Diálogo e Perfil de Raciocínio por Turno (300 DPI)."""

from __future__ import annotations

import json
import shutil
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.patches as mpatches
import matplotlib.pyplot as plt
import numpy as np

REPO_ROOT = Path(__file__).resolve().parent.parent.parent
METRICS_PATH = REPO_ROOT / "va1" / "arena" / "resultados" / "debate_metrics.json"


def main() -> None:
    data = json.loads(METRICS_PATH.read_text(encoding="utf-8"))
    turns = data["turns"]

    short_labels = [
        "T1.1\nAegis\n(Abertura)",
        "T1.2\nAurora\n(Google)",
        "T1.3\nOrion\n(Anthropic)",
        "T2.1\nAurora\n(Google)",
        "T2.2\nOrion\n(Anthropic)",
        "TFinal\nAegis\n(Síntese)",
    ]
    think_w = [t["thinking_words"] for t in turns]
    resp_w = [t["response_words"] for t in turns]
    lats = [t["latency_s"] for t in turns]

    fig, (ax1, ax2) = plt.subplots(
        1,
        2,
        figsize=(12.6, 4.9),
        dpi=300,
        gridspec_kw={"width_ratios": [1.35, 1.0]},
    )

    # === PAINEL ESQUERDO: Volume de Palavras (<thinking> vs Resposta) + Latência ===
    x = np.arange(len(short_labels))
    w = 0.56
    bars_resp = ax1.bar(x, resp_w, width=w, color="#1D4ED8", alpha=0.88, label="Argumento Público (palavras)")
    bars_think = ax1.bar(
        x,
        think_w,
        width=w,
        bottom=resp_w,
        color="#DC2626",
        alpha=0.82,
        hatch="//",
        edgecolor="#7F1D1D",
        label="Cadeia <thinking> Interna (palavras)",
    )

    for i, (rw, tw) in enumerate(zip(resp_w, think_w)):
        y_pub = 28 if i == 0 else rw / 2
        ax1.text(i, y_pub, f"{rw}", ha="center", va="center", color="white", fontsize=8.5, fontweight="bold")
        if tw > 0:
            ax1.text(i, rw + tw / 2, f"+{tw}", ha="center", va="center", color="white", fontsize=8.0, fontweight="bold")

    ax1.set_xticks(x)
    ax1.set_xticklabels(short_labels, fontsize=8.2)
    ax1.set_ylabel("Volume Textual (palavras)", fontsize=9.2, fontweight="bold", color="#1E293B")
    ax1.set_ylim(0, max(r + t for r, t in zip(resp_w, think_w)) + 110)
    ax1.set_title("(a) Evolução Quantitativa por Turno e Latência", fontsize=10.2, fontweight="bold", pad=10)
    ax1.grid(axis="y", linestyle="--", alpha=0.35)
    ax1.spines["top"].set_visible(False)

    ax1_lat = ax1.twinx()
    ax1_lat.plot(x, lats, color="#D97706", marker="o", linewidth=2.0, markersize=6, label="Latência (s)", zorder=5)
    offsets = [3.0, 2.2, 2.6, 2.2, 2.6, 3.0]
    for i, (lat, dy) in enumerate(zip(lats, offsets)):
        lbl_lat = f"{lat:.2f}s" if lat < 10 else f"{lat:.1f}s"
        ax1_lat.text(
            i,
            lat + dy,
            lbl_lat,
            ha="center",
            va="bottom",
            color="#92400E",
            fontsize=7.8,
            fontweight="bold",
            bbox=dict(boxstyle="round,pad=0.16", facecolor="white", edgecolor="#D97706", lw=0.8, alpha=0.95),
            zorder=6,
        )
    ax1_lat.set_ylabel("Latência por Turno (segundos)", fontsize=9.0, fontweight="bold", color="#B45309")
    ax1_lat.set_ylim(0, 42)
    ax1_lat.spines["top"].set_visible(False)

    h1, l1 = ax1.get_legend_handles_labels()
    h2, l2 = ax1_lat.get_legend_handles_labels()
    ax1.legend(h1 + h2, l1 + l2, loc="upper left", fontsize=7.6, frameon=True, facecolor="white", framealpha=0.92)

    # === PAINEL DIREITO: Fluxo Dialético de Evolução dos Argumentos ===
    ax2.set_xlim(0, 10)
    ax2.set_ylim(0, 10)
    ax2.axis("off")
    ax2.set_title("(b) Evolução Dialética e Concessões Empíricas", fontsize=10.2, fontweight="bold", pad=10)

    steps = [
        (
            8.35,
            "Fase 0 + T1.1 · Aegis (Grounding Web)",
            "Gini BR 2024=50,3 [E1] · Internet=84,46% [E2]\nIA concentrada em A/B [E4] · 40% empregos FMI [E7]",
            "#E0E7FF",
            "#3730A3",
        ),
        (
            6.35,
            "T1.2 · Aurora (Google) -> Tese Utópica",
            "Edge AI aberta + infraestrutura pública + AIEd [E6]\nCita queda do Gini como prova de reversibilidade",
            "#DCFCE7",
            "#15803D",
        ),
        (
            4.35,
            "T1.3 · Orion (Anthropic · Thinking 119w)",
            "Expõe falácia causal em [E1] + busca PNUD/FMI [E9]\nDesafia: qual incentivo obriga redistribuição?",
            "#FEE2E2",
            "#B91C1C",
        ),
        (
            2.35,
            "T2.1 -> T2.2 · Concessão & Tréplica (136w)",
            "Aurora concede [E1] e propõe 4 salvaguardas fiscais;\nOrion aponta arbitragem fiscal e captura regulatória",
            "#FEF3C7",
            "#B45309",
        ),
        (
            0.35,
            "TFinal · Aegis (Síntese · 3 Diretrizes)",
            "Separa fatos [E1-E9] de hipóteses normativas:\ninclusão significativa, auditoria aberta e redistribuição",
            "#F1F5F9",
            "#0E639C",
        ),
    ]

    for idx, (y, title, body, fc, ec) in enumerate(steps):
        rect = mpatches.FancyBboxPatch(
            (0.3, y),
            9.4,
            1.42,
            boxstyle="round,pad=0.05,rounding_size=0.18",
            facecolor=fc,
            edgecolor=ec,
            linewidth=1.4,
        )
        ax2.add_patch(rect)
        ax2.text(5.0, y + 1.06, title, ha="center", va="center", fontsize=8.3, fontweight="bold", color="#0F172A")
        ax2.text(5.0, y + 0.44, body, ha="center", va="center", fontsize=7.4, color="#1E293B", linespacing=1.22)
        if idx < len(steps) - 1:
            ax2.annotate(
                "",
                xy=(5.0, steps[idx + 1][0] + 1.48),
                xytext=(5.0, y - 0.04),
                arrowprops=dict(arrowstyle="-|>", color="#475569", lw=1.4),
            )

    plt.tight_layout()
    out_targets = [
        REPO_ROOT / "va1" / "arena_tech_report" / "figs" / "evolucao_dialogo.png",
        REPO_ROOT / "overleaf_repo" / "projeto_arena_desigualdade" / "figs" / "evolucao_dialogo.png",
    ]
    for p in out_targets:
        p.parent.mkdir(parents=True, exist_ok=True)
        fig.savefig(p, bbox_inches="tight", dpi=300)
        print("Gerado:", p)

    # Copia diagrama_arena.png para ambas as pastas de figuras
    src_diag = REPO_ROOT / "va1" / "arena" / "figs" / "diagrama_arena.png"
    for dst in (
        REPO_ROOT / "va1" / "arena_tech_report" / "figs" / "diagrama_arena.png",
        REPO_ROOT / "overleaf_repo" / "projeto_arena_desigualdade" / "figs" / "diagrama_arena.png",
    ):
        shutil.copy2(src_diag, dst)
        print("Copiado:", dst)


if __name__ == "__main__":
    main()
