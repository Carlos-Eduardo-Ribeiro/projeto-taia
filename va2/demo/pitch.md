# pitch · Carlos Eduardo Ribeiro — Rastro Cognitivo (Edge AI Edition)

> **uso:** fala de **4 minutos (sem ler)** + conteúdo enxuto dos **6 slides (PDF autoexplicativo)** para o [seminário · demonstração](./demo.md) (02/12).  
> **alinhamento com a banca (`pitch` · 4 blocos · meta 3/3 em cada bloco):** Problema e Contribuição · Método · Resultados · Comunicação.  
> **regra:** todos os números abaixo vêm diretamente do repositório (`va2/tec/tec.md`, `va2/flx/flx.md`, `va2/exp/exp.md` e `projeto_rastro_cognitivo/results/e1_results.json` / `e2_results.json`).

---

## 1 · Roteiro da Fala (4 minutos — fale com suas palavras, sem ler)

### Bloco 1 · Problema e Contribuição *(0:00 – 1:00 · 60 s)*
> "Hoje, em qualquer disciplina de programação, o estudante entrega um código que compila e passa nos testes — mas o professor não faz ideia se ele entendeu a arquitetura ou se só deu Ctrl+V de uma IA. A literatura já documenta isso como viés de automação: o aluno aceita a sugestão sem refletir.
>
> Já existem soluções tentando atacar essa dor. O competidor mais próximo é o **Codswallop**, uma extensão de VS Code que trava a tela com um quiz em texto gerado na nuvem pelo Claude — mas o aluno burla isso em cinco segundos colando a pergunta no ChatGPT. Existe também o **Viva**, que faz prova oral por voz na nuvem, mas só depois que o projeto acabou, quando a falha de aprendizado já aconteceu.
>
> No meu projeto, eu deixei de lado **duas ideias óbvias de propósito**: primeiro, eu desisti de **travar a tela da IDE**, porque isso cria um clima de polícia e ladrão e só faz o aluno desinstalar a ferramenta; segundo, eu desisti de **mandar tudo para uma API paga na nuvem** — não pelo preço, que daria uns 25 centavos de dólar por aluno ao mês, mas por privacidade e para funcionar offline em laboratório.
>
> A minha contribuição com o **Rastro Cognitivo** é juntar três peças que nenhuma ferramenta reúne juntas: auditoria **preventiva dentro do VS Code**, por **voz**, ancorada na **AST do código**, rodando **100% local** e sem travar o editor — se o aluno ignora o alerta, o código salva normal, mas a evasão aparece no painel do professor."

---

### Bloco 2 · Método, Reprodutibilidade e Ética *(1:00 – 2:00 · 60 s)*
> "Como isso funciona na prática? Eu separei o que é **regra** do que é **IA**. Quando o aluno salva ou cola um bloco de código, uma regra determinística lê o diff e extrai a **Árvore de Sintaxe Abstrata (AST)** em menos de um segundo. Comentário ou espaço não dispara nada. Só quando há mudança estrutural relevante — uma nova classe, recursão, padrão arquitetural, pipeline de dados — a extensão emite um alerta não-intrusivo.
>
> Aí entra a IA local em segundo plano: o microfone grava direto na **memória RAM**, o **faster-whisper** transcreve localmente e zera o áudio da memória imediatamente. Depois, o **Context Gate** verifica se a AST está presente e o **Qwen2.5-Coder** local cruza a fala com a estrutura real do código numa rubrica de 4 dimensões: alinhamento com a AST, causalidade técnica, coerência e fluidez.
>
> Sobre dados e cuidado com as pessoas: tudo segue a **Resolução CNS 510/2016** e **LGPD by Design**, com TCLE explícito antes da conexão. Uma camada de **Privacy Guard** na extensão e outra na borda da API bloqueiam qualquer envio de código-fonte, áudio ou transcrição crua — para o portal web só sobem métricas sanitizadas, e o aluno pode excluir a conta definitivamente a qualquer momento. Todo o código, os scripts de experimento e as suítes de teste — 37 testes em Python, 11 na extensão e 3 na API — estão abertos no repositório para qualquer pessoa reproduzir."

---

