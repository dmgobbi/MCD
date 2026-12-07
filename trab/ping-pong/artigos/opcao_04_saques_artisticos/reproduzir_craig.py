"""Reproduz ajuste geométrico do notebook Craig, sem widgets ou codificação de vídeo."""
from pathlib import Path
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

HERE = Path(__file__).resolve().parent
SOURCE = HERE.parents[1] / 'saque_craig_interativo.ipynb'
OUT = HERE / 'resultados_craig'
OUT.mkdir(exist_ok=True)
nb = json.loads(SOURCE.read_text())
module = types.ModuleType('craig_artigo4')
sys.modules[module.__name__] = module
ns = module.__dict__
for index in [2, 4, 10]:
    tree = ast.parse(''.join(nb['cells'][index]['source']))
    if index == 10:
        # Mantém alvo e definições; exclui o exemplo de execução ao final.
        tree.body = [node for node in tree.body if isinstance(node, ast.FunctionDef) or (
            isinstance(node, ast.Assign) and any(isinstance(t, ast.Name) and t.id == 'ALVO_PADRAO' for t in node.targets))]
    exec(compile(tree, f'{SOURCE.name}:cell-{index}', 'exec'), ns)

Saque, simular, resolver = ns['Saque'], ns['simular'], ns['resolver']
replace = ns['replace']
target = ns['ALVO_PADRAO']


def observables(sim):
    assert sim['ok'], 'Não houve dois eventos de mesa.'
    return np.array([sim['q1_cm'], sim['folga_cm'], sim['q2_cm'], sim['q2'][1]*100])


def spin_trajetoria(v, w):
    """Decompõe o spin no referencial horizontal da trajetória.

    h = direção horizontal da velocidade; e_lat = z × h (à esquerda do voo).
    Topspin para avanço em +h é ω·e_lat > 0; logo backspin = -ω·e_lat.
    Spin vertical = ω_z; componente axial (giro em torno do voo) = ω·h.
    """
    h = np.array([v[0], v[1], 0.]); h /= np.linalg.norm(h)
    e_lat = np.cross([0., 0., 1.], h)
    return {'backspin_trajetoria_rot_s': float(-np.dot(w, e_lat)/(2*np.pi)),
            'spin_axial_trajetoria_rot_s': float(np.dot(w, h)/(2*np.pi)),
            'direcao_horizontal_graus': float(np.degrees(np.arctan2(h[1], h[0])))}


def summary(s, sim):
    return {
        'parametros': asdict(s), 'alvos_atingidos_cm': observables(sim).tolist(),
        'velocidade_bola_m_s': float(np.linalg.norm(sim['v_bola'])),
        'spin_rad_s': sim['w_bola'].tolist(),
        'backspin_rot_s': float(-sim['w_bola'][1]/(2*np.pi)),
        'spin_vertical_rot_s': float(sim['w_bola'][2]/(2*np.pi)),
        'spin_x_rot_s': float(sim['w_bola'][0]/(2*np.pi)),
        'v_bola_m_s': sim['v_bola'].tolist(),
        'quique1_m': sim['q1'].tolist(), 'quique2_m': sim['q2'].tolist(),
        't_quique1_s': float(sim['tb1']), 't_quique2_s': float(sim['tb2']),
        'geometricamente_valido': bool(sim['valido']),
        'folga_base_rede_cm': float(sim['folga_cm']),
        **spin_trajetoria(sim['v_bola'], sim['w_bola']),
    }


def contact_check(sim):
    # Superfície sem rotação, sem binário independente: ΔL = r × impulso.
    mass, radius = ns['M_BOLA'], ns['R']
    inertia = (2/3)*mass*radius**2
    dv = sim['v_bola'] - sim['vb']
    delta_L = inertia*sim['w_bola']  # wb inicial = 0
    impulse_moment = np.cross(radius*sim['n'], mass*dv)
    error = delta_L - impulse_moment
    return {'delta_L_kg_m2_s': delta_L.tolist(), 'r_cross_impulso_kg_m2_s': impulse_moment.tolist(),
            'residuo_kg_m2_s': error.tolist(),
            'residuo_relativo_norma': float(np.linalg.norm(error)/np.linalg.norm(impulse_moment))}

