# sem2 · Carlos Eduardo Ribeiro

> roteiro do [seminário · iteração 2, demonstração](../4-seminario-demonstracao.md). de 4 a 6 slides, de 3 a 5
> minutos, com a demo rodando. em cada slide: o que aparece, o que você fala e quanto tempo leva.

**link dos slides:** [Google Slides — sem2](https://docs.google.com/presentation/d/1jpYJQZReLOFvK_TyNeDAQu9tMON7WIe_/edit?usp=sharing&ouid=117418456535055617749&rtpof=true&sd=true)

**a versão que roda:** extensão compilada e publicada `Rastro Cognitivo v2.1.0` (`ufrpe-taia.rastro-cognitivo` em [github.com/Carlos-Eduardo-Ribeiro/rastro-cognitivo](https://github.com/Carlos-Eduardo-Ribeiro/rastro-cognitivo), pacote local `projeto_rastro_cognitivo/extensao/dist/rastro-cognitivo-2.1.0.vsix`) + script reprodutível de medição [va2/sem2/medir_custo_e_falha_sem2.py](./medir_custo_e_falha_sem2.py) neste repositório (`projeto-taia`).

**a máquina:** Notebook Acer Aspire 5 (A514-54G, Windows 11, CPU 4 núcleos físicos / 8 lógicos, 7,78 GB RAM, sem GPU CUDA), rodando VS Code + extensão `Rastro Cognitivo v2.1.0` + motor local (`faster-whisper small int8` + `Ollama qwen2.5-coder:1.5b`), espelhado no projetor por cabo HDMI.

**a gravação de reserva:** [Google Drive — ensaio sem2 sem cortes](https://drive.google.com/file/d/11a0rVdc_bnVPzWsgdqRl8uP-HJzmNfpW/view?usp=sharing) (2ª passada do ensaio, sem cortes, na mesma máquina e versão `v2.1.0`)

## as quatro frases, sem IA

1. **a demo:** O estudante de programação salva uma mudança estrutural no VS Code, a extensão Rastro Cognitivo (`v2.1.0`) detecta a AST sem travar o editor e pede uma justificativa por voz; o motor local transcreve e avalia em background, entrega o veredito com nota na tela para o aluno conferir suas lacunas e envia só as métricas para o professor.
2. **o custo:** No meu Acer Aspire 5 de 8 GB de RAM, um áudio real de 13,7 s levou 29,76 s na primeira execução a frio e 8,48 s já aquecido, com pico combinado de 2,32 GB de RAM; o `flx.md` estimava 5 a 20 s e cerca de 3,5 GB, e a diferença veio do cold start do Qwen na primeira carga e do `faster-whisper` em `int8` na CPU gastar menos da metade da RAM da tabela oficial do Whisper.
3. **a falha:** No mesmo áudio real do aluno explicando o padrão Singleton, sob ruído de laboratório na faixa de voz (-7 dB), o Whisper corrompeu quase toda a frase ("visualer", "localis", "para o vitar", "estavear") e o Qwen 1.5B entrou em cascata dando 0/100 ao alucinar que `Database.__new__` não existia na AST — quando o gabarito do aluno era Passar e o sistema deveria se abster e pedir regravação; quem sofre é o aluno em laboratório barulhento, e o erro revela a necessidade de duas travas: checar a qualidade da transcrição e impedir que o LLM dê 0/100 contradizendo a própria AST.
4. **o que mudou:** No `sem1`, a extensão pausava e travava a IDE em mudanças críticas; agora mantive a auditoria por voz e AST 100% local, mas troquei o bloqueio por um alerta não-intrusivo rodando em background com taxa de evasão enviada ao professor, porque travar a tela vira "polícia e ladrão" e os 8 a 29 segundos de inferência na CPU quebrariam o fluxo do aluno.

## slide 1 · ponta a ponta · 80 s

- **aparece:** A tela real do VS Code rodando ao vivo no Acer Aspire 5 (não é print), com `database.py` aberto e a barra lateral da extensão compilada e publicada **Rastro Cognitivo `v2.1.0`** ativa.
- **a entrada:** Alteração estrutural real em Python (`class Database` implementando o padrão `Singleton` com `__new__`) salva no editor (`Ctrl+S`), seguida da justificativa falada real de `13,7 s` explicando a escolha arquitetural (áudio real do projeto `va2/tec/explicacao.mp4` / gravação ao vivo no microfone).
- **eu falo:** [salvo `database.py` com o Singleton e disparo a justificativa na barra lateral do VS Code] "Aqui é o VS Code rodando a extensão Rastro Cognitivo versão 2.1.0, já compilada e publicada, aqui no meu notebook. Eu faço o papel de um estudante de programação que acabou de colar ou escrever uma classe `Database` usando o padrão Singleton. Quando eu salvo o arquivo com `Ctrl+S`, a regra determinística lê a AST em menos de um milissegundo e percebe que houve mudança arquitetural — se fosse só comentário, ela não disparava nada. Reparem que o editor não travou: o alerta aparece aqui na barra lateral. Eu gravo a justificativa em voz alta — explicando que isolei a conexão com Singleton para evitar múltiplas conexões e estouro de memória — e clico em avaliar em background. [enquanto o motor processa, continuo mexendo no editor] Enquanto eu falo com vocês, o áudio está sendo transcrito na memória RAM pelo `faster-whisper` e apagado logo em seguida, sem sair do PC, e o `Qwen2.5-Coder` cruza a fala com a AST. [o veredito aparece na barra lateral] Pronto: `Passar (99/100)`, com feedback objetivo e registro no histórico somente leitura. O aluno acompanha onde tem lacuna e, para o painel do professor, sobem só as métricas — nunca o áudio nem o código."

## slide 2 · quanto custa · 55 s

- **aparece:** De um lado, a linha real da execução na tela (`medir_custo_e_falha_sem2.py` + `v2.1.0`, Acer Aspire 5, CPU 4c/8t, 7,78 GB RAM):
  - `áudio 13,7 s · AST 0,85 ms`
  - `1ª exec (frio): 29,76 s (Whisper 4,93 s + Qwen 24,83 s)`
  - `2ª exec (aquecido): 8,48 s (Whisper 3,23 s + Qwen 5,25 s)`
  - `pico RAM: 2,32 GB (Whisper 0,85 GB + Qwen 1,47 GB) · R$ 0`
  Do outro lado, a estimativa do `flx.md`:
  - `flx: 5–20 s · ~3,5 GB RAM (~2,0 GB Whisper + ~1,5 GB Qwen) · R$ 0`
- **medido:** Duas execuções seguidas nesta mesma máquina (Acer Aspire 5, Windows 11, CPU 4c/8t, 7,78 GB RAM, sem GPU CUDA) rodando o motor da `v2.1.0` sobre o áudio real de `13,7 s` (`explicacao.mp4`): **1ª execução (cold start): `29,76 s`** (`4,93 s` Whisper + `24,83 s` Qwen); **2ª execução (aquecido): `8,48 s`** (`3,23 s` Whisper + `5,25 s` Qwen); **pico combinado de memória RAM: `2,32 GB`** nas duas (`868,8 MB` ≈ `0,85 GB` no processo Python/Whisper `small int8` + `1.501,6 MB` ≈ `1,47 GB` no Ollama/Qwen2.5-Coder 1.5B). Em sala, leio o tempo que aparecer na tela na hora; se der diferente do ensaio, eu digo.
- **estimado no flx:** Tempo de `5 a 20 s` (medido no `tec.md`: `13,92 s`), RAM estimada de **`~3,5 GB`** (`~2,0 GB` pela [tabela oficial do Whisper](https://github.com/openai/whisper#available-models-and-languages) para o `small` + `~1,5 GB` para o Qwen 1.5B) e **`R$ 0`** (contra `~US$ 0,25/aluno/mês` na nuvem OpenAI).
- **eu falo:** "Quanto custa rodar isso localmente? No meu Acer Aspire 5 de 8 gigas de RAM, sem GPU, a regra da AST levou menos de 1 milissegundo. Na primeira execução a frio, o áudio real de 13,7 segundos levou 29,76 segundos no total — quase no limite de 30 segundos do nosso experimento. Mas na segunda execução seguida, com os modelos já carregados na RAM, caiu para 8,48 segundos: 3,23 do Whisper e 5,25 do Qwen. A diferença de 21 segundos é pura carga inicial do Qwen do disco para a memória — por isso a extensão já faz pré-aquecimento em segundo plano ao abrir o VS Code. Na memória, o pico combinado foi 2,32 gigas, mais de 1 giga abaixo dos 3,5 gigas estimados no `flx`. O Qwen bateu quase cravado em 1,47 giga, mas o Whisper caiu de 2 gigas para 0,85 giga porque a tabela oficial mede PyTorch em VRAM, enquanto nós usamos `faster-whisper` quantizado em `int8` na CPU. Já corrigi esses números no `flx.md`. E em dinheiro segue zero: nada saiu do notebook."

## slide 3 · a falha · 60 s

- **aparece:** Duas colunas lado a lado — **como saiu** vs. **gabarito e comportamento seguro**:
  - **Como saiu (ruído de lab `-7 dB`):** Transcrição quase toda corrompida: *"E **visualer** essa função de conexão com o **localis**, usando o quadro Singleton, **para o vitar** que aplica só a **ramiz** das conexões e **estavear** memória de servidor."* → Veredito: **`Barrar (0/100)`** · *"A função `Database.__new__` não está definida no AST fornecido."*
  - **O certo:** Gabarito do aluno (áudio original): **`Passar`** (explicou Singleton, múltiplas conexões e memória). Comportamento esperado do sistema sob ruído extremo: **inconclusivo / pedir regravação** (nunca `0/100` alucinando erro na AST).
- **a entrada:** O mesmo áudio real de `13,7 s` (`va2/tec/explicacao.mp4`) explicando corretamente o Singleton em `database.py`, misturado com ruído na faixa de voz humana (`300–3400 Hz`, SNR `-7 dB`, `seed=7`), simulando colegas conversando num laboratório de informática cheio (reproduzido por `va2/sem2/medir_custo_e_falha_sem2.py`).
- **a saída, como saiu:** Transcrição degradada em quase todos os termos técnicos pelo `faster-whisper small`: *"E visualer essa função de conexão com o localis, usando o quadro Singleton, para o vitar que aplica só a ramiz das conexões e estavear memória de servidor."* Veredito do `Qwen2.5-Coder 1.5B`: **`Barrar (0/100)`** (`LOW_ALIGNMENT`, zerando todas as 4 dimensões) com feedback alucinado: *"A função `Database.__new__` não está definida no AST fornecido."*
- **o certo:** Gabarito humano do aluno: **`Passar`** (o aluno demonstrou compreensão real da arquitetura Singleton e do motivo técnico). Comportamento seguro do sistema diante de áudio corrompido a `-7 dB`: **abstenção / pedido de regravação** por baixa confiança da transcrição, sem penalizar o aluno com `0/100` nem contradizer a AST.
- **eu falo:** "Esse caso eu trouxe de propósito porque expõe uma falha dupla em cascata. É exatamente o mesmo áudio de 13,7 segundos onde o aluno explicou o Singleton certo, mas agora com ruído na faixa de voz humana mais forte que a fala, a menos 7 dB, simulando um laboratório cheio. Olhem os dois erros que aconteceram juntos: primeiro, o `initial_prompt` da AST salvou a palavra `Singleton`, mas o Whisper corrompeu quase todo o resto da frase — `'visualer'`, `'localis'`, `'para o vitar'`, `'estavear'`. Segundo, ao receber esse texto quebrado, o Qwen 1.5B não se absteve: deu **`Barrar` com nota 0 de 100** e ainda alucinou dizendo que `Database.__new__` não estava na AST — sendo que a AST estava íntegra. Quem sofre é o estudante num laboratório barulhento: pelo áudio original ele merecia `Passar`, e o mínimo seguro do sistema era marcar como inconclusivo e pedir regravação, não cravar zero no relatório do professor. Isso revela que precisamos de duas travas: checagem de qualidade/confiança da transcrição antes de julgar e verificação de que o veredito do modelo não contradiz a AST — e essa taxa de falsos negativos (meta de no máximo 10%) vai ser medida de verdade no `sem3`."

## slide 4 · o que mudou desde o sem1 · 45 s

- **aparece:** Duas linhas limpas na tela:
  - `sem1: pausar/travar a IDE em mudanças críticas.`
  - `agora: alerta não-intrusivo em background + taxa de evasão para o professor.`
- **no sem1:** No [sem1.md](../sem1.md), a ideia central era pausar/travar a IDE quando o aluno fazia uma mudança estrutural crítica (como o *Codswallop*, só trocando quiz em texto por justificativa em voz local).
- **agora:** Mantive de propósito a auditoria preventiva por voz ancorada na AST e 100% local, mas **descartei travar a IDE**: a extensão `v2.1.0` emite um alerta não-intrusivo na barra lateral, avalia em background sem bloquear o editor e registra alertas ignorados como **taxa de evasão** no painel do professor.
- **eu falo:** "No `sem1`, eu defendi que o Rastro Cognitivo ia travar a IDE quando o aluno fizesse uma mudança crítica, parecido com o Codswallop, só que por voz. Eu mudei essa decisão por dois motivos que apareceram na prática. Primeiro, conversando sobre uso real com alunos no desenho do experimento: travar a tela cria clima de polícia e ladrão e faz o estudante desinstalar a extensão; deixando livre e reportando os alertas ignorados como taxa de evasão, quem cobra pedagogicamente é o professor, não o plugin. Segundo, pelo número que acabamos de medir: levar 8 segundos aquecido — ou quase 30 a frio — na CPU de um notebook de 8 gigas travando o editor mataria o fluxo de programação. Rodando em background, o aluno continua codando normalmente enquanto o motor local avalia."

## slide 5 · o fecho · 20 s

- **aparece:** Duas linhas curtas:
  - `Rastro Cognitivo v2.1.0 · 8,48 s aquecido · 2,32 GB RAM · R$ 0 · 100% local`
  - `No sem3: 30 áudios reais (falsos negativos ≤ 10% + falsos positivos) + protocolo E2 pós-CEP.`
- **eu falo:** "Em resumo: a extensão `v2.1.0` já roda 100% local no VS Code a 8,5 segundos aquecida, usando 2,3 gigas de RAM e zero de custo de nuvem, mas ainda sofre falha em cascata sob ruído forte de laboratório. O experimento com alunos reais ainda não rodou porque aguarda aprovação do comitê de ética — no `sem3`, trago a medição real tanto de falsos negativos quanto de falsos positivos nos 30 áudios do E1."

**tempo total, cronometrado, com a demo rodando:** 4 min 20 s no roteiro (80 s + 55 s + 60 s + 45 s + 20 s), com a gravação sem cortes no Acer Aspire 5 disponível no link de reserva acima.

## ensaio cético

**a pergunta mais difícil:** "Na fala você reduz o erro do Whisper à troca de 'para evitar' por 'para o vitar', mas a transcrição exibida no Slide 3 está quase toda corrompida e o Qwen 1.5B deu 0/100 alegando que `Database.__new__` não existe na AST — que estava íntegra. Como validar áudio/transcrição resolve uma alucinação do LLM sobre a própria AST, e por que o comportamento correto diante de um áudio destruído a -7 dB seria 'Passar' em vez de recusar a avaliação e pedir regravação?"

**o que eu mudei por causa dela:** Três ajustes diretos no roteiro e nos slides: (1) parei de minimizar o colapso do Whisper na Frase 3 e no Slide 3, assumindo explicitamente que a -7 dB quase toda a frase degradou; (2) separei a falha dupla em cascata (degradação do Whisper + alucinação do Qwen 1.5B sobre a AST íntegra) e distingui no Slide 3 o **gabarito do aluno (`Passar`)** do **comportamento seguro do sistema sob ruído extremo (abstenção / pedir regravação em vez de `0/100`)**; (3) incluí no Slide 5 que os 30 áudios reais do `sem3` vão medir **falsos negativos e falsos positivos** (não só falsos negativos), fechando a brecha sobre respostas rasas/enrolação.
