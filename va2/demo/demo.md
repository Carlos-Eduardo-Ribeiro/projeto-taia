# demo · Carlos Eduardo Ribeiro — Rastro Cognitivo (Edge AI Edition)

> folha do artefato [seminário · demonstração](../../pendentes_va2/demo.md) (`demo` 1–5 + `pitch` 4 blocos de 1–3 · **34 pontos**).  
> **quando:** quarta, 02/12, na aula · **visita da banca:** 10 min (~4 min fala + ~3 min banca usando a demo sozinha + ~3 min perguntas).

**link do deck (apresentação autoexplicativa):** [Google Slides — demo](https://docs.google.com/presentation/d/10GUVBsZ4SLYPQdUIGrShnQ8-Gg8SrMo7/edit?usp=sharing&ouid=117418456535055617749&rtpof=true&sd=true)  
**link do vídeo de reserva (1 a 2 min, sem cortes):** [Google Drive — demo de reserva sem cortes](https://drive.google.com/file/d/1EMfaVG4Jh6t_5XL9OWcNTi9s0W9r8jGn/view?usp=sharing)  
**roteiro do pitch (fala de 4 min + contexto pronto dos 6 slides):** [pitch.md](./pitch.md)  
**arquivo hands-on da estação (VS Code):** [demo_banca.py](./demo_banca.py)  
**repositório da disciplina (`projeto-taia`):** [github.com/Carlos-Eduardo-Ribeiro/projeto-taia](https://github.com/Carlos-Eduardo-Ribeiro/projeto-taia)  
**extensão compilada e publicada (`v2.1.0`):** `ufrpe-taia.rastro-cognitivo` ([github.com/Carlos-Eduardo-Ribeiro/rastro-cognitivo](https://github.com/Carlos-Eduardo-Ribeiro/rastro-cognitivo))  
**portal web (Railway):** [rastro-cognitivo-web-production.up.railway.app](https://rastro-cognitivo-web-production.up.railway.app)  
**máquina da estação:** Notebook Acer Aspire 5 (A514-54G, Windows 11, CPU 4c/8t, 7,78 GB RAM, sem GPU CUDA), rodando VS Code + extensão `Rastro Cognitivo v2.1.0` + motor local (`faster-whisper small int8` + `Ollama qwen2.5-coder:1.5b`).

---

## 0 · diagnóstico de estabilidade e plano B (antes de ir para a sala)

### dependências reais da demo

| componente | depende de internet? | depende de chave paga? | depende de máquina externa? | comportamento em sala e contingência |
|:--|:--:|:--:|:--:|:--|
| **Núcleo Edge AI** (AST diff `< 1 ms` + alerta não-intrusivo + microfone RAM-only + `faster-whisper small int8` + `Context Gate T4` + `Qwen2.5-Coder 1.5B` local + histórico somente leitura) | **Não** (modelos em cache local) | **Não** (`R$ 0`) | **Não** (roda no Acer Aspire 5) | Funciona **100% offline** na estação. Exige apenas **1 gravação de aquecimento** antes da banca chegar para sair do *cold start* (`29,76 s`) e operar aquecido (`8,48 s`). |
| **Portal Web de Turmas** (Railway + Grafo de Conhecimento + Radar 4D + multi-salas) | **Sim** (Wi-Fi/4G) | **Não** | **Sim** (servidor Railway) | Se a rede da sala cair, a fila offline (`OfflineSyncQueue`) guarda os eventos no VS Code sem travar a demo; a banca vê o veredito, nota, feedback e histórico direto na barra lateral. |

### checklist da estação (15 minutos antes da aula)
1. Abrir o VS Code no **Acer Aspire 5** com [demo_banca.py](./demo_banca.py) aberto no editor e a barra lateral da extensão **Rastro Cognitivo `v2.1.0`** visível e conectada a uma turma de demonstração.
2. Fazer **1 execução de aquecimento** (salvar uma função e avaliar) antes da banca chegar para carregar `faster-whisper small` (`0,85 GB`) e `Qwen2.5-Coder 1.5B` (`1,47 GB`) na RAM (`2,32 GB` combinados), reduzindo a resposta de `29,76 s` para **`~8,5 s`**.
3. Deixar o **deck em PDF** aberto em tela cheia (ou aba limpa) para a banca conseguir ler sozinha, o **Portal Web** aberto em outra aba (logado como Professor) e o **vídeo de reserva (`1 min 30 s`, sem cortes)** pronto no player local caso o microfone ou a máquina trave.
4. Verificar headset/microfone padrão do Windows (sala cheia tem ruído — lembrar que o próprio trabalho mostrou falha em cascata a `-7 dB`!).

---

## 1 · roteiro da demonstração hands-on (meta: nota 5/5 em `demo`)

> **Critério nível 5:** *"o avaliador usou sozinho e viu a técnica central processar uma entrada que ele escolheu"*.  
> **Armadilha do nível 3:** se você ficar no teclado conduzindo por ele, a nota trava em 3/5. **Passe o mouse, o teclado e o microfone para o avaliador!**

### Tarefa de 1 a 3 minutos para o avaliador fazer sozinho
1. **Entrada escolhida pelo avaliador (30 s):** Com [demo_banca.py](./demo_banca.py) aberto, convide o avaliador a **escrever ou colar qualquer função/classe Python** (ex.: recursão, Singleton, `try/except`, filtro/agrupamento, ou mudar só um comentário para testar o filtro negativo) e apertar **`Ctrl+S`**.
2. **Ação da técnica central — AST + Alerta não-intrusivo (15 s):** O avaliador vê que comentário não dispara nada, mas mudança estrutural dispara o alerta em `< 1 ms` na barra lateral **sem travar o editor** (ele pode continuar digitando!).
3. **Ação da técnica central — Voz local + Context Gate + Qwen 1.5B (60–90 s):** O avaliador escolhe livremente o cenário que quiser testar:
   - **Cenário A (Compreensão real):** clica em *Gravar Explicação por Voz*, explica com as próprias palavras o código que criou/colou, clica em *Parar e Avaliar em Background* → vê a transcrição local + veredito **`Passar`** + nota (`0–100`) + feedback.
   - **Cenário B (Tentativa de burla / desculpa vaga):** fala algo genérico (*"não sei, só copiei da IA"*) ou explica um conceito que **não está** na AST → vê **`Barrar`** entrar no **Histórico Somente Leitura**.
   - **Cenário C (Evasão):** clica em *Ignorar Alerta* → vê o evento **`Evasao`** contabilizado no histórico e (com internet) refletido no Portal Web do professor sem nenhum código ou áudio enviado.

---

## 2 · roteiro do vídeo de reserva (1 min 30 s, sem cortes — Plano B)

Grave no **Acer Aspire 5**, em tela cheia, com áudio do microfone e **sem nenhum corte** (entre **1 e 2 minutos**):

- **0:00–0:20:** Abrir [demo_banca.py](./demo_banca.py) no VS Code já aquecido. Mostrar primeiro um comentário simples salvo com `Ctrl+S` (nada dispara) e depois colar/salvar `class Database` (Singleton) → alerta não-intrusivo aparece na barra lateral sem travar o editor.
- **0:20–0:55:** Clicar em **Gravar Explicação por Voz**, explicar o Singleton em ~12 s, clicar em **Parar e Avaliar em Background** e continuar rolando/editando o arquivo enquanto o motor local (`faster-whisper` + `Qwen 1.5B`) processa em ~8–10 s → veredito **`Passar`** + transcrição + histórico somente leitura.
- **0:55–1:15:** Salvar uma 2ª função (ex.: recursão `fatorial`) e enviar uma desculpa genérica (*"só copiei para rodar"*) ou clicar em **Ignorar Alerta** → mostrar **`Barrar (0/100)`** / **`Evasao`** entrando no histórico.
- **1:15–1:30:** Alternar para o Portal Web no navegador, atualizar a turma e mostrar as métricas, o **Grafo de Lacunas**, o **Radar 4D** e a taxa de evasão (deixando visível que não há código-fonte nem áudio na nuvem).

---

## 3 · preparação para os 3 minutos de perguntas céticas (meta: 3/3 em Comunicação)

| pergunta provável da banca | resposta direta e lastreada no repositório |
|:--|:--|
| **"Vocês têm 100% no E1 de 30 casos — isso não é bom demais?"** | Os `100%` (`30/30`, `e1_results.json`) foram no avaliador semântico determinístico local. No **teste real com o `Qwen2.5-Coder 1.5B`** (`rodar_teste_sem3.py`, `N = 6`), ele ficou em **`83,3%` (`INCONCLUSIVO`)** e cometeu um **falso positivo real em `S05`** (aprovou `98/100` numa explicação bonita sobre outro código). Deixei isso explícito no Slide 3 e no Slide 4. |
| **"E o que aconteceu quando vocês testaram ruído de verdade?"** | No `medir_custo_e_falha_sem2.py`, com ruído na faixa de voz humana a `-7 dB`, o `faster-whisper` corrompeu quase toda a frase (`"para evitar"` → `"para o vitar"`) e o `Qwen 1.5B` deu **`Barrar (0/100)`** alucinando que `Database.__new__` não existia na AST. Isso provou que precisamos de uma trava de **abstenção / pedido de regravação** por baixa confiança acústica em vez de cravar zero. |
| **"Por que não usar a API da OpenAI se custa só ~US$ 0,25 por aluno/mês?"** | O próprio `flx.md` mostra que o motivo não é preço: é **privacidade (LGPD)** e **funcionamento offline em laboratório**. Na nuvem, áudio e código do estudante saem da universidade; no Edge AI, ambos morrem na RAM local (`2,32 GB` de pico, `R$ 0`). |
| **"Se o aluno ignorar todos os alertas, o sistema não serve para nada?"** | Serve exatamente para o professor: cada alerta ignorado vira evento de **`Evasao`** no histórico e no painel docente. Eu abandonei travar a IDE porque isso vira "polícia e ladrão" e faz o aluno desinstalar; quem cobra pedagogicamente é o professor. |
| **"O que o resultado de vocês ainda NÃO prova?"** | Quatro limites claros no Slide 4: (1) o experimento E2 (`e2_results.json`, `78,1%` vs `20,0%`) é **simulação pré-CEP** — não prova ganho de aprendizado em humanos reais; (2) a rodada completa de **`N = 70` no `Qwen 1.5B` real** com revisão independente de gabarito é o passo seguinte; (3) o `Qwen 1.5B` ainda sofre com desalinhamento sutil (`S05`) e ruído extremo (`-7 dB`); (4) medimos custo em 1 único notebook (`7,78 GB` RAM, sem IC de latência). |
| **"E se o PC do laboratório não tiver Python nem GPU?"** | A extensão `v2.1.0` (`ufrpe-taia.rastro-cognitivo`) baixa o binário standalone `rastro-engine` (verificado por SHA-256), faz profiling de hardware (`hardware_profiler.py`) e roda em CPU sem exigir Python nem GPU — no meu Acer Aspire 5 sem GPU, usa `2,32 GB` de RAM e responde em `8,48 s` aquecida. |

---

## 4 · checklist final dos 34 pontos (`demo` + `pitch`)

- [x] **Deck autoexplicativo** (6 slides de [pitch.md](./pitch.md)) pronto e link colado no topo deste arquivo (exportar em PDF ao enviar no slot `demo` do painel).
- [x] **Vídeo de reserva (1 a 2 min, sem cortes)** gravado no Acer Aspire 5 e link colado no topo deste arquivo.
- [x] **Fala cronometrada** 2 vezes em voz alta sem ler os slides (`5 min 22 s` e `6 min 24 s`, registrados em [pitch.md](./pitch.md)).
- [x] **Estação pré-aquecida** 15 min antes da banca (VS Code + [demo_banca.py](./demo_banca.py) + 1 execução de aquecimento + Portal Web aberto).
- [x] **Cobertura integral da rubrica (34 pontos):**
  - `demo (5/5)`: avaliador edita/cola código escolhido por ele em `demo_banca.py` e testa voz/burla/evasão sozinho.
  - `problema e contribuição (3/3)`: `76%` devs (Stack Overflow 2024) + Wermelinger/Prather + *Codswallop*/*Viva*/*comprehension-gate* + 2 ideias óbvias abandonadas (travar IDE e nuvem paga) justificadas.
  - `método (3/3)`: 9 passos (regra AST vs IA local) + reprodutibilidade (`v2.1.0`, scripts `sem2`/`sem3`, 51 testes) + origem/separação dos dados + ética (RAM-only, Privacy Guard, TCLE CNS 510/2016, E2 pós-CEP).
  - `resultados (3/3)`: custo real (`29,76 s` frio / `8,48 s` aquecido, `2,32 GB` RAM vs `~3,5 GB` `flx`) + E1 determinístico (`100%` vs `86,7%` vs `63,3%`) + E1 real Qwen (`83,3%` inconclusivo, FP `S05` vs `33,3%` Regex) + falha `-7 dB` + por que deu + o que NÃO prova.
  - `comunicação (3/3)`: deck que se lê sozinho + fala de 4 min sem ler + respostas prontas para perguntas céticas.
