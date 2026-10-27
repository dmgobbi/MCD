# Opção 1 — Precisão e esforço computacional

## Arquivos e argumento

- [Artigo editável](artigo.tex) e [PDF](artigo.pdf).
- Pergunta: como o aperto conjunto das tolerâncias e a política de parada se
  relacionam com o esforço de busca e a precisão do pouso?
- Argumento: no piloto, suficiência geométrica foi obtida antes do orçamento
  completo; continuar a busca melhorou o erro de pouso mediano.
- Alcance: comparação numérica condicional ao simulador, sem conclusão de
  desempenho físico ou de superioridade geral do algoritmo.

## Escolhas documentadas

| ID | Escolha | Justificativa e consequência |
| --- | --- | --- |
| O1-01 | Colocar o número de avaliações no centro da análise | É uma medida diretamente registrada; tempo inclui duas simulações por chamada e depende do ambiente |
| O1-02 | Comparar duas políticas no mesmo mapa v2 | Evita misturar mudança de dimensionalidade e contato, como ocorreria ao comparar diretamente notebooks 02 e 03 |
| O1-03 | Manter mesma semente e limites em cada par | A comparação compartilha o prefixo da busca; 18 execuções equivalem a nove pares, não 18 réplicas independentes |
| O1-04 | Mostrar erro de pouso além de viabilidade | Não confundir “entrou no alvo” com “atingiu o centro do alvo” |
| O1-05 | Reportar pares de tolerâncias | T2 e T3 variaram juntos; não há efeito individual identificado |
| O1-06 | Explicar o efeito dos raios no custo | Eles normalizam as distâncias e também alteram o equilíbrio com penalidades; não é somente mudança de aceitação |
| O1-07 | Manter a inconsistência de contato na discussão | A comparação computacional existe, mas os golpes não são previsões físicas validadas |
| O1-08 | Usar tabela e figura do piloto | A figura mostra medianas e quartis; com três sementes, não é evidência de uma lei de comportamento contínua |

## Caminho entre pergunta e evidência

Definir portais e limites → fixar cenário e mapa → executar políticas pareadas
→ congelar parâmetros finais → refinar voo de saída → comparar avaliações,
erros e viabilidade → interpretar o compromisso condicionado ao modelo.

Evidências: [resumo.csv](../../resultados/resumo_2026-10-25/resumo.csv),
[dados centrais por execução](../../resultados/piloto_2026-10-25/execucoes.jsonl),
[sensibilidade](../../resultados/resumo_2026-10-25/sensibilidade.json) e
[teste de contato](../../resultados/piloto_2026-10-25/verificacoes.json).
As demais tolerâncias têm diretórios próprios `piloto_2026-10-25_estreito` e
`piloto_2026-10-25_amplo`, também utilizados na tabela agregada.

## O que está concluído

18 buscas; três sementes por condição; cinco passos de saída por solução;
tabelas, figura e análise descritiva. O artigo completo preliminar está escrito
e usa exclusivamente esses dados. A redução percentual foi calculada a partir
das medianas, sem teste de significância ou cálculo de poder estatístico.

## Caminho para fortalecer esta opção

1. Revisar o mapa de contato, declarando impulso e momento de inércia, e guardar
   os resultados antigos como piloto da versão anterior.
2. Definir se o custo deve ficar fixo ao variar tolerâncias. Para estudar apenas
   a aceitação, separar explicitamente esses dois mecanismos.
3. Congelar o novo modelo e repetir as duas políticas com o mesmo orçamento.
4. Ampliar para pelo menos 20 sementes como escolha prática, sem apresentar esse
   número como garantia estatística; incluir alvos e entradas adicionais.
5. Cruzar T2 e T3 em uma grade 3 × 3 se o objetivo for separar seus efeitos.
6. Reportar resultados pareados, falhas, quartis e intervalos de sucesso; só então
   substituir as tabelas do piloto e atualizar resumo e conclusão.

## O que não prometer com esta versão

Não há tempo real demonstrado, alcance de braço, robustez a percepção, comparação
com um método robótico publicado, ótimo global certificado ou validação física.
A opção pode ser apresentada como piloto computacional se esse recorte for aceito
na disciplina. Uma conclusão sobre golpes fisicamente realizáveis exige a revisão.