### Bloco 3 · Resultados, Ablações e O Que Eles NÃO Provam *(2:00 – 3:15 · 75 s)*
> "Os resultados vieram em três etapas, sempre comparando com linhas de base:
>
> Primeiro, no custo real neste notebook — CPU e 8 gigas de RAM — o pipeline Whisper + Qwen levou **13,6 segundos** em média, bem abaixo do nosso teto de 30 segundos, mas lento o suficiente para travar a experiência se fosse síncrono. Foi esse número que me fez mover toda a inferência para uma thread em **background**.
>
> Segundo, no piloto E1 com o Qwen real rodando 4 casos, ele acertou o caso normal, tolerou erro fonético do Whisper — que trocou *'estoure'* por *'estore'* — e barrou a fala sem sentido. Mas no teste **T4**, quando tirei a AST do prompt, o modelo aprovou a resposta mesmo sem ver o código. Esse falso positivo provou que a AST não é enfeite e me levou a implementar o **Context Gate**, que bloqueia qualquer avaliação sem contexto estrutural.
>
> Terceiro, no benchmark estruturado de **30 casos** do repositório — separados de 5 casos de calibração — o pipeline completo atingiu **100% de acurácia** (0% de falso negativo e 0% de falso positivo). Quando fazemos a ablação **sem AST**, os falsos positivos saltam para **26,7%**, porque o modelo cai em 'fala bonita' desconectada do código. E quando trocamos a IA por **regras Regex de palavras-chave**, a acurácia despenca para **63,3%**, com **33,3% de falsos negativos** — estourando o nosso limite de 10% por causa de ruído fonético — e **40% de falsos positivos** com termos decorados.
>
> Agora, **o que esses resultados NÃO permitem concluir** — e eu faço questão de deixar claro: primeiro, a tabela do experimento E2 no repositório, com 8 participantes em quadrado latino, é uma **simulação pré-CEP** para validar a fórmula de redução de erros de T1 para T5; ela ainda **não prova ganho de aprendizado em alunos reais**, o que depende da aprovação do comitê de ética. Segundo, o benchmark de 30 casos rodou no avaliador semântico determinístico local — falta ainda rodar 30 áudios gravados por estudantes reais passando ao vivo por Whisper + Qwen e comparar par a par com a API da OpenAI."

---

### Bloco 4 · Produto Atual e Convite para a Demo *(3:15 – 4:00 · 45 s)*
> "Do seminário 2 para hoje, o protótipo de terminal virou um produto completo na versão **2.1.0**, publicado no VS Code Marketplace sem o aluno precisar instalar Python. Hoje a extensão já permite conectar **várias turmas ao mesmo tempo** e trocar de sala em um clique sem redigitar código, mostra o **histórico somente leitura** das justificativas e evasões — garantindo que só o alerta atual pode ser justificado — e alimenta o **Portal Web do professor** com **Grafo Interativo de Conhecimento**, **Radar 4D**, evolução temporal e arquivamento conceitual de turmas.
>
> Agora passo o notebook para vocês: podem editar ou colar qualquer código Python no VS Code, salvar com `Ctrl+S` e testar à vontade — explicando de verdade, tentando burlar com uma desculpa vazia ou ignorando o alerta — para ver a técnica reagir à entrada de vocês."

---

## 2 · Cola dos 6 Slides (para montar o PDF autoexplicativo)

> **Dica de design:** fundo limpo, 1 frase-título que resume o slide, fontes grandes (≥ 20 pt), nada de parágrafos longos — cada slide deve ser entendido em 15 segundos mesmo sem você ao lado.

### Slide 1 · Capa + Problema e Contribuição
- **Título:** *Rastro Cognitivo: o código chega pronto, mas o raciocínio se perdeu*
- **Quem sofre:** Alunos aceitam código de IA sem refletir (*Wermelinger, SIGCSE 2023; Prather, TOCHI 2023*) · Professores ficam sem evidência de autoria cognitiva.
- **Onde os competidores falham:**
  - *Codswallop*: trava a IDE com quiz em **texto** na nuvem → burlável via ChatGPT em 5 s.
  - *Viva*: voz na nuvem, mas só **pós-entrega** (não previne na codificação).
- **O que deixei de lado (e por quê):**
  - ❌ Travar a IDE → cria "polícia e ladrão" → trocado por **alerta não-intrusivo + métrica de evasão**.
  - ❌ API de nuvem paga (~US$ 0,25/aluno/mês) → envia voz e código a terceiros → trocado por **Edge AI local**.
- **Contribuição:** Auditoria preventiva na IDE + AST + Voz + Edge AI 100% local + Portal pedagógico LGPD.

### Slide 2 · Método, Arquitetura e Ética (LGPD by Design)
- **Título:** *Regra na AST, IA local na voz: áudio e código morrem na RAM*
- **Pipeline visual (6 etapas):**
  1. `Ctrl+S` / Paste → **Regra AST** filtra mudança estrutural vital (`< 1 s`).
  2. **Alerta não-intrusivo** na IDE (sem travar editor) → gravar voz ou ignorar (*evasão*).
  3. **Microfone RAM-only** → `faster-whisper` transcreve e **zera o buffer**.
  4. **Context Gate T4 + `Qwen2.5-Coder` local (background)** → rubrica 4D (*AST, Causalidade, Coerência, Fluidez*).
  5. **Extensão `v2.1.0`** → veredito + histórico **somente leitura** + **multi-salas** em 1 clique.
  6. **Privacy Guard (2 camadas)** → só métricas sanitizadas sobem ao Portal Web (Railway).
- **Ética e reprodutibilidade:** TCLE (Res. CNS 510/2016) · Exclusão LGPD Art. 18 (`DELETE /api/v1/student/me`) · `SecretStorage` + `X-Local-Token` · 51 testes automatizados (`37` Python + `11` JS + `3` API).

