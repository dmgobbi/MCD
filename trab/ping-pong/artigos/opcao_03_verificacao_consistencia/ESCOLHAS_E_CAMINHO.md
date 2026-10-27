# Opção 3 — Verificação numérica e consistência física

## Arquivos e argumento

- [Artigo editável](artigo.tex) e [PDF](artigo.pdf).
- Pergunta: quais componentes do simulador têm evidência de precisão numérica e
  quais condições necessárias de contato são ou não atendidas?
- Argumento: os testes positivos de integração coexistem com um contraexemplo
  de contato; refinar o passo não corrige uma lei de impacto inconsistente.
- Alcance: auditoria do código local sob hipóteses declaradas, sem contestar
  resultados físicos publicados ou afirmar validação empírica.

## Escolhas documentadas

| ID | Escolha | Justificativa e consequência |
| --- | --- | --- |
| O3-01 | Tornar a inconsistência o objeto principal | O resultado negativo é sustentado por teste registrado e derivação algébrica |
| O3-02 | Separar verificação, consistência e validação | Uma solução estável numericamente não comprova fidelidade à realidade |
| O3-03 | Usar superfície parada e normal +z | Elimina movimento da raquete e mudanças de referencial do contraexemplo |
| O3-04 | Declarar impulso pontual sem binário independente | É a hipótese específica na qual a transferência de spin pode ser confrontada com o impulso linear |
| O3-05 | Derivar a substituição centro → ponto | Explica por que reutilizar as matrizes altera os acoplamentos, em vez de apenas reportar números diferentes |
| O3-06 | Examinar v1 também | A diferença em relação a v2 não torna o mapa original correto; a inércia precisa ser compatível com os coeficientes |
| O3-07 | Não exigir energia da bola constante em golpe com raquete móvel | A raquete pode realizar trabalho; o teste principal usa relações de impulso |
| O3-08 | Manter a correção como trabalho futuro | Nenhum mapa corrigido foi implementado ou validado nesta redação |

## Caminho entre pergunta e evidência

Identificar hipóteses → verificar integrador → refinar diagnósticos → construir
caso de impacto simples → confrontar momentos linear e angular → derivar o efeito
da mudança de variável → formular condições para a revisão do contato.

Evidências numéricas: [teste de contato e atitude](../../resultados/piloto_2026-10-25/verificacoes.json),
[sensibilidade](../../resultados/resumo_2026-10-25/sensibilidade.json) e
[impactos controlados](../../resultados/impactos_2026-10-25/impactos.json).
Evidência de implementação: células 5 e 24 do [notebook 03](../../03_quique_alvo_trajeto.ipynb),
com índices contados a partir de zero.

## Derivações acrescentadas na redação

Estas são análises do código, não uma nova campanha de simulação:

- Para contato em `r = -R n`, um impulso `J` precisa satisfazer
  `m Δv = J` e `I Δω = r × J`, na hipótese de esfera rígida isotrópica.
- No par tangencial `(v_x, ω_y)`, a substituição de velocidade do centro pela
  velocidade do ponto nas matrizes atuais resulta em
  `v_x+ = (1-k_v+k_ω) v_x- + 2R(k_v-k_ω) ω_y-`.
- Com `k_v = k_ω`, a velocidade tangencial do centro fica inalterada, embora o
  mapa ainda possa gerar spin. O contraexemplo verifica esse comportamento.
- Para v1, a condição necessária de impulso é `I k_ω = m R² k_v`; coeficientes
  iguais não correspondem às inércias usuais de esfera maciça ou casca fina.

Essas identidades delimitam a hipótese examinada; não descrevem todos os
contatos deformáveis possíveis nem constituem uma calibração de borracha.

## Caminho para consolidar esta opção

1. Revisar a derivação, os sinais e os referenciais com o professor; confirmar
   se auditoria matemática do simulador é um escopo adequado à disciplina.
2. Confirmar a origem dos mapas e das referências dos notebooks, atribuindo o
   problema demonstrado à implementação examinada.
3. Manter o artigo centrado no diagnóstico se não houver tempo para corrigir.
   A conclusão não exige alegar um novo simulador ou desempenho físico de golpes.
4. Se houver extensão, declarar inércia, restituição e lei tangencial; calcular
   um impulso e usá-lo consistentemente nas atualizações de centro e spin.
5. Verificar casos normais/tangenciais, transformação de referenciais e balanços
   de impulso. Considerar trabalho da raquete ao analisar energia.
6. Repetir o piloto somente após congelar a nova implementação; uma validação
   empírica exigirá ainda dados físicos próprios.

## O que não prometer com esta versão

Não há correção já implementada, invalidação de artigos externos, certificação
completa do simulador, erro medido contra bola real ou prova de que os resultados
otimizados representam golpes executáveis. O resultado central é a incompatibilidade
local entre a formulação de contato declarada e a saída calculada.
