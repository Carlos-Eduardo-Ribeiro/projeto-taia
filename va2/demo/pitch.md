# pitch · Carlos Eduardo Ribeiro — Rastro Cognitivo (Edge AI Edition)

> **uso:** fala natural de **4 minutos (sem ler)** + conteúdo completo e autoexplicativo dos **6 slides (para gerar o deck em PDF)** do [seminário · demonstração](./demo.md) (`02/12`, 34 pontos).  
> **regra de ouro:** 100% dos números abaixo saíram diretamente dos scripts e resultados do repositório (`va2/sem2/medir_custo_e_falha_sem2.py`, `va2/sem3/rodar_teste_sem3.py`, `va2/flx/flx.md`, `va2/artigo/artigo.md`, `projeto_rastro_cognitivo/results/e1_results.json` e `e2_results.json`).

---

## 1 · Roteiro da Fala (4 minutos — falar sem ler)

### Bloco 1 · Problema e Contribuição *(0:00 – 1:00 · 60 s)*
> "Hoje, segundo o levantamento do Stack Overflow de 2024, 76% dos desenvolvedores já usam ou planejam usar IA no dia a dia. Na faculdade, o efeito colateral já está documentado na literatura: o estudante aceita o código pronto, ele compila, mas o raciocínio arquitetural se perdeu — e o professor não tem evidência se o aluno entendeu o que entregou.
>
> Já existem ferramentas tentando atacar isso. O **Codswallop** trava o VS Code com um quiz em texto no Claude — mas o aluno burla em 5 segundos colando a pergunta no ChatGPT. O **Viva** faz prova oral por voz na nuvem, mas só depois da entrega. E o **comprehension-gate** atua por texto no pull request.
>
> Eu abandonei **duas ideias óbvias de propósito**: primeiro, desisti de **travar a tela da IDE**, porque vira polícia e ladrão e 8 a 29 segundos de inferência travando o editor matariam o fluxo; segundo, desisti de **API paga na nuvem** — não pelo preço, que daria uns 25 centavos de dólar por aluno ao mês, mas por privacidade e uso offline em laboratório.
>
> A minha contribuição com o **Rastro Cognitivo (`v2.1.0`)** é juntar **AST determinística + alerta não-intrusivo + justificativa por voz + IA 100% local** no VS Code: se o aluno ignora o alerta, o editor não trava, mas a evasão aparece no painel do professor."

---

### Bloco 2 · Método, Reprodutibilidade e Ética *(1:00 – 2:00 · 60 s)*
> "A arquitetura separa o que é **regra** do que é **IA**. Quando o aluno salva ou cola um bloco no VS Code, uma regra determinística lê a AST em menos de 1 milissegundo. Comentário não dispara nada; só mudança estrutural vital emite o alerta não-intrusivo na barra lateral.
>
> Se o aluno aceita justificar, o microfone grava direto na **memória RAM**, o **faster-whisper `small` quantizado em `int8`** transcreve localmente e zera o buffer de áudio imediatamente. Depois, o **Context Gate** barra qualquer avaliação sem AST e o **Qwen2.5-Coder 1.5B** local cruza fala e AST em **background** numa rubrica de 4 dimensões.
>
> No cuidado com as pessoas: tudo segue a **Resolução CNS 510/2016** e **LGPD by Design**, com TCLE explícito. Duas camadas de **Privacy Guard** impedem o envio de código, áudio ou transcrição crua — só métricas sanitizadas e evasão sobem para o portal web. Os testes técnicos E1 não gravam terceiros, o estudo E2 com turma real aguarda o Comitê de Ética, e todo o código, scripts e 51 testes automatizados estão abertos no repositório para reprodução."

---