### Slide 3 · Resultados — Custo Real e Experimento E1 (com Ablações)
- **Título:** *Sem AST os falsos positivos chegam a 26,7%; Regex estoura falsos negativos (33,3%)*
- **Latência medida na CPU (Acer Aspire 5, 8 GB RAM):** `13,61 s` (`8,72 s` Whisper + `4,89 s` Qwen) → `< 30 s` e motivou execução em *background*.
- **Piloto E1 com Qwen real (4 casos):** `T1–T3` corretos (`2,45–6,81 s`), mas **`T4` sem AST passou indevidamente** → criação do **Context Gate (`MISSING_AST_CONTEXT`)**.
- **Benchmark estruturado E1 (30 casos teste / 5 calibração · `e1_results.json`):**

| Configuração | Acurácia | Falso Negativo (meta ≤ 10%) | Falso Positivo |
|:--|:--:|:--:|:--:|
| **Rastro Cognitivo (AST + Rubrica)** | **100,0%** (30/30) | **0,0%** | **0,0%** |
| Ablação 1: Sem AST (sem Context Gate) | 86,7% (26/30) | 0,0% | **26,7%** (4/15) |
| Ablação 2: Regras Regex / Palavras-chave | 63,3% (19/30) | **33,3%** ❌ | **40,0%** |

- **Por quê:** Sem AST aprova "fala bonita" desconectada do código; Regex quebra com ruído fonético (`"estore"`) e cai em termos decorados.

### Slide 4 · O Que os Resultados NÃO Provam (Limites e Próximos Passos)
- **Título:** *Transparência metodológica: o que falta validar com humanos*
- **1. Efeito pedagógico em alunos reais (E2):** a tabela no repositório (`e2_results.json`, 8 participantes em quadrado latino, redução `78,1%` vs `20,0%`) é **simulação pré-CEP** para validar o protocolo — **não prova aprendizado em humanos** antes do CEP.
- **2. 30 áudios reais no E1:** o benchmark de 30 casos rodou no avaliador semântico determinístico local; falta coletar e rodar os **30 áudios reais** no pipeline completo Whisper + Qwen.
- **3. Comparação pareada com nuvem:** custo OpenAI estimado (~US$ 0,25/mês), mas acurácia pareada ainda não medida nos 30 áudios reais.
- **4. Limite do modelo 1.5B em português:** ruídos pontuais observados no `tec.md` (`"estore"`, `"abrições"`) justificam perfil adaptativo para 7B em máquinas com mais RAM/GPU.

### Slide 5 · Do Protótipo ao Produto (`v2.1.0` + Portal Web)
- **Título:** *Extensão instalável em 1 clique + Portal Web com Grafo de Conhecimento*
- **Print 1 (Sidebar VS Code `v2.1.0`):** Multi-salas conectadas sem redigitar código + Alerta atual justificável + Histórico **Somente Leitura** (Aprovadas, Barradas, Evasões).
- **Print 2 (Portal Web no Railway):** **Grafo Interativo de Conhecimento** (*Alunos ↔ Categorias AST ↔ Lacunas*), **Radar 4D**, Evolução Temporal, tema Claro/Escuro e **Soft Delete** de sala (preservando dados no banco).
- **Instalação zero-Python:** `ufrpe-taia.rastro-cognitivo` no VS Code Marketplace + download automático do `rastro-engine` com verificação SHA-256.

### Slide 6 · Mão na Massa — Sua Vez, Banca! (3 minutos)
- **Título:** *Teste agora com o código e a resposta que você escolher*
- **Passo 1:** Edite ou cole qualquer função/classe em `analise.py` no VS Code e aperte **`Ctrl+S`**.
- **Passo 2:** Veja a **AST** detectar a mudança estrutural sem travar o editor.
- **Passo 3:** Escolha o cenário que quiser testar:
  - 🎙️ **Explicação real** → `Passar` + nota + rubrica 4D.
  - 🚫 **Desculpa genérica / bobagem** → `Barrar (0/100)`.
  - ⚠️ **Ignorar Alerta** → `Evasao` no Histórico Somente Leitura e no Portal do Professor.

---

## 3 · Cartão de Bolso (os 6 números reais para memorizar antes da banca)

| dado real | valor exato | fonte no repositório |
|:--|:--|:--|
| Latência real (Whisper + Qwen, CPU 8 GB) | **13,61 s** (`8,72 s` + `4,89 s`) | `va2/sem2.md` / `va2/tec/tec.md` |
| Custo da alternativa nuvem (descartada por privacidade) | **~US$ 0,25 / aluno / mês** (80 áudios) | `va2/flx/flx.md` |
| Benchmark E1 Completo (30 casos, determinístico) | **100%** (`0%` FN, `0%` FP) | `results/e1_results.json` |
| Ablação 1 (Sem AST / sem Context Gate) | **86,7%** (**26,7%** FP) | `results/e1_results.json` |
| Ablação 2 (Regras Regex / Palavras-chave) | **63,3%** (**33,3%** FN ❌ · **40%** FP) | `results/e1_results.json` |
| Cobertura de testes automatizados | **51 testes** (`37` Py + `11` JS + `3` Cloud) | `projeto_rastro_cognitivo/` |

---

**Tempos cronometrados nos ensaios (preencha após treinar em voz alta sem ler):**
- Ensaio 1: `[__ min __ s]`
- Ensaio 2: `[__ min __ s]`
