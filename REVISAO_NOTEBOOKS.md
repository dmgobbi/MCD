# Revisão dos notebooks de MCD

> **Atualização (07/12/2026).** O exemplo externo `competitive_robot_table_tennis`
> citado abaixo não faz parte deste repositório (a pasta está no `.gitignore`).
> A integração com MuJoCo e os estados de bola da DeepMind foi feita em
> `trab/ping-pong/05_topspin_corrigido_mujoco.ipynb`; a atividade 2 está em
> `trab/ping-pong/04_quique_alvo_45graus.ipynb`. Ambos foram executados do início
> ao fim com saídas gravadas. O restante deste relatório descreve a revisão de 13/10/2026.

Data: 13/10/2026.

Foram encontrados **16 notebooks**: 15 cópias locais de estudo/trabalho e
1 exemplo do repositório externo `competitive_robot_table_tennis`.
**12 notebooks foram renomeados**, preservando seu nome e caminho originais
na célula inicial e nos metadados `mcd_provenance`.

## Resultado da verificação

| Grupo | Quantidade | Validação realizada |
|---|---:|---|
| Derivadas (incluindo o guia, essencialmente Markdown) | 5 | Todas as células de código executadas em kernel limpo |
| Tensores/otimização | 6 | Todas as células de código executadas em kernel limpo |
| HMM | 1 | Execução até a seção anterior ao gradiente JAX; testes numéricos específicos |
| Trabalho de tênis de mesa | 3 | Física, otimização e diagnósticos executados; animações omitidas |
| Exemplo externo MuJoCo | 1 | Formato Jupyter e sintaxe; execução não realizada |

**Os 16 notebooks passaram na validação de formato e sintaxe.** As execuções
realizadas terminaram sem exceções. Cada execução começou em um kernel novo e
usou diretório temporário, sem depender das saídas ou variáveis previamente salvas.
A revisão do HMM e das diferenças finitas foi reexecutada após as correções de código/rótulos.
Os demais notebooks tiveram mudanças de organização ou texto; o código executável
foi preservado.

Além da execução, foram verificadas com tolerâncias numéricas:

- equivalência entre a log-verossimilhança do HMM calculada com scaling e
  com forward no domínio logarítmico;
- soma unitária das probabilidades posteriores `gamma` e `xi`;
- retorno `-inf` para observações impossíveis, no início e no interior da sequência;
- inversão entre `fold` e `unfold` nos três modos;
- equivalência entre o tensor CP explícito e os desdobramentos com Khatri–Rao
  nos três modos, nas duas versões de decomposições e no notebook de completação.

## Correções feitas

1. **Diferenças finitas:** o experimento rotulado como “3 pontos” usava três
   deslocamentos não nulos **mais o centro**, totalizando quatro amostras. Foram
   corrigidos os rótulos, a descrição e as afirmações de que mais pontos sempre
   melhoram a precisão. Foi acrescentada a observação de que subtrair a mesma
   amostra central correlaciona os erros, e de que viés e variância competem.
