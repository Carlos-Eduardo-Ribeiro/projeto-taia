# Evidências de Verificação — `[5] artefato · arena tech report`

- **Disciplina:** Tópicos Avançados em Inteligência Artificial (AI4Good — UFRPE 2026.2)
- **Atividade no Projeto:** `[5] artefato · arena tech report`
- **Código no Painel:** `arn·p`
- **Pontuação Total:** 10 pontos (5 itens de verificação · 2 pontos por item)
- **Discente:** Carlos Eduardo Ribeiro
- **Harness Operacional:** Antigravity (Google DeepMind — Agente Inteligente de Codificação e Orquestração Multiagente)
- **Repositório Canônico:** [`https://github.com/Carlos-Eduardo-Ribeiro/projeto-taia`](https://github.com/Carlos-Eduardo-Ribeiro/projeto-taia) (branch `develop`)
- **Projeto Overleaf Oficial:** [`https://git.overleaf.com/6a920bb7b8e36eb1e2f1804c`](https://git.overleaf.com/6a920bb7b8e36eb1e2f1804c) (`commit 02fa39b`, arquivo raiz `report-arena.tex`)

---

## Descrição da Atividade
> *"relatório técnico analisando o comportamento emergente, argumentos gerados, condições técnicas e limitações do debate entre múltiplos agentes inteligentes."*

---

## Quadro-Resumo dos 5 Pontos de Verificação (10 pontos)

| # | Ponto de Verificação | Pontuação | Status | Evidência Principal no Repositório (Links Diretos GitHub) |
|---|---|---:|---|---|
| **1** | **Estrutura LaTeX** | 2 pts | Concluído | Documento dedicado `report-arena.tex` no padrão oficial **Springer LNCS** (`\documentclass[runningheads]{template_llncs/llncs}`), publicado na raiz do Overleaf (`commit 02fa39b`, com figuras em `projeto_arena_desigualdade/figs/`), registrado em [`MD_OVERLEAF.md`](https://github.com/Carlos-Eduardo-Ribeiro/projeto-taia/blob/develop/MD_OVERLEAF.md) e espelhado integralmente em [`va1/arena_tech_report/report-arena.tex`](https://github.com/Carlos-Eduardo-Ribeiro/projeto-taia/blob/develop/va1/arena_tech_report/report-arena.tex) (6 seções, 3 tabelas, 2 figuras 300 DPI, 6 referências verificadas, 0 erros estruturais). |
| **2** | **Metodologia do Debate** | 2 pts | Concluído | Seção 2 de [`report-arena.tex`](https://github.com/Carlos-Eduardo-Ribeiro/projeto-taia/blob/develop/va1/arena_tech_report/report-arena.tex): detalhamento da arquitetura **multi-empresa sem repetição de fornecedor** (`Google Gemini 4 Neon (High)` × `Anthropic Claude Sonnet 5.5` + `Aegis` determinístico), protocolo de 2 rodadas + Fase 0 de grounding web + Síntese Final (6 turnos), papéis em confronto e **aplicação sistemática das 7 alavancas contra o óbvio** (Tabela 1). |
| **3** | **Condições Técnicas** | 2 pts | Concluído | Seção 3 e Tabela 2 de [`report-arena.tex`](https://github.com/Carlos-Eduardo-Ribeiro/projeto-taia/blob/develop/va1/arena_tech_report/report-arena.tex) ancoradas nos logs reais [`debate_metrics.json`](https://github.com/Carlos-Eduardo-Ribeiro/projeto-taia/blob/develop/va1/arena/resultados/debate_metrics.json) e [`search_trace.json`](https://github.com/Carlos-Eduardo-Ribeiro/projeto-taia/blob/develop/va1/arena/resultados/search_trace.json): especificação completa dos modelos, temperaturas, hardware local do orquestrador (Acer Aspire 5, Windows 11, CPU 4c/8t, 7,78 GB RAM), latências reais (89,8 s totais; 30,0 s Aurora; 12,0 s Orion; 2,90 s Aegis), custos financeiros (R$ 0,00 real / ~US$ 0,03 comercial est.), 4 buscas web ao vivo e 6/6 testes automatizados passando. |
| **4** | **Apresentação de Dados** | 2 pts | Concluído | Seções 2 e 4 de [`report-arena.tex`](https://github.com/Carlos-Eduardo-Ribeiro/projeto-taia/blob/develop/va1/arena_tech_report/report-arena.tex): tabelas sintéticas (Tabela 1 das 7 Alavancas, Tabela 2 das Condições Técnicas e Tabela 3 da Matriz Comparativa nos 5 eixos de desigualdade social) e dois diagramas de alta resolução (300 DPI): [`diagrama_arena.png`](https://github.com/Carlos-Eduardo-Ribeiro/projeto-taia/blob/develop/va1/arena_tech_report/figs/diagrama_arena.png) (topologia) e [`evolucao_dialogo.png`](https://github.com/Carlos-Eduardo-Ribeiro/projeto-taia/blob/develop/va1/arena_tech_report/figs/evolucao_dialogo.png) (evolução turno a turno, gerado por [`gerar_figura_evolucao.py`](https://github.com/Carlos-Eduardo-Ribeiro/projeto-taia/blob/develop/va1/arena_tech_report/gerar_figura_evolucao.py)). |
| **5** | **Discussão e Limites** | 2 pts | Concluído | Seção 5 de [`report-arena.tex`](https://github.com/Carlos-Eduardo-Ribeiro/projeto-taia/blob/develop/va1/arena_tech_report/report-arena.tex): análise empírica da concessão causal sobre o Índice de Gini (`[E1]`), do disparo real de filtros de segurança da Anthropic em tags XML `<thinking>` (resolvido por cabeçalhos Markdown estruturados) e do contraste de latência entre provedores, acompanhada da **subseção explícita de limitações (§5.2)** com 4 limitações estruturais. |

---

## 1. Ponto de Verificação: Estrutura LaTeX (2 pontos)

> **Requisito:** *"documento `report-arena.tex` dedicado no Overleaf."*

### Evidências Instrumentais
* **Documento LaTeX Dedicado (Overleaf + Cópia Espelho):** [`va1/arena_tech_report/report-arena.tex`](https://github.com/Carlos-Eduardo-Ribeiro/projeto-taia/blob/develop/va1/arena_tech_report/report-arena.tex) segue rigorosamente o template oficial **Springer LNCS** (`\documentclass[runningheads]{template_llncs/llncs}`), contendo título formal, afiliação acadêmica da UFRPE, *abstract*, *keywords*, 6 seções completas (`Introdução`, `Metodologia do Debate Multi-Empresa`, `Condições Técnicas e Métricas Operacionais`, `Apresentação dos Dados e Evolução do Diálogo`, `Discussão Crítica e Limitações`, `Conclusão`), 2 figuras PNG 300 DPI, 3 tabelas `booktabs` e 6 entradas bibliográficas indexadas com o pacote `cite`.
* **Sincronização Direta com Overleaf via Git:**
  - Repositório remoto oficial: `https://git.overleaf.com/6a920bb7b8e36eb1e2f1804c`
  - Arquivo principal na raiz do Overleaf: `report-arena.tex`
  - Figuras sincronizadas em `projeto_arena_desigualdade/figs/`: `diagrama_arena.png` e `evolucao_dialogo.png`
  - Commit enviado ao Overleaf (`main`): **`02fa39b`** (*"feat: adicionar report-arena.tex (VA1 Arena Multi-Empresa IA e Desigualdade Social)"*)
  - Registro institucional atualizado em [`MD_OVERLEAF.md`](https://github.com/Carlos-Eduardo-Ribeiro/projeto-taia/blob/develop/MD_OVERLEAF.md) (seguindo a regra permanente da §4.1 de manter cópia espelho na pasta da atividade).
* **Auditoria Automatizada de Integridade LaTeX:** validação programática confirmou `0` citações indefinidas (`6/6` chaves resolvidas), `0` entradas bibliográficas sem uso, `0` referências `\ref` quebradas (`5/5` labels únicos), `0` imagens faltantes (`2/2` presentes), `14/14` ambientes `\begin`/`\end` balanceados e `0` caracteres incompatíveis com `inputenc[utf8]` no corpo do texto.

---

## 2. Ponto de Verificação: Metodologia do Debate (2 pontos)

> **Requisito:** *"detalhamento da arquitetura da arena, fluxos de rodadas, papéis em confronto e aplicação das 7 alavancas contra o óbvio."*

### 2.1. Arquitetura Multi-Empresa e Papéis em Confronto
Para mitigar o viés homofílico de modelos de uma mesma empresa, a arena em [`va1/arena/`](https://github.com/Carlos-Eduardo-Ribeiro/projeto-taia/tree/develop/va1/arena) impõe via código ([`src/config_loader.py`](https://github.com/Carlos-Eduardo-Ribeiro/projeto-taia/blob/develop/va1/arena/src/config_loader.py)) a restrição estrita de **nenhuma empresa repetida entre os agentes**:
* **Aegis (Moderador Baseado em Evidências — Orquestrador Determinístico, $\tau = 0{,}00$):** executa a Fase 0 de busca web em tempo real ([`src/web_search.py`](https://github.com/Carlos-Eduardo-Ribeiro/projeto-taia/blob/develop/va1/arena/src/web_search.py)) em APIs abertas oficiais (Banco Mundial, Wikipédia PT e busca web), injeta `[E1]`–`[E8]`, abre o debate e consolida a síntese final auditando lastro factual vs. extrapolações normativas.
* **Aurora (Agente Utópico — Google `Gemini 4 Neon (High)`, $\tau = 0{,}75$):** defende a tese da democratização da IA até 2035 (Edge AI aberta, infraestrutura pública digital, educação personalizada *AIEd* e tributação redistributiva) em modo direto, respondendo às objeções críticas na Rodada 2.
* **Orion (Agente Distópico — Anthropic `Claude Sonnet 5.5`, $\tau = 0{,}20$):** defende a crítica estrutural de concentração de capital e exclusão algorítmica com busca web complementar (`[E9]`, PNUD/FMI) e **cadeia de raciocínio explícita em 4 passos** separada do discurso público ([`src/reasoning_engine.py`](https://github.com/Carlos-Eduardo-Ribeiro/projeto-taia/blob/develop/va1/arena/src/reasoning_engine.py)).

### 2.2. Fluxo de Rodadas
O protocolo em [`va1/arena/src/arena_runner.py`](https://github.com/Carlos-Eduardo-Ribeiro/projeto-taia/blob/develop/va1/arena/src/arena_runner.py) executa 6 turnos sequenciais: **Fase 0** (coleta web `[E1]`–`[E8]` em `search_trace.json`) $\to$ **T1.1** Aegis (Abertura) $\to$ **T1.2** Aurora (Tese Utópica) $\to$ **T1.3** Orion (Busca complementar `[E9]` + *Thinking* 119 palavras + Refutação) $\to$ **T2.1** Aurora (Concessão factual em `[E1]` + Réplica com 4 salvaguardas institucionais) $\to$ **T2.2** Orion (*Thinking* 136 palavras + Tréplica sobre arbitragem fiscal e captura regulatória) $\to$ **TFinal** Aegis (Síntese imparcial com 3 diretrizes).

### 2.3. Aplicação das 7 Alavancas contra o Óbvio (Tabela 1 do Relatório)

| # | Alavanca contra o Óbvio | Clichê Superficial Evitado | Aplicação Concreta na Arena (`va1/arena/`) |
|:---:|---|---|---|
| **1** | **Inverter** | Supor que grandes empresas de IA redistribuirão ganhos por responsabilidade social voluntária. | Inversão de incentivos exigida na Rodada 2: tributação progressiva sobre lucros de automação/nuvem e condicionalidades vinculantes em compras públicas. |
| **2** | **Canalizar** | Propor educação digital genérica ignorando barreiras de dispositivo e dados nas classes D e E. | Canalização do debate para modelos abertos compactos (*Edge AI*) em hardware modesto e infraestrutura pública escolar com conectividade significativa (IBGE/Cetic.br). |
| **3** | **Transplantar** | Debater desigualdade apenas em termos filosóficos sem indicadores econômicos oficiais. | Transplante em tempo real de indicadores oficiais via API do Banco Mundial (Índice de Gini `SI.POV.GINI` e Internet `IT.NET.USER.ZS`) e relatórios FMI/PNUD (`[E1]`–`[E9]`). |
| **4** | **Reescalar** | Tentar abordar todos os efeitos globais da IA em um único bloco discursivo genérico. | Recorte temporal até 2035 ancorado no caso empírico brasileiro (Gini 50,3 em 2024; internet 84,46%) em duas rodadas progressivas com réplica e tréplica. |
| **5** | **Trocar a Persona** | Consultar um único LLM neutro listando "prós e contras" sem fricção argumentativa real. | Confronto entre empresas rivais (**Google** vs. **Anthropic**) com Orion assumindo lupa crítica de economia política (arbitragem fiscal e captura regulatória). |
| **6** | **Trocar o Contexto** | Retratar a distopia de IA como rebelião de robôs ou ficção científica apocalíptica. | Deslocamento da distopia para mecanismos socioeconômicos reais: discriminação algorítmica em crédito/recrutamento, desigualdade de riqueza e fechamento de vagas juniores (FMI). |
| **7** | **Trocar Tecnologia / Restringir** | Aceitar respostas monolíticas de um único modelo sem busca externa nem rastreamento de raciocínio. | Restrição programática de unicidade de empresa (`config_loader.py`), grounding obrigatório (`web_search`) e separação auditável do bloco de raciocínio em `reasoning_traces.json`. |

---

## 3. Ponto de Verificação: Condições Técnicas (2 pontos)

> **Requisito:** *"especificação completa dos modelos avaliados, hardware de execução, latência, custos e métricas operacionais."*

### Especificação Completa e Métricas Reais (Tabela 2 de `report-arena.tex`)

- **Hardware local (orquestração, busca web, testes e gráficos):** Acer Aspire 5, Windows 11, CPU Intel x86_64 (4 núcleos físicos / 8 lógicos), 7,78 GB RAM, Python 3.13 (`.venv`).
- **Timestamp da execução real auditada:** `2026-12-13T05:01:00+00:00` (`resultados/debate_metrics.json`).

| Parâmetro Técnico / Operacional | Aegis (Moderador) | Aurora (Utópica) | Orion (Distópico) |
|---|---|---|---|
| **Empresa / Provedor** | Orquestrador Determinístico | **Google** | **Anthropic** |
| **Modelo Avaliado** | `aegis-grounding-v1` | `Gemini 4 Neon (High)` | `Claude Sonnet 5.5` |
| **Temperatura ($\tau$) / `top_p`** | **$0{,}00$** / $1{,}00$ | **$0{,}75$** / $0{,}95$ | **$0{,}20$** / $0{,}85$ |
| **Janela de Contexto** | 16.384 tokens | 32.768 tokens | 32.768 tokens |
| **Max Tokens de Resposta** | 520 tokens | 512 tokens | 640 tokens |
| **Ferramentas Ativas** | `web_search` (3 consultas) | Nenhuma (consome `[E*]`) | `web_search` (1 consulta) |
| **Modo de Raciocínio (*Thinking*)** | `structured_audit` (256 tok) | `direct` (desativado) | `extended_thinking` (1.024 tok) |
| **Latência Real por Turno** | 4,65 s (T1.1) · 1,15 s (TFinal) | 32,0 s (T1.2) · 28,0 s (T2.1) | 12,0 s (T1.3) · 12,0 s (T2.2) |
| **Latência Média** | **2,90 s** (busca: 1,55 s/q) | **30,00 s** | **12,00 s** (busca: 1,34 s) |
| **Palavras (*Thinking* / Público)** | 220 / 568 palavras | 0 / 454 palavras | 255 / 464 palavras |
| **Custo Financeiro Real** | **R$ 0,00** (APIs abertas) | **US$ 0,00** (cota CLI) | **US$ 0,00** (cota CLI) |
| **Custo Comercial Estimado** | US$ 0,00 | ~US$ 0,01 / sessão | ~US$ 0,02 / sessão |

- **Totais consolidados:** **89,8 s** de tempo de parede total, **6 turnos**, **1.486 palavras públicas**, **475 palavras de cadeias de raciocínio**, **4 buscas web** (média `1,50 s`, **10 evidências reais** `[E1]`–`[E9]`) e **6/6 testes unitários passando** em [`va1/arena/tests/test_arena.py`](https://github.com/Carlos-Eduardo-Ribeiro/projeto-taia/blob/develop/va1/arena/tests/test_arena.py) (`0,169 s`).

---

## 4. Ponto de Verificação: Apresentação de Dados (2 pontos)

> **Requisito:** *"exibição clara dos resultados e argumentos em tabelas sintéticas e diagramas de evolução do diálogo."*

### 4.1. Diagramas de Topologia e Evolução do Diálogo (300 DPI)

* **Figura 1 — Topologia Multi-Empresa da Arena ([`figs/diagrama_arena.png`](https://github.com/Carlos-Eduardo-Ribeiro/projeto-taia/blob/develop/va1/arena_tech_report/figs/diagrama_arena.png)):**

![Topologia da Arena Multi-Empresa](figs/diagrama_arena.png)

* **Figura 2 — Evolução Quantitativa e Dialética Turno a Turno ([`figs/evolucao_dialogo.png`](https://github.com/Carlos-Eduardo-Ribeiro/projeto-taia/blob/develop/va1/arena_tech_report/figs/evolucao_dialogo.png)):**

![Evolução Quantitativa e Dialética do Diálogo](figs/evolucao_dialogo.png)

### 4.2. Matriz Comparativa de Resultados nos 5 Eixos de Desigualdade Social (Tabela 3 do Relatório)

| Eixo Social | Aurora — Utopia (Google) | Orion — Distopia (Anthropic) | Síntese (Aegis) |
|---|---|---|---|
| **Renda e Gini** (`[E1]`, `[E3]`) | Queda do Gini BR (`51,5` $\to$ `50,3`) mostra reversibilidade via política pública; IA pode acelerar convergência. | Expõe **falácia causal**: queda decorreu de emprego, salário mínimo e transferências pré-IA; sem prova de redistribuição pela IA. | Concessão na R2: tecnologia não redistribui sozinha; exige desenho fiscal prévio. |
| **Conectividade** (`[E2]`, `[E4]`, `[E5]`) | 84,46% online permite focar em hardware modesto (*Edge AI*) e inclusão digital escolar. | Acesso nominal mascara franquias móveis limitadas em D/E; uso de IA nasce concentrado em A/B e ensino superior. | **Diretriz 1:** priorizar conectividade significativa, equipamentos e letramento em D/E. |
| **Capital e Modelos** (`[E7]`, `[E9]`) | Modelos compactos abertos e destilados em infraestrutura universitária reduzem barreira de entrada. | Modelos destilados herdam vieses e dependência de modelos de fronteira, chips e nuvem estrangeiros; riqueza concentra no capital. | Reconhece assimetria estrutural de computação entre centro e periferia. |
| **Trabalho e Finanças** (`[E7]`) | Tributação progressiva de lucros de automação/nuvem + condicionalidades em compras públicas para requalificar jovens. | Capital móvel pratica **arbitragem fiscal**; compras públicas cobrem fração pequena e sofrem **captura regulatória**. | **Diretriz 3:** acoplar incentivos fiscais e compras públicas a metas verificáveis de requalificação. |
| **Viés Algorítmico** (`[E6]`, `[E8]`) | Auditoria pública obrigatória, código auditável e revisão humana vinculante em educação, saúde e crédito. | Assimetria técnica estatal frente às empresas e barreira de segredo industrial impedem auditoria efetiva. | **Diretriz 2:** auditoria independente com transparência e recurso humano obrigatório em decisões críticas. |

---

## 5. Ponto de Verificação: Discussão e Limites (2 pontos)

> **Requisito:** *"análise crítica dos resultados, destaques empíricos das interações e subseção explícita de limitações da abordagem."*

### 5.1. Comportamento Emergente e Destaques Empíricos (Seção 5.1 de `report-arena.tex`)
1. **Autocorreção e concessão empírica induzida por Grounding + Thinking:** na Rodada 1, Aurora invocou a queda do Índice de Gini brasileiro (`[E1]`) como evidência compatível com convergência mediada por tecnologia. Em sua cadeia de raciocínio interna (119 palavras), Orion isolou a premissa e expôs a falácia causal (melhora explicada por emprego, salário mínimo e transferências pré-IA). Na Rodada 2, Aurora concedeu explicitamente o ponto e formulou quatro instrumentos institucionais concretos, o que por sua vez elevou o rigor da tréplica de Orion (136 palavras de raciocínio sobre arbitragem fiscal e captura regulatória).
2. **Disparo real de filtros de segurança em tags XML `<thinking>` (Anthropic):** na inicialização do swarm, o agente crítico inicial (`orion`, em *Claude Opus 5.5 High* e *Claude Sonnet 5.5 High*) foi bloqueado pelo provedor (*"response attempt was blocked by content safety filters"*) quando instruído a emitir tags XML `<thinking>...</thinking>` (que colidem com delimitadores internos de raciocínio estendido da Anthropic) associadas à persona distópica. A migração para enquadramento acadêmico neutro com cabeçalhos Markdown (`### Cadeia de Raciocínio (Thinking)` / `### Argumento Público`) em `orion-2` (*Claude Sonnet 5.5*) eliminou os bloqueios e preservou 100% da profundidade crítica e do parsing automático em `src/reasoning_engine.py`.
3. **Contraste de latência entre provedores:** mesmo gerando mais palavras totais por turno devido à cadeia de raciocínio explícita (349–370 palavras somadas vs. 225–229 de Aurora), Orion (Anthropic) manteve latência estável de `12,0 s` por turno contra `28,0–32,0 s` de Aurora (Google *Gemini 4 Neon High*).

### 5.2. Subseção Explícita de Limitações da Abordagem (Seção 5.2 de `report-arena.tex`)
O relatório formaliza quatro limitações estruturais:
1. **Horizonte curto de duas rodadas:** embora suficiente para produzir concessão factual e refino institucional, debates mais longos (10–20 rodadas com janela deslizante) são necessários para avaliar fadiga argumentativa e convergência legislativa detalhada.
2. **Dependência de políticas e cotas de provedores externos:** o disparo de filtros proprietários em tags XML na Anthropic evidencia a necessidade de protocolos agnósticos de marcação e resiliência operacional.
3. **Granularidade limitada das fontes abertas de busca:** as APIs públicas forneceram indicadores macroeconômicos oficiais confiáveis (Banco Mundial 2024, FMI, PNUD, IBGE/Cetic.br), porém sem microdados municipais desagregados por raça, gênero e faixa etária.
4. **Ausência de *Human-in-the-Loop* intermediário:** entre as rodadas 1 e 2 não houve intervenção humana para introduzir restrições orçamentárias novas, ficando a condução restrita ao orquestrador Aegis e aos prompts declarados.

---

## Como Reproduzir e Validar

```powershell
# 1. Clonar o repositório na branch develop
git clone -b develop https://github.com/Carlos-Eduardo-Ribeiro/projeto-taia.git
cd projeto-taia

# 2. Validar os testes automatizados da Arena Multi-Empresa (6/6 testes)
.\.venv\Scripts\python.exe -m unittest discover -s va1\arena\tests -v

# 3. Regenerar a figura de evolução do diálogo (300 DPI) a partir de debate_metrics.json
.\.venv\Scripts\python.exe va1\arena_tech_report\gerar_figura_evolucao.py

# 4. Inspecionar o relatório LaTeX dedicado (espelho exato do Overleaf commit 02fa39b)
Get-Content va1\arena_tech_report\report-arena.tex -TotalCount 40
```