### Bloco 3 · Resultados, Erros Reais e O Que NÃO Provam *(2:00 – 3:20 · 80 s)*
> "Os resultados vieram em três degraus reais no meu notebook — um Acer Aspire 5 de 7,78 gigas de RAM, CPU, sem GPU:
>
> Primeiro, **custo real medido**: AST levou **0,85 milissegundo**; o pipeline Whisper + Qwen levou **29,76 segundos** na primeira execução a frio e caiu para **8,48 segundos** aquecido, com pico combinado de **2,32 gigas de RAM** — mais de 1 giga abaixo dos 3,5 gigas que eu tinha estimado no `flx.md`, porque o `faster-whisper int8` gastou menos da metade da tabela oficial em PyTorch. E o custo de nuvem segue **zero**.
>
> Segundo, **comparação com linhas de base no E1**: no benchmark determinístico de **30 casos**, o pipeline completo fez **100%** contra **86,7%** sem AST — onde os falsos positivos saltam para **26,7%** — e **63,3%** com regras Regex, onde os falsos negativos estouram para **33,3%** e os falsos positivos para **40%**.
>
> Terceiro, **testando o `Qwen 1.5B` real** — e aqui eu trago exatamente onde ele falha: no teste pequeno de **6 casos**, o Regex caiu com **33,3%**, e o Qwen ficou em **83,3% (`inconclusivo`)** porque cometeu um **falso positivo real no caso `S05`**, aprovando com 98 uma explicação bonita de Singleton para uma função de validação. Além disso, aplicando ruído de laboratório a **-7 dB** sobre o meu áudio real de 13,7 segundos, o Whisper corrompeu a frase e o Qwen 1.5B deu **0/100** alucinando um erro na AST.
>
> Por isso deixo bem claro **o que os resultados NÃO provam**: o experimento E2 do repositório (`78,1%` vs `20,0%` em 8 perfis) é **simulação pré-CEP** — ainda não prova ganho em alunos reais; e para o E1 fechar o intervalo de confiança de 95% de Wilson com `FN ≤ 10%` e `FP ≤ 15%`, precisamos rodar o protocolo ampliado de **70 casos** com revisão independente de gabarito e adicionar trava de abstenção por qualidade acústica."

---

### Bloco 4 · Convite para a Demo Mão na Massa *(3:20 – 4:00 · 40 s)*
> "A extensão **`v2.1.0`** já está empacotada no VS Code Marketplace sem o aluno precisar instalar Python, com multi-salas em um clique, histórico somente leitura e portal web com grafo de lacunas e radar 4D.
>
> Agora o notebook é de vocês por 3 minutos: o arquivo `demo_banca.py` já está aberto no VS Code. Podem escrever ou colar o código Python que quiserem, apertar `Ctrl+S` e testar à vontade — explicando de verdade no microfone, tentando burlar com uma desculpa genérica, ou clicando em ignorar alerta — para ver a AST e o motor local processando a entrada que vocês escolherem."

---

## 2 · Contexto Pronto dos 6 Slides (para gerar o Deck PDF autoexplicativo)

> **Instrução de design (para Gamma / Canva / Google Slides / Gemini Slides):** Exatamente **6 slides**, fundo técnico limpo de alto contraste (`#0D1117` escuro ou branco minimalista), **1 frase-título que afirma a conclusão**, fontes grandes (`≥ 20 pt`), **ZERO parágrafos longos** — o deck precisa **se ler sozinho** sem o apresentador ao lado. **Não inventar nenhum número fora desta lista.**

---

### SLIDE 1 · Problema, Competidores e Contribuição
- **Título:** `O código compila, mas o raciocínio se perdeu — auditoria local por AST e voz na IDE`
- **Quem sofre:** `76%` dos devs usam (`62%`) ou planejam usar IA (*Stack Overflow 2024*); novatos aceitam código sem refletir (*Wermelinger, SIGCSE 2023; Prather et al., TOCHI 2023*) e professores ficam sem prova de autoria cognitiva.
- **Onde os competidores falham:**
  - *Codswallop* (VS Code): trava a IDE com quiz de **texto** no Claude → burlável copiando para o ChatGPT.
  - *Viva*: exame oral por voz na nuvem, mas só **pós-entrega**.
  - *comprehension-gate*: texto no pull request, fora do momento de codificação.
- **2 ideias óbvias abandonadas (e por quê):**
  - ❌ **Travar a tela da IDE** → clima de "polícia e ladrão" + `8–29 s` travariam o fluxo → trocado por **alerta não-intrusivo em background + taxa de evasão**.
  - ❌ **API paga na nuvem** (`~US$ 0,25/aluno/mês`) → envia áudio e código para fora → trocado por **Edge AI 100% local (LGPD + offline)**.
- **Contribuição:** Extensão VS Code `v2.1.0` (`ufrpe-taia.rastro-cognitivo`) combinando **AST + Voz RAM-only + Qwen 1.5B local + Portal pedagógico sanitizado**.

---

