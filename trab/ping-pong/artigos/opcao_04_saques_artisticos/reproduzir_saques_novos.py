"""Três saques novos com o modelo do notebook ``saque_craig_interativo.ipynb``.

O notebook do prof. Saulo Bortolon não é alterado: as células de modelo (2, 4),
as funções de figura (6), do ajuste (10) e do vídeo (12) são executadas a partir
do arquivo, como em ``reproduzir_craig.py``. Acrescentam-se apenas:

* ``simular_estendido``: continua a simulação depois do 2º quique com o mesmo
  ``voar``/``quique_mesa`` do notebook, para registrar o 3º contato com a mesa;
* ``escreve_gif``: grava os quadros do gerador de vídeo do notebook como GIF
  pequeno (o notebook grava MP4 com ffmpeg ou GIF de 1280 px).

Os parâmetros da tentativa de saque "fantasma" vieram de uma busca por evolução
diferencial (semente 1), repetível com ``--buscar`` (cerca de 15 min); a busca não
encontrou reversão do avanço no modelo linear, e o saque gravado é o que mais
freia a bola. A execução padrão usa os valores gravados e confirma os resultados. Execução padrão determinística.
"""
from pathlib import Path
import argparse
import ast
import csv
import hashlib
import json
import sys
import types
from dataclasses import asdict

import numpy as np
import scipy
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from PIL import Image

HERE = Path(__file__).resolve().parent
SOURCE = HERE.parents[1] / 'saque_craig_interativo.ipynb'
OUT = HERE / 'saques_novos'
OUT.mkdir(exist_ok=True)
nb = json.loads(SOURCE.read_text())
module = types.ModuleType('craig_saques_novos')
sys.modules[module.__name__] = module
ns = module.__dict__
for index in [2, 4, 6, 10, 12]:
    tree = ast.parse(''.join(nb['cells'][index]['source']))
    if index in (6, 10):
        # Mantém definições (e ALVO_PADRAO); exclui exemplos executados ao final da célula.
        tree.body = [node for node in tree.body if isinstance(node, (ast.FunctionDef, ast.Import, ast.ImportFrom)) or (
            isinstance(node, ast.Assign) and any(isinstance(t, ast.Name) and t.id == 'ALVO_PADRAO' for t in node.targets))]
    exec(compile(tree, f'{SOURCE.name}:cell-{index}', 'exec'), ns)

Saque, simular, resolver, replace = ns['Saque'], ns['simular'], ns['resolver'], ns['replace']
voar, quique_mesa = ns['voar'], ns['quique_mesa']
R, X_MIN, X_MAX, LARG = ns['R'], ns['X_MIN'], ns['X_MAX'], ns['LARG']


def simular_estendido(s, dt=1e-3, extra=0.15):
    """simular() do notebook + voo até o 3º contato com a mesa (ou 1,5 s) + trecho final."""
    sim = simular(s, dt=dt)
    if not sim['ok']:
        return sim
    T1, P1, V1, _ = voar(sim['p0'], sim['v_bola'], sim['w_bola'], 0.0, dt)
    v2, w2 = quique_mesa(V1[-1], sim['w_bola'])
    T2, P2, V2, _ = voar(P1[-1], v2, w2, T1[-1], dt)
    v3, w3 = quique_mesa(V2[-1], w2)
    T3, P3, V3, ok3 = voar(P2[-1], v3, w3, T2[-1], dt, t_max=1.5)
    t = np.r_[T1, T2[1:], T3[1:]]; P = np.vstack([P1, P2[1:], P3[1:]])
    W = np.vstack([np.tile(sim['w_bola'], (len(T1), 1)), np.tile(w2, (len(T2) - 1, 1)), np.tile(w3, (len(T3) - 1, 1))])
    out = dict(sim, v_pre_q2=V2[-1], v_pos_q2=v3, w_pos_q2=w3, ok3=bool(ok3),
               altura_max_apos_q1_m=float(P2[:, 2].max()), altura_max_apos_q2_m=float(P3[:, 2].max()))
    if ok3:
        v4, w4 = quique_mesa(V3[-1], w3)
        T4, P4, _, _ = voar(P3[-1], v4, w4, T3[-1], dt, t_max=extra, ate_mesa=False)
        t = np.r_[t, T4[1:]]; P = np.vstack([P, P4[1:]]); W = np.vstack([W, np.tile(w4, (len(T4) - 1, 1))])
        out.update(q3=P3[-1], tb3=float(T3[-1]))
    out.update(t=t, P=P, W=W, tend=float(t[-1]))
    return out


