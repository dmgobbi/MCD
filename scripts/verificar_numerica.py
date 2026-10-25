"""Confere identidades numéricas do HMM e a ordenação das decomposições CP."""
import ast,json,pathlib,numpy as np, math
from scipy.special import logsumexp
root=pathlib.Path(__file__).resolve().parents[1]
def functions(path):
 ns={'np':np,'math':math,'logsumexp':logsumexp,'N':10,'M':26,'EPS':1e-300,'norm':np.linalg.norm,'solve':np.linalg.solve,'pinv':np.linalg.pinv,'svd':np.linalg.svd}
 n=json.loads((root/path).read_text())
 for c in n['cells']:
  if c['cell_type']=='code':
   t=ast.parse(''.join(c['source'])); t.body=[x for x in t.body if isinstance(x,ast.FunctionDef) and x.name in {'lse','forward_log','backward_log','log_verossimilhanca','passo_E','fold','unfold','khatri_rao'}]
   exec(compile(t,str(path),'exec'),ns)
 return ns
ns=functions('notebooks/hmm_viterbi_baum_welch_gradiente.ipynb')
rng=np.random.default_rng(5); A=rng.random((10,10)); A/=A.sum(1,keepdims=True); B=rng.random((10,26)); B/=B.sum(1,keepdims=True); pi=np.ones(10)/10; obs=rng.integers(0,26,40)
g,xi,ll=ns['passo_E'](obs,np.log(A),np.log(B),np.log(pi))
np.testing.assert_allclose(ns['log_verossimilhanca'](obs,A,B,pi),ll,atol=1e-10)
np.testing.assert_allclose(np.exp(g).sum(1),1,atol=1e-12); np.testing.assert_allclose(np.exp(xi).sum((1,2)),1,atol=1e-12)
B[:,0]=0
assert ns['log_verossimilhanca'](np.array([0]),A,B,pi)==-np.inf
assert ns['log_verossimilhanca'](np.array([1,0]),A,B,pi)==-np.inf
print('HMM: scaling = log-forward; gamma/xi normalizados; sequências impossíveis = -inf')
for path in ['notebooks/tensores/03_decomposicoes_como_otimizacao.ipynb','notebooks/tensores/04_decomposicoes_como_otimizacao_svd_expandida.ipynb','notebooks/tensores/05_completacao_matrizes_tensores.ipynb']:
 ns=functions(path); X=rng.normal(size=(3,4,5))
 for mode in range(3):
  np.testing.assert_allclose(ns['fold'](ns['unfold'](X,mode),mode,X.shape),X)
 A,B,C=[rng.normal(size=(d,2)) for d in X.shape]; Y=np.einsum('ir,jr,kr->ijk',A,B,C)
 np.testing.assert_allclose(ns['unfold'](Y,0),A @ ns['khatri_rao'](C,B).T)
 np.testing.assert_allclose(ns['unfold'](Y,1),B @ ns['khatri_rao'](C,A).T)
 np.testing.assert_allclose(ns['unfold'](Y,2),C @ ns['khatri_rao'](B,A).T)
 print(path+': fold/unfold e ordenação CP/Khatri-Rao corretos')
