# demo · Carlos Eduardo Ribeiro

> folha do artefato [seminário · demonstração](../5-demonstracao.md) (`demo` 1–5 + `pitch` 4 blocos de 1–3 · 34 pontos).  
> **quando:** quarta, 02/12, na aula · **tempo total por visita da banca:** 10 min (~4 min fala + ~3 min banca usando a demo sozinha + ~3 min perguntas).

**link do deck (PDF):** `[preencha antes de 02/12: cole aqui o link público do PDF do deck no Google Drive/Canva]`  
**roteiro do pitch (fala de 4 min + cola dos 6 slides):** [pitch.md](./pitch.md)  
**link do vídeo de reserva (1 a 2 min):** `[preencha antes de 02/12: cole aqui o link do vídeo sem cortes rodando a demo de ponta a ponta]`  
**repositório da disciplina:** [github.com/Carlos-Eduardo-Ribeiro/projeto-taia](https://github.com/Carlos-Eduardo-Ribeiro/projeto-taia)  
**repositório da extensão (`v2.1.0`):** [github.com/Carlos-Eduardo-Ribeiro/rastro-cognitivo](https://github.com/Carlos-Eduardo-Ribeiro/rastro-cognitivo) · **Marketplace:** `ufrpe-taia.rastro-cognitivo`  
**portal web (nuvem Railway):** [rastro-cognitivo-web-production.up.railway.app](https://rastro-cognitivo-web-production.up.railway.app)  
**máquina da estação:** Notebook Acer Aspire 5 (A514-54G, CPU, 8 GB RAM), rodando VS Code + extensão `Rastro Cognitivo v2.1.0` + motor local `rastro-engine`.

---

## 0 · diagnóstico de estabilidade e plano B (antes de ir para a sala)

### dependências reais da demo

| componente | depende de internet? | depende de chave paga? | depende de máquina externa? | como se comporta na sala |
|:--|:--:|:--:|:--:|:--|
| **Núcleo da extensão** (AST diff + alerta não-intrusivo + microfone RAM-only + `faster-whisper` + `Qwen2.5-Coder` local + Context Gate T4 + histórico local) | **Não** (após 1º download prévio) | **Não** (`R$ 0`) | **Não** (roda no Acer Aspire 5) | Roda **100% offline** na máquina da estação. |
| **Portal Web de Turmas** (Railway + Grafo de Conhecimento + Radar 4D + multi-salas) | **Sim** (Wi-Fi/4G) | **Não** | **Sim** (servidor Railway) | Se a internet da sala cair, a **fila offline (`OfflineSyncQueue`)** guarda os eventos localmente sem travar a demo; a banca vê o resultado, nota e histórico direto na sidebar do VS Code. |

### checklist pré-banca (15 minutos antes da aula)
1. Abrir o VS Code no Acer Aspire 5 com um projeto de teste limpo (`demo_banca/vendas.py`) e a extensão **Rastro Cognitivo `v2.1.0`** ativa e conectada a uma turma de demonstração (ex.: `IA for Good — Banca`).
2. Fazer **1 gravação de aquecimento** antes da banca chegar para deixar `faster-whisper` e `Qwen2.5-Coder` carregados na RAM (elimina cold start).
3. Deixar uma aba do navegador aberta no Portal Web (logado como **Professor** na turma da banca) e o arquivo local do **vídeo de reserva (`demo_reserva.mp4`)** aberto no player pronto para `Play`.
4. Confirmar microfone do headset/notebook selecionado como padrão do Windows e testar volume (sala cheia pode ter ruído — deixar também o campo de texto da sidebar pronto apenas como diagnóstico comparativo se o ambiente estiver barulhento demais).

### plano B — roteiro do vídeo de reserva (1 min 30 s, gravado sem cortes)
- **0:00–0:20:** Abrir `vendas.py` no VS Code, colar/salvar um bloco estrutural (ex.: `class Database` com Singleton ou script Pandas com `groupby`/`idxmax`). Mostrar o alerta **não-intrusivo** aparecendo sem travar o editor.
- **0:20–0:55:** Clicar em **Gravar Explicação por Voz**, explicar a lógica em voz alta por ~15 s, clicar em **Parar e Avaliar em Background** e continuar digitando no editor enquanto o status mostra Whisper → Qwen em segundo plano até o veredito **`Passar`**.
- **0:55–1:15:** Fazer uma 2ª mudança estrutural e responder uma bobagem/desculpa genérica (ou clicar em **Ignorar Alerta**) mostrando **`Barrar (0/100)`** / **`Evasao`** entrando no **Histórico Somente Leitura** da extensão.
- **1:15–1:30:** Alternar para o Portal Web no navegador, atualizar o dashboard do professor e mostrar a nota, o **Grafo Interativo de Conhecimento**, o **Radar 4D** e o registro de evasão (sem nenhum trecho de código-fonte ou áudio).

---

## 1 · o deck (6 slides · 4 minutos · lê-se sozinho)

> **Regra de ouro:** cada slide tem **1 frase-título que afirma a conclusão**, dados reais do repositório (zero número inventado) e espaço visual limpo para a banca entender mesmo sem você ao lado.  
> **Nota para o aluno:** ajuste as frases de fala abaixo para o seu jeito natural de falar e cronometre 2 vezes em voz alta sem ler o slide.

### Slide 1 · Problema e Contribuição — *"O código chega pronto, mas o raciocínio se perdeu"* · **45 s**
- **O que aparece no slide (autoexplicativo):**
  - **Quem sofre:** Estudantes aceitam código de IA sem compreender a lógica (*viés de automação*, Wermelinger SIGCSE 2023; Prather TOCHI 2023) e professores não têm evidência de autoria cognitiva.
  - **O que já existe e onde falha:**
    - *Codswallop* (VS Code): trava a IDE com quiz de **texto** na nuvem (Claude) → burlável copiando a pergunta no ChatGPT.
    - *Viva*: exame oral por voz na nuvem, mas só **após a entrega** (não previne durante a codificação).
    - *comprehension-gate* (GitHub Action): texto no PR → facilmente gerado por IA.
  - **Ideia óbvia que deixei de lado (e por quê):**
    1. **Travar a tela da IDE** → cria "polícia e ladrão" e faz o aluno desinstalar; substituí por **alerta não-intrusivo + métrica de evasão** para o professor.
    2. **API de nuvem paga** → embora custe pouco (~US$ 0,25/aluno/mês), exige internet e envia áudio e código-fonte para terceiros.
  - **Contribuição:** Auditoria **preventiva na IDE**, por **voz**, ancorada na **AST**, rodando **100% local (Edge AI)** com painel pedagógico em nuvem recebendo **apenas métricas**.
- **Minha fala (resumo para falar sem ler):**
  > "O problema que eu ataco é direto: o estudante entrega um código funcional gerado por IA, mas o professor não sabe se ele entendeu a arquitetura ou só deu Ctrl+V. Já existem ferramentas como o *Codswallop*, que trava o VS Code com quiz em texto na nuvem — mas o aluno burla em 5 segundos colando a pergunta no ChatGPT — e o *Viva*, que faz exame oral só depois da entrega. Eu deixei de lado duas ideias óbvias: travar a IDE, porque vira polícia e ladrão, e mandar tudo pra nuvem paga, por privacidade. O **Rastro Cognitivo** junta AST + voz + IA local dentro do VS Code, sem travar a tela: se o aluno ignora, a evasão aparece no painel do professor."

### Slide 2 · Método e Arquitetura (Edge AI + LGPD) — *"Áudio e código morrem na RAM; só métricas sobem"* · **45 s**
- **O que aparece no slide:**
  - Fluxo visual em 6 caixas (extraído de `va2/flx/arquitetura.md`):
    1. **Aluno salva/cola código** → `Regra` extrai Diff + **AST** (Python/JS/Java) e filtra mudança estrutural vital (`< 1 s`).
    2. **Alerta não-intrusivo** na IDE (sem travar editor) → aluno grava voz ou ignora (*evasão*).
    3. **Microfone nativo em RAM** → **`faster-whisper` local** transcreve e **zera o buffer de áudio imediatamente**.
    4. **Context Gate T4 + `Qwen2.5-Coder` local** (em *background thread*) cruza **AST + transcrição** numa rubrica 4D (*Alinhamento AST, Causalidade Técnica, Coerência, Fluidez*).
    5. **Extensão (`v2.1.0`)**: exibe veredito + histórico **somente leitura** + troca de múltiplas salas em 1 clique.
    6. **Privacy Guard (cliente + API Railway)**: bloqueia código, áudio e transcrição; só métricas sanitizadas entram no Portal Web (Grafo de Conhecimento + Radar 4D).
  - **Cuidado ético e reprodutibilidade:** TCLE (Res. CNS 510/2016) em `va2/exp/TCLE.md`, token isolado em `SecretStorage`, `X-Local-Token` no motor local, direito de exclusão (`DELETE /api/v1/student/me`), participação voluntária sem afetar nota; código aberto e testado (`37` testes Python + `11` Node.js + `3` API Cloud).
- **Minha fala:**
  > "Para funcionar em laboratório de universidade sem gastar com API nem vazar dados, a arquitetura separa regra e IA. Detectar se a mudança é estrutural pela AST é regra determinística, instantânea. Só quando há mudança vital é que entra a IA local, em segundo plano: o áudio é capturado direto na RAM, o Whisper transcreve e o buffer é zerado na hora; o Qwen cruza a fala com a AST em 4 dimensões. Por causa do TCLE e da LGPD, o código-fonte, o áudio e a transcrição crua nunca saem do notebook — uma trava no cliente e outra na borda da API bloqueiam esses campos. Para o portal do professor só sobem as métricas."

### Slide 3 · Resultados (E1 — Técnica e Ablações) — *"Sem AST, falsos positivos disparam; Regex falha em ruído fonético"* · **50 s**
- **O que aparece no slide (números reais do repositório, sem invenção):**
  - **Custo medido no notebook real (`va2/tec/tec.md` e `va2/sem2.md`, CPU Acer Aspire 5, 8 GB RAM):**
    - Whisper `small` (`int8`) + Qwen2.5-Coder 1.5B: **13,61 s** (`8,72 s` Whisper + `4,89 s` Qwen) a **13,92 s** (`7,08 s` + `6,84 s`) — abaixo do limiar de **30 s**, mas alto o bastante para exigir execução em *background*.
  - **Piloto E1 com Qwen real (`va2/exp/exp.md`, commit `e951529`, 4 casos):**
    - `T1` Normal: `6,81 s` ✅ | `T2` Whisper com ruído (`"estore"`): `2,87 s` ✅ | `T3` Bobagem: `2,45 s` ✅ (`Barrar`) | **`T4` Sem AST: `2,74 s` — aprovou indevidamente** → revelou a falha crítica e gerou o **Context Gate T4 (`MISSING_AST_CONTEXT`)**.
  - **Benchmark estruturado E1 (`results/e1_results.json`, 30 casos separados de 5 de calibração, avaliador determinístico local):**

| Configuração | Acurácia | Falso Negativo (meta ≤ 10%) | Falso Positivo | T4 (Sem AST) |
|:--|:--:|:--:|:--:|:--:|
| **Rastro Cognitivo Completo (AST + Rubrica)** | **100,0%** (30/30) | **0,0%** (0/15) | **0,0%** (0/15) | Barrado ✅ |
| **Ablação 1: Sem AST (sem Context Gate)** | 86,7% (26/30) | 0,0% (0/15) | **26,7%** (4/15) | Falha ❌ |
| **Ablação 2: Regras Regex / Palavras-chave** | 63,3% (19/30) | **33,3%** (5/15) ❌ | **40,0%** (6/15) | — |

- **Por que deu o que deu:**
  - **Sem AST:** o modelo julga apenas "fala bonita" e aprova justificativas corretas para outro código (`26,7%` FP).
  - **Regex:** quebra com erros fonéticos do Whisper (ex.: `"estore"` em vez de `"estoure"` → `33,3%` FN) e cai em termos decorados sem explicação causal (`40,0%` FP).
- **Minha fala:**
  > "Os resultados vieram de três degraus. Primeiro, medindo na CPU deste notebook: Whisper + Qwen levaram 13,6 segundos — abaixo do teto de 30 segundos, mas provou que rodar travando a tela mataria a UX, então foi para background. Segundo, no piloto E1 com o Qwen real, o teste T4 sem AST aprovou um aluno sem ver o código; isso me obrigou a criar o Context Gate que barra qualquer avaliação sem AST. Terceiro, no benchmark de 30 casos do repositório comparado a duas ablações: sem AST os falsos positivos sobem para 26,7%; trocando por regex de palavras-chave, a acurácia cai para 63,3% e os falsos negativos batem 33,3%, estourando nosso limiar de 10%."

### Slide 4 · O que o resultado NÃO mostra (Limites e Protocolo E2) — *"Protocolo E2 validado em simulação; humanos dependem do CEP"* · **40 s**
- **O que aparece no slide (transparência explícita — critério nível 3):**
  - **O que os resultados atuais NÃO permitem concluir:**
    1. **Efeito pedagógico em alunos reais (E2):** a tabela de E2 no repositório (`va2/exp/exp.md` e `results/e2_results.json`, 8 participantes em quadrado latino, `seed=42`: redução de erros `T1→T5` de `78,1%` vs `20,0%`) é **simulação pré-CEP** para validar a matemática do protocolo. **Não prova ganho de aprendizado em humanos** — a coleta real aguarda aprovação do CEP (CNS 510/2016).
    2. **30 áudios reais end-to-end no E1:** o benchmark de 30 casos em `e1_results.json` rodou o avaliador semântico determinístico sobre casos estruturados; ainda falta rodar os **30 áudios gravados por estudantes reais** atravessando Whisper + Qwen2.5-Coder ao vivo.
    3. **Comparação pareada com nuvem (OpenAI Whisper + `gpt-4o-mini`):** o custo mensal foi estimado (~US$ 0,25/aluno/mês), mas a rodada pareada de acurácia ainda não foi executada.
    4. **Modelos 1.5B em português:** no `tec.md`, o Qwen 1.5B acertou o mérito técnico mas inventou a palavra `"abrições"` e o Whisper `small` escreveu `"estore"` — hardware melhor (7B) reduz esses ruídos.
- **Minha fala:**
  > "Tão importante quanto o que funcionou é dizer claramente o que os números não provam. O experimento E2 com 8 alunos em quadrado latino que está no repositório é uma simulação pré-CEP: valida a fórmula de redução de erros de T1 para T5, mas não prova ganho em estudantes reais antes do comitê de ética. Além disso, o benchmark de 30 casos rodou em modo determinístico local — o próximo passo é rodar os 30 áudios reais no Whisper + Qwen e comparar par a par com a API da OpenAI."

### Slide 5 · Evolução do Projeto e Produto Atual (`v2.1.0`) — *"Do script de terminal à extensão publicada + portal com grafos"* · **30 s**
- **O que aparece no slide:**
  - **Linha do tempo real:**
    - `sem1` → ideia de travar a IDE.
    - `sem2` → protótipo no terminal (`transcrever_02.py`, `13,61 s`), virada para **alerta não-intrusivo + evasão**.
    - `v2.0.0 → v2.1.0` → extensão VS Code empacotada no Marketplace (`ufrpe-taia.rastro-cognitivo`) com motor standalone, **multi-salas em 1 clique**, **histórico somente leitura** e **Portal Web no Railway** (Grafo de Conhecimento, Radar 4D, evolução temporal e soft delete de turmas).
- **Minha fala:**
  > "Do sem2 para hoje, o protótipo de terminal virou um produto instalável no VS Code Marketplace sem o aluno precisar instalar Python. Hoje ele já conecta várias turmas sem redigitar código, mostra o histórico somente leitura das justificativas e evasões, e alimenta o portal web do professor com grafo de lacunas e radar 4D."

### Slide 6 · Tarefa da Banca (Mão na Massa — 3 minutos) — *"Agora é com vocês: testem com a entrada que escolherem"* · **30 s**
- **O que aparece no slide (instruções curtas na tela para o avaliador):**
  1. **Edite ou cole** qualquer função/classe no arquivo `.py` aberto no VS Code e pressione **`Ctrl+S`**.
  2. Veja a **AST detectar a mudança** e abrir o alerta não-intrusivo na barra lateral.
  3. **Escolha livremente como responder:**
     - **Teste A (compreensão real):** clique em *Gravar Explicação por Voz* e explique com suas palavras o que o código faz → veja o veredito **`Passar`**.
     - **Teste B (tentativa de burlar / bobagem):** grave ou envie uma frase vaga (ex.: *"não sei, só copiei"*) → veja o veredito **`Barrar (0/100)`**.
     - **Teste C (evasão):** clique em *Ignorar Alerta* → veja o registro de **`Evasao`** no histórico somente leitura e no Portal Web do professor.
- **Minha fala:**
  > "Agora passo o notebook para vocês. Podem alterar ou colar o código Python que quiserem no editor, salvar com Ctrl+S e testar tanto uma explicação técnica real quanto uma desculpa genérica — ou ignorar o alerta — para ver a AST, a transcrição local e a avaliação reagindo à entrada de vocês."

**tempo total da fala (cronometrar antes de 02/12):** `[preencha após ensaiar 2x em voz alta: ex. 3 min 45 s e 3 min 55 s]`

---

## 2 · roteiro da demonstração hands-on (meta: nota 5/5 em `demo`)

Para atingir o **nível 5** (*"o avaliador usou sozinho e viu a técnica central processar uma entrada que ele escolheu"*):

1. **Entregue o teclado/mouse e o microfone ao avaliador** — **não conduza por ele** (conduzir limita a nota a 3/5).
2. **Deixe um arquivo `.py` editável aberto** (ex.: `demo_banca/analise.py`) com um comentário no topo sugerindo ideias caso o avaliador queira inspiração, mas deixe **100% livre** para ele escrever ou colar o código que quiser (ex.: função recursiva, classe, loop com cálculo, DataFrame Pandas) e falar a explicação que quiser.
3. **O que o avaliador precisa enxergar acontecer com a entrada escolhida por ele:**
   - **Detecção AST ao salvar (`Ctrl+S`):** mudança cosmética (só comentário) **não dispara** alerta; mudança estrutural **dispara** o alerta não-intrusivo e mostra a categoria AST extraída e o resumo estrutural na barra lateral.
   - **Processamento da fala/justificativa pela técnica central:** ao clicar em *Gravar Explicação por Voz* → *Parar e Avaliar em Background*, o editor **continua livre** enquanto o motor local transcreve (`Whisper`) e julga cruzando **AST + fala** (`Qwen2.5-Coder` + rubrica 4D), devolvendo o veredito (`Passar` ou `Barrar`), nota (`0–100`) e feedback.
   - **Integridade do histórico e painel do professor:** o item concluído vai para o **Histórico da Sala (Somente Leitura)** (não podendo mais ser re-justificado) e, havendo internet, atualiza o **Portal Web** do professor (Grafo de Conhecimento + Radar 4D + tabela de alunos).

---

## 3 · preparação para os 3 minutos de perguntas (ensaio cético)

| pergunta provável da banca | resposta direta e baseada em evidência do projeto |
|:--|:--|
| **"E se o aluno gerar a explicação no ChatGPT no celular e só ler em voz alta no microfone?"** | Dois pontos: (1) a rubrica já mede **sinal de fluidez** além do conteúdo, sinalizando respostas artificiais/curtas demais; (2) mesmo lendo, verbalizar a lógica ligada à AST já gera muito mais atrito cognitivo que um Ctrl+V silencioso, e o objetivo não é ser "polícia infalível", mas dar visibilidade ao professor sobre quem compreende e quem evade. |
| **"Se o aluno ignorar todos os alertas, a ferramenta não serve para nada?"** | Serve justamente para o professor: cada alerta ignorado sobe como evento de **Evasão** no dashboard e eleva a taxa de evasão do aluno (com filtro de risco no portal). Quem cobra pedagogicamente o aluno é o professor, não o plugin travando a IDE. |
| **"Vocês têm 100% de acurácia no E1 — isso não parece bom demais?"** | Sim, e deixei isso explícito no Slide 4: os `30/30` de `e1_results.json` rodaram no avaliador semântico determinístico local sobre 30 casos estruturados (comparando exatamente o mesmo conjunto contra Sem AST `86,7%` e Regex `63,3%`). Ainda falta rodar os 30 áudios reais de estudantes diferentes atravessando Whisper + Qwen2.5-Coder ao vivo. |
| **"Por que não usar a API da OpenAI se custa só ~US$ 0,25 por aluno/mês?"** | O próprio `flx.md` mostra que o motivo não é preço, é **privacidade (LGPD)** e **funcionamento offline em laboratório**. Na nuvem, voz e código-fonte de estudantes saem da universidade para servidores de terceiros; no Edge AI, áudio e código morrem na RAM local. |
| **"E se o PC do laboratório da universidade for fraco ou não tiver Python?"** | A extensão `v2.1.0` baixa o binário standalone `rastro-engine` (verificado por SHA-256) sem exigir Python nem terminal, faz **Hardware Profiling** na inicialização e escolhe o modelo GGUF compatível com a RAM/CPU da máquina, rodando a inferência em background para não congelar o editor. |
| **"Por que excluir uma sala no site não apaga do banco?"** | Porque é um **soft delete conceitual** (`active = 0`, `archived_at`): a turma some da interface do professor e dos alunos e bloqueia novas matrículas/eventos, preservando a rastreabilidade histórica e de pesquisa sem perda irreversível de dados. Já o aluno mantém seu direito LGPD (Art. 18) de exclusão definitiva da própria conta via `DELETE /api/v1/student/me`. |

---

## 4 · checklist final de alinhamento com os critérios da banca (34 pontos)

- [ ] **Deck em PDF** exportado com os 6 slides acima e link colado no slot `demo` do painel antes da aula de 02/12.
- [ ] **Vídeo de reserva (1 a 2 min)** gravado sem cortes no Acer Aspire 5, salvo localmente + link colado no slot `demo` do painel antes de 02/12.
- [ ] **Fala cronometrada** 2 vezes em voz alta (~4 minutos, sem ler os slides).
- [ ] **Demo pré-aquecida** no notebook antes da banca chegar (VS Code + `demo_banca/analise.py` + motor local aquecido + Portal Web aberto).
- [ ] **Cobertura dos 5 critérios:**
  - `demo (5/5)`: avaliador edita/salva código escolhido por ele e testa voz/burla/evasão sozinho no notebook.
  - `problema e contribuição (3/3)`: dor clara + Codswallop/Viva/artigos + ideias deixadas de lado (travar IDE e nuvem paga) justificadas.
  - `método (3/3)`: pipeline reproduzível + origem dos dados + TCLE/LGPD (RAM-only, Privacy Guard, Art. 18).
  - `resultados (3/3)`: números reais do repositório comparados às ablações (Sem AST e Regex) + explicação do porquê + limites explícitos (E2 simulado pré-CEP, E1 determinístico vs 30 áudios reais).
  - `comunicação (3/3)`: slides que se leem sozinhos + fala objetiva de 4 min + respostas prontas para perguntas céticas.
