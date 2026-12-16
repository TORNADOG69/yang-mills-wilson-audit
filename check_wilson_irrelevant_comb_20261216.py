import itertools
import numpy as np

def sym(k,L,eps):
    m=np.array(list(itertools.product(range(-(L//2), L-L//2),repeat=4)))
    p=(k+2*np.pi*m)/L
    g=np.exp(1j*p[:,:,None]*np.arange(L)).mean(axis=-1)
    B=(g.prod(axis=1)[:,None]*g)/L
    bsq=abs(B)**2
    alias=B.shape[0]
    assert alias==L**4
    lam=np.sum(abs(np.expm1(1j*p))**2,axis=1)
    C=np.sum(bsq/(lam*(1+eps*lam))[:,None],axis=0)
    q=1/C
    d=np.expm1(1j*k)
    u=q*d
    Q=np.diag(q)-np.outer(u,u.conj())/np.vdot(d,u)
    return Q,max(bsq.sum(axis=0))*L**2

rng=np.random.default_rng(20261216)
rows=0
mx=0.
for L in (1,2,4,8,16):
    worst=0.
    for k in rng.uniform(-np.pi,np.pi,(10,4)):
        Q0,b=sym(k,L,0)
        assert b<=1+1e-12
        l=np.sum(abs(np.expm1(1j*k))**2)
        for e in (-.03,-.004,.004,.03):
            Q,b=sym(k,L,e)
            D=Q-Q0
            assert b<=1+1e-12
            n=float(np.linalg.norm(D,2))
            ratio=n*L*L/(abs(e)*l*l)
            assert ratio<9*(np.pi/2)**24
            eig=np.linalg.eigvalsh(D*np.sign(e))
            assert min(eig)>-1e-10
            worst=max(worst,ratio); rows+=1
    mx=max(mx,worst)
    print(f'L={L:2} maximum normalized |D| = {worst:.6g}')
print(rows,'finite-perturbation cases, maximum normalized bound ratio',mx)
