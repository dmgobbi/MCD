# MCD

Notebooks e materiais da disciplina Matemática para Ciência de Dados.

## Ambiente Python

Na raiz deste diretório, execute o comando abaixo para criar o ambiente virtual,
instalar as dependências e registrar o kernel do Jupyter:

```bash
python3 -m venv .venv && \
  .venv/bin/python -m pip install --upgrade pip && \
  .venv/bin/python -m pip install -r requirements.txt && \
  .venv/bin/python -m ipykernel install --user \
    --name ufes-mcd \
    --display-name "Python — UFES MCD"
```

No VS Code, abra o notebook e selecione o kernel **Python — UFES MCD**.

Para confirmar que o notebook está usando o ambiente correto, execute em uma
célula:

```python
import sys

print(sys.executable)
```

O caminho exibido deve terminar em `MCD/.venv/bin/python`. O diretório `.venv`
é local e está ignorado pelo Git; o ambiente pode ser recriado a qualquer
momento com o comando acima.


## Ordem de estudo

Os nomes usam português, letras minúsculas e `snake_case`. Os notebooks
renomeados guardam o nome e o caminho originais em uma célula inicial e em
`metadata.mcd_provenance`. Os prefixos indicam a ordem de leitura por trilha.

### Derivadas

- [Guia da série](notebooks/guia_derivadas_machine_learning.ipynb)
- [00 — Revisão de Taylor](notebooks/00_revisao_taylor.ipynb)
- [01 — Derivação simbólica](notebooks/01_derivacao_simbolica_por_dentro.ipynb)
- [02 — Diferenças finitas 1D](notebooks/02_diferencas_finitas_1d.ipynb)
- [04 — Passo complexo](notebooks/04_passo_complexo.ipynb)

O número 03 foi mantido ausente: o guia aponta para um material externo de
**diferenças finitas generalizadas**, mas não há uma cópia local nesta pasta.
Os materiais 05–07 são mencionados como em construção no guia.

### Tensores e otimização

- [01 — Introdução ao ALS](notebooks/tensores/01_introducao_als.ipynb)
- [02 — Quatro métodos de otimização](notebooks/tensores/02_quatro_metodos_otimizacao.ipynb)
- [03 — Decomposições como otimização](notebooks/tensores/03_decomposicoes_como_otimizacao.ipynb)
- [04 — Versão com discussão expandida de SVD](notebooks/tensores/04_decomposicoes_como_otimizacao_svd_expandida.ipynb)
- [05 — Completação de matrizes e tensores](notebooks/tensores/05_completacao_matrizes_tensores.ipynb)
- [06 — Aplicações de completação](notebooks/tensores/06_aplicacoes_completacao.ipynb)

As versões 03 e 04 são distintas: a segunda acrescenta uma discussão sobre
SVD completa, econômica, truncada e inicializações degeneradas.

### Modelos de Markov

- [HMM: Viterbi, Baum–Welch e gradiente](notebooks/hmm_viterbi_baum_welch_gradiente.ipynb)

Para executar as seções JAX/Optax:

```bash
.venv/bin/python -m pip install -r requirements-hmm.txt
```

### Trabalho de tênis de mesa

Notebooks do prof. Saulo Bortolon (cópias sem alteração do código):

- [01 — Quique com topspin](trab/ping-pong/01_quique_topspin.ipynb)
- [02 — Quique para um alvo](trab/ping-pong/02_quique_alvo.ipynb)
- [03 — Alvo e tolerâncias no trajeto](trab/ping-pong/03_quique_alvo_trajeto.ipynb)

Entregas do grupo (detalhes em [trab/ping-pong/README.md](trab/ping-pong/README.md)):

- [04 — Raquete a ~45° escovando a bola até o alvo](trab/ping-pong/04_quique_alvo_45graus.ipynb) (atividade 2)
- [05 — Contato corrigido e integração com MuJoCo e os estados de bola da DeepMind](trab/ping-pong/05_topspin_corrigido_mujoco.ipynb) (atividade 1),
  com os dados em [`trab/ping-pong/dados_deepmind/`](trab/ping-pong/dados_deepmind/README.md)
- [Saques artísticos: artigo 4, saques replicados e saques novos](trab/ping-pong/artigos/opcao_04_saques_artisticos/SAQUES_REPLICADOS.md) (último trabalho)

O notebook de exemplo `ball_states_viz.ipynb` da DeepMind não é copiado para
cá (a pasta `trab/competitive_robot_table_tennis/` está no `.gitignore`); o
modelo MJCF e os estados de bola usados estão no notebook 05 e em
`dados_deepmind/`, com fonte e licença.

### Materiais do Classroom

[`materiais_classroom/`](materiais_classroom/README.md) guarda os arquivos
publicados pelo professor no Google Classroom da disciplina (notebooks, PDFs,
slides, enunciados e avisos), exceto os vídeos MP4.

## Revisão e validação

Consulte [o relatório da revisão](REVISAO_NOTEBOOKS.md) para os resultados,
correções e a correspondência entre os nomes antigos e novos. A execução local
não certifica todas as afirmações teóricas nem valida o modelo físico com dados reais.

```bash
.venv/bin/python -m pip install -r requirements-validacao.txt
# Formato Jupyter e sintaxe de todos os notebooks:
.venv/bin/python scripts/validar_notebooks.py
# Identidades numéricas do HMM e convenções CP:
.venv/bin/python scripts/verificar_numerica.py
# Kernel limpo; HMM sem JAX/treinos finais e tênis de mesa sem animações:
.venv/bin/python scripts/validar_notebooks.py --executar
# Execução integral de um notebook escolhido (pode ser demorada):
.venv/bin/python scripts/validar_notebooks.py --executar --completo notebooks/hmm_viterbi_baum_welch_gradiente.ipynb
```

O validador executa em diretórios temporários, sem sobrescrever saídas dos
notebooks ou GIFs existentes. O exemplo externo recebe validação de formato e
sintaxe, mas não é executado pelo script, mesmo com `--completo`.