def spin_trajetoria(v, w):
    """Mesma convenção de reproduzir_craig.py: h horizontal da velocidade, e_lat = z × h."""
    h = np.array([v[0], v[1], 0.]); h /= np.linalg.norm(h)
    e_lat = np.cross([0., 0., 1.], h)
    return {'backspin_trajetoria_rot_s': float(-np.dot(w, e_lat) / (2*np.pi)),
            'spin_axial_trajetoria_rot_s': float(np.dot(w, h) / (2*np.pi)),
            'spin_vertical_rot_s': float(w[2] / (2*np.pi))}


def curvatura_lateral_cm(sim):
    """Maior afastamento, em vista superior, entre o voo q1→q2 e o segmento reto q1–q2."""
    i1, i2 = np.searchsorted(sim['t'], [sim['tb1'], sim['tb2']])
    seg = sim['P'][i1:i2 + 1, :2]; a, b = seg[0], seg[-1]
    d = (b - a) / np.linalg.norm(b - a); normal = np.array([-d[1], d[0]])
    dev = (seg - a) @ normal
    return float(dev[np.argmax(np.abs(dev))] * 100)


def resumo_saque(nome, descricao, s, sim, alvo, custo):
    na_mesa = lambda q: bool(X_MIN <= q[0] <= X_MAX and abs(q[1]) <= LARG/2)
    d = {'nome': nome, 'descricao': descricao, 'parametros': asdict(s), 'alvo_cm': alvo, 'custo_2ms': custo,
         'valido_criterio_notebook': bool(sim['valido']),
         'q1_cm_da_borda_proximal': float(sim['q1_cm']), 'folga_rede_cm': float(sim['folga_cm']),
         'q2_cm_da_borda_distal': float(sim['q2_cm']), 'q2_m': sim['q2'].tolist(), 'q1_m': sim['q1'].tolist(),
         'raquete_m_s': float(s.v_raq), 'bola_m_s': float(np.linalg.norm(sim['v_bola'])),
         'spin_mesa_rot_s': (sim['w_bola'] / (2*np.pi)).tolist(),
         'backspin_eixo_y_rot_s': float(-sim['w_bola'][1] / (2*np.pi)),
         **spin_trajetoria(sim['v_bola'], sim['w_bola']),
         'curvatura_lateral_q1_q2_cm': curvatura_lateral_cm(sim),
         'altura_max_apos_q1_m': sim['altura_max_apos_q1_m'], 'altura_max_apos_q2_m': sim['altura_max_apos_q2_m'],
         'vx_antes_q2_m_s': float(sim['v_pre_q2'][0]), 'vx_apos_q2_m_s': float(sim['v_pos_q2'][0]),
         't_q1_s': float(sim['tb1']), 't_q2_s': float(sim['tb2'])}
    if 'q3' in sim:
        d.update(q3_m=sim['q3'].tolist(), t_q3_s=sim['tb3'], q3_na_mesa=na_mesa(sim['q3']),
                 q3_lado=('adversario' if sim['q3'][0] >= 0 else 'sacador'))
    return d


def escreve_gif(quadros_fn, tf, arquivo, fps, largura, altura, limite=2.8e6):
    """Substitui escreve_video do notebook: GIF com paleta adaptativa, < 3 MB."""
    arquivo = str(Path(arquivo).with_suffix('.gif'))
    quadros = [Image.frombytes('RGBA', (largura, altura), quadros_fn(t)).convert('RGB') for t in tf]
    for passo in (1, 2, 3, 4):
        sel = quadros[::passo] + [quadros[-1]] * 6
        pal = [q.quantize(colors=96, method=Image.Quantize.MEDIANCUT) for q in sel]
        pal[0].save(arquivo, save_all=True, append_images=pal[1:], duration=int(1000*passo/fps), loop=0, optimize=True)
        if Path(arquivo).stat().st_size < limite:
            break
    return arquivo


ns['escreve_video'] = escreve_gif

# --------------------------------------------------------------------------------------------
# Saque 1: curto, com dois quiques no lado adversário.
base_curto = replace(Saque(), elev=45., azim=0., y_golpe=0., y_ini=-0.10, v_raq=7., desc=30., desvio=0., z_golpe=.10)
alvo_curto = dict(q1_cm=25., folga_cm=4., q2_cm=100., y2_cm=0.)
s_curto, c_curto = resolver(base_curto, alvo=alvo_curto, tentativas=[[5, 30, 0, .1], [7, 20, 0, .12], [4, 40, 0, .08]])

