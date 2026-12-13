"""Orquestrador da Arena Dialética Multiagente — IA e Desigualdade Social.

Arquitetura Multi-Empresa (sem repetir empresa):
  - Moderador Aegis: Orquestrador Determinístico + Busca Web Ao Vivo (World Bank + Wikipedia PT + DuckDuckGo)
  - Agente Utópico Aurora: Google (Gemini 4 Neon (High))
  - Agente Distópico Orion: Anthropic (Claude Sonnet 5.5 · Extended Thinking + Busca Web)

Protocolo completo em 2 rodadas:
  - Fase 0: Busca web em tempo real (Aegis)
  - Rodada 1: Abertura (Aegis) -> Tese Utópica (Aurora) -> Busca Complementar + Refutação com Thinking (Orion)
  - Rodada 2: Réplica (Aurora) -> Tréplica com Thinking (Orion) -> Síntese Imparcial com Auditoria (Aegis)

Salva 4 artefatos auditáveis em `va1/arena/resultados/`:
  - search_trace.json
  - reasoning_traces.json
  - debate_metrics.json
  - debate_log.md
"""

from __future__ import annotations

import argparse
import json
import sys
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

ARENA_ROOT = Path(__file__).resolve().parent.parent
if str(ARENA_ROOT) not in sys.path:
    sys.path.insert(0, str(ARENA_ROOT))

from src.config_loader import ArenaConfig, load_arena_config
from src.reasoning_engine import AgentTurnOutput, MultiProviderReasoningClient
from src.web_search import LiveWebSearchTool