### SLIDE 2 · Método, Arquitetura, Dados e Ética (LGPD by Design)
- **Título:** `Regra na AST (< 1 ms), IA local na voz: áudio e código morrem na RAM`
- **Visual principal:** Inserir figura `va2/artigo/arquitetura_rastro.png` (9 passos: fronteira PC do Aluno RAM-only vs. Portal Web Railway).
- **Resumo do fluxo em 4 marcadores curtos:**
  1. `Ctrl+S` / Paste → **Regra AST** filtra mudança estrutural (`0,85 ms`; comentário não dispara).
  2. **Alerta não-intrusivo** → aluno grava voz (em background) ou ignora (**evasão**).
  3. **`faster-whisper small (int8)`** transcreve na RAM e **zera o buffer**; **`Context Gate T4` + `Qwen2.5-Coder 1.5B`** avaliam rubrica 4D.
  4. **Privacy Guard (2 camadas)** → só métricas sanitizadas sobem ao Portal Web (Grafo de Lacunas + Radar 4D).
- **Reprodutibilidade e Ética:** Repositórios abertos (`projeto-taia` + `rastro-cognitivo` `v2.1.0`, `51` testes automatizados) · Calibração (`C01–C05`) separada dos testes · TCLE (Res. CNS 510/2016) + LGPD Art. 18 · E1 sem terceiros; E2 aguarda CEP.

---

### SLIDE 3 · Resultados — Custo Real Medido e Comparação E1
- **Título:** `Roda a 8,48 s aquecido em 2,32 GB RAM (R$ 0) e supera Regex e Sem AST — mas Qwen 1.5B ainda expõe falhas reais`
- **Bloco A — Custo real no Acer Aspire 5 (`7,78 GB` RAM, CPU 4c/8t, sem GPU · áudio `13,7 s`):**
  - `AST: 0,85 ms` · `1ª exec (frio): 29,76 s` (`4,93 s` Whisper + `24,83 s` Qwen) · **`2ª exec (aquecido): 8,48 s`** (`3,23 s` + `5,25 s`)
  - **`Pico RAM combinado: 2,32 GB`** (`0,85 GB` Whisper `int8` + `1,47 GB` Qwen) vs. `~3,5 GB` estimado no `flx.md` · **`R$ 0`**
- **Bloco B — Comparação E1 (linhas de base e ablações reais do repositório):**

| Execução / Condição | `N` | Acurácia | FN (meta `≤ 10%`) | FP (meta `≤ 15%`) | Status |
|:--|:--:|:--:|:--:|:--:|:--|
| **Qwen 1.5B Real (`rodar_teste_sem3.py`)** | 6 | **83,3%** | 0,0% `[0–56%]` | **33,3%** `[6–79%]` | **Inconclusivo** (FP real em `S05`) |
| **Piso Regex (`rodar_teste_sem3.py`)** | 6 | 33,3% | **66,7%** ❌ | **66,7%** ❌ | **Caiu** |
| **Fallback determ. completo (sem LLM, `e1_results.json`)** | 30 | 100,0% | 0,0% | 0,0% | Referência determinística (sem LLM) |
| **Fallback determ. Sem AST (sem LLM)** | 30 | 86,7% | 0,0% | **26,7%** ❌ | Aprova fala bonita desconectada |
| **Fallback determ. Piso Regex (sem LLM)** | 30 | 63,3% | **33,3%** ❌ | **40,0%** ❌ | Quebra em ruído fonético (`"estore"`) |

- **Por que deu o que deu:** Sem AST cai em "fala bonita" (`26,7%` FP); Regex quebra com erros fonéticos; e o `Qwen 1.5B` real ainda falhou em desalinhamento sutil (`S05`, `98/100`) e em cascata sob ruído forte (`-7 dB` → `"para o vitar"` → `0/100` alucinando sobre `Database.__new__`).

---

