"""Replica, célula a célula, as seções numéricas do notebook de saques (versão de 45 células).

Executa as células de código do notebook do prof. Saulo Bortolon na ordem original,
captura a saída impressa de cada uma e a compara, número a número, com a saída
gravada no próprio arquivo do Classroom. As células 28 e 30 (Seção 7, portais)
importam o módulo ``sequencer``, que não acompanha o material; ficam registradas
como não executáveis. As animações da Seção 9 são gravadas como GIF nesta pasta,
em vez de ``/tmp``. O notebook original não é modificado.
"""
from pathlib import Path
import ast
import contextlib
import hashlib
import io
import json
import re
import sys

import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[3]
NOTEBOOK = REPO / 'materiais_classroom' / 'saques_artisticos_matematica_v45.ipynb'
OUT = HERE / 'resultados_v45'
OUT.mkdir(exist_ok=True)
nb = json.loads(NOTEBOOK.read_text())

NUM = re.compile(r'[-+]?\d+\.\d+(?:e[-+]?\d+)?|[-+]?\d+(?:e[-+]?\d+)?')
SEM_SEQUENCER = {28, 30}
SECOES = {2: '1 Quaternions', 4: '2 RKMK4', 7: '4 Voo', 9: '5.1 Mapa linear',
          11: '5.2 Giro em torno da normal', 13: '5.3 Contato não linear',
          15: '5.3 Calibração', 17: '5.3 Saturação de Coulomb', 19: '5.4 Giro ao longo do voo',
          22: '6 Saque fantasma (reversão)', 25: '6.1 Duração do contato',
          28: '7 Portais (sequencer)', 30: '7 Animação de portais (sequencer)',
          32: '8 Fantasma com efeito lateral', 35: '9 Topspin, backspin, sidespin',
          36: '9 Figura das três trajetórias', 38: '9 Gerador de vídeo (GIF)',
          39: '9 Exibição GIF backspin', 40: '9 Exibição GIF sidespin'}


def texto_gravado(cell):
    return ''.join(''.join(o.get('text', '')) for o in cell.get('outputs', [])
                   if o.get('output_type') == 'stream')


def comparar(gravado, obtido):
    a = [float(x) for x in NUM.findall(gravado)]
    b = [float(x) for x in NUM.findall(obtido)]
    if len(a) != len(b):
        return {'numeros_gravados': len(a), 'numeros_obtidos': len(b), 'iguais': False}
    dif = [abs(x - y) for x, y in zip(a, b)]
    return {'numeros_gravados': len(a), 'numeros_obtidos': len(b),
            'max_diferenca_absoluta': max(dif) if dif else 0.0,
            'texto_identico': gravado.strip() == obtido.strip(),
            # Tolerância absoluta 1e-9: só admite ruído de ponto flutuante
            # (p.ex. erro de 2,5e-16 impresso como 2,6e-16 em outra máquina).
            'iguais': (not dif) or max(dif) <= 1e-9}


ns = {'__name__': 'v45_replicado'}
plt.show = lambda *a, **k: None  # figuras são salvas explicitamente abaixo
relatorio = []
for index, cell in enumerate(nb['cells']):
    if cell['cell_type'] != 'code':
        continue
    item = {'celula': index, 'secao': SECOES.get(index, '?')}
    if index in SEM_SEQUENCER:
        item.update(status='nao_executada', motivo='importa o módulo sequencer, ausente do material')
        relatorio.append(item)
        continue
    src = ''.join(cell['source']).replace('f"/tmp/saque_', 'str(OUT_GIF) + f"/saque_')
    ns['OUT_GIF'] = OUT
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        exec(compile(ast.parse(src), f'{NOTEBOOK.name}:cell-{index}', 'exec'), ns)
    obtido = buf.getvalue()
    if index == 36:
        plt.gcf().savefig(OUT / 'secao9_trajetorias.png', dpi=100)
        plt.close('all')
    gravado = texto_gravado(cell)
    item['status'] = 'executada'
    if gravado:
        item['comparacao'] = comparar(gravado, obtido)
        item['saida_obtida'] = obtido
    relatorio.append(item)

# Métricas da Seção 9 (mesmos três saques do dicionário `saques` da célula 35).
R, NET_X, NET_H = ns['R_BALL'], ns['NET_X'], ns['NET_HEIGHT']
secao9 = []
for nome, cfg in ns['saques'].items():
    p, w = cfg['p'], cfg['w']
    zc = p[:, 2]
    # Eventos de mesa: amostras com centro em z = R (o wrapper repete a
    # posição do contato no início do trecho seguinte; duplicatas são unidas).
    idx_q = []
    for i in np.where(np.abs(zc - R) < 1e-6)[0]:
        if i > 0 and (not idx_q or np.linalg.norm(p[i] - p[idx_q[-1]]) > 1e-3):
            idx_q.append(int(i))
    i_rede = int(np.argmin(np.abs(p[:, 0] - NET_X)))
    secao9.append({
        'saque': nome, 'spin_inicial_rad_s': cfg['w0'].tolist(),
        'quiques_x_m': [float(p[i, 0]) for i in idx_q], 'quiques_y_m': [float(p[i, 1]) for i in idx_q],
        'quique_final_e_chegada_sem_impacto': bool(idx_q and idx_q[-1] == len(zc) - 1),
        'altura_max_m': float(zc.max()), 'folga_rede_base_cm': float((p[i_rede, 2] - R - NET_H) * 100),
        'y_final_m': float(p[-1, 1]), 'duracao_s': float(cfg['t'][-1]),
        'spin_apos_ultimo_quique_rad_s': w[-1].tolist()})
(OUT / 'secao9_metricas.json').write_text(json.dumps(secao9, ensure_ascii=False, indent=2) + '\n')

resumo = {
    'notebook': str(NOTEBOOK.relative_to(REPO)),
    'notebook_sha256': hashlib.sha256(NOTEBOOK.read_bytes()).hexdigest(),
    'celulas_codigo': len(relatorio),
    'executadas': sum(r['status'] == 'executada' for r in relatorio),
    'nao_executadas': [r['celula'] for r in relatorio if r['status'] != 'executada'],
    'saidas_comparadas': sum('comparacao' in r for r in relatorio),
    'saidas_identicas_numericamente': sum(r.get('comparacao', {}).get('iguais', False) for r in relatorio),
    'celulas': relatorio,
    'gifs': {p.name: p.stat().st_size for p in sorted(OUT.glob('*.gif'))},
    'python': sys.version, 'numpy': np.__version__, 'matplotlib': matplotlib.__version__,
}
(OUT / 'comparacao_saidas.json').write_text(json.dumps(resumo, ensure_ascii=False, indent=2) + '\n')
print(json.dumps({k: v for k, v in resumo.items() if k != 'celulas'}, ensure_ascii=False, indent=2))
for r in relatorio:
    c = r.get('comparacao')
    print(f"célula {r['celula']:2d} [{r['secao']}]: {r['status']}"
          + (f"; números {c['numeros_obtidos']}/{c['numeros_gravados']}, iguais={c['iguais']}" if c else ''))
print(json.dumps(secao9, ensure_ascii=False, indent=2))
