# CONTEXT — Arena Multiagente: Inteligência Artificial e Desigualdade Social

## 1. Propósito do Experimento

Este subrepositório (`va1/arena/`) implementa um **ambiente experimental de múltiplos agentes** projetado para conduzir, auditar e registrar um debate dialético estruturado (**Utopia × Distopia**) sobre os impactos socioeconômicos da Inteligência Artificial na **desigualdade social**.

Para evitar monocultura de família de modelos e vieses compartilhados de pré-treinamento, a arquitetura emprega **modelos externos de empresas distintas (sem repetir empresa entre agentes)** articulados por um moderador determinístico baseado em evidências web em tempo real:

1. **Aegis (Moderador Baseado em Evidências — Orquestrador Determinístico + Busca Web Ao Vivo):** ancora o debate em indicadores públicos recuperados em tempo de execução (World Bank Open Data API, Wikipedia PT, IBGE/Cetic.br e FMI via busca web), proíbe estatísticas sem lastro, conduz as duas rodadas dialéticas e consolida a síntese imparcial com diretrizes de governança.
2. **Aurora (Agente Utópico — Google `Gemini 4 Neon (High)`):** opera em temperatura mais exploratória (`0.75`, `top_p=0.95`, modo direto) defendendo o cenário de **democratização e redistribuição**, articulando modelos abertos locais (*Edge AI*), infraestrutura pública digital, IA na educação (`AIEd`), auditoria pública e tributação progressiva sobre ganhos de automação.
3. **Orion (Agente Distópico com Cadeia de Raciocínio — Anthropic `Claude Sonnet 5.5`):** opera em temperatura analítica baixa (`0.20`, `top_p=0.85`), com busca web complementar e **cadeia de raciocínio explícita (`Thinking`) em 4 etapas** estritamente separada do argumento público, auditando premissas ocultas, concentração de capital computacional, mobilidade fiscal, captura regulatória e exclusão algorítmica.

---

## 2. Tema Central e Recorte Dialético

> **Questão condutora:** *"A expansão da Inteligência Artificial até 2035 tende a reduzir a desigualdade social pela democratização (Utopia) ou a aprofundá-la pela concentração de capital e exclusão algorítmica (Distopia)?"*

O experimento investiga três eixos críticos da desigualdade social:
- **Desigualdade de renda e concentração de capital (Índice de Gini):** quem captura os ganhos de produtividade da IA — detentores de capital computacional/nuvem ou trabalhadores, jovens entrantes e microempreendedores?
- **Desigualdade de acesso e conectividade significativa (exclusão digital):** qual a distância entre acesso básico via smartphone limitado e domínio efetivo de ferramentas de IA generativa entre classes A/B e D/E?
- **Desigualdade institucional e discriminação algorítmica:** salvaguardas normativas (tributação, compras públicas, auditoria estatal e modelos destilados abertos) conseguem superar incentivos de mercado e assimetria técnica até 2035?

---

## 3. Objetivos de Auditoria do Experimento

1. **Rastreabilidade Declarativa de Prompts e Parâmetros:** todo o comportamento dos agentes (empresa, modelo, temperatura, `top_p`, janela de contexto, ferramentas e budget de raciocínio) é especificado em `config.yaml` e `prompts/*.md`, carregado e validado por `src/config_loader.py` (incluindo verificação de não repetição de empresa entre os agentes).
2. **Grounding em Tempo de Execução (Web Search):** comprovação da recuperação real de fontes externas com URL, fonte, resumo e timestamp UTC em `resultados/search_trace.json`, injetadas no turno de abertura e citadas explicitamente (`[E1]`–`[E8]` + fontes complementares de Orion) durante o debate.
3. **Auditoria de Cadeia de Raciocínio (Thinking/Reasoning):** separação estrutural entre o raciocínio interno (`reasoning_trace`) e o discurso público (`public_argument`), com registro integral das cadeias reais da Anthropic (`Claude Sonnet 5.5`) e da auditoria do moderador em `resultados/reasoning_traces.json` e blocos colapsáveis `<details>` em `resultados/debate_log.md`.
4. **Suporte Multi-Provedor Externo e Testes Automatizados:** motor `src/reasoning_engine.py` compatível com Google Gemini API, Anthropic Messages API (com *extended thinking*), OpenRouter e orquestrador determinístico Aegis, validado pela suíte `tests/test_arena.py`.

---

## 4. Estrutura do Subrepositório

```text
va1/arena/
├── CONTEXT.md                     # Propósito, tema Desigualdade Social e papéis multi-empresa (Item 1)
├── README.md                      # Diagrama Mermaid + PNG, tabela de modelos, protocolo e resumo (Item 2)
├── EVIDENCIAS_ARENA.md            # Relatório de evidências dos 5 itens de verificação = 10 pontos
├── config.yaml                    # Parâmetros explícitos de temperatura, contexto, provedores e thinking (Item 3)
├── prompts/
│   ├── moderador.md               # System prompt do Moderador Aegis (Item 3)
│   ├── utopico.md                 # System prompt da Agente Utópica Aurora — Google (Item 3)
│   └── distopico.md               # System prompt do Agente Distópico Orion — Anthropic + Thinking (Itens 3 e 5)
├── src/
│   ├── __init__.py
│   ├── config_loader.py           # Carregador validado de config.yaml + prompts/*.md + checagem multi-empresa
│   ├── web_search.py              # Ferramenta real de busca web (World Bank + Wikipedia PT + DuckDuckGo) (Item 4)
│   ├── reasoning_engine.py        # Motor multi-provedor externo (Google / Anthropic / OpenRouter / Aegis) (Item 5)
│   ├── arena_runner.py            # Orquestrador dialético em 2 rodadas + persistência dos 4 artefatos
│   └── generate_diagram.py        # Gerador da figura figs/diagrama_arena.png (300 DPI)
├── figs/
│   └── diagrama_arena.png         # Diagrama visual de papéis, empresas, busca web e fluxo de raciocínio
├── resultados/
│   ├── search_trace.json          # Log auditável das buscas web executadas em tempo real
│   ├── reasoning_traces.json      # Cadeias de raciocínio reais (<thinking>) de Orion (Anthropic) e Aegis
│   ├── debate_metrics.json        # Métricas reais da execução multi-empresa (palavras, turnos, provedores)
│   └── debate_log.md              # Transcrição real completa do debate + síntese imparcial final do Aegis
└── tests/
    └── test_arena.py              # Suíte de testes automatizados (config, busca, provedores, thinking, protocolo)
```
