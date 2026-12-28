"""E3 checks. (1) diagonal RP constraint on examples: isotropic free scalar and 2D Ising: cosh E + cos p >= 2.
(2) 2D Potts/XY transfer matrices on a ring of L sites (symmetric transfer matrix, isotropic nearest-neighbour): lowest E in each momentum sector vs arccosh(2-cos p).
Finite rings are not infinite volume, so (2) is indicative only."""
import numpy as np
for K in (.2,.4,.44068679,.5,.8): print('Ising K=%.3f  coshE+cos p ='%K, np.cosh(2*K)/np.tanh(2*K))
def ring(q,L,K,clock=False):
    N=q**L; s=np.array(np.unravel_index(np.arange(N),(q,)*L)).T
    w=(lambda d: np.cos(2*np.pi*d/q)) if clock else (lambda d:(d%q==0)*1.)
    h=sum(w(s[:,i]-s[:,(i+1)%L]) for i in range(L)); one=np.exp(K*w(np.arange(q)[:,None]-np.arange(q)[None]))
    V=one
    for _ in range(L-1): V=np.kron(V,one)
    T=np.exp(K*h/2)[:,None]*V*np.exp(K*h/2)[None]
    sh=np.ravel_multi_index(np.roll(s,1,axis=1).T,(q,)*L)
    top=np.linalg.eigvalsh(T)[-1]; out=[]
    for n in range(L//2+1):
        P=np.zeros((N,N),complex); idx=np.arange(N); cur=idx.copy()
        for k in range(L): P[cur,idx]+=np.exp(-2j*np.pi*n*k/L)/L; cur=sh[cur]
        M=P@T@P; ev=np.sort(np.linalg.eigvalsh((M+M.conj().T)/2))[::-1]
        e=ev[1] if n==0 else ev[0]; p=2*np.pi*n/L
        out.append((round(p,3),round(-np.log(e/top),4),round(np.arccosh(2-np.cos(p)),4)))
    return out
for q,L,Ks,c in ((2,8,(.2,.44068679,.6),False),(3,6,(.5,np.log(1+3**.5),1.3),False),(4,5,(.6,np.log(3),),False),(5,4,(1.,1.1,1.5),True)):
    for K in Ks: print('q',q,'L',L,'K %.3f'%K,'clock' if c else 'potts',ring(q,L,K,c))
