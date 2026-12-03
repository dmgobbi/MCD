"""Ensaios locais do artigo 4, a partir de funções do notebook fornecido."""
from pathlib import Path
import ast
import contextlib
import csv
import hashlib
import io
import json
import platform
import sys
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent
PING_PONG = HERE.parents[1]
NOTEBOOK = PING_PONG / 'saques_artisticos_matematica(1).ipynb'
REPORT = PING_PONG / 'relatorio-2.pdf'
OUT = HERE / 'resultados'
OUT.mkdir(exist_ok=True)
nb = json.loads(NOTEBOOK.read_text())
ns = {'__name__': 'notebook_extracted'}
# Somente as células numéricas autossuficientes; não importa sequencer,
# não instala dependências e não executa células de animação.
cells = [2, 4, 7, 9, 13, 15]
log = io.StringIO()
with contextlib.redirect_stdout(log):
    for index in cells:
        src = ''.join(nb['cells'][index]['source'])
        exec(compile(ast.parse(src), f'{NOTEBOOK.name}:cell-{index}', 'exec'), ns)
(OUT / 'inicializacao.txt').write_text(log.getvalue())
R, L, W, NET = ns['R_BALL'], ns['TABLE_LENGTH'], ns['TABLE_WIDTH'], ns['NET_X']


def trajectory(name, omega, max_bounces=6, dt=4e-4, dt_contact=2e-6):
    # Mesmo estado e encadeamento da célula 32. É PRÉ-impacto na mesa,
    # apesar da descrição "logo após" no comentário original.
    p = np.array([NET + .12, 0., R + 1e-6])
    v = np.array([1.6, 0., -1.])
    w = np.array(omega, dtype=float)
    q = np.array([1., 0., 0., 0.]); t = 0.
    events, tracks = [], []
    for k in range(max_bounces):
        ts, ps, vs, qs, ws, bounced = ns['simulate_until_table_or_time'](p,v,q,w,t,t+1.2,dt)
        tracks.extend([[float(ts[j]), *ps[j].tolist()] for j in range(len(ts))])
        if not bounced:
            break
        p, v_in, q, w_in, t = ps[-1], vs[-1], qs[-1], ws[-1], ts[-1]
        inside = abs(p[1]) <= W/2 and 0 <= p[0] <= L
        event = {'caso':name, 'quique':k+1, 't':float(t), 'x':float(p[0]), 'y':float(p[1]),
                 'vx_antes':float(v_in[0]), 'vy_antes':float(v_in[1]), 'dentro_mesa':bool(inside)}
        if not inside:
            event.update(vx_depois=None,vy_depois=None,duracao_s=None)
            events.append(event);break  # não aplica impacto fora do retângulo
        v,w,duration=ns['table_bounce_ode'](p,v_in,w_in,dt_contact=dt_contact)
        event.update(vx_depois=float(v[0]),vy_depois=float(v[1]),duracao_s=float(duration))
        events.append(event)
        # Reprodução fiel: wrapper descarta posição e tempo do contato.
        # Não representa saque completo nem integração híbrida validada.
    return events,np.array(tracks)

cases = {'sem_spin':[0,0,0], 'backspin':[0,-480,0], 'misto':[180,-480,0]}
records=[]; trajectories={}
for name,omega in cases.items():
    ev,tr=trajectory(name,omega);records+=ev;trajectories[name]=tr
    np.savez_compressed(OUT/f'trajetoria_{name}.npz',t=tr[:,0],p=tr[:,1:])
with (OUT/'quiques.csv').open('w') as f:
    writer=csv.DictWriter(f,fieldnames=list(records[0]),lineterminator="\n");writer.writeheader();writer.writerows(records)

saturation=[]
vin=np.array([-3.,0.,-2.])
for wx in [50,150,300,600]:
    w=np.array([float(wx),0.,0.])
    vl,_=ns['table_bounce_linear'](vin,w)
    vo,_,dur=ns['table_bounce_ode'](np.array([0.,0.,R+1e-6]),vin,w)
    saturation.append({'omega_x':wx,'vy_linear':float(vl[1]),'vy_ode':float(vo[1])})
with (OUT/'saturacao.csv').open('w') as f:
    wr=csv.DictWriter(f,fieldnames=list(saturation[0]),lineterminator="\n");wr.writeheader();wr.writerows(saturation)

durations=[]
for speed in [.5,1,2,3,4,6,8,12,16]:
    _,vout,_,duration=ns['simulate_contact_remond'](np.array([0.,0.,R+1e-6]),
        np.array([0.,0.,-float(speed)]),np.zeros(3),np.array([0.,0.,1.]),np.zeros(3),np.zeros(3),
        0.,0.,ns['KN_TABLE'],ns['CN_TABLE'],ns['N_TABLE'],R,ns['M_BALL'],dt=5e-7,gravity=False)
    durations.append({'velocidade':speed,'duracao_ms':duration*1000})
with (OUT/'duracao.csv').open('w') as f:
    wr=csv.DictWriter(f,fieldnames=list(durations[0]),lineterminator="\n");wr.writeheader();wr.writerows(durations)
b,log_a=np.polyfit(np.log([d['velocidade'] for d in durations]),np.log([d['duracao_ms']/1000 for d in durations]),1)
# Contraexemplo à necessidade universal de vários quiques.
vx0=.15
single_v,single_w,single_duration=ns['table_bounce_ode'](np.array([0.,0.,R+1e-6]),
    np.array([vx0,0.,-3.]),np.array([0.,-500.,0.]))
