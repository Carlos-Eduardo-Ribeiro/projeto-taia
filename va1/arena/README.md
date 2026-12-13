# Arena Dialética Multiagente — IA e Desigualdade Social (`va1/arena/`)

> **Disciplina:** Tópicos Avançados em Inteligência Artificial (AI4Good — UFRPE 2026.2)  
> **Atividade:** `[5] artefato · arena git repo` (`arn·c`) · **10 pontos** (5 itens de verificação · 2 pts/item)  
> **Tema Central:** *"A expansão da Inteligência Artificial até 2035 tende a reduzir a desigualdade social pela democratização (Utopia) ou a aprofundá-la pela concentração de capital e exclusão algorítmica (Distopia)?"*

---

## 1. Arquitetura Multi-Empresa (Sem Repetir Empresa)

Para eliminar vieses compartilhados de uma única família de modelos, a arena confronta agentes executados em **provedores externos de empresas distintas**, coordenados por um moderador determinístico ancorado em busca web em tempo real:

| Agente | Papel Dialético | Empresa / Provedor | Modelo | Temp. | `top_p` | Contexto | Ferramentas | Raciocínio (`Thinking`) | Prompt |
|---|---|---|---|---:|---:|---:|---|---|---|
| **Aegis** (`aegis`) | Moderador Baseado em Evidências | Orquestrador Determinístico (APIs Públicas Abertas) | `aegis-grounding-orchestrator-v1` | `0.00` | `1.00` | `16.384` | `web_search` | `structured_audit` (`256` tok, trace separado) | [`prompts/moderador.md`](prompts/moderador.md) |
| **Aurora** (`aurora`) | Agente Utópico (Democratização) | **Google** (`google`) | `Google Gemini 4 Neon (High)` (`gemini-4-neon-high`) | `0.75` | `0.95` | `32.768` | *(nenhuma — usa evidências do Aegis)* | `direct` (desativado) | [`prompts/utopico.md`](prompts/utopico.md) |
| **Orion** (`orion`) | Agente Distópico (Crítica Sistêmica) | **Anthropic** (`anthropic`) | `Anthropic Claude Sonnet 5.5` (`claude-sonnet-5-5`) | `0.20` | `0.85` | `32.768` | `web_search` | `extended_thinking` (`1.024` tok, 4 etapas separadas) | [`prompts/distopico.md`](prompts/distopico.md) |

Todos os hiperparâmetros, endpoints externos (`Google Gemini API`, `Anthropic Messages API`, `OpenRouter` e `Aegis Determinístico`) e validação de unicidade de empresa são declarados em [`config.yaml`](config.yaml) e carregados programaticamente por [`src/config_loader.py`](src/config_loader.py).

---

## 2. Diagrama de Papéis, Busca Web e Protocolo de Comunicação

### 2.1 Diagrama Visual de Alta Resolução (300 DPI)

![Diagrama da Arena Dialética Multiagente](figs/diagrama_arena.png)

### 2.2 Diagrama de Fluxo e Sequência (Mermaid)

```mermaid
flowchart TD
    CFG["Especificação Declarativa (config.yaml + prompts/*.md)"] --> WS["Busca Web em Tempo Real (src/web_search.py)"]
    WS -->|"World Bank API + Wikipedia PT + IBGE/Cetic.br + FMI"| AEGIS["Aegis (Moderador Determinístico · temp=0.0)"]
    AEGIS -->|"Fase 0 + Abertura com [E1]..[E8]"| AURORA["Aurora — Google Gemini 4 Neon (High) (temp=0.75 · modo direto)"]
    AURORA -->|"Rodada 1: Tese Utópica"| ORION["Orion — Anthropic Claude Sonnet 5.5 (temp=0.20 · Thinking + Web Search)"]
    WS -.->|"Busca Complementar (PNUD/FMI)"| ORION
    ORION -->|"Rodada 1: Thinking 4 etapas + Refutação"| AURORA
    AURORA -->|"Rodada 2: Réplica com Salvaguardas"| ORION
    ORION -->|"Rodada 2: Tréplica com Thinking"| AEGIS
    AEGIS -->|"Auditoria Factual + Síntese + 3 Diretrizes"| OUT["Artefatos em resultados/ (search_trace, reasoning_traces, debate_metrics, debate_log)"]
```

```mermaid
sequenceDiagram
    participant WS as Web Search Ao Vivo
    participant A as Aegis (Moderador)
    participant U as Aurora (Google)
    participant D as Orion (Anthropic · Thinking)
    WS->>A: Fase 0 — Indicadores [E1]..[E8] (Gini, Internet, IBGE/Cetic.br, FMI)
    A->>U: Rodada 1 — Abertura + Evidências + Questão Central
    U->>D: Rodada 1 — Tese Utópica (229 palavras, cita [E1]..[E8])
    WS->>D: Busca Complementar (PNUD/FMI — desigualdade de riqueza [E9])
    Note over D: Cadeia de Raciocínio Interna (119 palavras · 4 etapas)
    D->>U: Rodada 1 — Refutação Distópica (230 palavras + pergunta estrutural)
    U->>D: Rodada 2 — Réplica com 4 Salvaguardas (225 palavras)
    Note over D: Cadeia de Raciocínio Interna (136 palavras · 4 etapas)
    D->>A: Rodada 2 — Tréplica Sistêmica (234 palavras)
    Note over A: Auditoria de Grounding (131 palavras)
    A->>A: Turno Final — Síntese Imparcial + 3 Diretrizes de Governança
```

---

## 3. Protocolo Dialético Executado

