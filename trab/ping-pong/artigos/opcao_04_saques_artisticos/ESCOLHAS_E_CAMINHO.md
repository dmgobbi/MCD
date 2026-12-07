# Artigo 4 — Reversão e ajuste do gesto da raquete

Preparado em **03/12/2026** e revisado em **07/12/2026** com
`saque_craig_interativo.ipynb`. Versão atual: [PDF, 9 páginas](artigo.pdf), [LaTeX](artigo.tex) e
[notebook complementar executado](artigo_04_saques_backspin.ipynb). A versão de 7 páginas de 03/12 permanece no histórico Git,
no commit `9394e6f`; o PDF atual incorpora o novo estudo.

## Pergunta e recorte atual

Como explicar a reversão por backspin e construir, no modelo, um gesto que
atinja uma trajetória prescrita? O texto agora tem dois estudos complementares:

| Estudo | Entrada e objetivo | Modelo e executor | Alcance |
|---|---|---|---|
| A — Reversão e atrito limitado | Estado proposto da bola antes de um impacto na metade adversária; seis eventos | Contato não linear do notebook `saques_artisticos_matematica(1).ipynb`; `reproduzir.py` | Reprodução da reversão, deriva e limite de atrito; resultados de 03/12 preservados |
| B — Gesto para alvos geométricos | Gesto da raquete, lançamento idealizado, quique próprio, rede e quique adversário | Mapa linear do novo notebook; `reproduzir_craig.py` | Ajuste por mínimos quadrados e avaliação de 25°, 30° e 35°; executado em 07/12 |

O novo estudo não substitui a EDO não linear por uma versão supostamente
idêntica. Mudam o mapa de contato, os coeficientes aerodinâmicos, a origem de
coordenadas, os estados e os objetivos. Sua identificação como “Craig Bryant”
vem do notebook, não de uma reconstrução medida de um saque desse jogador.

O relatório `relatorio-2.pdf` é atribuído a Saulo Bortolon conforme sua capa.
A autoria do artigo, informada pelo usuário, é **João Henrique, Pedro Henrique,
Daniel, Gabriel e Theo**, todos da **Universidade Federal do Espírito Santo**.
Essa identificação não altera a atribuição dos materiais de origem nem presume
autoria do código fornecido.
Nenhum dos notebooks de origem foi editado. Os artigos 1–3 foram preservados.

## Correspondência com a Seção 11 do notebook anterior

| Orientação | Implementação atual | Limite |
|---|---|---|
| Escolher vídeo real | Tutorial de Ma Lin; metadados e trecho em `video_referencia.json` | Não é vídeo de Craig; nenhuma nova observação de vídeo foi feita em 07/12 |
| Extrair observáveis | Quatro posições da bola na imagem entre 27,1 e 27,8 s de reprodução | Tolerância visual ±8 px e temporal conservadora ±0,1 s; sem homografia ou escala de câmera lenta |
| Contar quiques e estimar velocidade | Recuo aparente de cerca de 60 px identificado; impossibilidade de contagem/velocidade métrica documentada | Não inventa contatos ocultos, nem converte pixels em metros |
| Propor estado da bola | Estado da célula 32 anterior e dois controles | Hipóteses ilustrativas, não parâmetros medidos no atleta |
| Simular e comparar | CSVs e figuras da reversão; comparação visual em painéis distintos | Sem erro quantitativo vídeo–modelo |
| Desafio opcional da raquete | Agora há ajuste de quatro parâmetros para quatro alvos no notebook Craig | Não é solução de raquete para o contato não linear anterior nem identificação a partir do vídeo |
| Discutir divergências | Diferenças de modelo, impulso, calibração, discretização e comparação empírica | Bons alvos geométricos não certificam consistência física ou todas as regras esportivas |

A reconstrução quantitativa de um saque real continua incompleta: spin,
velocidade métrica e contagem total de quiques não foram extraídos com segurança.
O avanço é a construção geométrica de um gesto em outro modelo de contato.

## Fontes e evidências

Consulta inicial em 03/12; novas evidências consultadas e reproduzidas em
**07/12/2026**. `verified` é restrito ao alcance indicado.

