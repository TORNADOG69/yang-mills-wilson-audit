"""Finite asymmetric-moment and cubic-invariance diagnostics, not Wilson samples."""
import itertools
import numpy as np
from numpy.polynomial.legendre import leggauss
x,w=leggauss(120); x=9*x; w=9*w
X=np.stack(np.meshgrid(x,x,indexing='ij'),axis=-1)
W=w[:,None]*w[None,:]
var_max=score_max=segment_max=0
mins=[]
for b,s,t in itertools.product((-.23,.0,.29),(-.37,.12,.35),(-.22,.0,.31)):
    B=np.array([[2.,b],[b,1.65]])
    q=np.array([s,t]); a=np.linalg.eigvalsh(B)[0]-max(abs(q))
    S=.5*np.einsum('...i,ij,...j->...',X,B,X)+np.sin(X)@q
    P=np.exp(-S)*W; P/=P.sum()
    mean=np.einsum('ij,ijk->k',P,X)
    mins.append(np.linalg.norm(mean))
    score=np.einsum('ij,ijk->k',P,X@B+q*np.cos(X))
    var=np.einsum('ij,ijk->k',P,(X-mean)**2)
    avg_h=B+np.diag(q*(np.cos(mean)-1)/np.where(mean!=0,mean,1.))
    gradmean=B@mean+q*np.cos(mean)
    segment_max=max(segment_max,np.max(abs(avg_h@mean+q-gradmean)))
    score_max=max(score_max,np.max(abs(score)))
    var_max=max(var_max,np.max(a*var))
    assert np.max(abs(gradmean))<=(np.max(np.sum(abs(B),axis=1))+max(abs(q)))/np.sqrt(a)
rng=np.random.default_rng(178179)
def odd(v):
    return np.linalg.det(v)*np.exp(-np.sum(v*v))
rot_max=0.
for j in range(48):
    R=np.linalg.qr(rng.normal(size=(3,3)))[0]
    R[:,0]*=np.linalg.det(R)
    v=rng.normal(size=(3,3))/2
    rot_max=max(rot_max,abs(odd(v@R)-odd(v)),abs(odd(v)+odd(-v)))
print('27 asymmetric Gaussian-weight quadratures, 48 rotations')
print('mean norm range', min(mins),max(mins),'score',score_max,
      'segment',segment_max,'scaled variance',var_max,'invariance/parity',rot_max)
assert max(mins)>.10 and max(score_max,segment_max,rot_max)<3e-12 and var_max<1
