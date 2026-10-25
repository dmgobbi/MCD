"""Valida formato/sintaxe; --executar usa kernel limpo e diretório temporário."""
import argparse
import ast
import json
import os
from pathlib import Path
import sys
import tempfile

import nbformat
from IPython.core.inputtransformer2 import TransformerManager

ROOT = Path(__file__).resolve().parents[1]
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('notebooks', nargs='*', help='Caminhos relativos a MCD; vazio = todos')
parser.add_argument('--executar', action='store_true')
parser.add_argument('--completo', action='store_true', help='Inclui JAX, treinos longos e animações locais')
args = parser.parse_args()
paths = [ROOT / p for p in args.notebooks] if args.notebooks else sorted(ROOT.rglob('*.ipynb'))
failed = False
with tempfile.TemporaryDirectory(prefix='mcd-validation-') as temp:
    temp = Path(temp)
    kernel = temp / 'kernels' / 'mcd-validation'
    kernel.mkdir(parents=True)
    (kernel / 'kernel.json').write_text(json.dumps({
        'argv': [sys.executable, '-m', 'ipykernel_launcher', '-f', '{connection_file}'],
        'display_name': 'MCD validation', 'language': 'python',
    }))
    os.environ['JUPYTER_PATH'] = str(temp) + os.pathsep + os.environ.get('JUPYTER_PATH', '')
    os.environ['MPLBACKEND'] = 'Agg'
    for p in paths:
        omitted = []
        status = 'formato e sintaxe OK'
        try:
            n = nbformat.read(p, as_version=4)
            nbformat.validate(n)
            for i, c in enumerate(n.cells):
                if c.cell_type == 'code':
                    ast.parse(TransformerManager().transform_cell(c.source))
            external = 'competitive_robot_table_tennis' in p.parts
            if args.executar and external:
                status += '; exemplo externo não executado (Colab/GPU/rede)'
            elif args.executar:
                from nbclient import NotebookClient
                skip_hmm = False
                for i, c in enumerate(n.cells):
                    if c.cell_type != 'code':
                        continue
                    if p.name.startswith('hmm_') and 'import jax' in c.source:
                        skip_hmm = True
                    animation = 'ping-pong' in p.parts and (
                        'FuncAnimation' in c.source or 'Image(filename=' in c.source)
                    if not args.completo and (skip_hmm or animation):
                        omitted.append(i)
                        c.source = '# Omitida na execução parcial.'
                run_dir = temp / p.stem
                run_dir.mkdir()
                NotebookClient(n, timeout=600, kernel_name='mcd-validation',
                               resources={'metadata': {'path': str(run_dir)}}).execute()
                status += '; execução ' + ('parcial' if omitted else 'integral') + ' OK'
        except Exception as e:
            failed = True
            status = f'FALHOU: {type(e).__name__}: {str(e)[-1200:]}'
        print(json.dumps({'notebook': str(p.relative_to(ROOT)), 'status': status,
                          'celulas_omitidas_base_zero': omitted}, ensure_ascii=False))
sys.exit(int(failed))