assert single_v[0]<0
# Refinamento de voo E contato: não é estimativa de erro contra dados reais.
refined,_=trajectory('misto_refinado',cases['misto'],dt=2e-4,dt_contact=1e-6)
base=[e for e in records if e['caso']=='misto']
assert len(refined)==len(base)
max_delta=max(abs(a[key]-c[key]) for a,c in zip(base,refined) for key in ['x','y'])
max_vx_delta=max(abs(a['vx_depois']-c['vx_depois']) for a,c in zip(base,refined))
summary={'n_quiques':6,'calibracao':{'cN_mesa':ns['CN_TABLE'],'e_mesa':ns['E_TABLE'],
    'cN_raquete':ns['CN_RACKET'],'e_raquete':ns['E_RACKET']},
    'expoente_duracao':float(b),'expoente_elastico':float((1-ns['N_TABLE'])/(1+ns['N_TABLE'])),
    'reversao_um_quique':{'vx_antes':vx0,'vx_depois':float(single_v[0]),'duracao_s':float(single_duration)},
    'refinamento':{'dt_voo_base':4e-4,'dt_voo_fino':2e-4,'dt_contato_base':2e-6,'dt_contato_fino':1e-6,
    'max_diferenca_xy_m':float(max_delta),'max_diferenca_vx_m_s':float(max_vx_delta)},
    'observacao_video':{'url':'https://www.youtube.com/watch?v=J7gJwbsXEFM',
    'status':'inspeção visual dos quadros; anotações manuais em observacoes_video.csv; sem calibração métrica'},
    'limitacoes':['Estado inicial proposto, não estimado metricamente de vídeo.',
      'Reprodução do wrapper original: posição/tempo de contato não propagados ao voo seguinte.',
      'Seis eventos após chegada pré-impacto na metade adversária; não há golpe de raquete nem teste de legalidade.']}
(OUT/'resumo.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n')
manifest={'data':'2026-12-03','python':sys.version,'numpy':np.__version__,'matplotlib':matplotlib.__version__,
 'platform':platform.platform(),'celulas_executadas_base_zero':cells,
 'entradas':{p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in [NOTEBOOK,REPORT,HERE/'observacoes_video.csv',HERE/'video_referencia.json']},
 'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
 'estado_inicial':{'p':[NET+.12,0,R+1e-6],'v':[1.6,0,-1.],'spins':cases},
 'saidas':{p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(OUT.iterdir()) if p.suffix in {'.csv','.json','.npz','.txt'} and p.name!='manifesto.json'}}
(OUT/'manifesto.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')

plt.rcParams.update({'font.size':10,'figure.dpi':130})
fig,axes=plt.subplots(1,3,figsize=(12,3.6))
labels={'sem_spin':'Sem spin','backspin':'Backspin','misto':'Backspin + lateral'}
for name in cases:
    ev=[e for e in records if e['caso']==name and e['dentro_mesa']]
    k=[e['quique'] for e in ev]
    axes[0].plot(k,[e['vx_depois'] for e in ev],'o-',label=labels[name])
    axes[1].plot(k,[e['y'] for e in ev],'o-',label=labels[name])
    tr=trajectories[name];axes[2].plot(tr[:,1],tr[:,2],label=labels[name])
axes[0].axhline(0,c='gray',lw=.8);axes[0].set(xlabel='Evento de quique',ylabel='vx após impacto (m/s)')
axes[1].set(xlabel='Evento de quique',ylabel='y no impacto (m)')
axes[2].axvline(NET,c='gray',ls='--',lw=.8);axes[2].set(xlabel='x (m)',ylabel='y (m)',title='Vista superior simulada')
for ax in axes:ax.grid(alpha=.25)
axes[0].legend(fontsize=8);fig.tight_layout();fig.savefig(HERE/'trajetorias.pdf');fig.savefig(HERE/'trajetorias.png');plt.close(fig)
fig,ax=plt.subplots(figsize=(6,3.4))
ax.plot([d['omega_x'] for d in saturation],[d['vy_linear'] for d in saturation],'o-',label='Mapa linear')
ax.plot([d['omega_x'] for d in saturation],[d['vy_ode'] for d in saturation],'s-',label='Contato não linear')
ax.set(xlabel='ωx (rad/s)',ylabel='vy após impacto (m/s)');ax.legend();ax.grid(alpha=.25);fig.tight_layout();fig.savefig(HERE/'saturacao.pdf');plt.close(fig)
print(json.dumps(summary,ensure_ascii=False,indent=2))

# Comparação em painéis separados: pixels do vídeo não são metros simulados.
obs=np.genfromtxt(HERE/'observacoes_video.csv',delimiter=',',names=True)
fig,axes=plt.subplots(1,2,figsize=(9,3.5))
axes[0].errorbar(obs['t_video_s'],obs['u_px'],yerr=obs['incerteza_px'],fmt='o-',capsize=3)
axes[0].set(xlabel='Tempo no vídeo editado (s)',ylabel='u na imagem (pixels)',title='Observação manual do vídeo')
tr=trajectories['backspin'];axes[1].plot(tr[:,0],tr[:,1])
axes[1].set(xlabel='Tempo simulado após início (s)',ylabel='x (m)',title='Hipótese simulada: backspin')
for ax in axes:ax.grid(alpha=.25)
fig.tight_layout();fig.savefig(HERE/'comparacao_visual.pdf');plt.close(fig)