1. **Fase 0 — Grounding Web em Tempo Real (`src/web_search.py`):** Aegis executa 3 consultas estruturadas (Índice de Gini do Brasil no Banco Mundial, exclusão digital/conectividade significativa e exposição do emprego à IA) recuperando `[E1]`–`[E8]` com URLs reais e timestamps UTC em [`resultados/search_trace.json`](resultados/search_trace.json).
2. **Rodada 1 — Tese vs. Refutação com Thinking:**
   - **Aegis** apresenta os indicadores oficiais (Gini Brasil 2024 = `50,3` vs `51,5` em 2023; internet = `84,46%`) e formula a pergunta central.
   - **Aurora (Google)** apresenta a tese de democratização via Edge AI aberta, infraestrutura pública digital e educação (`AIEd`).
   - **Orion (Anthropic)** realiza busca complementar (PNUD/FMI `[E9]`), executa a cadeia de raciocínio em 4 etapas (Premissas → Checagem `[E*]` → Riscos Estruturais → 2 Argumentos Centrais) e expõe a falácia de atribuição causal do Gini e a concentração de capital computacional.
3. **Rodada 2 — Réplica vs. Tréplica + Síntese Final:**
   - **Aurora (Google)** concede a causalidade pré-IA de `[E1]` e propõe 4 mecanismos concretos (tributação de lucros de automação/nuvem, condicionalidades em compras públicas, modelos compactos destilados e auditoria obrigatória).
   - **Orion (Anthropic)** audita as 4 salvaguardas em nova cadeia `<thinking>` (arbitragem fiscal, captura regulatória, assimetria técnica de auditoria e herança de vieses em modelos destilados).
   - **Aegis** consolida a síntese imparcial comparando os argumentos mais sólidos, separando fatos de premissas normativas e formulando **3 diretrizes concretas de governança** em [`resultados/debate_log.md`](resultados/debate_log.md).

---

## 4. Resumo Quantitativo da Execução Real

| Métrica | Valor Real Registrado | Artefato Comprobatório |
|---|---:|---|
| Provedores / Empresas Distintas | `3` (Google, Anthropic, Aegis Determinístico) | [`resultados/debate_metrics.json`](resultados/debate_metrics.json) |
| Rodadas Dialéticas / Turnos Totais | `2` rodadas / `6` turnos | [`resultados/debate_log.md`](resultados/debate_log.md) |
| Consultas Web Executadas / Evidências | `4` consultas / `10` resultados (`[E1]`–`[E9]`) | [`resultados/search_trace.json`](resultados/search_trace.json) |
| Turnos com Cadeia de Raciocínio (`Thinking`) | `4` / `4` (`2` Orion Anthropic + `2` Aegis) | [`resultados/reasoning_traces.json`](resultados/reasoning_traces.json) |
| Palavras de Thinking de Orion (Anthropic) | `255` palavras (`119` na R1 + `136` na R2) | [`resultados/reasoning_traces.json`](resultados/reasoning_traces.json) |
| Palavras de Argumento Público (Total) | `1.486` palavras nos `6` turnos | [`resultados/debate_metrics.json`](resultados/debate_metrics.json) |

---

## 5. Como Reproduzir e Validar

```powershell
# 1. Rodar a suíte completa de testes automatizados (config, busca, provedores, thinking e artefatos)
C:\codigos\projeto_taia\.venv\Scripts\python.exe -m unittest va1\arena\tests\test_arena.py -v

# 2. Regerar o diagrama visual em alta resolução (300 DPI)
C:\codigos\projeto_taia\.venv\Scripts\python.exe va1\arena\src\generate_diagram.py

# 3. Executar uma nova sessão ao vivo via APIs externas (Google Gemini + Anthropic Claude)
#    Defina GEMINI_API_KEY e ANTHROPIC_API_KEY no ambiente (nunca commitar chaves!)
C:\codigos\projeto_taia\.venv\Scripts\python.exe va1\arena\src\arena_runner.py --config va1\arena\config.yaml --saida va1\arena\resultados
```

---

## 6. Quadro-Resumo dos 5 Pontos de Verificação (10 pontos)

| # | Ponto de Verificação | Pontuação | Status | Artefato Principal |
|---|---|---:|---|---|
| **1** | **Subrepositório estruturado** | 2 pts | Concluído | Diretório isolado `va1/arena/` com [`CONTEXT.md`](CONTEXT.md) detalhando propósito, tema Desigualdade Social e arquitetura multi-empresa |
| **2** | **Diagrama e fluxo** | 2 pts | Concluído | [`README.md`](README.md) com diagramas Mermaid + figura 300 DPI [`figs/diagrama_arena.png`](figs/diagrama_arena.png) gerada por [`src/generate_diagram.py`](src/generate_diagram.py) |
| **3** | **Especificação de prompts** | 2 pts | Concluído | [`config.yaml`](config.yaml) + [`prompts/moderador.md`](prompts/moderador.md), [`prompts/utopico.md`](prompts/utopico.md), [`prompts/distopico.md`](prompts/distopico.md) validados por [`src/config_loader.py`](src/config_loader.py) |
| **4** | **Capacidade de busca** | 2 pts | Concluído | [`src/web_search.py`](src/web_search.py) + log real [`resultados/search_trace.json`](resultados/search_trace.json) (`4` consultas, `10` evidências com URLs e timestamps UTC) |
| **5** | **Capacidade de raciocínio** | 2 pts | Concluído | [`src/reasoning_engine.py`](src/reasoning_engine.py) + traces reais de Orion (Anthropic) e Aegis em [`resultados/reasoning_traces.json`](resultados/reasoning_traces.json) e [`resultados/debate_log.md`](resultados/debate_log.md) |

Para o relatório completo de auditoria com links diretos para o GitHub, consulte [`EVIDENCIAS_ARENA.md`](EVIDENCIAS_ARENA.md).