# Os parâmetros padrão do arquivo já são uma solução arredondada.
default = Saque()
default_sim = simular(default)
default_summary = summary(default, default_sim)
rows, cases = [], []
for elev in [25., 30., 35.]:
    solution, cost = resolver(replace(Saque(), elev=elev))
    sim = simular(solution, dt=1e-3)
    fine = simular(solution, dt=5e-4)
    assert sim['valido'] and fine['valido']
    stats = summary(solution, sim)
    stats['custo_malha_2ms'] = float(cost)
    stats['refinamento_05ms_cm'] = observables(fine).tolist()
    stats['max_delta_refinamento_cm'] = float(np.max(np.abs(observables(fine)-observables(sim))))
    cases.append(stats)
    rows.append({'elev_graus': elev, 'raquete_m_s': solution.v_raq,
                 'bola_m_s': stats['velocidade_bola_m_s'], 'backspin_rot_s': stats['backspin_rot_s'],
                 'vertical_rot_s': stats['spin_vertical_rot_s'],
                 'q1_cm': sim['q1_cm'], 'folga_cm': sim['folga_cm'],
                 'q2_cm': sim['q2_cm'], 'y2_cm': sim['q2'][1]*100,
                 'custo_2ms': float(cost), 'max_delta_refinamento_cm': stats['max_delta_refinamento_cm'],
                 'backspin_trajetoria_rot_s': stats['backspin_trajetoria_rot_s'],
                 'spin_axial_trajetoria_rot_s': stats['spin_axial_trajetoria_rot_s'],
                 'direcao_horizontal_graus': stats['direcao_horizontal_graus']})
    np.savez_compressed(OUT/f'trajetoria_{int(elev)}graus.npz', t=sim['t'], p=sim['P'], w=sim['W'])
# Repete o teste do solver começando do gesto alterado do notebook.
bad = Saque(v_raq=14., desc=15., desvio=40., z_golpe=.09)
recovered, recovered_cost = resolver(bad)
recovered_stats = summary(recovered, simular(recovered))
# Degenerescência conhecida do referencial local em n paralelo ao eixo vertical.
with np.errstate(divide='ignore', invalid='ignore'):
    pole_basis = ns['base_local'](np.array([0., 0., -1.]))
expected = np.array([target['q1_cm'], target['folga_cm'], target['q2_cm'], target['y2_cm']])

# Sensibilidade ao coeficiente angular do mapa: k_ω = k_v (arquivo) versus
# k_ω = 1,5·k_v, que zera o resíduo de impulso de casca esférica com contato
# pontual. O notebook não é alterado: só o namespace desta execução.
original_maps = {'RAQUETE': ns['RAQUETE'], 'MESA': ns['MESA']}
variants = {
    'arquivo_kw_igual_kv': {},
    'raquete_kw_1_5kv': {'RAQUETE': (0.85, 0.60, 0.90)},
    'raquete_e_mesa_kw_1_5kv': {'RAQUETE': (0.85, 0.60, 0.90), 'MESA': (0.93, 0.32, 0.48)},
}
sens_rows, same_gesture = [], {}
for label, change in variants.items():
    for key, coef in change.items():
        ns[key] = ns['modelo_colisao'](*coef)
    try:
        fixed = simular(default, dt=1e-3)
        same_gesture[label] = {'alvos_atingidos_cm': observables(fixed).tolist() if fixed['ok'] else None,
                               'valido': bool(fixed.get('valido', False)),
                               'residuo_relativo_impulso': contact_check(fixed)['residuo_relativo_norma'],
                               'backspin_rot_s': float(-fixed['w_bola'][1]/(2*np.pi)),
                               **spin_trajetoria(fixed['v_bola'], fixed['w_bola'])}
        for elev in [25., 30., 35.]:
            sol, cost = resolver(replace(Saque(), elev=elev))
            sim = simular(sol, dt=1e-3)
            err = float(np.max(np.abs(observables(sim)-expected))) if sim['ok'] else float('nan')
            sens_rows.append({'variante': label, 'elev_graus': elev, 'raquete_m_s': sol.v_raq,
                'bola_m_s': float(np.linalg.norm(sim['v_bola'])),
                'backspin_rot_s': float(-sim['w_bola'][1]/(2*np.pi)),
                'backspin_trajetoria_rot_s': spin_trajetoria(sim['v_bola'], sim['w_bola'])['backspin_trajetoria_rot_s'],
                'vertical_rot_s': float(sim['w_bola'][2]/(2*np.pi)),
                'custo_2ms': float(cost), 'max_erro_alvo_cm': err, 'valido': bool(sim.get('valido', False)),
                'residuo_relativo_impulso': contact_check(sim)['residuo_relativo_norma']})
    finally:
        ns.update(original_maps)
