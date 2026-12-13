"""Gera figura de arquitetura (9 passos · Edge AI + LGPD) para o artigo LNCS no Overleaf."""

from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.patches as mpatches
import matplotlib.pyplot as plt


def draw_box(ax, x, y, w, h, text, face, edge, fontsize=8.2, bold=False):
    box = mpatches.FancyBboxPatch(
        (x, y),
        w,
        h,
        boxstyle="round,pad=0.02,rounding_size=0.05",
        facecolor=face,
        edgecolor=edge,
        linewidth=1.5,
    )
    ax.add_patch(box)
    ax.text(
        x + w / 2,
        y + h / 2,
        text,
        ha="center",
        va="center",
        fontsize=fontsize,
        fontweight="bold" if bold else "normal",
        color="#111827",
        linespacing=1.25,
    )


def draw_arrow(ax, x1, y1, x2, y2, label="", lx=None, ly=None, rad=0.0, color="#374151", ls="-"):
    ax.annotate(
        "",
        xy=(x2, y2),
        xytext=(x1, y1),
        arrowprops=dict(
            arrowstyle="-|>",
            color=color,
            lw=1.5,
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
            bbox=dict(boxstyle="round,pad=0.18", facecolor="white", edgecolor="none", alpha=0.92),
        )


def main() -> None:
    fig, ax = plt.subplots(figsize=(12.2, 5.6), dpi=300)
    ax.set_xlim(0, 12.6)
    ax.set_ylim(0, 5.9)
    ax.axis("off")

    # Fronteira local (LGPD)
    local_bg = mpatches.FancyBboxPatch(
        (0.2, 0.35),
        8.75,
        5.25,
        boxstyle="round,pad=0.05,rounding_size=0.12",
        facecolor="#F8FAFC",
        edgecolor="#0E639C",
        linewidth=1.8,
        linestyle="--",
    )
    ax.add_patch(local_bg)
    ax.text(
        0.4,
        5.36,
        "PC DO ALUNO — Processamento 100% Local (Áudio e Código morrem na RAM)",
        fontsize=9.5,
        fontweight="bold",
        color="#0E639C",
    )

    # Fronteira nuvem
    cloud_bg = mpatches.FancyBboxPatch(
        (9.65, 0.35),
        2.75,
        5.25,
        boxstyle="round,pad=0.05,rounding_size=0.12",
        facecolor="#FEFCE8",
        edgecolor="#B45309",
        linewidth=1.8,
        linestyle="--",
    )
    ax.add_patch(cloud_bg)
    ax.text(
        9.82,
        5.36,
        "PORTAL WEB (Nuvem)",
        fontsize=9.5,
        fontweight="bold",
        color="#B45309",
    )

    C_PESSOA = ("#DCFCE7", "#15803D")
    C_REGRA = ("#DBEAFE", "#1D4ED8")
    C_IA = ("#FEF3C7", "#B45309")

    # Linha superior (Passos 1 -> 2 -> 3 -> 4)
    draw_box(ax, 0.45, 3.95, 1.80, 0.95, "1. Aluno salva/cola\ncódigo no VS Code\n(Pessoa)", *C_PESSOA)
    draw_box(ax, 2.60, 3.95, 1.80, 0.95, "2. Diff + Extração\nde AST\n(Regra · <1 ms)", *C_REGRA)
    draw_box(ax, 4.75, 3.95, 1.80, 0.95, "3. Filtro de\nMudança Vital\n(Regra)", *C_REGRA)
    draw_box(ax, 6.95, 3.95, 1.75, 0.95, "4. Alerta não-\nintrusivo na IDE\n(Pessoa)", *C_PESSOA)

    draw_arrow(ax, 2.25, 4.42, 2.60, 4.42)
    draw_arrow(ax, 4.40, 4.42, 4.75, 4.42)
    draw_arrow(ax, 6.55, 4.42, 6.95, 4.42, "Sim", lx=6.75, ly=4.62)

    # Linha inferior (Passos 5 -> 6 -> 7 -> 8) em background
    draw_box(ax, 0.45, 1.45, 1.80, 1.05, "5. faster-whisper\nsmall (int8) em RAM\n(IA · zera áudio)", *C_IA)
    draw_box(ax, 2.60, 1.45, 1.80, 1.05, "6. Context Gate T4\n+ Prompt AST/Rubrica\n(Regra)", *C_REGRA)
    draw_box(ax, 4.75, 1.45, 1.80, 1.05, "7. Qwen2.5-Coder\n1.5B (Ollama/GGUF)\n(IA · background)", *C_IA)
    draw_box(ax, 6.95, 1.45, 1.75, 1.05, "8. Veredito + Histórico\nSomente Leitura\n(Regra · LGPD)", *C_REGRA)

    # Setas 4 -> 5 (grava voz) e 4 -> 8 (ignora = evasão)
    draw_arrow(
        ax,
        7.30,
        3.95,
        1.35,
        2.50,
        "Grava voz (execução em background)",
        lx=3.95,
        ly=3.26,
        rad=0.06,
        color="#15803D",
    )
    draw_arrow(
        ax,
        8.05,
        3.95,
        8.05,
        2.50,
        "Ignora\n(Evasão)",
        lx=8.05,
        ly=3.22,
        color="#B91C1C",
        ls="--",
    )

    draw_arrow(ax, 2.25, 1.98, 2.60, 1.98)
    draw_arrow(ax, 4.40, 1.98, 4.75, 1.98)
    draw_arrow(ax, 6.55, 1.98, 6.95, 1.98)

    # Passo 9 no servidor/portal
    draw_box(
        ax,
        9.90,
        2.15,
        2.25,
        1.85,
        "9. Dashboard do Professor\n(Railway · LGPD)\n\nGrafo de Lacunas,\nRadar 4D e Evasão\n(SEM código / SEM áudio)",
        *C_REGRA,
        fontsize=8.2,
    )
    draw_arrow(
        ax,
        8.70,
        1.98,
        9.90,
        3.05,
        "Só métricas\nsanitizadas",
        lx=9.30,
        ly=2.92,
        color="#0E639C",
    )

    # Legenda inferior
    legend_items = [
        mpatches.Patch(facecolor=C_PESSOA[0], edgecolor=C_PESSOA[1], label="Pessoa (sem travar editor)"),
        mpatches.Patch(facecolor=C_REGRA[0], edgecolor=C_REGRA[1], label="Regra Determinística"),
        mpatches.Patch(facecolor=C_IA[0], edgecolor=C_IA[1], label="IA Local (Edge AI · R$ 0)"),
    ]
    ax.legend(handles=legend_items, loc="lower left", bbox_to_anchor=(0.03, 0.08), ncol=3, frameon=False, fontsize=8.5)

    out_paths = [
        Path(__file__).resolve().parent / "arquitetura_rastro.png",
        Path(__file__).resolve().parent.parent.parent / "overleaf_repo" / "projeto_rastro_cognitivo" / "figs" / "arquitetura_rastro.png",
    ]
    for p in out_paths:
        p.parent.mkdir(parents=True, exist_ok=True)
        fig.savefig(p, bbox_inches="tight", dpi=300)
        print("Gerado:", p)


if __name__ == "__main__":
    main()
