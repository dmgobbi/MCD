#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "$0")"
for opcao in opcao_01_precisao_esforco opcao_02_metodos_numericos opcao_03_verificacao_consistencia opcao_04_saques_artisticos; do
  (
    cd -- "$opcao"
    pdflatex -interaction=nonstopmode -halt-on-error artigo.tex > compilacao.txt
    pdflatex -interaction=nonstopmode -halt-on-error artigo.tex > compilacao.txt
  )
done