| ID | Uso / afirmação | Estado | Artefato e alcance |
|---|---|---|---|
| E1 | Orientações e contato não linear | `verified` local | `../../saques_artisticos_matematica(1).ipynb`, 44 células; exercício na célula 43 |
| E2 | Relatório da etapa anterior e atribuição | `source-claim` | `../../relatorio-2.pdf`, 7 páginas; capa identifica Saulo Bortolon |
| E3 | Vídeo e coordenadas projetadas | `verified` no alcance visual | [Tutorial de Ma Lin](https://www.youtube.com/watch?v=J7gJwbsXEFM); inspeção em 03/12, sem calibração métrica |
| E4 | Estudo do ghost serve em 2019 | `verified` quanto ao registro indexado | [Mohammed, Lakhan e Comissiong](https://www.iaeng.org/publication/WCE2019/WCE2019_pp36-41.pdf); título correto: **A Mathematical Model for the Table Tennis Ma Lin Ghost Serve**. Sem leitura integral nesta redação |
| E5 | Família de contato Hunt–Crossley | `verified` quanto ao registro/resumo | [Hunt e Crossley, 1975](https://doi.org/10.1115/1.3423596); não verifica todos os detalhes locais |
| E6 | Referência RKMK | `source-claim` dos materiais | [Sveier et al., 2019](https://doi.org/10.2514/1.G004578); referência anterior, sem nova leitura integral |
| E7 | Reversão, duração, refinamento não linear | `verified` computacionalmente em 03/12 | `resultados/*.csv`, `resumo.json` e `manifesto.json`; preservados nesta revisão |
| E8 | Vários quiques não são obrigatórios | `verified` como contraexemplo do modelo | `resultados/resumo.json`, `reversao_um_quique`; saída `vx≈-1.1247` m/s |
| E9 | Saída lateral perto da rede | `unknown` / não demonstrada nos seis eventos | Todos os eventos reproduzidos ficam sobre a mesa; `abs(y6)≈0.344<0.7625` m |
| E10 | Relação de rolamento e limite de impulso | `inference` / derivação explícita | Equações no artigo para casca esférica e hipóteses declaradas |
| E11 | Correspondência bibliográfica exata com Rémond | `unknown` | A fonte anterior não identifica referência suficiente; nenhuma foi inventada |
| E12 | Modelo e ajuste geométrico do gesto | `verified` local | `../../saque_craig_interativo.ipynb`, 22 células; constantes/mapas na 2, simulação na 4 e solver na 10 |
| E13 | Valores de velocidade/spin para 25°, 30°, 35° | `verified` computacionalmente | `resultados_craig/angulos.csv`; reotimização de cada ângulo e avaliação a 1 ms |
| E14 | Persistência geométrica após refinamento | `verified` no ensaio | `resultados_craig/resumo.json`; solução ajustada a 2 ms, reavaliada a 1 ms e 0,5 ms sem reajuste |
| E15 | Identidade de impulso do novo mapa | `inference` analítica e `verified` no teste | `consistencia_impulso_raquete` no resumo; resíduo relativo de 1/3 sob hipóteses de contato pontual/casca esférica |
| E16 | `least_squares` resolve mínimos quadrados locais com limites | `verified` documental | [Documentação SciPy](https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.least_squares.html), consultada em 07/12; página 1.18.0 e ambiente 1.18.1 registrado no manifesto |
| E17 | Coeficientes “calibrados TT3D/ACE” | `source-claim`, calibração `unknown` | Comentário do novo notebook; dados, relatório de ajuste e incertezas não acompanharam o arquivo |
| E18 | Reconstrução de saque real de Craig Bryant | `unknown` | O novo notebook não contém vídeo/medições; os alvos são declarados como escolhas |

## Resultados novos e interpretação

Para contatos a 25°, 30° e 35°, a velocidade da raquete reproduzida é
16,0609, 17,1018 e 18,1961 m/s; o backspin é 30,7537, 38,8123 e
47,1730 rot/s. Os quatro alvos são 15 cm, 12 cm, 30 cm e −26,25 cm.
O estado padrão de 30° dá aproximadamente 12,135 m/s de bola, com componentes
fixas de spin (−24,014, −38,812, 62,077) rot/s.

O custo quase nulo é a metade da soma dos quadrados de resíduos geométricos
escalados, não energia ou esforço. A reotimização de outros quatro parâmetros
impede tratar a comparação como variação isolada da elevação. O solver é local,
usa até quatro inícios e pode encerrar cedo; não prova unicidade, velocidade
mínima ou ótimo global.

Na malha de 1 ms, o maior desvio de um alvo é `0.0008962200` cm; entre 1 ms e
0,5 ms a maior mudança é `0.0001918179` cm. Essa precisão é numérica, sem
correspondência demonstrada com erro físico. O teste recupera a solução padrão
a partir do gesto alterado do notebook.

### Consistência do contato

Para uma casca esférica com inércia `J=2mR²/3` e impulso pontual sem binário
independente, `J Δω = r × m Δv`. As matrizes exigiriam `k_w=1.5*k_v`, mas
mesa e raquete adotam `k_w=k_v`. O teste do gesto padrão tem resíduo relativo
`0.3333333333`, normalizado pela norma do momento do impulso. Isso é uma
limitação da interpretação mecânica sob essas hipóteses, não uma rejeição
indiscriminada de modelos empíricos nem atribuição de erro à literatura original.

Os coeficientes não foram alterados: corrigir o modelo exige resolver novamente
os gestos e repetir os testes. A base local também fica singular no polo
vertical; os ângulos 25°–35° ficam fora dessa degenerescência.

## Reprodução

Na pasta `periodo-8/MCD`:

```bash
# Estudo anterior, contato não linear (NumPy e Matplotlib):
.venv/bin/python trab/ping-pong/artigos/opcao_04_saques_artisticos/reproduzir.py
# Novo estudo, gesto e alvos (acrescenta SciPy):
.venv/bin/python trab/ping-pong/artigos/opcao_04_saques_artisticos/reproduzir_craig.py
```

O novo executor carrega células 2 e 4 e as definições/alvo da 10, sem o exemplo
final dessa célula. Roda o padrão, três ângulos, refinamentos, recuperação de
gesto alterado e testes de impulso e singularidade da base. Cria
`resultados_craig/`, manifesto próprio e `craig_trajetorias.pdf/png`.
O executor anterior e seus dados não foram alterados nesta revisão.

Para compilar somente o artigo 4, nesta pasta:

```bash
pdflatex -interaction=nonstopmode -halt-on-error artigo.tex
pdflatex -interaction=nonstopmode -halt-on-error artigo.tex
```

`../compilar.sh` inclui a opção 4. O artigo usa três figuras próprias: `trajetorias.pdf`,
`comparacao_visual.pdf` e `craig_trajetorias.pdf`. Há quatro tabelas: as três
anteriores e a nova de ângulos. `saturacao.pdf` continua como figura complementar
não citada.

### Interface e vídeo

Widgets e codificação de vídeo do novo notebook foram inspecionados no código,
mas não executados em interface Jupyter. Não se declara teste manual de botões
ou geração dos MP4 nesta revisão. NumPy, SciPy e Matplotlib bastam para o novo
executor; o notebook interativo ainda requer `ipywidgets` e FFmpeg (ou o caminho
alternativo GIF/Pillow descrito em seu código).

A referência anterior de vídeo continua documentada em `video_referencia.json`
e `observacoes_video.csv`. A cópia de inspeção foi obtida temporariamente com
`yt-dlp`, formato 134, em 03/12. Vídeo e quadros não foram incorporados ao
repositório; preservam-se link, hash e anotações próprias. Nada no novo estudo
transforma esses pixels em dados métricos de Craig.

## Verificações e continuação

- Novo executor concluído; 25°, 30° e 35° geometricamente válidos nas duas malhas de avaliação.
- Hashes do notebook novo, script e dados no manifesto; fontes anteriores preservadas.
- PDF recompilado em duas passagens; citações e referências resolvidas.
- Tabelas conferidas com os CSVs e figuras inspecionadas no PDF.

O passo seguinte é conferir a interpretação mecânica do mapa e suas evidências
de calibração, antes de transferir gestos para a EDO não linear. Para validação
empírica, é necessário vídeo identificável sem cortes, escala temporal conhecida,
calibração espacial e observações independentes do ajuste. Autoria, adequação
acadêmica e interpretações físicas continuam sujeitas à revisão do aluno.


## Notebook complementar atualizado

Arquivo: [artigo_04_saques_backspin.ipynb](artigo_04_saques_backspin.ipynb).
Reúne os dois núcleos numéricos, as observações de vídeo, equações, parâmetros
editáveis e resultados. Os modelos são isolados em módulos Python em memória
para impedir mistura dos coeficientes globais e das origens de coordenadas.
Não são importados arquivos locais ou executores externos durante os cálculos;
os hashes das fontes copiadas ficam nos metadados de proveniência.

A autoria informada pelo usuário e a afiliação UFES aparecem na primeira célula.
Os notebooks de origem foram preservados. A atribuição dos materiais fornecidos
continua separada da autoria deste relatório.

A execução padrão foi conferida em kernel limpo e diretório temporário vazio,
com interface opcional desativada. O arquivo é entregue com tabelas e imagens
salvas e sem depender do estado prévio do kernel. Consulte
[VALIDACAO_NOTEBOOK.json](VALIDACAO_NOTEBOOK.json) para contagens e hash do
notebook executado. Alterar os parâmetros ou executar novamente muda o arquivo
e torna esse hash histórico.

O notebook contém a interface e os geradores de vídeo derivados do Craig,
ativados apenas por `ATIVAR_INTERFACE = True`. Essa opção requer dependências
adicionais e pode escrever arquivos multimídia; não foi exercitada na verificação
numérica padrão. As células de conferência final usam os cenários de referência
do artigo: se explorar novos parâmetros, restaure o padrão antes desses checks.
