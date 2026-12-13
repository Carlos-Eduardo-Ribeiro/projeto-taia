# sem3 · Carlos Eduardo Ribeiro

> roteiro do [seminário · iteração 3, como vai ser o teste](../4-seminario-teste.md). de 4 a 6 slides,
> de 5 a 7 minutos. em cada slide: o que aparece, o que você fala e quanto tempo leva.

**link dos slides:** [Google Slides — sem3](https://docs.google.com/presentation/d/1qoxpQ8nkhERuPPzxDGqi1z8IE_0ePPPU/edit?usp=sharing&ouid=117418456535055617749&rtpof=true&sd=true)

**o commit da regra:** commit [2132c6d](https://github.com/Carlos-Eduardo-Ribeiro/projeto-taia/commit/2132c6d) na branch `develop` de [projeto-taia](https://github.com/Carlos-Eduardo-Ribeiro/projeto-taia) registrando este `va2/sem3/sem3.md` e `va2/sem3/rodar_teste_sem3.py` (emendando o tamanho amostral do `exp.md` de `N = 30` para `N = 70` para viabilizar o IC 95% de Wilson e explicitando `FP ≤ 15%` e `P95 ≤ 30 s`, sem alterar o limiar de `FN ≤ 10%` pré-registrado no commit [3403538](https://github.com/Carlos-Eduardo-Ribeiro/projeto-taia/commit/3403538c009813d65dbdd5d48d7b2cafd8888998)).

**a máquina e a versão:** Notebook Acer Aspire 5 (A514-54G, Windows 11, CPU 4 núcleos físicos / 8 lógicos, 7,78 GB RAM, sem GPU CUDA); eu rodo o script `va2/sem3/rodar_teste_sem3.py` contra o motor local `Rastro Cognitivo v2.1.0` (`faster-whisper small int8` + `Ollama qwen2.5-coder:1.5b`, `temperature=0.0`).

**a ética:** teste técnico E1 **sem coleta de estudantes externos** (casos estruturados e áudios gravados pelo autor passando pelo `faster-whisper small` com ruído controlado na faixa de voz, sem gravação nem identificação de terceiros). O experimento pedagógico E2 com turma real fica reservado para após aprovação formal no Comitê de Ética (Res. CNS 510/2016, TCLE já pronto em [va2/exp/TCLE.md](../exp/TCLE.md)).

## as quatro frases, sem IA

1. **o competidor:** Como `Codswallop` e `Viva` não publicam taxas abertas nem rodam localmente offline, o confronto decisivo nos mesmos casos é contra o **mesmo `Qwen2.5-Coder 1.5B` lendo o código-fonte bruto** (sem extração de AST nem Context Gate — `86,7%` de acurácia e `26,7%` de FP na ablação sem AST do piloto `e1_results.json`, `N = 30`), mantendo o Regex (`63,3%`, `33,3%` FN, `40,0%` FP) apenas como piso determinístico mínimo, seguindo a métrica de corretores LLM de Cong et al. (BEA 2026).
2. **o que quero mostrar:** quero mostrar que o pacote **AST + Context Gate** do Rastro Cognitivo melhora a detecção de **alinhamento técnico entre explicação falada e mudança estrutural na IDE** (100% local, sem vazar áudio nem código) para estudantes e professores de programação, comparado ao mesmo `Qwen 1.5B` lendo código-fonte bruto e ao piso Regex — com `FN ≤ 10%`, `FP ≤ 15%` (IC 95% de Wilson) e latência aquecida `P95 ≤ 30 s` (passou, caiu ou inconclusivo).
3. **a comparação:** 70 casos novos (`35 Passar`, sendo 15 áudios reais transcritos pelo `faster-whisper small` com ruído controlado, e `35 Barrar`, entre enrolação e explicações corretas para outro código), com gabarito escrito antes e checado por um segundo revisor humano, passam pelas três condições na mesma máquina; o duelo central isola o pacote **AST + Context Gate (A)** contra **código-fonte bruto no mesmo `Qwen 1.5B` (B)**.
4. **o caminho até o pitch:** o script `va2/sem3/rodar_teste_sem3.py` já rodou pequeno no `Qwen2.5-Coder 1.5B` real (`N = 6`, `2 min 17 s`, revelando timeout a frio de `25 s` e um falso positivo real em `S05`); dia `25/11` rodo os 70 casos (`~25 min` na CPU), dia `27/11` confiro a tabela, e o plano B é rodar em lotes com checkpoint em JSON entre `25/11` e `26/11` sem tocar no código (e, se der `INCONCLUSIVO` ou `CAIU`, levar o diagnóstico exato por subgrupo ao pitch de `02/12`).

## slide 1 · o competidor e o que ele consegue · 75 s

- **aparece:** Dois blocos limpos + 1 linha de contexto:
  - **Confronto decisivo (piloto `e1_results.json`, `N = 30`):** `Sem AST: Acurácia 86,7% · FN 0,0% · FP 26,7%` | **Piso determinístico (Regex):** `Acurácia 63,3% · FN 33,3% · FP 40,0%`
  - **Referência da métrica:** primeira página de [Cong et al. (BEA 2026)](https://aclanthology.org/2026.bea-1.19/) (*Estimating LLM Grading Ability*).
  - Embaixo: `Codswallop (quiz texto + Claude) e Viva (nuvem pós-entrega): sem benchmark aberto comparável.`
- **a medida dele, e o número:** Taxa de Falso Negativo e Taxa de Falso Positivo contra gabarito binário (`Passar`/`Barrar`), como em Cong et al. (BEA 2026). Nos 30 casos estruturados do nosso piloto ([projeto_rastro_cognitivo/results/e1_results.json](../../projeto_rastro_cognitivo/results/e1_results.json)): o **piso determinístico Regex** ficou em **`63,3%`** (`33,3%` FN, `40,0%` FP) e no teste pequeno real (`N = 6`) caiu para **`33,3%`** (`66,7%` FN e `66,7%` FP). Como vencer Regex em fala com ruído é fácil demais, o **competidor sério da banca** é o **próprio `Qwen2.5-Coder 1.5B` recebendo o código-fonte bruto** (sem extração de AST nem Context Gate), cuja versão sem AST no piloto teve **`86,7%`** de acurácia e **`26,7%` de FP**.
- **eu falo:** "Os produtos mais próximos — o `Codswallop`, que trava a IDE com quiz em texto no Claude, e o `Viva`, que faz prova oral na nuvem depois da entrega — não publicam taxas abertas de erro e não rodam offline. Em vez de fingir comparação com eles, eu sigo a métrica de corretores de IA de Cong et al. no BEA 2026 — falso negativo e falso positivo contra gabarito — e monto duas referências nos mesmos casos. O Regex fica só como piso determinístico mínimo, porque ele já desabou para 63% no piloto de 30 casos e 33% no teste pequeno. O confronto que realmente vale para a banca é contra o próprio `Qwen 1.5B` recebendo o código-fonte bruto, sem a nossa extração de AST nem o Context Gate — para provar se o pacote estrutural realmente reduz falsos positivos ou se o código bruto já bastaria."

## slide 2 · o que quero mostrar e como vou medir · 95 s

- **aparece:** A frase no topo e a tabela de decisão embaixo (zero parágrafo):
  - *"Quero mostrar que o pacote AST + Context Gate melhora a detecção de alinhamento técnico entre fala e código na IDE (100% local), comparado ao mesmo Qwen 1.5B com código bruto e ao piso Regex."*
  - **Alvo (erro real, não satisfação):** `FN ≤ 10%` (meta do `exp.md`) · `FP ≤ 15%` (ao lado) · `Latência P95 ≤ 30 s` (mediana reportada)
  - **Passou:** IC 95% de Wilson inteiro `≤ 10%` (FN) **e** `≤ 15%` (FP) **e** `P95 ≤ 30 s`
  - **Caiu:** IC 95% inteiro `> 10%` (FN) **ou** `> 15%` (FP) **ou** `P95 > 30 s`
  - **Inconclusivo:** IC 95% cruza o limiar (`10%` FN ou `15%` FP)
- **o alvo:** Dois erros diretos do problema — **Falso Negativo** (barrar injustamente quem explicou certo a estrutura do código) e **Falso Positivo** (aprovar enrolação ou explicação desconectada do código real). Coloco o **FP obrigatoriamente ao lado do FN** para impedir que um modelo complacente zere o FN aprovando tudo. A estatística de latência é a **mediana e o P95 aquecidos (`P95 ≤ 30 s`)** — o timeout HTTP de `45 s` existe só para evitar fallback silencioso em picos pontuais de CPU, mas qualquer execução acima de `30 s` conta contra o P95. Não há nenhuma medida de gosto ou usabilidade.
- **passou, caiu, inconclusivo:** Calculados por **IC 95% de Wilson** (`va2/sem3/rodar_teste_sem3.py`), evitando `[0%–0%]` ilusório em amostras pequenas. Em `N = 70` (`35 Passar` + `35 Barrar`):
  - **Passou:** `0/35` FN (`IC [0,0%–9,9%] ≤ 10%`), `≤ 1/35` FP (`IC [0,5%–14,5%] ≤ 15%`) e `P95 ≤ 30 s`.
  - **Caiu:** `≥ 8/35` FN (`IC [12,1%–39,0%] > 10%`) ou `≥ 11/35` FP (`IC [18,6%–48,0%] > 15%`) ou `P95 > 30 s`.
  - **Inconclusivo:** `1` a `7` FN ou `2` a `10` FP (o intervalo cruza o limiar — reporto honestamente no pitch quantos casos faltariam para fechar a margem, sem afrouxar a régua depois do piloto).
- **eu falo:** "A promessa que eu testo no dia 25 é específica: se o pacote AST mais Context Gate melhora a detecção de alinhamento técnico entre a fala e o código, 100% local. Eu não meço se o usuário 'gostou' — meço falso negativo com o teto de 10% commitado no `exp.md`, falso positivo ao lado com teto de 15%, e latência no P95 aquecido abaixo de 30 segundos. O timeout do script foi para 45 segundos só para não mascarar lentidão com fallback, mas acima de 30 segundos o P95 reprova. Subi de 30 para 70 casos pela matemática do intervalo de confiança de Wilson: com 15 positivos era impossível fechar abaixo de 10%; com 35 por classe a régua é apertada — exige zero erro em FN e no máximo um em FP para cravar 'passou' — e eu mantive a régua rígida de propósito. Se der inconclusivo ou cair, eu levo o diagnóstico aberto no pitch."

## slide 3 · como será a comparação · 95 s

- **aparece:** Esquema limpo em fluxo horizontal:
  - `70 casos novos (35 Passar [15 áudios reais no Whisper] + 35 Barrar · gabarito revisado)` → `[A: Pacote AST + Context Gate + Qwen 1.5B]` | `[B: Código-fonte bruto + Qwen 1.5B]` | `[C: Piso Regex]` → `FN [IC 95%] · FP [IC 95%] · Med/P95 · Diagnóstico exploratório por subgrupo`
- **quem ou o que entra:** **70 casos novos e independentes** dos 5 casos de calibração (`C01–C05`) e dos 6 do teste pequeno (`S01–S06`):
  - **35 `Passar`:** 20 explicações técnicas corretas cobrindo 8+ padrões estruturais + **15 casos com transcrição real gerada passando áudios gravados pelo `faster-whisper small int8` sob ruído controlado na faixa de voz (`300–3400 Hz`)** (sem inventar erro de digitação fingindo ser Whisper).
  - **35 `Barrar`:** 18 enrolações/desculpas genéricas + **17 explicações tecnicamente corretas mas referentes a outro código** (desalinhamento estrutural, o cenário crítico onde `S05` falhou).
- **as condições:**
  - **A (nossa ideia):** Pacote **AST + Context Gate + Rubrica 4D + `Ollama qwen2.5-coder:1.5b`** (testamos o pacote completo explicitamente, sem vender como ablação de um componente só).
  - **B (rival local justo):** **Mesmo `Ollama qwen2.5-coder:1.5b` + mesma rubrica**, recebendo o **código-fonte bruto (`raw_code`)** em vez da extração AST e sem Context Gate (assim B **vê o código** nos 17 casos de desalinhamento, tornando a disputa justa).
  - **C (piso determinístico):** Regras Regex / palavras-chave (`KeywordBaselineEvaluator`).
- **o que fica igual:** Os mesmos 70 casos, o mesmo gabarito commitado antes da execução, `temperature = 0.0`, aquecimento prévio fora da contagem, timeout de `45 s`, a mesma máquina (Acer Aspire 5, CPU, 7,78 GB RAM) e o mesmo script `va2/sem3/rodar_teste_sem3.py`. A quebra por subgrupo (`N = 15–20`) é explicitamente **exploratória/diagnóstica** (sem poder estatístico para teste de Wilson).
- **o gabarito:** Cada caso nasce com código, AST e rótulo (`Passar`/`Barrar`) commitados pelo autor antes de `25/11`, passando por **conferência de um segundo revisor humano** (colega/monitor de computação) antes da execução para mitigar viés autoral.
- **eu falo:** "Para a comparação ser justa e não bater em espantalho, a condição B não fica cega ao código: o mesmo `Qwen 1.5B` recebe o código-fonte bruto nos mesmos 70 casos, e o duelo central mede se o nosso pacote AST mais Context Gate supera ler código bruto. Os 15 casos com ruído não são erros digitados à mão: são áudios reais passados no nosso `faster-whisper small` com ruído controlado na faixa de voz. O gabarito é commitado antes do dia 25 e revisado por um segundo avaliador humano para reduzir viés de quem escreveu o código. E a tabela por subgrupo entra como diagnóstico exploratório, porque com 15 ou 20 casos o intervalo de Wilson é largo demais para decisão formal."

## slide 4 · como chegar ao pitch com resultado · 70 s

- **aparece:** Linha do tempo em 5 marcos + resultado do teste pequeno:
  - `18/11 Regra commitada` → `19–24/11 70 casos + 15 áudios Whisper + revisão gabarito` → `25/11 Execução em sala (~25 min CPU)` → `27/11 Conferência` → `02/12 Tabela no pitch`
  - Embaixo: `Teste pequeno real (N=6 · Qwen 1.5B · 2 min 17 s): achou timeout a frio (25 s → 45 s + warmup) e FP real em S05.`
- **já pronto:** O motor local da extensão `v2.1.0`, o script `va2/sem3/rodar_teste_sem3.py` (já atualizado com **Condição B usando código-fonte bruto**, aquecimento fora da contagem, timeout `45 s`, mediana/P95 e IC 95% de Wilson) e o TCLE (`va2/exp/TCLE.md`) para a fase futura pós-CEP.
- **o teste pequeno (já rodado de verdade antes de 18/11):** Rodei `python va2/sem3/rodar_teste_sem3.py --modo pequeno` (`N = 6`, `3 Passar` + `3 Barrar`) no `Ollama qwen2.5-coder:1.5b` real (`137,34 s` de parede). **O que quebrou e o que descobri:**
  1. **Quebrou o timeout a frio em `S01` (`27,07 s > 25 s`):** caiu silenciosamente no fallback determinístico local — corrigido no script com **1 chamada de aquecimento fora da contagem** e timeout de **`45 s`**.
  2. **Falso Positivo real em `S05` (desalinhamento AST):** o aluno explicou Singleton sobre uma AST de `validate_payload` e o `Qwen 1.5B` aprovou com `98/100` (`A = 83,3%`, `B = 83,3%`, ambos `INCONCLUSIVO`; `C Regex = 33,3%`, `CAIU`) — mostrando na prática que o teste pode cair ou dar inconclusivo.
  3. **Tempo calibrado na CPU:** `~11–13 s` por chamada ao `Qwen 1.5B` → 70 casos × 2 condições LLM = 140 chamadas ≈ **`25 minutos`**, cabendo com folga na aula de `25/11`.
- **plano B (operacional e científico):**
  - *Operacional:* se a CPU aquecer ou desacelerar em sala em `25/11`, rodar em lotes com pausa térmica salvando checkpoint em disco (`--saida-json`) entre `25/11` e `26/11`, sem alterar o código nem o gabarito commitado.
  - *Científico:* se o resultado oficial der `INCONCLUSIVO` ou `CAIU` (ex.: FP elevado no `Qwen 1.5B` como já sinalizou `S05`), levar ao pitch de `02/12` o resultado transparente + diagnóstico exploratório de qual subgrupo quebrou e qual correção (ex.: modelo 7B ou checagem determinística cruzada) entra a seguir.
- **eu falo:** "O cronograma cabe até o dia 25 porque eu já rodei o teste pequeno de ponta a ponta no `Qwen 1.5B` real: 6 casos levaram 2 minutos e 17 segundos, projetando uns 25 minutos para os 70 casos em sala. E o teste pequeno já pegou duas falhas reais antes do dia 25: o timeout a frio em 25 segundos que derrubava silenciosamente para o fallback — já corrigido com aquecimento fora da contagem e timeout de 45 segundos — e um falso positivo real no caso `S05`, onde o Qwen aprovou explicação de Singleton sobre uma função de validação. Meu plano B é duplo: se a CPU esquentar em sala, rodo em lotes com checkpoint entre 25 e 26 sem tocar no código; e se a régua de Wilson der inconclusivo ou cair, eu apresento o diagnóstico exato no pitch sem maquiar número."

## slide 5 · o fecho · 35 s

- **aparece:** Duas linhas limpas:
  - `O que o dia 25 responde: alinhamento técnico local (E1 — A vs. B com código bruto em 70 casos).`
  - `O que o dia 25 NÃO responde: aprendizado em turma real (E2 aguarda CEP) nem generalização fora de casos autorais.`
- **eu falo:** "Para fechar com total clareza: o dia 25 mede se o pacote AST mais Context Gate no `Qwen 1.5B` local consegue detectar alinhamento técnico melhor que ler código bruto, dentro das nossas metas de falso negativo, falso positivo e P95. Ele ainda tem dois limites explícitos: usa casos construídos e revisados antes da coleta com turma, e não mede ganho de aprendizado de estudantes reais — o experimento E2 com humanos fica para depois da aprovação no comitê de ética, já apoiado no número técnico medido em sala."

**tempo total, cronometrado:** 4 min 11 s e 5 min 20 s, duas vezes seguidas em voz alta.

## ensaio cético

**a pergunta mais difícil:** "A comparação é justa? O baseline Regex (33,3% no N=6) é um espantalho fácil de vencer sob ruído fonético, e na ablação A vs. B você muda AST e Context Gate ao mesmo tempo sem deixar claro se B vê o código-fonte bruto nos 17 casos de desalinhamento — além de o gabarito dos 70 casos ser escrito pelo próprio autor após ver a falha S05."

**o que eu mudei por causa dela:** Cinco ajustes diretos no plano e no script `va2/sem3/rodar_teste_sem3.py`: (1) tornei a **Condição B um rival justo** recebendo o **código-fonte bruto (`raw_code`)** no mesmo `Qwen 1.5B` (sem deixá-lo cego ao código) e assumi explicitamente que A testa o **pacote AST + Context Gate**; (2) rebaixei o **Regex** para *piso determinístico mínimo*, deixando claro que o duelo central é **A vs. B**; (3) corrigi a Frase 2 para medir **alinhamento técnico entre fala e código** (fiel a E1), defini **mediana/P95 ≤ 30 s** e marquei a quebra por subgrupo como **exploratória**; (4) garanti que os **15 casos de ruído do Whisper** passem áudios reais pelo `faster-whisper small` e incluí **revisão do gabarito por um segundo avaliador humano** antes de 25/11 (mantendo o limite autoral explícito no Slide 5); (5) substituí o falso plano B ("rodar offline") por um **plano B operacional (lotes com checkpoint JSON) e científico (relato transparente de `INCONCLUSIVO`/`CAIU`)**.