# Saque 2: sidespin para o canto aberto (contato deslocado 60° para o lado da bola).
base_lateral = replace(Saque(), elev=20., azim=60., y_golpe=.50, y_ini=.10)
alvo_lateral = dict(q1_cm=20., folga_cm=8., q2_cm=15., y2_cm=-65.)
s_lateral, c_lateral = resolver(base_lateral, alvo=alvo_lateral)

# Saque 3: tentativa de "fantasma" — backspin para inverter o avanço no 2º quique (lado adversário).
# Resultado da busca (semente 1): o menor vx após o 2º quique é +0,22 m/s; no mapa linear do
# notebook Craig (k_ω = k_v) a reversão não aparece dentro destes limites. O saque gravado é o
# melhor encontrado: a bola quase para depois do 2º quique ("quase fantasma").
# Objetivo da busca: minimizar vx logo após o 2º quique, com saque válido pelo critério do
# notebook, golpe a no máximo 30 cm e penalidade se a bola passar de 30 cm de altura após o 1º quique.
FANTASMA_LIMITES = [(10, 85), (1, 40), (-10, 60), (-30, 30), (.03, .30)]   # elev, v_raq, desc, desvio, z_golpe
FANTASMA_GRAVADO = [84.99472898784299, 5.135550394240605, 5.275678366801966, 25.93579618226324, 0.20810587176243717]


def saque_fantasma(x):
    return replace(Saque(), elev=float(x[0]), azim=0., y_golpe=0., y_ini=-0.10,
                   v_raq=float(x[1]), desc=float(x[2]), desvio=float(x[3]), z_golpe=float(x[4]))


def objetivo_fantasma(x):
    sim = simular_estendido(saque_fantasma(x), dt=2e-3)
    if not sim['ok'] or not np.isfinite(sim['folga_cm']):
        return 100.
    pen = 0. if sim['valido'] else 10. + max(0., -sim['folga_cm'])
    pen += 5*max(0., sim['altura_max_apos_q1_m'] - 0.30)
    return float(sim['v_pos_q2'][0] + pen)


parser = argparse.ArgumentParser()
parser.add_argument('--buscar', action='store_true', help='refaz a evolução diferencial (lenta)')
args = parser.parse_args()
if args.buscar:
    from scipy.optimize import differential_evolution
    busca = differential_evolution(objetivo_fantasma, FANTASMA_LIMITES, seed=1, maxiter=50, popsize=15,
                                   tol=1e-6, polish=False)
    x_fantasma = busca.x.tolist()
    print('busca:', busca.fun, x_fantasma)
else:
    x_fantasma = FANTASMA_GRAVADO
s_fantasma = saque_fantasma(x_fantasma)

casos = [
    ('curto_dois_quiques', 'Saque curto com backspin: 2º quique 37 cm após a rede e 3º contato ainda na mesa adversária.',
     s_curto, alvo_curto, float(c_curto)),
    ('lateral_canto', 'Saque longo com contato lateral (azimute 60°) e 2º quique no canto aberto, a 11 cm da lateral.',
     s_lateral, alvo_lateral, float(c_lateral)),
    ('fantasma_retorno', 'Tentativa de saque fantasma: a busca minimiza vx após o 2º quique; o melhor saque quase para (vx = +0,22 m/s), sem inverter.',
     s_fantasma, {'objetivo': 'minimizar vx após o 2º quique', 'z_golpe_max_m': .30, 'altura_max_apos_q1_m': .30},
     objetivo_fantasma(x_fantasma)),
]
resultados, sims = [], {}
for nome, descricao, s, alvo, custo in casos:
    sim = simular_estendido(s, dt=1e-3)
    fino = simular_estendido(s, dt=5e-4)
    assert sim['ok'] and fino['ok']
    r = resumo_saque(nome, descricao, s, sim, alvo, custo)
    obs = lambda z: np.array([z['q1_cm'], z['folga_cm'], z['q2_cm'], z['q2'][1]*100, z['v_pos_q2'][0]])
    r['max_delta_refinamento_05ms'] = float(np.max(np.abs(obs(fino) - obs(sim))))
    resultados.append(r); sims[nome] = sim
    fig = ns['figura_trajetoria']([sim], [nome.replace('_', ' ')])
    ax_top = fig.axes[0]
    if 'q3' in sim:
        ax_top.plot(sim['q3'][0], sim['q3'][1], 's', color='tab:orange', mec='k', label='3º contato')
        ax_top.legend(loc='upper right', fontsize=8)
    fig.savefig(OUT / f'{nome}.png', dpi=90); plt.close(fig)
    ns['gerar_video'](sim, str(OUT / f'{nome}.mp4'), modo='completo', fps=15, largura=480)

