# Opção 2 — Aplicação de métodos numéricos

## Arquivos e argumento

- [Artigo editável](artigo.tex) e [PDF](artigo.pdf).
- Pergunta: como integração, contato e otimização se articulam e quais evidências
  sustentam cada componente do simulador?
- Argumento: a aplicação conecta conteúdos de MCD e permite verificar cada camada
  com um diagnóstico adequado; as camadas não se validam mutuamente.
- Alcance: estudo didático computacional, sem novo integrador ou controle robótico.

## Escolhas documentadas

| ID | Escolha | Justificativa e consequência |
| --- | --- | --- |
| O2-01 | Organizar por translação, atitude, contato e busca | Torna explícito qual objeto matemático cada método trata |
| O2-02 | Escrever a convenção de quaternion | Escalar primeiro, velocidade angular no mundo e produto à esquerda; evita ambiguidade de sinais e referenciais |
| O2-03 | Usar teste não colinear de velocidade angular | O voo usa spin constante; uma condição variável permite avaliar a atitude em caso não trivial |
| O2-04 | Usar DOP853 como referência numérica | É independente do passo RKMK implementado, mas não é solução exata; as tolerâncias são declaradas |
| O2-05 | Mostrar ordem observada e erro angular | Norma unitária é imposta por normalização e não basta para verificar precisão |
| O2-06 | Usar os nove impactos para distinguir normal e direção de voo | A invariância implementada se refere à normal; projeções na direção de voo podem mudar |
| O2-07 | Manter a busca como aplicação final | Mostra o uso do simulador em um problema inverso sem transformar o texto em revisão ampla de robótica |
| O2-08 | Não atribuir melhor pouso ao RKMK | A atitude não entra na força do voo e não foi feita comparação de integradores para pouso |

## Caminho entre pergunta e evidência

Definir estado e equações → identificar espaços vetoriais e rotações → verificar
atitude contra referência → variar condições no instante do impacto → aplicar
busca de parâmetros → discutir o que cada resultado realmente mede.

Evidências: [verificações de atitude](../../resultados/piloto_2026-10-25/verificacoes.json),
[nove impactos](../../resultados/impactos_2026-10-25/impactos.json) e
[buscas agregadas](../../resultados/resumo_2026-10-25/resumo.csv).
A verificação RKMK carrega o núcleo do notebook 03; ela não constitui execução
integral do notebook 01, suas animações e seu laço de referência extenso.

## O que está concluído

Referência constante de atitude; referência variável com quatro passos; nove
impactos; comparação das buscas e refinamento do voo de saída. O texto completo
preliminar está escrito com equações e resultados de cada camada.

## Caminho para fortalecer esta opção

1. Confirmar com o professor se o enfoque de integração dos conteúdos atende ao
   objetivo do artigo; reduzir detalhes da busca se houver limite de páginas.
2. Revisar o contato e repetir os impactos e buscas afetados.
3. Recalcular a referência de atitude com tolerâncias mais restritas ou outra
   referência independente, caso se queira discutir o piso de erro.
4. Se houver uma pergunta comparativa, medir RKMK, exponencial para spin constante
   e outro integrador com critérios justos de precisão e custo; isso é extensão,
   não experimento já realizado.
5. Considerar eventos com localização mais precisa antes de discutir ordem do
   erro de pouso. Não transportar automaticamente a ordem do voo para eventos.
6. Consolidar uma conclusão centrada nas relações matemáticas verificadas,
   mantendo a separação entre atitude, translação e validação física.

## O que não prometer com esta versão

Não há demonstração de que RKMK reduz o erro do alvo, solução exata para o caso
variável, comparação de integradores, chop completo, calibração aerodinâmica,
trajetória de braço ou validação com bola real. Variações de spin são aplicadas
no contato com velocidade de entrada fixa, não durante toda a chegada.
