# Saques replicados — resposta ao "último trabalho"

Referência: notebook `saques_artisticos_matematica(1).ipynb` do prof. Saulo
Bortolon (post de 03/12/2026; usamos também a versão posterior de 45 células,
[`materiais_classroom/saques_artisticos_matematica_v45.ipynb`](../../../../materiais_classroom/saques_artisticos_matematica_v45.ipynb))
e `saque_craig_interativo.ipynb` (post de 05/12/2026).

Legenda: ✔ replicado · ◐ replicado em parte · ✘ não replicado.

## Mensagem para enviar no Classroom

> Professor, segue o que conseguimos replicar do notebook de saques. Replicamos
> numericamente todas as seções executáveis (17 de 19 células de código, 12 de 12
> saídas impressas idênticas), incluindo o saque fantasma (reversão do avanço por
> backspin), o fantasma com deriva lateral e os três saques da Seção 9 (topspin,
> backspin e sidespin, com GIFs). Os portais da Seção 7 não rodaram porque o módulo
> `sequencer` não veio com o material. Na Seção 11 ajustamos o estado da bola a 4
> pontos de um vídeo do saque fantasma de Ma Lin: os dados preferem backspin, mas não
> medem o spin. Com o notebook Craig reproduzimos os alvos de 25°, 30° e 35° e geramos
> três saques novos; o fantasma não aparece no mapa linear do Craig. Detalhes e
> arquivos: trab/ping-pong/artigos/opcao_04_saques_artisticos/ no repositório.

## Notebook de saques artísticos (versão de 45 células)

Reprodução célula a célula com [`reproduzir_v45.py`](reproduzir_v45.py): executa as
células na ordem do arquivo e compara cada número impresso com a saída gravada
pelo professor ([`resultados_v45/comparacao_saidas.json`](resultados_v45/comparacao_saidas.json)).

| Seção / efeito | | Evidência | Resultado |
|---|---|---|---|
| 1–2. Quaternions e RKMK4 | ✔ | `comparacao_saidas.json` (células 2, 4) | saídas idênticas |
| 4. Voo com arrasto e Magnus | ✔ | célula 7 | saída idêntica |
| 5.1–5.2. Mapa linear; spin em torno da normal não desvia no quique | ✔ | células 9, 11 | saídas idênticas |
| 5.3. Contato não linear (Hunt–Crossley + Coulomb), calibração e saturação | ✔ | células 13, 15, 17; `reproduzir.py` | $e$ = 0,93 (mesa) e 0,85 (raquete) recuperados; atrito satura |
| 5.4. Mergulho com giro ao longo do voo gera desvio lateral | ✔ | célula 19 | saída idêntica |
| 6. **Saque fantasma** (backspin inverte o avanço) | ✔ | célula 22; [`resultados/resumo.json`](resultados/resumo.json); artigo, "Reversão e deriva lateral" | reversão em um quique: $v_x$ de +0,15 para −1,1247 m/s; backspin puro inverte após o 4º impacto e chega a −0,866 m/s no 6º |
| 6.1. Duração do contato quase independente da velocidade | ✔ | célula 25; `resumo.json` | expoente ajustado −0,1227 (teórico −0,1304) |
| 7. Portais geométricos e animação 3D | ✘ | células 28 e 30 | dependem do módulo `sequencer`, que não acompanha o notebook |
| 8. **Fantasma com efeito lateral** | ✔ | célula 32; artigo, tabela do cenário misto | 1ª inversão de $v_x$ no evento 4 (+0,341 → −0,0356 m/s); deriva lateral $\lvert y_6\rvert$ = 0,344 m |
| 9. **Topspin, backspin e sidespin** (com vídeo) | ✔ | células 35–40; [`resultados_v45/secao9_metricas.json`](resultados_v45/secao9_metricas.json), GIFs em `resultados_v45/` | saídas idênticas; o sidespin desvia o 2º quique para $y$ = −0,324 m; GIFs `saque_topspin.gif`, `saque_backspin.gif`, `saque_sidespin.gif` |
| 11. Exercício: vídeo → observáveis → estado → simulação → comparação | ◐ | [`secao11_comparacao_video.ipynb`](secao11_comparacao_video.ipynb), [`resultados_secao11/`](resultados_secao11/), artigo, "Comparação quantitativa com os quatro pontos do vídeo" | vídeo: [tutorial do saque fantasma de Ma Lin](https://www.youtube.com/watch?v=J7gJwbsXEFM), 4 pontos (±8 px). Backspin do notebook: RMS 7,24 px; sem spin: 9,57 px; estado ajustado: RMS 1,50 px, mas $\omega_y$ não identificável (±2,34·10³ rad/s). Não há contagem de quiques nem medida métrica |
| Guia de vídeos em câmera lenta (célula 44, só na versão de 45 células) | — | — | texto de referência, sem cálculo |

## Notebook Craig (`saque_craig_interativo.ipynb`)

| Saque | | Evidência | Resultado |
|---|---|---|---|
| Alvos padrão do professor, contato a 25°, 30° e 35° | ✔ | [`reproduzir_craig.py`](reproduzir_craig.py), [`resultados_craig/angulos.csv`](resultados_craig/angulos.csv) | raquete 16,06 / 17,10 / 18,20 m/s; backspin em eixos da mesa 30,75 / 38,81 / 47,17 rot/s; **alinhado ao voo 36,26 / 45,37 / 54,76 rot/s** (a 30°: 285,1 rad/s) |
| Sensibilidade: mapa consistente $k_\omega=1{,}5\,k_v$ | ✔ | [`resultados_craig/sensibilidade_k_omega.csv`](resultados_craig/sensibilidade_k_omega.csv) | com a raquete consistente, os alvos exigem 19,05 / 20,86 / 22,86 m/s e 62,36 / 80,37 / 100,20 rot/s alinhados ao voo |
| Novo 1: curto, dois quiques do lado adversário | ✔ | [`saques_novos/curto_dois_quiques.gif`](saques_novos/curto_dois_quiques.gif), [`reproduzir_saques_novos.py`](reproduzir_saques_novos.py) | raquete 10,87 m/s; 41,2 rot/s de backspin; 2º quique 37 cm após a rede; 3º contato ainda na mesa adversária |
| Novo 2: sidespin para o canto aberto | ✔ | [`saques_novos/lateral_canto.gif`](saques_novos/lateral_canto.gif) | contato lateral (azimute 60°); 102,6 rot/s de spin vertical; curva lateral de 12,1 cm; 2º quique a 11 cm da lateral |
| Novo 3: fantasma no modelo Craig | ✘ | [`saques_novos/fantasma_retorno.gif`](saques_novos/fantasma_retorno.gif), [`saques_novos/parametros_resultados.json`](saques_novos/parametros_resultados.json) | a evolução diferencial não achou reversão no mapa linear: o melhor saque quase para depois do 2º quique ($v_x$ = +0,22 m/s). A reversão só aparece no contato não linear da Seção 6 |

## Limites

- Os saques novos e os alvos do Craig são escolhas nossas e do notebook, não
  medidas de um saque real; validade só pelo critério geométrico do notebook.
- O mapa linear do Craig usa $k_\omega=k_v$ (resíduo de 1/3 no impulso angular
  de uma casca esférica); a sensibilidade acima mostra o efeito.
- A comparação com vídeo usa 4 pontos lidos à mão, sem calibração de câmera e
  com câmera lenta não confirmada.
