# Artigo 4 — Saques artísticos: escolhas, evidências e reprodução

Preparado em **03/12/2026**. Arquivos principais: [PDF](artigo.pdf) e
[LaTeX](artigo.tex). São 7 páginas, no formato dos artigos anteriores, com data,
texto e referências próprios desta etapa.

## Pergunta e recorte

Como o backspin e o impulso de atrito produzem uma reversão, e quais afirmações
os novos exemplos sustentam? O artigo começa com chegada pré-impacto na metade
adversária; não reconstrói o golpe da raquete ou a legalidade completa do saque.
O relatório `relatorio-2.pdf` é atribuído a Saulo Bortolon conforme sua capa. A
nova redação não atribui ao aluno autoria do código ou das fontes fornecidas.

As referências locais, a extração de equações e as reproduções são independentes
dos resultados do piloto de outubro. Os artigos anteriores não foram reescritos.

## Correspondência com a Seção 11 do notebook

| Orientação | Implementação no artigo | Limite |
|---|---|---|
| Escolher vídeo real | Tutorial de Ma Lin, canal PingSunday EmRatThich; URL e trecho em `video_referencia.json` | Escolhido nesta redação; o usuário não havia escolhido um vídeo |
| Extrair observáveis | Quatro posições aproximadas da bola na imagem, entre 27,1 e 27,8 s de reprodução | ±8 px de tolerância visual e ±0,1 s conservador; sem homografia ou escala de câmera lenta |
| Contar quiques, identificar reversão e estimar velocidade | Recuo aparente de cerca de 60 px identificado; falta de contagem e velocidade métrica documentada | Não inventa contatos ocultos por legenda/enquadramento nem equipara pixels a metros |
| Propor estado e justificativa | Estado da célula 32 e dois controles; condição ideal de rolamento derivada | Estado herdado e proposto, sem ajuste inverso ao vídeo |
| Simular e comparar | CSVs por impacto, três gráficos no artigo e curvas de trajetória | Comparação visual em painéis distintos, não erro quantitativo vídeo–modelo |
| Discutir divergências | Escalas, parâmetros, regularização, encadeamento do contato, portais e limites físicos | Não declara validação empírica do simulador |
| Desafio opcional da raquete | Mantido como continuação | Não executado; `sequencer.py` não veio nos dois arquivos novos |

O artigo contém os itens do relatório proposto, mas **a comparação quantitativa
com um saque real permanece incompleta**: número total de quiques, velocidade em
m/s e spin não foram extraídos com segurança. O aluno deve revisar as anotações
visuais e ampliar a observação antes de apresentar reconstrução métrica do saque.

## Evidências e fontes

Consulta em **03/12/2026**. `verified` significa verificação no alcance indicado;
não certifica todas as afirmações da fonte.

