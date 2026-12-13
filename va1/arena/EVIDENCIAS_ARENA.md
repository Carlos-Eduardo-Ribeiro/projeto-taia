# Evidências de Verificação — `[5] artefato · arena git repo`

- **Disciplina:** Tópicos Avançados em Inteligência Artificial (AI4Good — UFRPE 2026.2)
- **Atividade no Projeto:** `[5] artefato · arena git repo`
- **Código no Painel:** `arn·c`
- **Pontuação Total:** 10 pontos (5 itens de verificação · 2 pontos por item)
- **Discente:** Carlos Eduardo Ribeiro
- **Harness Operacional:** Antigravity (Google DeepMind — Orquestração Multiagente)
- **Arquitetura Multi-Empresa:** **Google** (`Gemini 4 Neon (High)`) × **Anthropic** (`Claude Sonnet 5.5` · Extended Thinking + Busca Web) + **Aegis** (Orquestrador Determinístico + Busca Web Ao Vivo)
- **Repositório Canônico:** [`https://github.com/Carlos-Eduardo-Ribeiro/projeto-taia`](https://github.com/Carlos-Eduardo-Ribeiro/projeto-taia)

---

## Descrição da Atividade
> *"ambiente experimental de múltiplos agentes concorrentes ou colaborativos debatendo cenários complexos (utopia x distopia) em torno dos impactos da inteligência artificial."*

---

## Quadro-Resumo dos 5 Pontos de Verificação (10 pontos)

| # | Ponto de Verificação | Pontuação | Status | Evidência Principal no Repositório (Links Diretos GitHub) |
|---|---|---:|---|---|
| **1** | **Subrepositório estruturado** | 2 pts | Concluído | Diretório isolado e modularizado em [`va1/arena/`](https://github.com/Carlos-Eduardo-Ribeiro/projeto-taia/tree/develop/va1/arena) contendo [`CONTEXT.md`](https://github.com/Carlos-Eduardo-Ribeiro/projeto-taia/blob/develop/va1/arena/CONTEXT.md) com propósito experimental, recorte temático em **Inteligência Artificial e Desigualdade Social** (eixos de renda/Gini, exclusão digital e discriminação algorítmica), papéis multi-empresa sem repetição de fornecedor, árvore completa do subrepositório e suíte de testes [`tests/test_arena.py`](https://github.com/Carlos-Eduardo-Ribeiro/projeto-taia/blob/develop/va1/arena/tests/test_arena.py). |
| **2** | **Diagrama e fluxo** | 2 pts | Concluído | [`README.md`](https://github.com/Carlos-Eduardo-Ribeiro/projeto-taia/blob/develop/va1/arena/README.md) documentando papéis, responsabilidades, tabela completa de empresas/modelos/temperaturas, protocolo dialético em 2 rodadas + síntese final, **2 diagramas Mermaid** (fluxo e sequência) e figura vetorial rasterizada em **300 DPI** [`figs/diagrama_arena.png`](https://github.com/Carlos-Eduardo-Ribeiro/projeto-taia/blob/develop/va1/arena/figs/diagrama_arena.png) gerada por [`src/generate_diagram.py`](https://github.com/Carlos-Eduardo-Ribeiro/projeto-taia/blob/develop/va1/arena/src/generate_diagram.py). |
| **3** | **Especificação de prompts** | 2 pts | Concluído | Especificação 100% declarativa e validada programaticamente por [`src/config_loader.py`](https://github.com/Carlos-Eduardo-Ribeiro/projeto-taia/blob/develop/va1/arena/src/config_loader.py) (incluindo checagem automática de não repetição de empresa) em [`config.yaml`](https://github.com/Carlos-Eduardo-Ribeiro/projeto-taia/blob/develop/va1/arena/config.yaml) — definindo temperaturas (`0.00`, `0.75`, `0.20`), `top_p`, janelas de contexto (`16k`/`32k`), ferramentas e budgets de *thinking* — combinada aos system prompts isolados em [`prompts/moderador.md`](https://github.com/Carlos-Eduardo-Ribeiro/projeto-taia/blob/develop/va1/arena/prompts/moderador.md), [`prompts/utopico.md`](https://github.com/Carlos-Eduardo-Ribeiro/projeto-taia/blob/develop/va1/arena/prompts/utopico.md) e [`prompts/distopico.md`](https://github.com/Carlos-Eduardo-Ribeiro/projeto-taia/blob/develop/va1/arena/prompts/distopico.md). |
| **4** | **Capacidade de busca** | 2 pts | Concluído | Integração funcional de busca web em tempo de execução em [`src/web_search.py`](https://github.com/Carlos-Eduardo-Ribeiro/projeto-taia/blob/develop/va1/arena/src/web_search.py) (`World Bank Open Data API`, `Wikipedia PT API` e `DuckDuckGo HTML`), comprovada pelo log auditável real [`resultados/search_trace.json`](https://github.com/Carlos-Eduardo-Ribeiro/projeto-taia/blob/develop/va1/arena/resultados/search_trace.json) com **4 consultas executadas** e **10 evidências coletadas** (`[E1]`–`[E9]`, URLs reais e timestamps UTC) citadas ao longo de todo o debate em [`resultados/debate_log.md`](https://github.com/Carlos-Eduardo-Ribeiro/projeto-taia/blob/develop/va1/arena/resultados/debate_log.md). |
| **5** | **Capacidade de raciocínio** | 2 pts | Concluído | Motor multi-provedor externo [`src/reasoning_engine.py`](https://github.com/Carlos-Eduardo-Ribeiro/projeto-taia/blob/develop/va1/arena/src/reasoning_engine.py) com suporte nativo a **Anthropic Extended Thinking**, Google Gemini API, OpenRouter e separação estrita `<thinking>`/`<resposta>`, comprovado pelas cadeias reais de raciocínio em 4 etapas do agente **Orion (Anthropic Claude Sonnet 5.5)** (`119` palavras na Rodada 1 + `136` palavras na Rodada 2 = `255` palavras de reflexão crítica) e auditorias do **Aegis** (`89` + `131` palavras) registradas em [`resultados/reasoning_traces.json`](https://github.com/Carlos-Eduardo-Ribeiro/projeto-taia/blob/develop/va1/arena/resultados/reasoning_traces.json), [`resultados/debate_metrics.json`](https://github.com/Carlos-Eduardo-Ribeiro/projeto-taia/blob/develop/va1/arena/resultados/debate_metrics.json) e blocos `<details>` de [`resultados/debate_log.md`](https://github.com/Carlos-Eduardo-Ribeiro/projeto-taia/blob/develop/va1/arena/resultados/debate_log.md). |

> **Links Diretos para os Artefatos Principais no Repositório (`develop`):**
> - **Contexto Experimental (`CONTEXT.md`):** [`https://github.com/Carlos-Eduardo-Ribeiro/projeto-taia/blob/develop/va1/arena/CONTEXT.md`](https://github.com/Carlos-Eduardo-Ribeiro/projeto-taia/blob/develop/va1/arena/CONTEXT.md)
> - **Documentação e Fluxo (`README.md`):** [`https://github.com/Carlos-Eduardo-Ribeiro/projeto-taia/blob/develop/va1/arena/README.md`](https://github.com/Carlos-Eduardo-Ribeiro/projeto-taia/blob/develop/va1/arena/README.md)
> - **Diagrama Arquitetural 300 DPI (`figs/diagrama_arena.png`):** [`https://github.com/Carlos-Eduardo-Ribeiro/projeto-taia/blob/develop/va1/arena/figs/diagrama_arena.png`](https://github.com/Carlos-Eduardo-Ribeiro/projeto-taia/blob/develop/va1/arena/figs/diagrama_arena.png)
> - **Configuração Declarativa (`config.yaml`):** [`https://github.com/Carlos-Eduardo-Ribeiro/projeto-taia/blob/develop/va1/arena/config.yaml`](https://github.com/Carlos-Eduardo-Ribeiro/projeto-taia/blob/develop/va1/arena/config.yaml)
> - **Motor Multi-Provedor e Thinking (`src/reasoning_engine.py`):** [`https://github.com/Carlos-Eduardo-Ribeiro/projeto-taia/blob/develop/va1/arena/src/reasoning_engine.py`](https://github.com/Carlos-Eduardo-Ribeiro/projeto-taia/blob/develop/va1/arena/src/reasoning_engine.py)
> - **Ferramenta de Busca Web (`src/web_search.py`):** [`https://github.com/Carlos-Eduardo-Ribeiro/projeto-taia/blob/develop/va1/arena/src/web_search.py`](https://github.com/Carlos-Eduardo-Ribeiro/projeto-taia/blob/develop/va1/arena/src/web_search.py)
> - **Orquestrador Dialético (`src/arena_runner.py`):** [`https://github.com/Carlos-Eduardo-Ribeiro/projeto-taia/blob/develop/va1/arena/src/arena_runner.py`](https://github.com/Carlos-Eduardo-Ribeiro/projeto-taia/blob/develop/va1/arena/src/arena_runner.py)
> - **Transcrição Real Completa (`resultados/debate_log.md`):** [`https://github.com/Carlos-Eduardo-Ribeiro/projeto-taia/blob/develop/va1/arena/resultados/debate_log.md`](https://github.com/Carlos-Eduardo-Ribeiro/projeto-taia/blob/develop/va1/arena/resultados/debate_log.md)
> - **Log Real de Busca Web (`resultados/search_trace.json`):** [`https://github.com/Carlos-Eduardo-Ribeiro/projeto-taia/blob/develop/va1/arena/resultados/search_trace.json`](https://github.com/Carlos-Eduardo-Ribeiro/projeto-taia/blob/develop/va1/arena/resultados/search_trace.json)
> - **Cadeias de Raciocínio Reais (`resultados/reasoning_traces.json`):** [`https://github.com/Carlos-Eduardo-Ribeiro/projeto-taia/blob/develop/va1/arena/resultados/reasoning_traces.json`](https://github.com/Carlos-Eduardo-Ribeiro/projeto-taia/blob/develop/va1/arena/resultados/reasoning_traces.json)
> - **Métricas da Execução (`resultados/debate_metrics.json`):** [`https://github.com/Carlos-Eduardo-Ribeiro/projeto-taia/blob/develop/va1/arena/resultados/debate_metrics.json`](https://github.com/Carlos-Eduardo-Ribeiro/projeto-taia/blob/develop/va1/arena/resultados/debate_metrics.json)
> - **Suíte de Testes Automatizados (`tests/test_arena.py`):** [`https://github.com/Carlos-Eduardo-Ribeiro/projeto-taia/blob/develop/va1/arena/tests/test_arena.py`](https://github.com/Carlos-Eduardo-Ribeiro/projeto-taia/blob/develop/va1/arena/tests/test_arena.py)

---

## Detalhamento Técnico por Ponto de Verificação

### Item 1 — Subrepositório Estruturado (`2 pts`)
O experimento foi isolado em `va1/arena/` com separação rigorosa entre especificação declarativa (`config.yaml` + `prompts/`), código-fonte modular (`src/`), visualizações (`figs/`), artefatos auditáveis de execução (`resultados/`) e testes automatizados (`tests/`). O documento [`CONTEXT.md`](https://github.com/Carlos-Eduardo-Ribeiro/projeto-taia/blob/develop/va1/arena/CONTEXT.md) formaliza a questão norteadora sobre **IA e Desigualdade Social até 2035**, os três eixos de análise (renda/Gini, conectividade significativa e discriminação algorítmica) e a justificativa metodológica da arquitetura multi-empresa.

### Item 2 — Diagrama e Fluxo (`2 pts`)
O [`README.md`](https://github.com/Carlos-Eduardo-Ribeiro/projeto-taia/blob/develop/va1/arena/README.md) apresenta dois diagramas Mermaid (fluxograma de arquitetura e diagrama de sequência turno a turno) acompanhados da figura de alta resolução (300 DPI) abaixo:

![Diagrama da Arena Dialética Multiagente](figs/diagrama_arena.png)

### Item 3 — Especificação de Prompts e Parâmetros (`2 pts`)
Nenhum prompt ou hiperparâmetro fica embutido no código do orquestrador. O arquivo [`config.yaml`](https://github.com/Carlos-Eduardo-Ribeiro/projeto-taia/blob/develop/va1/arena/config.yaml) declara explicitamente os parâmetros de cada agente, validados em tempo de carga por [`src/config_loader.py`](https://github.com/Carlos-Eduardo-Ribeiro/projeto-taia/blob/develop/va1/arena/src/config_loader.py):

| Agente | Empresa | Modelo | Temperatura | `top_p` | Contexto | Max Tokens | Ferramentas | Raciocínio |
|---|---|---|---:|---:|---:|---:|---|---|
| **Aegis** | Orquestrador Determinístico | `aegis-grounding-orchestrator-v1` | `0.00` | `1.00` | `16.384` | `520` | `web_search` | `structured_audit` (`256` tok) |
| **Aurora** | **Google** | `Gemini 4 Neon (High)` | `0.75` | `0.95` | `32.768` | `512` | `[]` | `direct` (`0` tok) |
| **Orion** | **Anthropic** | `Claude Sonnet 5.5` | `0.20` | `0.85` | `32.768` | `640` | `web_search` | `extended_thinking` (`1.024` tok) |

### Item 4 — Capacidade de Busca em Tempo de Execução (`2 pts`)
A ferramenta [`src/web_search.py`](https://github.com/Carlos-Eduardo-Ribeiro/projeto-taia/blob/develop/va1/arena/src/web_search.py) integra `World Bank Open Data API`, `Wikipedia PT API` e `DuckDuckGo HTML`. Na execução registrada em [`resultados/search_trace.json`](https://github.com/Carlos-Eduardo-Ribeiro/projeto-taia/blob/develop/va1/arena/resultados/search_trace.json), foram executadas **4 consultas** (3 do Moderador Aegis + 1 complementar do Agente Orion) com **10 evidências reais** (`[E1]`–`[E9]`):

- **`[E1]` Banco Mundial (`SI.POV.GINI`):** Índice de Gini do Brasil em **2024 = 50,3** (recuo frente a **51,5** em 2023), mantendo o país entre os mais desiguais do mundo.
- **`[E2]` Banco Mundial (`IT.NET.USER.ZS`):** **84,46%** da população brasileira utilizando internet em 2024 (vs **84,15%** em 2023).
- **`[E4]` IBGE / Cetic.br (`NIC.br`):** embora ~95% dos domicílios acessem a internet, classes D/E dependem de pacotes móveis limitados em smartphones e o uso de IA generativa concentra-se fortemente nas classes A/B e no ensino superior.
- **`[E7]` FMI (`imf.org`):** cerca de **40%** dos empregos globais expostos à IA (**60%** em economias avançadas), com concentração de ganhos no capital e estreitamento da porta de entrada para jovens.
- **`[E8]`–`[E9]` Wikipedia PT e PNUD/FMI (`undp.org`):** discriminação algorítmica em crédito/recrutamento e ampliação da desigualdade de riqueza entre centro e periferia.

### Item 5 — Capacidade de Raciocínio (`Thinking/Reasoning`) (`2 pts`)
O motor [`src/reasoning_engine.py`](https://github.com/Carlos-Eduardo-Ribeiro/projeto-taia/blob/develop/va1/arena/src/reasoning_engine.py) implementa suporte nativo ao bloco `thinking` da Anthropic Messages API e parsing dual (`<thinking>`/`<resposta>` e seções Markdown estruturadas), garantindo separação auditável entre pensamento interno e discurso público.

| Turno | Agente (Empresa) | Raciocínio Ativo | Palavras `<thinking>` | Palavras Resposta | Destaque Analítico da Execução Real |
|---|---|---|---:|---:|---|
| **1.1 Abertura** | Aegis (Determinístico) | `structured_audit` | `89` | `140` | Seleciona `[E1]`, `[E2]`, `[E4]` e `[E7]` e enquadra questão imparcial |
| **1.2 Tese Utópica** | Aurora (Google) | `direct` | `0` | `229` | Propõe Edge AI aberta, infraestrutura pública digital e AIEd (`[E6]`) |
| **1.3 Refutação** | Orion (Anthropic) | `extended_thinking` | `119` | `230` | Expõe falácia causal em `[E1]` e concentração de capital em `[E7]`/`[E9]` |
| **2.1 Réplica** | Aurora (Google) | `direct` | `0` | `225` | Concede `[E1]` e detalha 4 salvaguardas (tributação, compras, destilação, auditoria) |
| **2.2 Tréplica** | Orion (Anthropic) | `extended_thinking` | `136` | `234` | Audita arbitragem fiscal, captura regulatória e herança de vieses em modelos destilados |
| **Final — Síntese** | Aegis (Determinístico) | `structured_audit` | `131` | `428` | Separa fatos de hipóteses normativas e consolida **3 diretrizes de governança** |

---

## Como Reproduzir e Validar Localmente

```powershell
# 1. Executar a suíte completa de testes unitários e de integração
C:\codigos\projeto_taia\.venv\Scripts\python.exe -m unittest va1\arena\tests\test_arena.py -v

# 2. Regerar o diagrama visual de papéis e protocolo (300 DPI)
C:\codigos\projeto_taia\.venv\Scripts\python.exe va1\arena\src\generate_diagram.py

# 3. Executar uma nova rodada completa com APIs externas (Google Gemini + Anthropic Claude)
C:\codigos\projeto_taia\.venv\Scripts\python.exe va1\arena\src\arena_runner.py --config va1\arena\config.yaml --saida va1\arena\resultados
```
