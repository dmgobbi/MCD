# Fontes, evidências e limites de atribuição

Consulta para esta redação: **27/10/2026**. Pergunta editorial: quais afirmações
podem sustentar três recortes de artigo da disciplina com os artefatos existentes?
Critérios: evidência rastreável, coerência com a pergunta, distinção entre
observação e interpretação, reprodução local e ausência de resultados futuros
apresentados como concluídos. Não foram atribuídos pesos ou escores aos critérios.

## Fontes externas

| ID | Fonte primária e publicação | Afirmação sustentada | Estado e limite da consulta |
| --- | --- | --- | --- |
| F1 | [Koç, Maeda e Peters, 2018 — texto dos autores](https://www.ias.informatik.tu-darmstadt.de/uploads/Publications/Online_optimal_trajectory_generation.pdf), [DOI](https://doi.org/10.1016/j.robot.2018.03.012) | O problema de geração de golpes tem formulação de controle ótimo que inclui tempo/trajetória e contexto robótico | `verified`: texto acessível; usado como contexto, sem comparação de desempenho com o código local |
| F2 | [Sveier, Sjøberg e Egeland, 2019 — DOI](https://doi.org/10.2514/1.G004578), [publicações do coautor na NTNU](https://www.ntnu.edu/employees/oe) | Existência e referência bibliográfica do trabalho de integração RKMK para quaternions | `verified` quanto ao registro bibliográfico; o DOI não abriu nesta ferramenta e não se alegou nova leitura integral do artigo. Fórmulas dos manuscritos foram conferidas no código local; o teste local é evidência separada |
| F3 | [SciPy — differential_evolution](https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.differential_evolution.html) | API do otimizador, configuração de população e orçamento | `verified`: documentação oficial consultada. A página corrente identificou manual 1.18.0; o manifesto local registra SciPy 1.18.1. A chamada realmente usada está preservada no executor |
| F4 | [SciPy — solve_ivp](https://docs.scipy.org/doc/scipy/reference/generated/scipy.integrate.solve_ivp.html) | DOP853 como método disponível para construir referência numérica | `verified`: documentação oficial consultada; tolerâncias e referência efetiva foram lidas no executor local, não inferidas da documentação |
| F5 | [Nakashima et al., 2010 — registro institucional](https://nagoya.repo.nii.ac.jp/records/12580) | Referência histórica citada pelos notebooks sobre contato com atrito/elasticidade | `unknown` quanto à correspondência das matrizes locais com as equações publicadas. Acesso direto retornou HTTP 429; resultado institucional indexado foi localizado. Não foi usado para declarar coeficientes locais calibrados nem para atribuir ao artigo a inconsistência encontrada |

Todas as fontes desta tabela foram verificadas/tentadas em 27/10/2026. A revisão
não é sistemática nem pretende estabelecer novidade do trabalho. F5 permanece
fora da bibliografia compartilhada dos artigos enquanto a atribuição das matrizes
não for conferida. A fonte recente sobre tolerância a erros, mencionada no README
do piloto, também não foi usada como base de resultados ou comparação nesta redação.

## Evidência local

Os caminhos abaixo são relativos a `trab/ping-pong`.

| ID | Afirmação | Estado | Artefato e alcance |
| --- | --- | --- | --- |
| L1 | Foram registradas 18 buscas, três sementes por condição e duas políticas | `verified` | `resultados/piloto_2026-10-25*/execucoes.jsonl` e manifestos; nove pares, não 18 réplicas independentes |
| L2 | Medianas de avaliações 215/105/105 contra 400 e erros de pouso tabelados | `verified` | `resultados/resumo_2026-10-25/resumo.csv`; números das tabelas arredondados |
| L3 | Todas as soluções finais foram geometricamente viáveis em passo fino | `verified` | Campos `fine.success` dos registros; 3/3 por condição, sem inferência de sucesso real |
| L4 | A maior alteração dos três diagnósticos foi aproximadamente 0.030 mm | `verified` | `convergencia.csv` por busca e `resumo_2026-10-25/sensibilidade.json`; compara malhas de saída, não toda a chegada |
| L5 | Erros angulares diminuíram por fatores próximos de 16 | `verified` | `piloto_2026-10-25/verificacoes.json`; ordem observada calculada com `log2(e(h)/e(h/2))` e arredondada no texto |
| L6 | Norma unitária após normalização não basta para verificar precisão | `inference` | Normalização explícita no núcleo RKMK; a avaliação usa também erro angular contra referência |
| L7 | Os nove impactos distinguem invariância normal e projeção no voo | `verified` | `resultados/impactos_2026-10-25/impactos.json`; spin variado no contato com velocidade fixa |
| L8 | O mapa v2 gera spin no teste parado sem alteração de velocidade tangencial | `verified` | `verificacoes.json`, item `stationary_contact`, e célula 24 do notebook 03 |
| L9 | Essa saída é incompatível com impulso pontual sem binário independente | `inference` | Derivação explícita no artigo 3: `m Δv = J`, `I Δω = r × J`; hipótese de esfera rígida isotrópica |
| L10 | O mapa v1 precisa satisfazer `I k_ω = m R² k_v` sob as mesmas hipóteses | `inference` | Derivação a partir da célula 5 do notebook 03; condição necessária, sem calibração ou prova de suficiência |
| L11 | Os caminhos editoriais propostos atendem ao objetivo de MCD | `user-preference` para o contexto de disciplina; `inference` para a adequação de cada recorte | Usuário confirmou artigo para a disciplina; enunciado, formato, critérios de avaliação e prazo não foram fornecidos |

## Derivações e alegações novas

A opção 3 desenvolve a mudança de variável do centro para o ponto e a condição
de impulso/inércia. São análises desta redação sobre o código. Não foram
atribuídas a uma fonte externa nem apresentadas como resultado de um modelo
corrigido. A conferência de redação avalia a identidade tangencial em nove casos
pontuais adicionais; isso não é nova campanha de otimização ou validação empírica.
O registro está em [verificacao_redacao.json](verificacao_redacao.json).

## Pendências que podem mudar os textos

1. Evidência que requer revisão humana: sinais e hipóteses do contato,
   interpretação dos resultados, autoria e origem dos notebooks.
2. Verificação externa prioritária: conferir o modelo publicado de contato
   com seu texto completo antes de atribuir as matrizes locais a ele.
3. Dados faltantes: calibração física, outras bolas de entrada, replicação maior
   e restrições robóticas; nenhuma dessas evidências foi presumida.
4. Informação editorial faltante: modelo do professor, limite de páginas e
   regras de assistência por IA. Os PDFs atuais usam apresentação genérica.

Não há declaração de novo método, superioridade estatística, autoria individual
do simulador ou validação real. A redação permanece material para revisão pelo aluno.


## Atualização de 03/12/2026 — saques artísticos

A opção 4 tem [mapa próprio de evidências e escopo](opcao_04_saques_artisticos/ESCOLHAS_E_CAMINHO.md),
baseado nos dois arquivos novos, observações de vídeo e reproduções específicas
do contato não linear. As verificações e restrições do piloto de outubro acima
não foram promovidas a validação desse novo modelo.


## Revisão de 07/12/2026 — gesto da raquete no notebook Craig

A opção 4 foi atualizada com `saque_craig_interativo.ipynb`. O
[mapa da revisão](opcao_04_saques_artisticos/ESCOLHAS_E_CAMINHO.md) separa o
modelo linear de gesto/alvos da EDO não linear anterior. Resultados dos três
ângulos, recuperação de gesto, refinamento e teste de consistência de impulso
estão em `opcao_04_saques_artisticos/resultados_craig/`. Os alvos são prescritos;
a menção a calibração TT3D/ACE e a identificação com Craig não são tomadas
como validação empírica sem os dados correspondentes.