| ID | Afirmação / uso | Estado | Fonte e alcance |
|---|---|---|---|
| E1 | Orientações do exercício e funções numéricas | `verified` | `../../saques_artisticos_matematica(1).ipynb`, 44 células; célula 43 contém o enunciado |
| E2 | Etapa de saques artísticos e atribuição do relatório | `source-claim` | `../../relatorio-2.pdf`, 7 páginas; texto local lido com `pdftotext`; capa identifica Saulo Bortolon |
| E3 | Vídeo de referência e retorno projetado | `verified` no alcance visual | [Tutorial no YouTube](https://www.youtube.com/watch?v=J7gJwbsXEFM); metadados obtidos e quadros examinados; anotações manuais são aproximadas |
| E4 | Existência de estudo do ghost serve em 2019 | `verified` quanto a título/autores/resumo indexado | [Mohammed, Lakhan e Comissiong](https://www.iaeng.org/publication/WCE2019/WCE2019_pp36-41.pdf); título correto é **A Mathematical Model for the Table Tennis Ma Lin Ghost Serve**, diferente do título nos dois arquivos fornecidos. Não foi possível obter o texto integral nesta consulta |
| E5 | Modelo dissipativo de contato de Hunt–Crossley | `verified` quanto ao registro e resumo | [Hunt e Crossley, 1975](https://doi.org/10.1115/1.3423596), ASME, 42(2), 440–445; não atribui ao artigo todos os detalhes da implementação |
| E6 | Referência RKMK | `source-claim` dos materiais locais | [Sveier et al., 2019](https://doi.org/10.2514/1.G004578); mantida a bibliografia anterior, sem nova leitura integral |
| E7 | Números das tabelas, duração e refinamento | `verified` computacionalmente | `resultados/*.csv`, `resumo.json`, `manifesto.json`; produzidos pelo executor atual |
| E8 | Necessidade universal de vários quiques | Contradita pelo teste local | `resumo.json`, `reversao_um_quique`; entrada `v=(0.15,0,-3)`, `w=(0,-500,0)` dá `vx_saida≈-1.1247` m/s |
| E9 | Saída lateral perto da rede demonstrada no exemplo de seis eventos | `unknown` / não demonstrada | Na janela reproduzida, todos os impactos continuam na mesa e `abs(y6)≈0.344<0.7625` m |
| E10 | Relação de rolamento e limite de impulso | `inference` / derivação explícita | Equações do artigo a partir de impulso e inércia de casca esférica; hipóteses planas declaradas |
| E11 | Correspondência exata do código com modelo de Rémond | `unknown` | Fontes novas não trazem identificação bibliográfica suficiente; não foi inventada uma referência |

O vídeo é tutorial/republicação, não um experimento controlado. Sua descrição
não é usada como evidência de velocidades ou parâmetros físicos. Os dois
arquivos fornecidos também não são duas validações independentes: apresentam
o mesmo arcabouço e exemplos relacionados.

## Correções de interpretação incorporadas

- O estado da célula 32 tem `vz=-1`: é **pré-impacto**, apesar do comentário
  original dizer “logo após um quique”.
- O notebook imprime `vv[-1,0]`, velocidade **antes** do contato. Registramos as
  duas velocidades; a primeira saída negativa é a do impacto 4, enquanto a
  primeira entrada negativa aparece no evento 5.
- A necessidade de vários quiques não decorre apenas de duração submilissegundo.
  Um teste adicional do mesmo modelo encontra reversão no primeiro impacto.
- A bisseção ajusta `cN`; `kN` e `n` são fixados. Isso não é calibração simultânea
  dos dois coeficientes a partir de medições.
- O atrito dinâmico implementado na mesa é `mu_k=0.22`, enquanto `mu_s=0.25`.
  O código regulariza baixas velocidades, sem aderência estática exata.
- O expoente `n=1.3` não é o hertziano clássico `1.5`. A geometria de raio
  `sqrt(R*delta)` não transforma pressão uniforme em distribuição hertziana.
- A atualização de quaternion é à esquerda, com velocidade angular no mundo;
  o texto não repete sem ressalvas a fórmula à direita do notebook.
- Não foram reproduzidas as alegações de novidade tática nem de saída lateral
  perto da rede como se tivessem sido demonstradas nesta janela.

Os arquivos novos de origem foram preservados, sem edições.

## Reprodução

Na pasta `periodo-8/MCD`:

```bash
.venv/bin/python trab/ping-pong/artigos/opcao_04_saques_artisticos/reproduzir.py
```

O script usa NumPy e Matplotlib, carrega somente as seis células numéricas
explicitamente selecionadas e não depende do caminho `/home/claude/saque_artistico`.
Executa três trajetórias de seis eventos, quatro comparações de atrito, nove
impactos de duração, um caso de reversão imediata e o refinamento misto.
Recria os CSVs, NPZs, gráficos e manifesto; não altera o notebook original.
O wrapper original descarta posição e duração no reinício do voo, limite
explicitado no artigo. Não foi corrigido silenciosamente para essa reprodução.

Para recompilar somente o artigo 4, dentro desta pasta:

```bash
pdflatex -interaction=nonstopmode -halt-on-error artigo.tex
pdflatex -interaction=nonstopmode -halt-on-error artigo.tex
```

O script `../compilar.sh` também inclui a opção 4. As três figuras citadas no
PDF são geradas pelo executor; `saturacao.pdf` é uma figura complementar,
enquanto a tabela de saturação é apresentada no artigo.

### Rastreabilidade do vídeo

A cópia de inspeção foi obtida temporariamente com `yt-dlp`, formato `134`.
O vídeo e os quadros não foram incluídos no repositório; metadados selecionados,
hash do vídeo e anotações próprias ficam em `video_referencia.json` e
`observacoes_video.csv`. Não são armazenados URLs temporários assinados.
Os quadros foram amostrados com FFmpeg, a partir de 27 s, a 10 quadros/s; quatro
amostras foram ampliadas para leitura manual. É possível repetir a leitura
com uma cópia de inspeção equivalente, respeitando edição e resolução.
`yt-dlp` e `imageio-ffmpeg` foram instalados no ambiente local apenas para esta
inspeção; não são dependências para reproduzir os cálculos a partir das anotações.

## Verificação e próximo passo

- Executor concluído sem exceções; a saída registra calibração e refinamento.
- PDF compilado em duas passagens; referências cruzadas e citações resolvidas.
- Tabelas conferidas contra os CSVs; gráficos inspecionados no PDF.
- Hashes dos materiais de origem preservados no manifesto.

Antes de uma entrega quantitativa: escolher um trecho de melhor visibilidade,
confirmar a escala de câmera lenta, calibrar a mesa e marcar os impactos;
depois ajustar parâmetros e comparar com observações que não participaram do
ajuste. Autoria do novo texto, adequação ao formato da disciplina e interpretações
físicas devem ser revisadas pelo aluno. A redação não presume regras adicionais
fornecidas pelo professor além da Seção 11.