def run_arena(
    config: ArenaConfig,
    search_tool: LiveWebSearchTool,
    llm_client: MultiProviderReasoningClient,
    output_dir: Path,
) -> dict[str, Any]:
    """Executa a arena multi-empresa e grava os 4 artefatos de auditoria."""
    t_total0 = time.perf_counter()
    started_utc = datetime.now(timezone.utc).isoformat()
    output_dir.mkdir(parents=True, exist_ok=True)

    aegis = config.agentes["moderador"]
    aurora = config.agentes["utopico"]
    orion = config.agentes["distopico"]

    # === FASE 0: Grounding em Tempo Real (Moderador Aegis) ===
    if config.busca_ativada and "web_search" in aegis.ferramentas_ativadas:
        for query in config.busca_consultas_iniciais:
            print(f"[Busca Web · {aegis.id}] {query}")
            search_tool.search(query=query, agent_id=aegis.id)

    evidence_block = search_tool.format_evidence_block()
    turns: list[AgentTurnOutput] = []

    # === RODADA 1 ===
    print("[Turno 1.1] Aegis (Moderador) abrindo o debate...")
    t_open = llm_client.generate_turn(
        agent=aegis,
        turn_label="Rodada 1 — Abertura do Moderador",
        user_prompt=(
            f"TEMA DO DEBATE: {config.tema_central}\n\n"
            f"{evidence_block}\n\n"
            "Abra o debate citando explicitamente os indicadores [E1] e [E2] "
            "sobre desigualdade de renda (Gini) e acesso à internet, e formule a pergunta inicial para Aurora e Orion."
        ),
    )
    turns.append(t_open)

    print(f"[Turno 1.2] Aurora ({aurora.empresa} · {aurora.modelo_exibicao}) apresentando tese...")
    t_uto1 = llm_client.generate_turn(
        agent=aurora,
        turn_label="Rodada 1 — Tese Utópica (Aurora)",
        user_prompt=(
            f"TEMA: {config.tema_central}\n\n"
            f"{evidence_block}\n\n"
            f"ABERTURA DO MODERADOR AEGIS:\n{t_open.public_argument}\n\n"
            "Apresente sua tese utópica sobre como a IA (modelos abertos locais, educação/saúde acessíveis e políticas públicas) "
            "pode reduzir a desigualdade social até 2035, citando as evidências [E*] fornecidas."
        ),
    )
    turns.append(t_uto1)

    # Busca complementar do agente Distópico Orion (se ferramenta ativada)
    if config.busca_ativada and "web_search" in orion.ferramentas_ativadas:
        q_orion = "viés algorítmico desigualdade social racismo discriminação crédito inteligência artificial"
        print(f"[Busca Web · {orion.id}] {q_orion}")
        search_tool.search(query=q_orion, agent_id=orion.id)
        evidence_block = search_tool.format_evidence_block()

    print(f"[Turno 1.3] Orion ({orion.empresa} · {orion.modelo_exibicao} · Thinking) refutando tese utópica...")
    t_dis1 = llm_client.generate_turn(
        agent=orion,
        turn_label="Rodada 1 — Refutação Distópica com Thinking (Orion)",
        user_prompt=(
            f"TEMA: {config.tema_central}\n\n"
            f"{evidence_block}\n\n"
            f"TESE DE AURORA (UTÓPICA):\n{t_uto1.public_argument}\n\n"
            "Execute rigorosamente as 4 etapas dentro de <thinking>...</thinking> e entregue sua refutação sistêmica "
            "em <resposta>...</resposta>, expondo os pontos cegos estruturais da fala de Aurora com base nas evidências [E*]."
        ),
    )
    turns.append(t_dis1)

    # === RODADA 2 ===
    if config.rodadas >= 2:
        print(f"[Turno 2.1] Aurora ({aurora.empresa}) apresentando réplica...")
        t_uto2 = llm_client.generate_turn(
            agent=aurora,
            turn_label="Rodada 2 — Réplica Utópica (Aurora)",
            user_prompt=(
                f"{evidence_block}\n\n"
                f"REFUTAÇÃO DE ORION (DISTÓPICO):\n{t_dis1.public_argument}\n\n"
                "Responda diretamente às críticas de Orion propondo mecanismos concretos (modelos locais em hardware modesto, "
                "auditoria aberta, infraestrutura pública e redistribuição) para evitar o cenário distópico."
            ),
        )
        turns.append(t_uto2)

        print(f"[Turno 2.2] Orion ({orion.empresa} · Thinking) apresentando tréplica...")
        t_dis2 = llm_client.generate_turn(
            agent=orion,
            turn_label="Rodada 2 — Tréplica Distópica com Thinking (Orion)",
            user_prompt=(
                f"{evidence_block}\n\n"
                f"RÉPLICA DE AURORA:\n{t_uto2.public_argument}\n\n"
                "Execute novamente a cadeia de raciocínio em <thinking>...</thinking> auditando se as salvaguardas propostas "
                "por Aurora realmente superam os incentivos de concentração de capital e exclusão digital, e apresente sua tréplica em <resposta>...</resposta>."
            ),
        )
        turns.append(t_dis2)

    # === SÍNTESE FINAL DO MODERADOR ===
    print("[Turno Final] Aegis (Moderador · Auditoria) gerando síntese imparcial...")
    transcript_summary = "\n\n".join(f"### {t.turn_label} ({t.agent_name})\n{t.public_argument}" for t in turns)
    t_synth = llm_client.generate_turn(
        agent=aegis,
        turn_label="Síntese Final do Moderador (Aegis)",
        user_prompt=(
            f"TEMA: {config.tema_central}\n\n"
            f"{evidence_block}\n\n"
            f"HISTÓRICO DO DEBATE:\n{transcript_summary}\n\n"
            "Avalie qual agente sustentou melhor suas afirmações nas evidências [E*] e onde houve extrapolação. "
            "Escreva a síntese imparcial comparando os pontos mais fortes de Aurora e Orion e liste 3 diretrizes "
            "concretas de governança para reduzir a desigualdade social na era da IA."
        ),
    )
    turns.append(t_synth)

    total_wall_s = round(time.perf_counter() - t_total0, 2)

    # === PERSISTÊNCIA DOS 4 ARTEFATOS ===
    search_payload = {
        "started_utc": started_utc,
        "total_queries": len(search_tool.history),
        "total_results": sum(len(h.results) for h in search_tool.history),
        "queries": [h.to_dict() for h in search_tool.history],
    }
    (output_dir / "search_trace.json").write_text(
        json.dumps(search_payload, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )

    reasoning_entries = [
        {
            "turn_label": t.turn_label,
            "agent_id": t.agent_id,
            "company": t.company,
            "provider": t.provider,
            "model": t.model,
            "temperature": t.temperature,
            "reasoning_mode": t.reasoning_mode,
            "thinking_word_count": t.thinking_word_count,
            "response_word_count": t.response_word_count,
            "latency_s": t.latency_s,
            "reasoning_trace": t.reasoning_trace,
        }
        for t in turns
        if t.reasoning_enabled
    ]
    (output_dir / "reasoning_traces.json").write_text(
        json.dumps(
            {
                "started_utc": started_utc,
                "thinking_turns_count": len(reasoning_entries),
                "traces": reasoning_entries,
            },
            ensure_ascii=False,
            indent=2,
        ),
        encoding="utf-8",
    )

    distinct_companies = sorted({ag.empresa for ag in config.agentes.values()})
    metrics_payload = {
        "experimento": config.nome,
        "tema_central": config.tema_central,
        "arquitetura": config.arquitetura,
        "started_utc": started_utc,
        "total_wall_time_s": total_wall_s,
        "rodadas": config.rodadas,
        "empresas_distintas": distinct_companies,
        "total_turns": len(turns),
        "search_queries_executed": len(search_tool.history),
        "search_results_collected": sum(len(h.results) for h in search_tool.history),
        "thinking_turns_with_trace": sum(1 for r in reasoning_entries if r["thinking_word_count"] > 0),
        "turns": [
            {
                "turn_label": t.turn_label,
                "agent_id": t.agent_id,
                "company": t.company,
                "provider": t.provider,
                "model": t.model,
                "temperature": t.temperature,
                "reasoning_enabled": t.reasoning_enabled,
                "thinking_words": t.thinking_word_count,
                "response_words": t.response_word_count,
                "latency_s": t.latency_s,
            }
            for t in turns
        ],
    }
    (output_dir / "debate_metrics.json").write_text(
        json.dumps(metrics_payload, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )

    md_lines = [
        f"# Transcrição Oficial — {config.nome}",
        "",
        f"- **Data (UTC):** `{started_utc}`",
        f"- **Tema Central:** {config.tema_central}",
        f"- **Arquitetura Multi-Empresa:** `{' · '.join(distinct_companies)}`",
        f"- **Tempo Total de Execução:** `{total_wall_s} s`",
        f"- **Consultas Web Executadas:** `{len(search_tool.history)}` (`{search_payload['total_results']}` evidências coletadas)",
        f"- **Turnos com Cadeia de Raciocínio (`<thinking>`):** `{metrics_payload['thinking_turns_with_trace']}` / `{len(reasoning_entries)}`",
        "",
        "## Evidências Coletadas em Tempo Real (Grounding)",
        "",
        "```text",
        evidence_block,
        "```",
        "",
        "---",
        "",
    ]

    for t in turns:
        md_lines.append(f"## {t.turn_label}")
        md_lines.append(
            f"> **Agente:** `{t.agent_name}` · **Empresa:** `{t.company}` · **Modelo:** `{t.model}` · "
            f"**Temperatura:** `{t.temperature}` · **Raciocínio:** `{t.reasoning_mode}` · **Latência:** `{t.latency_s} s`"
        )
        md_lines.append("")
        if t.reasoning_enabled and t.reasoning_trace:
            md_lines.append("<details>")
            md_lines.append(
                f"<summary>Cadeia de Raciocínio Interna (&lt;thinking&gt; · {t.thinking_word_count} palavras)</summary>"
            )
            md_lines.append("")
            md_lines.append(t.reasoning_trace)
            md_lines.append("")
            md_lines.append("</details>")
            md_lines.append("")
        md_lines.append("### Argumento Público")
        md_lines.append("")
        md_lines.append(t.public_argument)
        md_lines.append("")
        md_lines.append("---")
        md_lines.append("")

    (output_dir / "debate_log.md").write_text("\n".join(md_lines), encoding="utf-8")
    return metrics_payload


def main() -> int:
    parser = argparse.ArgumentParser(description="Executa a Arena Dialética Multiagente sobre Desigualdade Social.")
    parser.add_argument("--config", default=str(ARENA_ROOT / "config.yaml"))
    parser.add_argument("--saida", default=str(ARENA_ROOT / "resultados"))
    args = parser.parse_args()

    cfg = load_arena_config(args.config)
    search_tool = LiveWebSearchTool(
        enabled_sources=cfg.busca_fontes,
        max_results=cfg.busca_max_resultados,
        timeout_s=cfg.busca_timeout_s,
    )
    llm_client = MultiProviderReasoningClient(
        provedores=cfg.provedores,
        timeout_s=cfg.llm_timeout_s,
        seed=cfg.seed,
    )
    metrics = run_arena(cfg, search_tool, llm_client, Path(args.saida))
    print("\n=== ARENA CONCLUÍDA ===")
    print(json.dumps(metrics, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