2. **Guia de derivadas:** a exigência de extensão holomorfa foi limitada aos
   métodos multicomplexos; hyperduais usam a álgebra dual para diferenciar funções
   reais suficientemente diferenciáveis. A afirmação de que toda derivação
   aproximada vem de Taylor foi limitada aos métodos discutidos. Referência:
   [Fike e Alonso](https://ris.utwente.nl/ws/files/151130452/Fike2011optimization_paper.pdf).
3. **HMM:** `log_verossimilhanca` usava um piso positivo para probabilidades
   nulas e retornava um número finito para sequências impossíveis. Agora retorna
   `-np.inf`. A instalação automática de Optax dentro de uma célula foi substituída
   por dependências explícitas em `requirements-hmm.txt`.
4. **Avaliação do HMM:** uma nota identifica que escolher a melhor iteração
   pelo conjunto chamado “teste” transforma esse conjunto em validação. Os
   resultados escolhidos assim não são uma estimativa final independente.
5. **Decomposições:** a unicidade do produto da SVD truncada foi condicionada
   à separação dos valores singulares na posição do corte.
6. **Quatro métodos:** o modelo com termo `xy` foi descrito como afim em cada
   variável separadamente, em vez de conjuntamente linear em `(x,y)`.
7. **Navegação:** o guia ganhou links para as cópias locais. A ausência do
   notebook 03 da trilha de derivadas foi explicitada; o material remoto não foi
   baixado nem revisado. As duas versões de decomposições foram preservadas.

As saídas do HMM e de diferenças finitas foram limpas para não exibir resultados
anteriores às alterações. As demais saídas e imagens existentes foram preservadas.
Os nomes de GIFs usados pelas animações também foram preservados.

## Limites

- **Não é uma certificação matemática de todo o material.** Foram revisados
  código, estrutura, textos centrais e resultados locais; a bibliografia inteira
  e todas as demonstrações não foram auditadas.
- **HMM:** as seções JAX/Optax, os treinos longos finais e a comparação estruturada
  não foram executados. JAX e Optax não estavam instalados no ambiente da revisão.
- **Tênis de mesa:** os cálculos e otimizações passaram; geração e visualização
  dos GIFs não foram testadas. Isso não comprova validade física dos parâmetros,
  precisão de um simulador real nem sucesso de uma jogada experimental.
- **MuJoCo externo:** o notebook contém instalação/download de dados e configuração
  de GPU para Colab. O repositório externo não foi alterado nem executado.
- O uso do backend `Agg` na execução sem interface produziu avisos sobre `plt.show()`;
  isso não é uma verificação visual dos gráficos.

## Nomes antigos e novos

| Nome atual | Nome original |
|---|---|
| [notebooks/guia_derivadas_machine_learning.ipynb](notebooks/guia_derivadas_machine_learning.ipynb) | `notebooks/Derivadas_MML.ipynb` |
| [notebooks/00_revisao_taylor.ipynb](notebooks/00_revisao_taylor.ipynb) | `notebooks/00_taylor_review.ipynb` |
| [notebooks/hmm_viterbi_baum_welch_gradiente.ipynb](notebooks/hmm_viterbi_baum_welch_gradiente.ipynb) | `notebooks/HMM_Viterbi_BaumWelch_Gradiente_revisado(2).ipynb` |
| [notebooks/tensores/01_introducao_als.ipynb](notebooks/tensores/01_introducao_als.ipynb) | `notebooks/Tensores/introducao_als.ipynb` |
| [notebooks/tensores/02_quatro_metodos_otimizacao.ipynb](notebooks/tensores/02_quatro_metodos_otimizacao.ipynb) | `notebooks/Tensores/quatro_metodos_otimizacao.ipynb` |
| [notebooks/tensores/03_decomposicoes_como_otimizacao.ipynb](notebooks/tensores/03_decomposicoes_como_otimizacao.ipynb) | `notebooks/Tensores/decomposicoes_como_otimizacao.ipynb` |
| [notebooks/tensores/04_decomposicoes_como_otimizacao_svd_expandida.ipynb](notebooks/tensores/04_decomposicoes_como_otimizacao_svd_expandida.ipynb) | `notebooks/Tensores/Novo_decomposicoes_como_otimizacao(2).ipynb` |
| [notebooks/tensores/05_completacao_matrizes_tensores.ipynb](notebooks/tensores/05_completacao_matrizes_tensores.ipynb) | `notebooks/Tensores/completacao_matrizes_tensores.ipynb` |
| [notebooks/tensores/06_aplicacoes_completacao.ipynb](notebooks/tensores/06_aplicacoes_completacao.ipynb) | `notebooks/Tensores/aplicacoes_completacao.ipynb` |
| [trab/ping-pong/01_quique_topspin.ipynb](trab/ping-pong/01_quique_topspin.ipynb) | `trab/ping-pong/quique_topspin.ipynb` |
| [trab/ping-pong/02_quique_alvo.ipynb](trab/ping-pong/02_quique_alvo.ipynb) | `trab/ping-pong/quique_alvo.ipynb` |
| [trab/ping-pong/03_quique_alvo_trajeto.ipynb](trab/ping-pong/03_quique_alvo_trajeto.ipynb) | `trab/ping-pong/quique_alvo_trajeto.ipynb` |

## Reproduzir a verificação

Na pasta MCD, siga os comandos de [validação no README](README.md#revisão-e-validação).
O script `scripts/validar_notebooks.py` identifica execução parcial e informa os
índices das células omitidas, contados a partir de zero. O script
`scripts/verificar_numerica.py` confere as identidades listadas acima com as funções
lidas dos notebooks atuais.