### SLIDE 4 · O Que os Resultados NÃO Provam (Limites e Próximos Passos)
- **Título:** `Transparência metodológica: o que os números ainda não permitem concluir`
- **4 limites explícitos (card limpo):**
  1. **Aprendizado em turma real (E2):** a curva no repositório (`e2_results.json`, `N = 8` sintéticos, `seed=42`, redução `78,1%` vs `20,0%`, evasão `15%`, `+12,08 s`) é **simulação pré-CEP** — **não prova ganho em humanos** antes do Comitê de Ética.
  2. **Fechamento estatístico do E1 (`N = 70`):** o teste no `Qwen 1.5B` real (`N = 6`) ficou **inconclusivo**; o protocolo ampliado (`2132c6d`, `35 Passar` com `15` áudios reais no Whisper + `35 Barrar`, rival justo com código bruto e revisão humana de gabarito) fecha o IC 95% de Wilson.
  3. **Robustez acústica (`-7 dB`) e modelo `1.5B`:** sob ruído forte de laboratório, precisamos adicionar **trava de abstenção / pedido de regravação** por baixa confiança em vez de cravar `0/100` (e perfil `7B` quando houver GPU/RAM).
  4. **Hardware único:** custo medido em 1 notebook (`7,78 GB` RAM, 2 passadas), sem intervalo de confiança de latência entre máquinas diferentes.

---

### SLIDE 5 · Produto Atual (`v2.1.0` + Portal Web)
- **Título:** `Do protótipo no terminal à extensão publicada no VS Code Marketplace + Portal com Grafos`
- **Print 1 (Sidebar VS Code `v2.1.0`):** Multi-salas em 1 clique + Alerta atual não-intrusivo + Histórico **Somente Leitura** (Passar / Barrar / Evasão) + instalação zero-Python (`rastro-engine` verificado por SHA-256).
- **Print 2 (Portal Web no Railway):** **Grafo Interativo de Conhecimento** (*Alunos ↔ Categorias AST ↔ Lacunas*), **Radar 4D**, evolução temporal e arquivamento (soft delete) preservando rastreabilidade.

---

### SLIDE 6 · Mão na Massa — Sua Vez, Banca! (3 minutos)
- **Título:** `Teste agora sozinho em demo_banca.py com a entrada que você escolher`
- **3 passos grandes na tela:**
  1. **Escreva ou cole** qualquer função/classe Python em `demo_banca.py` e aperte **`Ctrl+S`**.
  2. Veja a **AST** detectar a mudança em `< 1 ms` **sem travar o editor** (teste um comentário para ver que não dispara).
  3. **Escolha livremente como responder:**
     - 🎙️ **Explicar de verdade no microfone** → `Passar` + nota + rubrica 4D.
     - 🚫 **Tentar burlar (desculpa vaga / falar de outro código)** → `Barrar`.
     - ⚠️ **Clicar em Ignorar Alerta** → `Evasao` no Histórico Somente Leitura e no Portal do Professor.

---

## 3 · Cartão de Bolso (Números Reais para Falar Sem Ler)

| dado real | valor exato | fonte no repositório |
|:--|:--|:--|
| Adoção de IA por devs (problema) | **76%** (`62%` usando) | Stack Overflow Developer Survey 2024 |
| Custo real (Acer Aspire 5, CPU 7,78 GB) | **`0,85 ms` AST · `29,76 s` frio / `8,48 s` aquecido · `2,32 GB` RAM · `R$ 0`** | `va2/sem2/medir_custo_e_falha_sem2.py` |
| Estimativa anterior (`flx.md`) | `5–20 s` · `~3,5 GB` RAM · `~US$ 0,25/mês` (nuvem) | `va2/flx/flx.md` |
| Benchmark determinístico E1 (`N = 30`) | Completo **`100%`** · Sem AST **`86,7%`** (`26,7%` FP) · Regex **`63,3%`** (`33,3%` FN, `40%` FP) | `results/e1_results.json` |
| Teste real Qwen 1.5B (`N = 6`) | A/B **`83,3%`** (`INCONCLUSIVO`, FP `S05`) · Regex **`33,3%`** (`CAIU`) | `va2/sem3/rodar_teste_sem3.py` |
| Falha real em ruído (`-7 dB`) | Whisper `"para o vitar"` → Qwen **`Barrar (0/100)`** alucinando sobre `Database.__new__` | `va2/sem2/medir_custo_e_falha_sem2.py` |
| Simulação pré-CEP E2 (`N = 8` sint.) | Redução **`78,1%` vs `20,0%`** (`+58,1 pp`), evasão **`15%`**, **`+12,08 s`** *(sem humanos)* | `results/e2_results.json` |

**Tempos cronometrados nos 2 ensaios da fala (em voz alta):**
- Ensaio 1: `5 min 22 s`
- Ensaio 2: `6 min 24 s`
*(Nota de banca: como a visita dura ~10 min, enxugar ~1 min na fala ao vivo garante 3 min completos para a banca testar o `demo_banca.py` sozinha e 3 min para perguntas.)*
