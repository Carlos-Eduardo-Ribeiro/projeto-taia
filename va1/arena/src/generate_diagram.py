"""Gera o diagrama visual de papéis multi-empresa, fluxo de busca web e raciocínio da Arena (300 DPI)."""

from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.patches as mpatches
import matplotlib.pyplot as plt


def box(ax, x, y, w, h, text, fc, ec, fs=8.2, bold=False):
    p = mpatches.FancyBboxPatch(
        (x, y),
        w,
        h,
        boxstyle="round,pad=0.04,rounding_size=0.10",
        facecolor=fc,
        edgecolor=ec,
        linewidth=1.7,
    )
    ax.add_patch(p)
    ax.text(
        x + w / 2,
        y + h / 2,
        text,
        ha="center",
        va="center",
        fontsize=fs,
        fontweight="bold" if bold else "normal",
        color="#111827",
        linespacing=1.28,
    )


def arrow(ax, x1, y1, x2, y2, label="", lx=None, ly=None, rad=0.0, color="#374151", ls="-"):
    ax.annotate(
        "",
        xy=(x2, y2),
        xytext=(x1, y1),
        arrowprops=dict(
            arrowstyle="-|>",
            color=color,
            lw=1.6,
            linestyle=ls,
            connectionstyle=f"arc3,rad={rad}",
        ),
    )
    if label:
        mx = lx if lx is not None else (x1 + x2) / 2
        my = ly if ly is not None else (y1 + y2) / 2
        ax.text(
            mx,
            my,
            label,
            fontsize=7.6,
            ha="center",
            va="center",
            color=color,
            fontweight="bold",
            bbox=dict(boxstyle="round,pad=0.20", facecolor="white", edgecolor="#E2E8F0", lw=0.6, alpha=0.96),
        )


def main() -> None:
    fig, ax = plt.subplots(figsize=(13.2, 6.8), dpi=300)
    ax.set_xlim(0, 13.6)
    ax.set_ylim(0, 7.0)
    ax.axis("off")

    # Título e subtítulo
    ax.text(
        6.8,
        6.68,
        "Arena Dialética Multiagente — Inteligência Artificial e Desigualdade Social",
        ha="center",
        va="center",
        fontsize=13.0,
        fontweight="bold",
        color="#0F172A",
    )
    ax.text(
        6.8,
        6.34,
        "Arquitetura Multi-Empresa (sem repetir empresa): Google × Anthropic + Moderador Determinístico com Busca Web Ao Vivo",
        ha="center",
        va="center",
        fontsize=8.8,
        color="#475569",
    )

    # Linha superior (y = 4.75 .. 6.00)
    box(
        ax,
        0.35,
        4.75,
        2.85,
        1.25,
        "Especificação Declarativa\nconfig.yaml + prompts/*.md\n\nEmpresas, Temperaturas,\nContexto, Ferramentas & Thinking",
        "#F1F5F9",
        "#475569",
        fs=7.9,
    )

    box(
        ax,
        3.95,
        4.75,
        3.55,
        1.25,
        "Busca Web em Tempo Real\nsrc/web_search.py (Item 4)\n\nWorld Bank API (Gini / Internet)\n+ Wikipedia PT + IBGE/Cetic.br + FMI",
        "#DBEAFE",
        "#1D4ED8",
        fs=7.9,
    )

    box(
        ax,
        8.35,
        4.75,
        4.90,
        1.25,
        "Aegis — Moderador Baseado em Evidências\nOrquestrador Determinístico · temp=0.0 · ctx=16k · web_search\n\nFase 0: Grounding [E1]..[E8]  ·  Rodada 1: Abertura\nTurno Final: Auditoria Factual & Síntese (3 Diretrizes)",
        "#E0E7FF",
        "#3730A3",
        fs=7.9,
    )

    # Linha intermediária (y = 2.15 .. 3.85)
    box(
        ax,
        0.35,
        2.15,
        4.60,
        1.70,
        "Aurora — Agente Utópico (Democratização)\nEmpresa: Google  ·  Modelo: Gemini 4 Neon (High)\ntemp=0.75 · top_p=0.95 · ctx=32k · modo direto\n\nRodada 1: Edge AI aberta, infraestrutura pública e AIEd\nRodada 2: Tributação, compras públicas e auditoria",
        "#DCFCE7",
        "#15803D",
        fs=7.9,
    )

    box(
        ax,
        5.55,
        2.42,
        2.10,
        1.16,
        "Protocolo\nDialético\n(2 Rodadas)\narena_runner.py",
        "#FEF3C7",
        "#B45309",
        fs=8.1,
        bold=True,
    )

    box(
        ax,
        8.25,
        2.15,
        5.00,
        1.70,
        "Orion — Agente Distópico (Crítica Sistêmica)\nEmpresa: Anthropic  ·  Modelo: Claude Sonnet 5.5\ntemp=0.20 · top_p=0.85 · ctx=32k · web_search + Thinking\n\nCadeia <thinking> 4 etapas separada de <resposta>\nRodadas 1 e 2: Capital, captura regulatória e vieses [E*]",
        "#FEE2E2",
        "#B91C1C",
        fs=7.9,
    )

    # Linha inferior (y = 0.30 .. 1.40)
    box(
        ax,
        0.35,
        0.30,
        12.90,
        1.10,
        "Artefatos Auditáveis Persistidos em va1/arena/resultados/\n"
        "search_trace.json (4 consultas · 10 evidências + URLs UTC)   ·   reasoning_traces.json (cadeias <thinking> Anthropic & Aegis)\n"
        "debate_metrics.json (Google vs Anthropic · palavras e latências)   ·   debate_log.md (transcrição completa + síntese)",
        "#F8FAFC",
        "#0E639C",
        fs=8.0,
    )

    # Setas superiores (sem sobreposição)
    arrow(ax, 3.20, 5.38, 3.95, 5.38, "config", lx=3.58, ly=5.62, color="#475569")
    arrow(ax, 7.50, 5.38, 8.35, 5.38, "[E1]..[E8]", lx=7.92, ly=5.62, color="#1D4ED8")

    # Setas da camada superior para a intermediária (bem espaçadas)
    arrow(
        ax,
        5.72,
        4.75,
        9.40,
        3.85,
        "busca complementar (PNUD/FMI)",
        lx=6.60,
        ly=4.34,
        rad=0.0,
        color="#1D4ED8",
        ls="--",
    )
    arrow(
        ax,
        10.80,
        4.75,
        6.80,
        3.58,
        "abertura & síntese",
        lx=10.85,
        ly=4.34,
        rad=0.0,
        color="#3730A3",
    )

    # Setas bidirecionais entre Aurora <-> Protocolo <-> Orion
    arrow(ax, 4.95, 3.16, 5.55, 3.16, "", color="#15803D")
    arrow(ax, 5.55, 2.84, 4.95, 2.84, "", color="#B45309")
    arrow(ax, 7.65, 3.16, 8.25, 3.16, "", color="#B45309")
    arrow(ax, 8.25, 2.84, 7.65, 2.84, "", color="#B91C1C")

    # Setas para a camada de persistência
    arrow(ax, 6.60, 2.42, 6.60, 1.40, "logs, métricas & evidências", lx=6.60, ly=1.82, color="#0E639C")
    arrow(ax, 10.75, 2.15, 10.75, 1.40, "trace <thinking> separado", lx=11.95, ly=1.78, color="#B91C1C", ls="--")

    out = Path(__file__).resolve().parent.parent / "figs" / "diagrama_arena.png"
    out.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out, bbox_inches="tight", dpi=300)
    print("Diagrama gerado:", out)


if __name__ == "__main__":
    main()
