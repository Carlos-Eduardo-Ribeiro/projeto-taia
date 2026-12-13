# artigo · Carlos Eduardo Ribeiro

> registro do artefato [artigo](../../pendentes_va2/artigo.md): o esqueleto do artigo inteiro, marco a marco. o texto
> completo em LaTeX (Springer LNCS) mora no Overleaf (`overleaf_repo/artigo_rastro_cognitivo.tex`); aqui ficam o argumento,
> de onde veio cada parte, as fichas dos 10 artigos conferidos nos DOIs, a auditoria cega e a resposta a cada pendência.

## passo 0 · veículo e modelo

**o veículo alvo:** **AIED — International Conference on Artificial Intelligence in Education** (conferência de excelência da lista de *Educação* dos veículos da disciplina, publicada na série **Springer LNCS**). Escolhida porque o artigo combina IA aplicada à educação em computação (auditoria de compreensão de código por voz + Edge AI) e utiliza exatamente o template oficial **Springer LNCS (`template_llncs/llncs.cls`)** já configurado no repositório Overleaf do projeto.

**o artigo base:** **Cong, L., Hahn, S., Gombert, S., Camus, L., Drachsler, H., Kroehne, U. (2026)**, *"Estimating LLM Grading Ability and Response Difficulty in Automatic Short Answer Grading via Item Response Theory"*, BEA 2026 (ACL), DOI [`10.18653/v1/2026.bea-1.19`](https://doi.org/10.18653/v1/2026.bea-1.19), em conjunto com **Edwards, S. H. (2004)**, *"Using Software Testing to Move Students from Trial-and-Error to Reflection-in-Action"*, SIGCSE 2004, DOI [`10.1145/971300.971312`](https://doi.org/10.1145/971300.971312). Cong et al. fornecem o molde de avaliação de corretores baseados em LLM por taxas de acerto, falsos negativos e falsos positivos contra gabarito; Edwards fornece o molde de intervenção reflexiva dentro da IDE.

**o modelo compila:** `artigo_rastro_cognitivo.tex` publicado no projeto Overleaf da disciplina (commit `aad6700`, template Springer LNCS `\documentclass[runningheads]{template_llncs/llncs}` com figuras em `projeto_rastro_cognitivo/figs/`), com cópia espelho versionada nesta pasta em [artigo_rastro_cognitivo.tex](./artigo_rastro_cognitivo.tex) e BibTeX conferido em [referencias.bib](./referencias.bib).

---

## marco 1 · introdução

**o argumento, sem IA (4 tópicos, um por parágrafo):**

1. **o problema e quem sofre:** 76% dos desenvolvedores já usam (62%) ou planejam usar ferramentas de IA no desenvolvimento ([Stack Overflow Developer Survey 2024](https://survey.stackoverflow.co/2024/ai)), e estudos empíricos mostram que novatos aceitam código gerado sem refletir sobre a lógica (Wermelinger 2023; Prather et al. 2023) — quem sofre são os estudantes (perda de fundamentos) e os professores (sem evidência de autoria cognitiva).
2. **o que se usa hoje e onde falha:** ferramentas existentes como *Codswallop* (trava a IDE com quiz em texto no Claude — facilmente burlado no ChatGPT), *Viva* (prova oral na nuvem, só após a entrega) e *comprehension-gate* (texto no PR) falham em unir prevenção na IDE, resistência à fraude textual e privacidade local.
3. **a proposta e o óbvio abandonado:** o **Rastro Cognitivo (Edge AI Edition)** junta leitura determinística de AST com justificativa por voz 100% local no VS Code (`v2.1.0`), abandonando duas ideias óbvias: **travar a tela da IDE** (substituído por alerta não-intrusivo em background + taxa de evasão) e **usar APIs de nuvem pagas** (substituído por processamento RAM-only local por privacidade/LGPD e uso offline).
4. **as contribuições:**
   - **C1 (Experimento E1):** arquitetura Edge AI não-intrusiva (`AST + Context Gate + faster-whisper small int8 + Qwen2.5-Coder 1.5B`) rodando em CPU comum de 8 GB RAM, medida em custo real, ablações e falha sob ruído.
   - **C2 (Protocolo E2):** desenho experimental intra-sujeito com métrica de evasão e validação matemática em simulação pré-CEP (Res. CNS 510/2016) para testar redução de erros estruturais repetidos.

**de onde veio cada frase:**
- Parágrafo 1: crise de perda de raciocínio crítico/alienação do [brw.md](../brw.md) §1 + número aberto do Stack Overflow 2024 + artigos Wermelinger (2023) e Prather et al. (2023) do [cmp.md](../cmp.md) §3. *(Nenhuma projeção de "e se todo mundo usasse" do `brw.md` §6a foi usada como dado.)*
- Parágrafo 2: catálogo de ferramentas (*Codswallop*, *Viva*, *comprehension-gate*) e clichês policiais do [cmp.md](../cmp.md) §2 e [brw.md](../brw.md) §2.
- Parágrafo 3: alavanca *juntar* (`AST Falada`) e descartes punitivos do [brw.md](../brw.md) §4–5 + decisão de alerta não-intrusivo/evasão do [exp.md](../exp/exp.md) §3 e [sem2.md](../sem2/sem2.md) Slide 4 + política RAM-only do [flx.md](../flx/flx.md) §3.
- Parágrafo 4: frase de contribuição do [cmp.md](../cmp.md) §6 ligada diretamente a E1 e E2 do [exp.md](../exp/exp.md) §1–3.

---

## marco 2 · trabalhos relacionados

| abordagem | os artigos (DOIs conferidos) | a diferença (onde avançamos) | a concessão (onde perdemos ou empatamos) |
|:--|:--|:--|:--|
| 1. IA generativa no ensino de programação e alienação cognitiva | Wermelinger (2023) · Prather et al. (TOCHI 2023) · Prather, Denny, Leinonen, Becker et al. (ITiCSE-WGR 2023) · Puryear & Sprint (2022) · Andleeb et al. (SIGCITE 2025) · Suh et al. (EAIT 2025) · McNichols et al. (LAK 2026) | Atuamos preventivamente dentro da IDE exigindo verbalização arquitetural local, em vez de apenas observar o problema ou analisar diálogos textuais passivos | A maioria (Prather TOCHI, Puryear & Sprint, Andleeb, Suh e McNichols) avaliou estudantes reais em turmas; até aqui validamos o motor técnico (E1) e simulamos o protocolo E2 aguardando o CEP |
| 2. Equivalência linguagem natural–código e correção por LLM | Eghbali, Liu & Pradel (FSE 2026) · Cong et al. (BEA 2026) · Edwards (SIGCSE 2004, base de fricção reflexiva) | Aplicamos validação semântica ancorada na AST por voz em tempo de edição na IDE, 100% local | Modelos grandes de nuvem têm maior fluência em português; nosso modelo local de 1,5B requer Context Gate e ainda usa taxas binárias (FN/FP com IC de Wilson) sem modelagem IRT como Cong et al. |
| 3. Interfaces de voz em IDEs | Rosenblatt (ASSETS 2017, resumo estendido) · Nowrin, Ordóñez & Vertanen (ASSETS 2022) | Usamos voz como prova cognitiva arquitetural (com vocabulário AST no prompt), não como substituto de teclado para ditar sintaxe | Eles conduziram estudos com programadores reais; nossos testes acústicos até aqui usam gravações do autor com ruído controlado |

**a ficha de cada artigo (10 artigos do catálogo do `cmp.md` com autores/DOIs corrigidos após conferência):**
1. **Wermelinger (SIGCSE 2023, `10.1145/3545945.3569830`):** *Propõe:* avaliação empírica do Copilot em problemas CS1. *Como:* submete enunciados e analisa soluções/testes. *Resultado:* Copilot resolve boa parte das tarefas, exigindo leitura crítica do aluno. *Limitação:* estudo empírico sem ferramenta corretiva.
2. **Prather et al. (TOCHI 2023, `10.1145/3617367`):** *Propõe:* estudo observacional de novatos usando Copilot na IDE. *Como:* sessões gravadas e análise qualitativa de interação. *Resultado:* identifica padrões de confiança cega (viés de automação). *Limitação:* não propõe mecanismo de auditoria na IDE.
3. **Prather, Denny, Leinonen, Becker et al. (ITiCSE-WGR 2023, `10.1145/3623762.3633499`):** *Propõe:* relatório de grupo de trabalho sobre IA generativa na educação em computação. *Como:* síntese da literatura e levantamentos com docentes/estudantes. *Resultado:* mostra que políticas puramente policiais falham e recomenda novas formas de avaliação ativa. *Limitação:* trabalho de diretrizes, sem implementação de software.
4. **Puryear & Sprint (JCSC 2022, `10.5555/3575618.3575622`):** *Propõe:* integração do GitHub Copilot em sala de aula. *Como:* uso orientado em exercícios de programação com coleta de percepções. *Resultado:* acelera escrita de código, mas levanta risco de dependência nos fundamentos. *Limitação:* não audita compreensão estrutural em tempo real.
5. **Andleeb, Kantorski & Carver (SIGCITE 2025, `10.1145/3769694.3771128`):** *Propõe:* avaliação contrabalanceada do ChatGPT em programação introdutória. *Como:* desenho contrabalanceado medindo qualidade de código, aprendizado conceitual e percepções. *Resultado:* separa ganhos de entrega de retenção conceitual. *Limitação:* avaliação externa ao fluxo da IDE, sem intervenção preventiva por voz.
6. **Suh, Lee & Lee (EAIT 2025, `10.1007/s10639-025-13542-4`):** *Propõe:* análise de resultados educacionais com ChatGPT comparando iniciantes e intermediários. *Como:* estudo comparativo por nível prévio de proficiência. *Resultado:* evidencia que iniciantes sem orientação estruturada não obtêm ganhos equivalentes de aprendizagem. *Limitação:* estudo empírico sem ferramenta local de auditoria.
7. **McNichols, Ikram & Lan (LAK 2026, `10.1145/3785022.3785029`):** *Propõe:* dataset *StudyChat* de diálogos de estudantes com ChatGPT em disciplina de IA. *Como:* coleta e taxonomia de turnos conversacionais reais. *Resultado:* documenta dificuldades de estudantes em verbalizar/raciocinar tecnicamente em texto. *Limitação:* restrito a texto em chat web, sem vínculo à AST da IDE.
8. **Eghbali, Liu & Pradel (PACMSE/FSE 2026, `arXiv:2606.22247`):** *Propõe:* engenharia de software centrada em linguagem natural via equivalência código-documentação. *Como:* LLMs checam equivalência semântica entre especificações naturais e código. *Resultado:* comprova viabilidade de validação semântica entre texto e estrutura de software. *Limitação:* foco corporativo/documentação, não em auditoria oral local de estudantes.
9. **Nowrin, Ordóñez & Vertanen (ASSETS 2022, `10.1145/3517428.3550392`):** *Propõe:* investigação do uso de reconhecimento de fala por programadores com deficiência motora. *Como:* estudo empírico com usuários reais ditando código. *Resultado:* comprova viabilidade de ASR na programação e mapeia atritos com vocabulário técnico e ruído. *Limitação:* focado em ditado de sintaxe (acessibilidade), não em avaliação pedagógica.
10. **Rosenblatt (ASSETS 2017, resumo estendido/SRC, `10.1145/3132525.3134824`):** *Propõe:* *VocalIDE*, interface de voz acoplada à IDE para programação. *Como:* protótipo de edição guiada por fala. *Resultado:* demonstra integração de captura vocal dentro de um editor de código. *Limitação:* trabalho curto (2 páginas) focado em entrada de código, não em auditoria semântica.

*(Nota de transparência: durante a conferência dos DOIs para este artigo, corrigimos imprecisões de autoria/veículo que constavam no `cmp.md` inicial — ex.: `Andleeb et al. 2025`, `Suh et al. 2025`, `McNichols et al. 2026`, `Puryear & Sprint 2022`, `Nowrin et al. 2022`, `Rosenblatt 2017` e `Prather et al. ITiCSE-WGR 2023` — garantindo que 100% das entradas no artigo batem com os DOIs reais.)*

**a tabela comparativa:** Tabela 1 do artigo (`\label{tab:comparativa}`), trazendo a matriz do `cmp.md` §5 com os 6 trabalhos/ferramentas mais próximos + o Rastro Cognitivo, preservando explicitamente os dois eixos em que nossa proposta perde (não entrega código pronto e ainda não tem estudo empírico em turma real pós-CEP).

---

## marco 3 · método

**a figura:** `projeto_rastro_cognitivo/figs/arquitetura_rastro.png` (gerada por [gerar_figura_arquitetura.py](./gerar_figura_arquitetura.py) a partir de [va2/flx/arquitetura.md](../flx/arquitetura.md)), percorrida passo a passo na Seção 3.1 do artigo.

| componente | recebe | faz, com | produz | onde roda | custo, medido ou estimado |
|:--|:--|:--|:--|:--|:--|
| Analisador AST (`ast_analyzer.py`) | Diff / código salvo (.py, .js, .java) | Parsing AST nativo e filtro de complexidade (regra) | Categoria AST, resumo estrutural e vocabulário técnico | PC do aluno | R$ 0 · **medido:** `0,85 ms` (`< 1 s` estimado no `flx`) |
| Transcrição (`transcriber.py`) | Áudio em RAM (`13,7 s`) + vocabulário AST | `faster-whisper small` (`int8`) + limpeza imediata do `bytearray` em RAM | Transcrição e métricas de fluidez vocal | PC do aluno | R$ 0 · **medido:** `3,23–4,93 s` · `0,85 GB` RAM (`~2,0 GB` est.) |
| Context Gate + Avaliador (`evaluator.py`) | Resumo AST + transcrição + rubrica 4D | Bloqueio determinístico sem AST + `Qwen2.5-Coder 1.5B` (Ollama/GGUF) | Veredito (`Passar`/`Barrar`), nota `0–100`, lacunas e feedback | PC do aluno (`background`) | R$ 0 · **medido:** `5,25 s` aquec. / `24,83 s` frio · `1,47 GB` RAM (`~1,5 GB` est.) |
| Orquestrador + Privacy Guard + Portal | Resultado do job / evento de evasão | `ThreadPoolExecutor`, filtro LGPD, fila offline, Starlette/DB | Histórico somente leitura + painel docente sanitizado no Railway | PC do aluno → Railway | R$ 0 local (`< 100 ms` est.) · US$ 0–5/mês nuvem (**estimado** plano Hobby) |

**a técnica base:** `Whisper` (Radford et al., ICML 2023) via `faster-whisper small (int8)` + `Qwen2.5-Coder 1.5B` (Hui et al., 2024, via Ollama/GGUF). Modificações aplicadas: (1) patch `av.open` para Python 3.13; (2) injeção de vocabulário da AST no `initial_prompt` do Whisper (frase fixa sem treino); (3) limpeza imediata de áudio em RAM (LGPD); (4) `Context Gate` determinístico corrigindo o falso positivo `T4` + execução em `background` com `warmup_async`.

**reprodução:** Repositórios `github.com/Carlos-Eduardo-Ribeiro/projeto-taia` e `github.com/Carlos-Eduardo-Ribeiro/rastro-cognitivo` (`v2.1.0`). Parâmetros padrão da extensão (`ollama_timeout_s = 25.0`, limiares AST) ficam em `src/config.py`, seleção dinâmica de perfil (`small/int8` + `qwen2.5-coder:1.5b`) em `src/core/hardware_profiler.py`, e parâmetros do protocolo E1 (`timeout_s = 45.0` + `warmup`) em `va2/sem3/rodar_teste_sem3.py`. Comando de exemplo na Seção 3.6: `python va2/sem2/medir_custo_e_falha_sem2.py` (saída fiel colada) e `python va2/sem3/rodar_teste_sem3.py --modo pequeno`.

---

## marco 4 · desenho dos experimentos

| hipótese | o número que a derruba | o commit e escopo |
|:--|:--|:--|
| E1: Pacote AST + Context Gate + Qwen 1.5B discrimina alinhamento técnico fala–código na IDE sem travar o fluxo | `FN > 10%` ou `FP > 15%` (IC 95% de Wilson inteiro acima) ou `P95 > 30 s`; IC cruzando o limiar → *inconclusivo* | `3403538` (06/11/2026: FN/tempo iniciais) e `2132c6d` (12/12/2026: emenda pré-teste do protocolo `N = 70`, posterior ao teste pequeno `N = 6`) |
| E2: Alerta reflexivo não-intrusivo por voz (com evasão reportada) reduz erros estruturais repetidos (`T1→T5`) | Redução `T1→T5` inferior a `30 pp` acima da condição sem extensão | `3403538` (06/11/2026: protocolo pré-CEP) |

**a receita:** selecionar casos com gabarito pré-commitado → rodar todas as condições nos mesmos casos na mesma máquina (`temperature=0.0`) → comparar vereditos ao gabarito → calcular Acurácia, FN, FP (IC 95% de Wilson) e Mediana/P95.

**dados:** Calibração (`C01–C05`) estritamente separada de: piloto real Qwen (`N = 4`), benchmark determinístico (`N = 30`), teste pequeno real (`N = 6`) e protocolo ampliado (`N = 70`: `35 Passar` com `15` áudios reais no Whisper sob ruído controlado + `35 Barrar` com revisão de 2º avaliador humano). Incerteza por **IC 95% de Wilson**.

**linhas de base e ablação:** Jeito de hoje (sem auditoria na IDE) e competidores técnicos mensuráveis — Condição B (mesmo `Qwen 1.5B` lendo código-fonte bruto, sem AST/Gate; ou ablação sem AST no piloto `N=30`) e Condição C (piso determinístico Regex/palavras-chave).

**ética:** Testes técnicos de E1 sem terceiros (apenas autor + ruído controlado). E2 com estudantes humanos aguarda aprovação formal no CEP (Res. CNS 510/2016; TCLE em [va2/exp/TCLE.md](../exp/TCLE.md)); resultados de E2 no artigo são declarados explicitamente como **simulação determinística pré-CEP (`seed=42`)**.

**emendas:** 5 emendas datadas registradas na Tabela 4 do artigo com datas reais do Git (`2026-11-13` `820ef2e` alerta não-intrusivo; `2026-11-13` `e951529` Context Gate T4; `2026-11-13` `30b5183` Redução `T1→T5`; `2026-12-12` `2132c6d` `N=30→70`, Wilson, `FP ≤ 15%`, `P95 ≤ 30 s`, warmup + timeout `45 s`; e `2026-12-12` `2132c6d` Condição B justa com `raw_code`).

---

## marco 5 · resultados e discussão

| hipótese / execução | resultado, com `n` e intervalo (script fonte) | veredito |
|:--|:--|:--|
| E1 — Custo real (`Acer Aspire 5`) | `29,76 s` frio / `8,48 s` aquecido · pico `2,32 GB` RAM (`0,85` Whisper + `1,47` Qwen) · `R$ 0` (`va2/sem2/medir_custo_e_falha_sem2.py`) | Observado em 2 execuções (sem IC de latência) |
| E1 — Piloto real Qwen (`N = 4`) | `T1–T3` corretos (`2,45–6,81 s`), `T4` sem AST aprovado indevidamente (`va2/exp/piloto_e1.py`) | Motivou o Context Gate (Emenda 2) |
| E1 — Benchmark determinístico (`N = 30`) | Completo `100,0%` (`FN 0% [0–20,4%]`, `FP 0% [0–20,4%]`, `0,0007 s`) vs. Sem AST `86,7%` (`FP 26,7%`) vs. Regex `63,3%` (`FN 33,3%`, `FP 40,0%`) (`run_e1_benchmark.py` / `e1_results.json`) | Inconclusivo no IC 95% (`N=15`/classe) · Regex contrariada |
| E1 — Teste pequeno `Qwen 1.5B` real (`N = 6`, pré-Emendas 4–5) | A = `83,3% [43,6–97,0%]` (`FN 0% [0–56,1%]`, `FP 33,3% [6,1–79,2%]`, `13,42 s` méd., `S01` em fallback após `25 s`); B = `83,3%` (`9,47 s` méd., sem código bruto); C Regex = `33,3%` (`va2/sem3/rodar_teste_sem3.py`) | Inconclusivo (A/B) · Regex contrariada (Caiu) |
| E2 — Protocolo intra-sujeito (`N = 8` sint.) | Redução `T1→T5`: Com Extensão `78,1%` (`40%–100%`) vs. Sem Extensão `20,0%` (`0%–50%`) = `+58,1 pp`, evasão `15,0%`, tempo extra `12,08 s` (`run_e2_protocol.py` / `e2_results.json`, `seed=42`) | Inconclusivo (simulação pré-CEP sem humanos) |

**ablação e erros:**
1. Retirar a AST elevou FP de `0%` para `26,7%` em `N = 30`; trocar por Regex elevou FN para `33,3%` e FP para `40,0%`.
2. **Erro real 1 (ruído `-7 dB`, `medir_custo_e_falha_sem2.py`):** Whisper corrompeu quase toda a frase (`"para evitar"` → `"para o vitar"`) e o `Qwen 1.5B` deu `Barrar (0/100)` alucinando ausência de `Database.__new__` na AST íntegra.
3. **Erro real 2 (`S05`, `rodar_teste_sem3.py`):** `Qwen 1.5B` aprovou (`98/100`) explicação de Singleton para uma AST de `validate_payload`.
4. **Erro real 3 (`va2/tec/tec.md`):** `"estore"` no Whisper e `"abrições"` no feedback do Qwen 1.5B.

**a discussão:** Observamos que o Rastro Cognitivo roda localmente em `8,48 s` aquecido com `2,32 GB` de RAM a custo zero; comparado a regras Regex (`33,3%–63,3%`) e à avaliação sem AST (`26,7%` FP), isso sugere que ancorar a avaliação na AST melhora substancialmente a discriminação estrutural; porém, **não permite concluir** que o modelo `1.5B` já atinja `FN ≤ 10%` e `FP ≤ 15%` em uso real nem que produza ganho pedagógico em estudantes reais antes do teste `N = 70` e da aprovação do CEP.

**limitações:** E2 ainda é simulação pré-CEP; `N = 70` no Qwen real aguarda execução da rodada final; gabarito autoral requer revisão independente; medições restritas a um único notebook (7,78 GB RAM, sem GPU).

---

## marco 6 · pronto para submissão

**título:** *Rastro Cognitivo (Edge AI Edition): Auditoria Não-Intrusiva de Compreensão Estrutural de Código na IDE por Voz, AST e Modelos Locais*

**resumo, em cinco movimentos:** Problema (76% usam/planejam IA; aceitação cega sem autoria cognitiva) → Proposta (extensão VS Code 100% local com AST + alerta não-intrusivo + voz RAM-only + Qwen 1.5B + Context Gate + evasão) → Método (E1 local vs. sem AST/código bruto vs. Regex + protocolo E2 simulado pré-CEP) → Resultado com números (`8,48 s` aquecido / `29,76 s` frio, `2,32 GB` RAM, `R$ 0`; `100%` vs `86,7%` vs `63,3%` em `N=30` determinístico; `83,3%` inconclusivo em `N=6` no Qwen real com FP `S05` e falha `0/100` a `-7 dB`; E2 simulado) → Conclusão (viável localmente a custo zero, mas exige travas de qualidade acústica e teste `N = 70` + E2 pós-CEP).

**a conclusão responde a:** C1 (arquitetura Edge AI roda em 8,48 s / 2,32 GB, porém com fragilidades reais de `1.5B` em `S05` e `-7 dB` assumidas abertamente) e C2 (protocolo E2 e TCLE validados em simulação, aguardando CEP). A introdução foi revisada para não prometer tempo real nem ganho pedagógico já comprovado em humanos.

**referências conferidas:** 18 referências conferidas em DOIs/páginas oficiais ([referencias.bib](./referencias.bib)), incluindo os 10 artigos do `cmp.md` (com correção das autorias/veículos imprecisos), as 3 ferramentas concorrentes (*Codswallop*, *Viva*, *comprehension-gate*), `Cong et al. (2026)`, `Edwards (2004)`, `Radford et al. (2023)`, `Hui et al. (2024)` e `Stack Overflow (2024)`.

**formato:** Modelo oficial Springer **LNCS** (`\documentclass[runningheads]{template_llncs/llncs}` em `overleaf_repo/artigo_rastro_cognitivo.tex`), figuras separadas em alta resolução (300 DPI), sem citações indefinidas (`\usepackage{cite}`). Versão da disciplina redigida em português com autoria identificada conforme `MD_OVERLEAF.md` e `MD_DOCUMENTACAO.md`; para submissão externa real duplo-cega à AIED, será necessária tradução integral para inglês e anonimização do cabeçalho, do identificador `ufrpe-taia.rastro-cognitivo` e das URLs de repositório GitHub.

---

## auditoria cega

**o veredito da conversa nova** (revisor independente em contexto limpo, sobre a primeira versão de `artigo_rastro_cognitivo.tex` e `va2/artigo/artigo.md`, colado sem editar):

| item | passa ou não passa | trecho que prova | pendência |
|:--|:--|:--|:--|
| 1. introdução | passa | `artigo_rastro_cognitivo.tex` L. 44 (`"segundo o levantamento anual do Stack Overflow de 2024, 76\% dos desenvolvedores já utilizam (62\%) ou planejam utilizar ferramentas de Inteligência Artificial...~\cite{stackoverflow2024ai}"`), L. 46 (*Codswallop*, *Viva* e *comprehension-gate* e suas falhas), L. 48 (`"Nossa proposta abandona deliberadamente duas escolhas óbvias...: (i) abandonamos o bloqueio punitivo da IDE... e (ii) abandonamos APIs de nuvem pagas"`) e L. 50–54 (2 contribuições ligadas a `Experimento E1` e `Protocolo E2`). | Ressalva menor (não bloqueante): incluir referências/URLs no `.tex` para *Codswallop*, *Viva* e *comprehension-gate* e explicitar que os 76% do Stack Overflow referem-se a desenvolvedores em geral, não apenas estudantes iniciantes. |
| 2. trabalhos relacionados | não passa | Os 10 artigos do `cmp` estão distribuídos em 3 subseções com fechamento `\emph{Diferença e concessão:}` (L. 62–75) e há `tab:comparativa` (L. 77–96). Porém: (i) L. 65 generaliza `"todos os trabalhos citados envolveram dezenas ou centenas de estudantes reais em sala"` e L. 90 marca `Wermelinger (2023)` com `\checkmark` em `"Estudo com turma real"` (falso: estudo conduzido pelo autor sem estudantes); (ii) L. 90–91 marcam `Wermelinger (2023)` e `Prather et al. (2023)` com `\checkmark` em `"Preventivo na IDE"`, embora sejam estudos sobre o GitHub Copilot; (iii) L. 92 marca `Eghbali et al. (2026)` com `\checkmark` em `"Entrega código"` (falso: gera documentação); (iv) L. 87–89 citam `Viva`, `Codswallop` e `comprehension-gate` sem referência/URL no `.tex`. | Corrigir os erros factuais na Tabela 1 (`tab:comparativa`) e na L. 65 sobre `Wermelinger (2023)`, `Prather et al. (2023)`, `Eghbali et al. (2026)` e `McNichols et al. (2026)`, e referenciar formalmente as três ferramentas concorrentes no `.tex`. |
| 3. método | não passa | Há figura da arquitetura (`\label{fig:arquitetura}`, L. 105–110), técnica base citada (`\cite{radford2023whisper}` e `\cite{hui2024qwen25coder}`, L. 139) e comando de exemplo (`python va2/sem2/medir_custo_e_falha_sem2.py`, L. 144). Contudo, **não há uma subseção por componente**: L. 112 concentra os 4 componentes em uma única `\subsection{Componentes, Local de Execução e Custos}` + Tabela 2 (L. 115–130), com apenas dois `\paragraph` de componentes (L. 132 e 134), deixando `Orquestrador + Privacy Guard` (L. 127) sem subseção/parágrafo em prosa e sem custo estimado/medido do servidor `Railway` (`"R\$~0 local"`). Além disso, L. 142 atribui `timeout=45s` e parâmetros dos modelos a `src/config.py`, mas o arquivo real define `ollama_timeout_s = 25.0` e não declara `small`/`int8`/`qwen2.5-coder:1.5b`; e L. 148 inclui `13.15s` na saída resumida de `medir_custo_e_falha_sem2.py`, valor que o script não imprime. | Criar uma `\subsection` por componente (incluindo `Orquestrador + Privacy Guard` e estimativa/medição de custo do Railway), alinhar L. 142 ao conteúdo real de `src/config.py` e corrigir/rastrear o valor `13.15s` na saída de exemplo. |
| 4. desenho dos experimentos | não passa | Há hipóteses com limiares e commits na Tabela 3 (L. 159–172) e ética/TCLE em §4.3 (L. 180). Porém: (i) a Tabela 4 (`tab:emendas`, L. 186 `"Registro datado de emendas metodológicas"`) **não traz nenhuma data** (L. 193–197 listam só hashes/fases); (ii) `va2/artigo/artigo.md` L. 81 lista `2132c6d` sob `"o commit, antes de 25/11"`, mas o commit real é de `2026-12-12`, posterior à execução `N=6` reportada na Tabela 5; (iii) contradição na Condição B: L. 177 afirma `"mesmo Qwen 1.5B lendo o código-fonte bruto, ou ablação sem AST no piloto de N=30"`, omitindo que o teste pequeno `N=6` (`sem3`) foi executado antes das Emendas 4 e 5 (Condição B ainda sem código bruto/AST e `S01` estourando timeout de 25 s para fallback determinístico); (iv) §4.2 (L. 174–177) omite a receita passo a passo e as linhas de base/ablações de E2. | Incluir datas reais em todas as 5 emendas da Tabela 4, corrigir a cronologia de `2132c6d` (pré-teste apenas de `N=70`, não de `N=6`), explicitar sob qual condição B e timeout o `N=6` realmente rodou (ou reexecutá-lo após Emendas 4–5) e documentar receita e linhas de base de E2 em §4.2. |
| 5. resultados e discussão | não passa | Há exemplos reais de erro (§5.3, L. 266–272) e limitações (§5.4, L. 277). Porém: (i) **labels duplicados em LaTeX** nas L. 262–263 (`\label{fig:e1}` e `\label{fig:e2}` no mesmo `\caption`), fazendo L. 231 (`"As Figuras~\ref{fig:e1} e~\ref{fig:e2}"`) e L. 261 apontarem ambas para o mesmo número de figura; (ii) a Tabela 5 (`tab:resultados`, L. 233–254) omite a latência pré-registrada (`Mediana/P95`) de E1, reporta `N=6` sem expor o fallback de `S01` e a Condição B sem código bruto, omite veredito formal (`inconclusiva`) e dispersão/IC de E2 (L. 250), enquanto `artigo.md` L. 102 declara `"Sustentada (custo/tempo aquecido)"` com `n=1` passada aquecida sem incerteza; (iii) L. 222 (`tab:custo`) escreve `"< 50\% VRAM"` apesar de o notebook não possuir GPU (L. 35, 207); (iv) L. 250 inverte os rótulos `(A)` e `(B)` de E2 em relação a E1 sem defini-los no `.tex`; (v) o piloto `N=4` (`piloto_e1.py`, L. 175) e `12,08 s` de E2 (`artigo.md` L. 105) faltam nos resultados do `.tex`, e Tabela 5 usa siglas opacas (`e1`, `sem3`, `e2`) sem citar `run_e2_protocol.py`/`e2_results.json`. | Separar `fig:e1` e `fig:e2` em figuras distintas ou subfiguras; incluir Mediana/P95 em E1 e dispersão + veredito formal em E2 na Tabela 5; corrigir `"VRAM"` para RAM (L. 222); esclarecer a execução real de `N=6` e os rótulos A/B de E2; mapear cada número ao script/JSON exato (incluindo `N=4`, `13.15s` e `12,08 s`). |
| 6. pronto para submissão | não passa | Título (L. 21), resumo em cinco movimentos (L. 35) e conclusão respondendo às Contribuições 1 e 2 (L. 283) estão presentes. Porém: (i) **violação de anonimização duplo-cega da AIED** tanto no cabeçalho (L. 25–30 com nome, UFRPE e e-mail) quanto no corpo (L. 142 com `ufrpe-taia.rastro-cognitivo` e URLs `github.com/Carlos-Eduardo-Ribeiro/...` — `artigo.md` L. 129 esquece L. 142); (ii) **formato AIED/LNCS:** manuscrito em português (`\usepackage[brazil]{babel}`, L. 10) em vez do inglês exigido pela conferência, além dos labels colidentes em L. 262–263; (iii) distorções factuais em referências conferidas e ausência de referências para as 3 ferramentas concorrentes; (iv) **auditoria cega inacabada** em `va2/artigo/artigo.md` L. 135–137 (`"[em andamento...]"`). | Anonimizar integralmente cabeçalho, pacote VS Code e URLs de repositório; adequar idioma ao padrão inglês da AIED em caso de submissão real; corrigir labels duplicados e desalinhamentos bibliográficos; concluir o registro da auditoria cega e da resposta autoral em `va2/artigo/artigo.md`. |

**Conferência de 5 referências (da auditoria cega):** Os metadados bibliográficos de `wermelinger2023copilot`, `eghbali2026nlse`, `cong2026grading`, `andleeb2025chatgpt` e `mcnichols2026studychat` são autênticos, mas havia desalinhamentos de conteúdo em 4 deles (`Wermelinger` foi sem estudantes; `Eghbali` gera documentação e não código; `McNichols` analisa atos de diálogo e relação com provas; `Cong` usa IRT além de FN/FP agregados).

**a minha resposta (correções aplicadas item a item):**
1. **Introdução:** concordo com as ressalvas; adicionei as 3 citações formais com URLs de *Codswallop*, *Viva* e *comprehension-gate* no `.tex` e em `referencias.bib`, e deixei explícito que os `76%` do Stack Overflow 2024 se referem a desenvolvedores em geral.
2. **Trabalhos relacionados:** concordo integralmente com todas as correções factuais; reescrevi a Seção 2 e a Tabela 1 removendo o erro sobre `Wermelinger (2023)` (agora marcado como avaliação do autor sem estudantes e sem auditoria preventiva na IDE), corrigi `Prather et al. (2023)` em auditoria na IDE, ajustei a coluna da Tabela 1 para *"Gera código ou doc."* cobrindo `Eghbali et al. (2026)`, alinhei a descrição de `McNichols et al. (2026)` a atos de diálogo e provas, e declarei explicitamente em §2.2 que nossa avaliação usa FN/FP sem modelagem IRT como `Cong et al. (2026)`.
3. **Método:** concordo; criei quatro `\subsection` dedicadas (uma por componente, incluindo *Orquestrador, Privacy Guard e Portal Web* com estimativa de US$ 0–5/mês no Railway), corrigi o mapeamento real de `src/config.py` (`ollama_timeout_s = 25.0`), `src/core/hardware_profiler.py` e `va2/sem3/rodar_teste_sem3.py` (`timeout_s = 45.0`), e ajustei a saída de exemplo para refletir fielmente o que `medir_custo_e_falha_sem2.py` imprime.
4. **Desenho dos experimentos:** concordo; inseri as datas reais do histórico Git em todas as 5 emendas da Tabela 4 (`2026-11-13` e `2026-12-12`), corrigi a cronologia de `2132c6d` (pré-teste de `N = 70`, posterior ao `N = 6`), deixei explícito em §4.2 e na nota da Tabela 5 que o teste pequeno `N = 6` rodou antes das Emendas 4–5, e documentei a receita passo a passo e linhas de base/ablação de E2 em §4.2.
5. **Resultados e discussão:** concordo; separei `\label{fig:e1}` e `\label{fig:e2}` em duas figuras independentes (Figuras 2 e 3), incluí o piloto `N = 4`, latências, `12,08 s` e faixas de dispersão de E2 (`40%–100%` vs `0%–50%`) + veredito formal `Inconclusivo (sem humanos)` na Tabela 5 mapeando cada script/JSON exato, corrigi `VRAM` para `RAM` na Tabela 4 de custo, desfiz a ambiguidade A/B em E2 e removi o veredito `"Sustentada"` de `n = 1` passada aquecida neste registro.
6. **Pronto para submissão:** concordo quanto aos labels duplicados, referências e conclusão da auditoria (já corrigidos); quanto ao idioma português e à identificação do autor/repositórios no `.tex`, mantenho deliberadamente assim nesta versão da disciplina por exigência explícita de `MD_OVERLEAF.md` e `MD_DOCUMENTACAO.md`, registrando no Marco 6 que uma submissão externa real duplo-cega à AIED exigirá tradução para inglês e anonimização completa (cabeçalho, pacote `ufrpe-taia.rastro-cognitivo` e URLs do GitHub).
