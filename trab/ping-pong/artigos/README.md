# Três caminhos para o artigo de MCD

Versões redigidas em **27/10/2026**, com os resultados locais do piloto de
25/10/2026. Os três textos são artigos completos preliminares, com resumo,
introdução, formulação/método, resultados, discussão, conclusão e referências.
São **alternativas de um mesmo trabalho da disciplina**, usando evidências em
comum, e não três pesquisas independentes.

## Onde está cada versão

| Opção | Texto e PDF | Escolhas e caminho de desenvolvimento |
| --- | --- | --- |
| 1 — Precisão e esforço | [LaTeX](opcao_01_precisao_esforco/artigo.tex) · [PDF](opcao_01_precisao_esforco/artigo.pdf) | [Decisões e próximos passos](opcao_01_precisao_esforco/ESCOLHAS_E_CAMINHO.md) |
| 2 — Métodos numéricos | [LaTeX](opcao_02_metodos_numericos/artigo.tex) · [PDF](opcao_02_metodos_numericos/artigo.pdf) | [Decisões e próximos passos](opcao_02_metodos_numericos/ESCOLHAS_E_CAMINHO.md) |
| 3 — Verificação e consistência | [LaTeX](opcao_03_verificacao_consistencia/artigo.tex) · [PDF](opcao_03_verificacao_consistencia/artigo.pdf) | [Decisões e próximos passos](opcao_03_verificacao_consistencia/ESCOLHAS_E_CAMINHO.md) |

## Como escolher

| Critério | Opção 1 | Opção 2 | Opção 3 |
| --- | --- | --- | --- |
| Pergunta central | Qual o compromisso entre precisão e esforço de busca? | Como os métodos matemáticos se articulam no simulador? | O que está numericamente verificado e fisicamente consistente? |
| Resultado principal | Menos avaliações até primeira solução viável; menor erro com orçamento completo | Convergência de atitude, efeito do braço/punho e aplicação da busca | Contraexemplo de contato e derivação dos acoplamentos |
| Conteúdo de MCD enfatizado | Otimização e análise experimental | EDOs, rotações, integração e otimização | Modelagem, álgebra e verificação |
| Evidência central | 18 buscas e refinamento de saída | Atitude, nove impactos e buscas | Referência de atitude, sensibilidade e teste pontual de contato |
| Principal limite | Resultados condicionados a contato inconsistente e cenário único | Amplitude pode diluir a pergunta | Escopo de auditoria precisa ser aceito pelo professor |
| Trabalho para uma conclusão física sobre golpes | Revisar modelo e repetir campanha | Revisar contato e repetir os ensaios afetados | Não faz essa conclusão; correção seria continuação |

**Recomendação editorial:** a opção 1 é a mais direta para um artigo de comparação
de busca; a opção 2 funciona melhor se a avaliação da disciplina valorizar a
integração dos conteúdos; a opção 3 está mais alinhada à evidência disponível
agora, pois transforma a inconsistência encontrada em objeto de investigação.
Isso é julgamento editorial, não uma exigência conhecida do professor.

## Escolhas comuns aos três textos

1. **Formato:** LaTeX em uma coluna, A4, 11 pt, com apresentação genérica. Não foi
   presumido modelo SBC, ABNT ou limite de páginas, pois não foram fornecidos.
2. **Autoria:** consta apenas a identificação institucional da disciplina. Nomes,
   turma, professor e origem dos notebooks devem ser preenchidos/conferidos pelo
   aluno; acesso ao repositório não comprova autoria individual do simulador.
3. **Idioma:** português, com resumo e palavras-chave. Abstract em inglês não foi
   incluído por não haver exigência informada; poderá ser acrescentado após a
   escolha do texto e revisão do resumo definitivo.
4. **Estado:** artigos preliminares, não submissões finalizadas. A condição do
   contato aparece no resumo, no corpo e na discussão, sem ocultar seu efeito.
5. **Dados:** nenhum resultado foi inventado e nenhuma nova busca foi executada
   para a redação. Dados do piloto foram relidos e seus hashes foram conferidos.
6. **Recorte:** interceptação fixa, uma entrada de bola, sem braço robótico,
   validação física ou aprendizado de máquina. Não foi adicionada uma rede
   neural apenas por se tratar de MCD.
7. **Precisão:** as tabelas de busca arredondam medianas para duas casas decimais;
   os arquivos de origem preservam os valores completos. As porcentagens da
   opção 1 são razões entre medianas, não uma inferência estatística.
8. **Citações:** referências bibliográficas compartilhadas em
   [referencias.tex](referencias.tex), com ligações para as fontes. O alcance da
   consulta está no [mapa de evidências](FONTES_E_EVIDENCIAS.md).
9. **Independência dos enfoques:** resultados podem se repetir porque a base é a
   mesma; a pergunta, a hierarquia de evidências, a discussão e a conclusão mudam.

## Percurso já concluído

Notebooks originais → executores do piloto → registros por semente → tabelas de
agregação e verificações → três recortes de artigo → documentos de escolha.

O estado-base consultado para o simulador é o commit `afb9a4c`. Esse identificador
não é um commit dos novos artigos. Os manifestos dos pilotos coincidem com os
hashes dos arquivos-fonte atuais consultados nesta redação. O histórico anterior
de organização não foi usado como substituto dos dados presentes.

## Compilar e conferir

Na pasta `periodo-8/MCD/trab/ping-pong/artigos`:

```bash
bash compilar.sh
```

São necessárias as dependências LaTeX do preâmbulo, incluindo português no
Babel, Latin Modern, AMSMath, Booktabs, Graphicx, Microtype e Hyperref. O script
executa duas passagens de `pdflatex` por opção. Cada PDF é produzido ao lado de
seu `.tex`; auxiliares e logs são ignorados pelo Git. O artigo 1 usa a figura
PDF existente em `../resultados/resumo_2026-10-25/piloto.pdf`.

Editar o `.tex` da opção escolhida altera o texto; editar `preambulo.tex` ou
`referencias.tex` afeta as três versões. Não editar o PDF como fonte.

## Caminho até a entrega

1. Escolher **um** enfoque e conferir o escopo com o professor.
2. Confirmar autoria/origem dos materiais e regras de assistência por IA.
3. Executar o caminho específico da opção escolhida, mantendo separadas as
   etapas já realizadas e as propostas.
4. Adaptar ao modelo e ao limite de páginas exigidos, se houver.
5. Revisar equações, interpretação, citações e texto pelo aluno; recompilar.

Os documentos de escolha detalham o que falta para cada enfoque. Nenhuma etapa
futura foi promovida a resultado experimental nos manuscritos.
