# Pitch Completo — Rastro Cognitivo (Edge AI Edition)

> **Objetivo deste arquivo:** Conteúdo mestre, 100% lastreado nos artefatos, scripts e medições reais do projeto (`brw`, `cmp`, `tec`, `flx`, `exp`, `sem1`, `sem2`, `sem3`, `artigo`, `demo` e `projeto_rastro_cognitivo`), formatado pronto para colar no **Gamma** e gerar a apresentação completa.

**link do pitch (Gamma / Google Slides):** [Apresentação Pitch Completo — Rastro Cognitivo](https://docs.google.com/presentation/d/1-3aFbref3KKHsuqTkSiZflS6HBSYBwKB/edit?usp=sharing&ouid=117418456535055617749&rtpof=true&sd=true)  
**repositório da disciplina:** [github.com/Carlos-Eduardo-Ribeiro/projeto-taia](https://github.com/Carlos-Eduardo-Ribeiro/projeto-taia)  
**extensão VS Code (`v2.1.0` publicada):** `ufrpe-taia.rastro-cognitivo` ([github.com/Carlos-Eduardo-Ribeiro/rastro-cognitivo](https://github.com/Carlos-Eduardo-Ribeiro/rastro-cognitivo))  
**portal web (Railway):** [rastro-cognitivo-web-production.up.railway.app](https://rastro-cognitivo-web-production.up.railway.app)  
**vídeo de reserva da demo (sem cortes):** [Google Drive](https://drive.google.com/file/d/1EMfaVG4Jh6t_5XL9OWcNTi9s0W9r8jGn/view?usp=sharing)  
**artigo científico (Springer LNCS):** `va2/artigo/artigo_rastro_cognitivo.tex` (publicado no Overleaf, commit `aad6700`, 18 referências conferidas)

---

## Instruções para o Gamma (Prompt / Diretrizes de Geração)

- **Idioma:** Português (Brasil).
- **Quantidade:** **10 cards/slides** (um por seção marcada com `### SLIDE` abaixo).
- **Estilo visual:** Tema técnico moderno e limpo (fundo escuro `#0D1117` com alto contraste ou claro minimalista; destaques em azul `#0E639C`, verde `#28A745` para sucesso/local, âmbar `#D97706` para inconclusivo/alerta e vermelho `#C82333` para falhas/erros).
- **Regra editorial rígida:** **1 ideia principal por slide**, textos curtos, uso intenso de KPIs grandes, tabelas enxutas, cards lado a lado e linha do tempo. **NÃO inventar nenhum número, percentual, ferramenta ou citação fora deste documento.**

---

### SLIDE 1 · Capa — Rastro Cognitivo (Edge AI Edition)
- **Layout sugerido no Gamma:** Capa com título grande, subtítulo de impacto e 4 badges de status.
- **Título:** `Rastro Cognitivo (Edge AI Edition)`
- **Subtítulo:** `Auditoria não-intrusiva de compreensão estrutural de código na IDE por Voz, AST e Modelos Locais`
- **Badges / Destaques:**
  - `Extensão VS Code v2.1.0 Publicada`
  - `100% Edge AI Local · R$ 0 em nuvem`
  - `LGPD by Design · Áudio RAM-only`
  - `Portal Web com Grafo de Lacunas & Radar 4D`
- **Autoria:** Carlos Eduardo Ribeiro · UFRPE · Tópicos Avançados em Inteligência Artificial (AI4Good)
- **Nota do apresentador:** Abrir com a frase central: o código hoje chega pronto e compila, mas o raciocínio se perdeu — o Rastro Cognitivo devolve visibilidade de autoria cognitiva sem travar a IDE e sem vazar dados para a nuvem.

---

### SLIDE 2 · O Problema — A Crise da Alienação Cognitiva na Programação
- **Layout sugerido no Gamma:** 1 KPI gigante à esquerda + 3 cards de dor/evidência à direita.
- **Título:** `O código compila, mas o raciocínio arquitetural se perdeu`
- **KPI em destaque:** **`76%`** dos desenvolvedores já utilizam (`62%`) ou planejam utilizar ferramentas de IA no desenvolvimento (*Stack Overflow Developer Survey 2024*).
- **Evidência científica:**
  - **Viés de automação:** estudantes aceitam sugestões geradas por IA sem compreender a lógica (*Wermelinger, SIGCSE 2023; Prather et al., TOCHI 2023*).
  - **Lacuna de fundamentos:** uso não orientado de ChatGPT melhora o código entregue, mas tem efeito misto ou nulo na aprendizagem conceitual de iniciantes (*Andleeb et al., SIGCITE 2025; Suh et al., EAIT 2025*).
  - **Fracasso da abordagem policial:** detectores de IA e proibições viram "polícia e ladrão" (*Prather et al., ITiCSE-WGR 2023*).
- **Quem sofre:**
  - **Estudante:** enfraquece fundamentos e não sabe depurar ou adaptar o próprio código.
  - **Professor:** recebe entregas funcionais sem nenhuma evidência de autoria cognitiva.
- **Nota do apresentador:** Mostrar que o problema não é o uso de IA em si, mas delegar o raciocínio sem comprovação de entendimento.

---

### SLIDE 3 · Competidores e as 2 Ideias Óbvias Que Abandonamos
- **Layout sugerido no Gamma:** Tabela comparativa enxuta em cima + 2 cards vermelhos/verdes ("O que abandonamos → O que fizemos") embaixo.
- **Título:** `Por que as ferramentas atuais falham — e o que deixamos de lado de propósito`
- **O que já existe e onde falha:**

| Solução | Como atua | Onde falha |
|:--|:--|:--|
| **Codswallop** *(VS Code)* | Trava a IDE com quiz em **texto** via Claude | Aluno burla em 5 s colando a pergunta no ChatGPT |
| **Viva** *(Web)* | Prova oral por voz na nuvem | Acontece só **pós-entrega** (não previne na codificação) |
| **comprehension-gate** *(GitHub)* | Perguntas em texto no Pull Request | Texto facilmente gerado por IA, fora da IDE |

- **2 ideias óbvias abandonadas (com evidência):**
  - ❌ **Abandonamos travar a tela da IDE** → cria clima de polícia e ladrão (aluno desinstala) e `8–29 s` de inferência congelariam o editor → ✅ **Alerta não-intrusivo em background + taxa de evasão para o professor.**
  - ❌ **Abandonamos API paga na nuvem** (`~US$ 0,25/aluno/mês`, 80 justificativas/mês) → não pelo preço, mas por **privacidade (LGPD)** e **operação offline em laboratórios universitários** → ✅ **Edge AI 100% local com áudio RAM-only.**
- **Nota do apresentador:** Ressaltar que a decisão local veio da privacidade e do laboratório offline, e a troca do bloqueio veio do feedback pedagógico + latência real medida na CPU.

---

### SLIDE 4 · Arquitetura Edge AI — 9 Passos e Fronteira LGPD
- **Layout sugerido no Gamma:** Fluxograma em 2 zonas (Zona Azul: PC do Aluno 100% Local vs. Zona Âmbar: Portal Web Nuvem) + destaque de 3 camadas. *(Opcional: inserir a imagem `va2/artigo/arquitetura_rastro.png`).*
- **Título:** `Regra determinística na AST (< 1 ms), IA local na voz: áudio e código morrem na RAM`
- **Zona 1 — PC do Aluno (100% Local · R$ 0):**
  1. **Passos 1–3 (Regra · `0,85 ms`):** Aluno salva/cola código → `ast_analyzer.py` extrai diff + **AST** (Python/JS/TS/Java) e filtra mudanças cosméticas/comentários.
  2. **Passo 4 (Pessoa · Sem travar):** Só mudanças estruturais vitais abrem o alerta não-intrusivo na sidebar (gravar voz ou ignorar → *evasão*).
  3. **Passo 5 (IA Local · RAM-only):** Microfone captura direto na RAM → **`faster-whisper small (int8)`** com `initial_prompt` da AST transcreve e **zera o `bytearray` de áudio imediatamente**.
  4. **Passos 6–8 (Regra + IA em Background):** **`Context Gate T4`** bloqueia qualquer chamada sem AST válida → **`Qwen2.5-Coder 1.5B`** (Ollama/GGUF, `temp = 0.0`) avalia rubrica 4D (*Alinhamento AST, Causalidade Técnica, Coerência, Fluidez*) em `ThreadPoolExecutor` → exibe veredito + **Histórico Somente Leitura**.
- **Zona 2 — Portal Web do Professor (Railway · LGPD):**
  5. **Passo 9 (Privacy Guard em 2 camadas):** Cliente e API bloqueiam código, áudio e transcrição crua → sobem **apenas métricas pseudonimizadas e evasões** (TCLE Res. CNS 510/2016 + direito de exclusão LGPD Art. 18 via `DELETE /api/v1/student/me`).
- **Nota do apresentador:** Deixar nítida a separação entre o que é regra determinística (instantânea) e onde a IA é realmente necessária (voz e avaliação semântica).

---

### SLIDE 5 · Produto Real Construído e Publicado (`v2.1.0` + Portal Web)
- **Layout sugerido no Gamma:** 2 colunas (Esquerda: Extensão VS Code `v2.1.0` · Direita: Portal Web no Railway) + faixa inferior de engenharia/qualidade.
- **Título:** `Do protótipo no terminal ao ecossistema completo: extensão publicada + portal com grafos`
- **Coluna 1 — Extensão VS Code (`ufrpe-taia.rastro-cognitivo` v2.1.0):**
  - Instalação **zero-Python**: download automático do executável standalone `rastro-engine` com verificação **SHA-256**.
  - **Hardware Profiling adaptativo** (`psutil`): escolhe modelo compatível com CPU/RAM/GPU (`high → medium → low → ultra_low`).
  - **Multi-salas em 1 clique** (troca de turma sem redigitar código) + **Histórico Somente Leitura** (só o alerta atual é justificável).
  - **Fila Offline (`OfflineSyncQueue`)**: se a internet cair, nada trava; sincroniza quando voltar.
- **Coluna 2 — Portal Web Multi-Turmas (Starlette + PostgreSQL no Railway):**
  - **Grafo Interativo de Conhecimento** (*Alunos ↔ Categorias AST ↔ Lacunas*).
  - **Radar 4D** das dimensões da rubrica + **Evolução Temporal** da turma.
  - Painel de **Taxa de Evasão** e filtro de alunos em risco + **Soft Delete** conceitual de turmas (preservando rastreabilidade).
- **Engenharia validada:** **`51` testes automatizados** (`37` Python + `11` extensão Node.js + `3` API Cloud/LGPD) e código aberto no GitHub.
- **Nota do apresentador:** Mostrar que não é mockup nem protótipo frágil — é software empacotado, testado e pronto para uso imediato.

---

### SLIDE 6 · Custo Real Medido em Hardware Acadêmico Comum
- **Layout sugerido no Gamma:** 4 cards de KPI no topo + tabela compacta "Estimado (`flx.md`) vs. Medido Real" embaixo.
- **Título:** `Roda em notebook comum de 8 GB RAM sem GPU: 8,48 s aquecido, 2,32 GB RAM e R$ 0`
- **Máquina medida:** Notebook Acer Aspire 5 (Windows 11, CPU 4 cores / 8 threads, `7,78 GB` RAM, sem GPU CUDA) · áudio real `explicacao.mp4` (`13,7 s`) via `va2/sem2/medir_custo_e_falha_sem2.py`.
- **KPIs no topo:**
  - **`0,85 ms`** extração AST
  - **`8,48 s`** execução aquecida (`29,76 s` a frio)
  - **`2,32 GB`** pico combinado de RAM
  - **`R$ 0`** custo de nuvem
- **Comparação Medido vs. Estimado no `flx.md`:**

| Métrica | Estimado (`flx.md`) | Medido (Frio / Aquecido) | Causa real da diferença |
|:--|:--:|:--:|:--|
| **Extração AST** | `< 1 s` | **`0,85 ms`** | Regra determinística instantânea |
| **Tempo total (Whisper + Qwen)** | `5–20 s` | **`29,76 s` / `8,48 s`** | *Cold start* do Qwen (`24,83 s → 5,25 s`); resolvido com `warmup_async` |
| **Pico RAM Whisper `small`** | `~2,0 GB` (PyTorch) | **`0,85 GB`** (`868,8 MB`) | `faster-whisper` (`CTranslate2`) quantizado em `int8` na CPU |
| **Pico RAM Qwen 1.5B** | `~1,5 GB` | **`1,47 GB`** (`1.501,6 MB`) | Bateu com a estimativa; total **`2,32 GB`** (`-1,18 GB` vs `~3,5 GB`) |
| **Custo financeiro** | `R$ 0` (`~US$ 0,25` nuvem) | **`R$ 0`** | Processamento 100% local |

- **Nota do apresentador:** Explicar que o `cold start` de `29,76 s` motivou o pré-aquecimento em segundo plano e reforçou por que a avaliação não pode travar o editor.

---

### SLIDE 7 · Resultados Experimentais (E1, Ablações e Falhas Reais)
- **Layout sugerido no Gamma:** Tabela comparativa E1 à esquerda + 2 cards de "Falhas Reais Encontradas" à direita.
- **Título:** `Supera Regex e Sem AST — mas o Qwen 1.5B real expõe duas falhas concretas`
- **Tabela de resultados reais do repositório (separando LLM real de fallback determinístico):**

| Execução / Condição | `N` | Acurácia [IC 95% Wilson] | FN (meta `≤ 10%`) | FP (meta `≤ 15%`) | Veredito |
|:--|:--:|:--:|:--:|:--:|:--|
| **Qwen 1.5B Real — A (`rodar_teste_sem3.py`)** | 6 | **`83,3%`** `[43,6–97,0]` | `0,0%` `[0–56,1]` | **`33,3%`** `[6,1–79,2]` | 🟡 **Inconclusivo** |
| **Piso Regex — C (`rodar_teste_sem3.py`)** | 6 | `33,3%` `[9,7–70,0]` | **`66,7%`** ❌ | **`66,7%`** ❌ | 🔴 **Caiu** |
| **Fallback Determ. Completo (sem LLM, `e1_results`)** | 30 | `100,0%` `[88,6–100]` | `0,0%` `[0–20,4]` | `0,0%` `[0–20,4]` | Referência local |
| **Fallback Determ. Sem AST (sem LLM)** | 30 | `86,7%` `[70,3–94,7]` | `0,0%` | **`26,7%`** ❌ | Aprova fala desconectada |
| **Fallback Determ. Regex (sem LLM)** | 30 | `63,3%` `[45,5–78,1]` | **`33,3%`** ❌ | **`40,0%`** ❌ | Quebra em ruído fonético |

- **As 2 falhas reais que descobrimos (sem maquiar):**
  1. **Falha dupla em cascata sob ruído de lab (`-7 dB`, `medir_custo_e_falha_sem2.py`):** no áudio real `explicacao.mp4`, o Whisper trocou *"para evitar"* por *"para o vitar"* e corrompeu quase toda a frase; o `Qwen 1.5B` não se absteve, cravou **`Barrar (0/100)`** e alucinou que `Database.__new__` não existia na AST íntegra. → *Lição:* adicionar trava de **abstenção / pedido de regravação** por baixa confiança acústica.
  2. **Falso positivo real em desalinhamento (`S05`, `rodar_teste_sem3.py`):** explicação bonita de Singleton sobre uma AST de `validate_payload` recebeu **`98/100`** do `Qwen 1.5B`. → *Lição:* modelos `1.5B` precisam de checagem cruzada determinística ou perfil `7B` quando houver hardware.
- **Nota do apresentador:** Transparência gera credibilidade: não vendemos "100% do LLM" — mostramos exatamente onde o `1.5B` brilha e onde quebra.

---

### SLIDE 8 · Rigor Científico, Limites e Próximo Protocolo (`N = 70` + E2 Pós-CEP)
- **Layout sugerido no Gamma:** 2 colunas contrastantes ("O que os números NÃO provam" vs. "Protocolo pré-registrado e Artigo LNCS").
- **Título:** `Transparência metodológica: limites explícitos, protocolo N = 70 e artigo auditado`
- **Coluna 1 — O que os resultados atuais NÃO permitem concluir:**
  - **Aprendizado humano real (E2):** a curva do repositório (`e2_results.json`, `N = 8` sintéticos, `seed = 42`: redução `T1→T5` de `78,1%` vs. `20,0%` = `+58,1 pp`, evasão `15%`, `+12,08 s`) é **simulação pré-CEP** — valida a matemática do quadrado latino, mas **não prova ganho em alunos reais** antes do CEP.
  - **Fechamento estatístico do E1 no `Qwen 1.5B`:** `N = 6` ficou inconclusivo e rodou antes da atualização de `warmup` + timeout `45 s`.
  - **Hardware único:** medições feitas em 1 notebook (`7,78 GB` RAM, sem GPU) em 2 passadas.
- **Coluna 2 — Rigor e Próximos Passos já prontos:**
  - **Protocolo E1 ampliado (`commit 2132c6d` · `va2/sem3/rodar_teste_sem3.py`):** **`N = 70`** casos novos (`35 Passar` com `15` áudios reais no Whisper sob ruído + `35 Barrar` com revisão de 2º avaliador humano), duelo justo **A (`AST + Context Gate + Qwen 1.5B`)** vs. **B (`mesmo Qwen 1.5B com código-fonte bruto`)** vs. **C (`piso Regex`)**, julgados por **IC 95% de Wilson** (`FN ≤ 10%`, `FP ≤ 15%`, `P95 ≤ 30 s`).
  - **Artigo Científico Completo (Springer LNCS — alvo AIED):** `artigo_rastro_cognitivo.tex` publicado no Overleaf (`aad6700`) + cópia em `va2/artigo/`, com **18 referências conferidas em DOIs reais** e **auditoria cega independente** concluída (15 correções aplicadas).
- **Nota do apresentador:** Mostrar maturidade científica: cada decisão tem commit datado, emenda documentada e limite assumido.

---

### SLIDE 9 · Linha do Tempo — Evolução Completa do Projeto
- **Layout sugerido no Gamma:** Timeline horizontal ou vertical de 6 marcos.
- **Título:** `Da ideação ao produto publicado e artigo auditado`
- **Marcos reais (rastreáveis ao Git):**
  1. **`brw` & `cmp` (Concepção):** crise da alienação cognitiva, alavanca *AST Falada*, matriz contra 10 artigos e 10 ferramentas.
  2. **`sem1` & `tec` (Prova de Conceito):** `transcrever_02.py` (`13,92 s` local), primeira descoberta dos ruídos `"estore"` e `"abrições"`.
  3. **`flx` & `exp` (Virada de Arquitetura · `3403538`, `820ef2e`, `e951529`):** abandono do bloqueio da IDE → alerta não-intrusivo + evasão; descoberta de `T4` → criação do **Context Gate**; TCLE (CNS 510/2016) e simulação E2.
  4. **`sem2` (Medição Real & Falha · `d29cf3e`):** medição real na CPU (`8,48 s` aquecido, `2,32 GB` RAM), atualização do `flx.md` e descoberta da falha dupla sob ruído `-7 dB`.
  5. **`sem3` (Protocolo Rigoroso · `2132c6d`):** teste pequeno real no `Qwen 1.5B` (`N = 6`, timeout `25s→45s` + FP `S05`), protocolo `N = 70` com IC 95% de Wilson e rival justo com código bruto.
  6. **`v2.1.0`, `artigo` & `demo` (`aad6700`, `819f8d3`):** extensão publicada no Marketplace + Portal Railway + artigo LNCS auditado no Overleaf + estação hands-on `demo_banca.py`.

---

### SLIDE 10 · Fecho & Convite para Testar Ao Vivo
- **Layout sugerido no Gamma:** 3 cards de ação hands-on + rodapé limpo com links do ecossistema.
- **Título:** `Teste agora com o código e a resposta que você escolher`
- **Estação hands-on (`va2/demo/demo_banca.py` no VS Code · 3 minutos):**
  1. **Escreva ou cole qualquer função/classe Python** e aperte **`Ctrl+S`** → veja a AST disparar em `< 1 ms` sem travar o editor (comentário não dispara).
  2. **Teste o caminho que quiser:**
     - 🎙️ **Explicação real por voz** → `Passar` + nota + rubrica 4D.
     - 🚫 **Desculpa vaga / outro conceito** → `Barrar`.
     - ⚠️ **Ignorar Alerta** → `Evasao` no Histórico Somente Leitura e no Portal Web.
  3. **Confira no Portal do Professor:** Grafo de Conhecimento, Radar 4D e evasão — **zero código e zero áudio enviados**.
- **Frase de encerramento:** *"Rastro Cognitivo `v2.1.0`: devolvendo o raciocínio para o teclado — 100% local, transparente nos limites e pronto para testar agora."*

---

## Tabela Mestra de Referência Rápida (Fonte Única da Verdade para o Gamma)

| Dado | Valor exato | Origem no repositório |
|:--|:--|:--|
| Adoção de IA por devs | `76%` (`62%` usando) | Stack Overflow Developer Survey 2024 |
| Versão da extensão | `Rastro Cognitivo v2.1.0` (`ufrpe-taia.rastro-cognitivo`) | `projeto_rastro_cognitivo/extensao/` |
| Máquina medida | Acer Aspire 5, Windows 11, CPU 4c/8t, `7,78 GB` RAM, sem GPU | `va2/sem2/sem2.md` |
| Custo real medido (`13,7 s` áudio) | AST `0,85 ms` · Frio `29,76 s` · Aquecido `8,48 s` · Pico RAM `2,32 GB` (`0,85` + `1,47`) · `R$ 0` | `va2/sem2/medir_custo_e_falha_sem2.py` |
| Estimativa anterior (`flx.md`) | `5–20 s` · `~3,5 GB` RAM (`~2,0` + `~1,5`) · nuvem `~US$ 0,25/aluno/mês` | `va2/flx/flx.md` |
| Falha real em ruído (`-7 dB`) | Whisper `"para o vitar"` → Qwen `Barrar (0/100)` alucinando sobre `Database.__new__` | `va2/sem2/medir_custo_e_falha_sem2.py` |
| Teste real Qwen 1.5B (`N = 6`) | A/B `83,3%` (`FN 0%`, `FP 33,3%`, `INCONCLUSIVO`, FP `S05`) · Regex `33,3%` (`CAIU`) | `va2/sem3/rodar_teste_sem3.py` |
| Fallback determinístico (`N = 30`, sem LLM) | Completo `100%` · Sem AST `86,7%` (`26,7%` FP) · Regex `63,3%` (`33,3%` FN, `40%` FP) | `projeto_rastro_cognitivo/results/e1_results.json` |
| Simulação pré-CEP E2 (`N = 8`, `seed=42`) | Redução `78,1%` vs `20,0%` (`+58,1 pp`), evasão `15,0%`, `+12,08 s` *(sem humanos)* | `projeto_rastro_cognitivo/results/e2_results.json` |
| Protocolo ampliado pré-registrado | `N = 70` (`35` Passar [15 áudios Whisper] + `35` Barrar), IC 95% Wilson, `P95 ≤ 30 s` | `commit 2132c6d` (`va2/sem3/sem3.md`) |
| Cobertura de testes automatizados | `51` testes (`37` Python + `11` Node.js + `3` Cloud/LGPD) | `projeto_rastro_cognitivo/` |
| Artigo científico publicado | Springer LNCS (`artigo_rastro_cognitivo.tex`, Overleaf `aad6700`, 18 refs conferidas) | `va2/artigo/artigo.md` |