with (OUT/'sensibilidade_k_omega.csv').open('w') as f:
    writer = csv.DictWriter(f, fieldnames=list(sens_rows[0]), lineterminator='\n')
    writer.writeheader(); writer.writerows(sens_rows)

result = {
    'data': '2026-12-07',
    'alvo_ordenado': ['q1_cm', 'folga_cm', 'q2_cm', 'y2_cm'], 'alvos_cm': expected.tolist(),
    'padrao': default_summary, 'angulos_reotimizados': cases,
    'recuperacao_gesto_perturbado': {'custo_2ms': float(recovered_cost), **recovered_stats},
    'max_erro_alvo_cm_na_malha_1ms': float(max(np.max(np.abs(np.array(c['alvos_atingidos_cm'])-expected)) for c in cases)),
    'consistencia_impulso_raquete': contact_check(default_sim),
    'base_no_polo_finita': bool(np.isfinite(pole_basis).all()),
    'convencao_spin_trajetoria': 'h = direção horizontal de v; e_lat = z × h; backspin = -ω·e_lat; axial = ω·h',
    'sensibilidade_k_omega': {'variantes': {k: {kk: list(vv) for kk, vv in v.items()} for k, v in variants.items()},
                              'mesmo_gesto_padrao': same_gesture, 'reotimizado': sens_rows},
    'coeficientes': {'CD': ns['CD'], 'CL': ns['CL'], 'mesa': [0.93,.32,.32], 'raquete': [.85,.60,.60]},
    'limites': ['Alvos prescritos, não medidos de um saque de Craig Bryant.',
               'Mapa linear, distinto da EDO não linear dos ensaios anteriores.',
               'Custos são resíduos geométricos escalados; não energia, esforço físico ou ótimo global.',
               'Widgets e codificação de vídeo não executados nesta reprodução.',
               'Calibração TT3D/ACE mencionada no notebook não veio acompanhada de dados de suporte.'],
}
with (OUT/'angulos.csv').open('w') as f:
    writer = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator='\n')
    writer.writeheader(); writer.writerows(rows)
(OUT/'resumo.json').write_text(json.dumps(result, ensure_ascii=False, indent=2)+'\n')
manifest = {'data': '2026-12-07', 'notebook': str(SOURCE.relative_to(HERE.parents[1])),
    'notebook_sha256': hashlib.sha256(SOURCE.read_bytes()).hexdigest(),
    'script_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    'celulas_base_zero': [2,4,10], 'celula10': 'ALVO_PADRAO e funções; exemplo final excluído',
    'python': sys.version, 'numpy': np.__version__, 'scipy': scipy.__version__,
    'matplotlib': matplotlib.__version__, 'passos_s': {'ajuste':.002,'avaliacao':.001,'refinamento':.0005},
    'saidas': {p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(OUT.iterdir()) if p.name!='manifesto.json'},
}
(OUT/'manifesto.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')

fig, axes = plt.subplots(1,2,figsize=(10,3.5))
for case in cases:
    angle = case['parametros']['elev']
    with np.load(OUT/f'trajetoria_{int(angle)}graus.npz') as data:
        pos=data['p'];axes[0].plot(pos[:,0],pos[:,1],label=f'{angle:g}°');axes[1].plot(pos[:,0],pos[:,2])
    for q in [case['quique1_m'],case['quique2_m']]:axes[0].plot(q[0],q[1],'o',ms=4)
axes[0].set(xlabel='x centrado na mesa (m)',ylabel='y (m)',title='Vista superior: gestos reotimizados')
axes[1].set(xlabel='x centrado na mesa (m)',ylabel='z do centro da bola (m)',title='Vista lateral')
axes[0].axvline(0,c='gray',lw=.8);axes[1].plot([0,0],[0,ns['ALT_REDE']],c='black',lw=3)
axes[1].axhline(ns['R'],c='gray',ls=':',lw=.7)
axes[0].legend();
for ax in axes:ax.grid(alpha=.2)
fig.tight_layout();fig.savefig(HERE/'craig_trajetorias.pdf');fig.savefig(HERE/'craig_trajetorias.png');plt.close(fig)
print(json.dumps(result,ensure_ascii=False,indent=2))
