"""E5 check. q-state Potts/Ising: Z_axis(L,L) = Tr_L T^L, Z_diag = torus <(L,-L),(L/2,L/2)> = Tr_{2L}(T^{L/2} U^{L/2}), Z_axis(2L,L/2) = Tr_{2L} T^{L/2}.
Claim: 1 <= Z_diag/Z_axis(L,L) <= Z_axis(2L,L/2)/Z_axis(L,L). Vector-free trace with bond-by-bond application."""
import numpy as np, sys
def T_apply(M,q,n,K):
    # T = V^{1/2} (kron W) V^{1/2} on columns of M
    s=np.array(np.unravel_index(np.arange(q**n),(q,)*n)); h=sum((s[i]==s[(i+1)%n]) for i in range(n)); v=np.exp(K*h/2.)[:,None]
    W=np.exp(K*np.eye(q)); X=(v*M).reshape((q,)*n+(-1,))
    for i in range(n): X=np.moveaxis(np.tensordot(W,X,axes=(1,i)),0,i)
    return v*X.reshape(q**n,-1)
def tr(q,n,t,K,shift=0,block=512):
    N=q**n; idx=np.arange(N).reshape((q,)*n); sh=np.transpose(idx,[(i+shift)%n for i in range(n)]).reshape(-1); tot=0.
    for a in range(0,N,block):
        c=np.arange(a,min(N,a+block)); M=np.zeros((N,len(c))); M[c,np.arange(len(c))]=1.
        for _ in range(t): M=T_apply(M,q,n,K)
        tot+=M[sh[c],np.arange(len(c))].sum()
    return tot
for q,Ls in ((2,(2,4,6)),(3,(2,4))):
    Kc=np.log(1+q**.5)
    for f in (.6,1.,1.4):
        for L in Ls:
            if q==3 and L==4 and f!=1.: continue
            za=tr(q,L,L,f*Kc); zd=tr(q,2*L,L//2,f*Kc,shift=L//2); zz=tr(q,2*L,L//2,f*Kc)
            print('q%d K/Kc=%.1f L=%d  Zd/Za=%.4f  bound=%.4f  ok=%s'%(q,f,L,zd/za,zz/za,1-1e-9<=zd/za<=zz/za+1e-9),flush=True)