# Verificações que sustentam as descrições acima.
rc, rl, rf = resultados
assert rc['valido_criterio_notebook'] and rc['q3_na_mesa'] and rc['q3_lado'] == 'adversario'
assert rl['valido_criterio_notebook'] and abs(rl['q2_m'][1]) <= LARG/2
assert rf['valido_criterio_notebook'] and 0 < rf['vx_apos_q2_m_s'] < 0.3   # quase para, sem reverter

with (OUT / 'resumo.csv').open('w') as f:
    campos = ['nome', 'raquete_m_s', 'bola_m_s', 'backspin_eixo_y_rot_s', 'backspin_trajetoria_rot_s',
              'spin_vertical_rot_s', 'q1_cm_da_borda_proximal', 'folga_rede_cm', 'q2_cm_da_borda_distal',
              'vx_apos_q2_m_s', 'altura_max_apos_q1_m', 'curvatura_lateral_q1_q2_cm', 'valido_criterio_notebook']
    w = csv.DictWriter(f, fieldnames=campos, extrasaction='ignore', lineterminator='\n')
    w.writeheader(); w.writerows(resultados)
dados = {'data': '2026-12-07', 'modelo': str(SOURCE.relative_to(HERE.parents[1])),
         'notebook_sha256': hashlib.sha256(SOURCE.read_bytes()).hexdigest(),
         'script_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
         'celulas_base_zero': [2, 4, 6, 10, 12], 'python': sys.version, 'numpy': np.__version__,
         'scipy': scipy.__version__, 'matplotlib': matplotlib.__version__,
         'convencao_spin_trajetoria': 'h = direção horizontal de v; e_lat = z × h; backspin = -ω·e_lat; axial = ω·h',
         'fantasma_busca': {'metodo': 'scipy.optimize.differential_evolution', 'semente': 1, 'maxiter': 50,
                            'popsize': 15, 'limites': FANTASMA_LIMITES, 'x': x_fantasma, 'refeita': bool(args.buscar)},
         'saques': resultados,
         'gifs_bytes': {p.name: p.stat().st_size for p in sorted(OUT.glob('*.gif'))},
         'limites': ['Mapa linear do notebook (k_ω = k_v), sem saturação de Coulomb; ver sensibilidade em resultados_craig.',
                     'Alvos escolhidos por nós, não medidos em vídeo; validade só pelo critério geométrico do notebook.',
                     'O 3º contato usa o mesmo mapa de mesa; não se verificam regras de lançamento ou visibilidade.',
                     'Fantasma: a busca por evolução diferencial não encontrou reversão (vx após o 2º quique > 0) com golpe até 30 cm e altura até 30 cm após o 1º quique.']}
(OUT / 'parametros_resultados.json').write_text(json.dumps(dados, ensure_ascii=False, indent=2) + '\n')
for r in resultados:
    print(f"{r['nome']}: raquete {r['raquete_m_s']:.2f} m/s, bola {r['bola_m_s']:.2f} m/s, "
          f"backspin y {r['backspin_eixo_y_rot_s']:.1f} / trajetória {r['backspin_trajetoria_rot_s']:.1f} rot/s, "
          f"vertical {r['spin_vertical_rot_s']:.1f} rot/s, q1 {r['q1_cm_da_borda_proximal']:.1f} cm, "
          f"folga {r['folga_rede_cm']:.2f} cm, q2 {r['q2_cm_da_borda_distal']:.1f} cm (y={r['q2_m'][1]*100:.1f} cm), "
          f"vx após q2 {r['vx_apos_q2_m_s']:+.3f} m/s, q3 {np.round(r.get('q3_m', [np.nan]*3), 3)}, "
          f"curvatura {r['curvatura_lateral_q1_q2_cm']:.1f} cm, altura máx. após q1 {r['altura_max_apos_q1_m']:.3f} m, "
          f"refinamento {r['max_delta_refinamento_05ms']:.2g}")
print(json.dumps(dados['gifs_bytes']))
