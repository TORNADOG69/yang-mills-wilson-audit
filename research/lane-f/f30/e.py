import numpy as np, itertools, scipy.sparse.linalg as spl
def setup(L,k):
    r=np.arange(L)-(L-1)//2
    n=np.array(list(itertools.product(r,repeat=4))).T
    p=(np.array(k)[:,None]+2*np.pi*n)/L          # 4 x L^4
    d=1-np.exp(1j*p)                             # (d w)_m = w_x - w_{x+m}
    lam=(abs(d)**2).sum(0); sm=(1-lam/16)**(L*L)
    ls=np.array([sum(np.exp(1j*p[m]*j) for j in range(L)) for m in range(4)])
    # unit normalised plane waves on cell: amplitude 1/L^2 ; centre at 0
    W=ls*sm/L**2 ; Es=sm/L**2 ; D=1-np.exp(1j*np.array(k))
    return n,p,d,lam,sm,W,Es,D
def low(L,k,kap):
    n,p,d,lam,sm,W,Es,D=setup(L,k);N=L**4
    # rescale links by L : a = b/L... quadratic form in units: L^2 * link block, L * cross, centre
    # W d = D E check
    err=max(abs(W[m]*d[m]-D[m]*Es).max() for m in range(4))
    diag=np.concatenate([np.tile(lam*L*L,4),[1.]])
    V=[];C=[]
    for m in range(4):
        x=np.zeros(4*N+1,complex);x[m*N:(m+1)*N]=np.conj(W[m])*L;x[-1]=np.conj(D[m]);V.append(x);C.append(kap)
    # F=d^*a-L^2 E g: F F* - Lap part : full vector field; cross -L^2 d E, centre L^4 E*E -1
    c=np.zeros(4*N+1,complex);
    for m in range(4): c[m*N:(m+1)*N]=-L**3*d[m]*np.conj(Es)
    g=np.zeros(4*N+1,complex);g[-1]=1
    V+= [(c+g)/2**.5,(c-g)/2**.5]; C+=[1,-1]
    V.append(g);C.append(L**4*(abs(Es)**2).sum()-1)
    i0=np.where(lam<1e-14)[0]
    # shift by +1 on zero modes
    sh=diag.copy()
    j0=np.where(abs(n).sum(0)==0)[0][0]
    for m in range(4):
        x=np.zeros(4*N+1,complex);x[m*N+j0]=1;V.append(x);C.append(-1.);sh[m*N+j0]+=1
    V=np.array(V).T;C=np.array(C)
    K=np.where(abs(C)<1e-14,0,C)
    S=np.eye(len(C))+ (K[:,None]*(V.conj().T@(V/sh[:,None])))
    Si=np.linalg.inv(S)*K[None,:]
    def inv(x):
        y=x.ravel()/sh; return y-(V@(Si@(V.conj().T@y)))/sh
    M=4*N+1
    a=1/spl.eigsh(spl.LinearOperator((M,M),matvec=inv,dtype=complex),1,which='LA',return_eigenvectors=False)[0]
    # B
    db=lam*L*L+(np.arange(N)==j0); U=np.zeros((N,2),complex);U[:,0]=np.conj(Es)*L*L;U[j0,1]=1;cb=np.array([1,-1.])
    Sb=np.linalg.inv(np.eye(2)+cb[:,None]*(U.conj().T@(U/db[:,None])))*cb
    b=1/spl.eigsh(spl.LinearOperator((N,N),matvec=lambda x:(lambda y:y-(U@(Sb@(U.conj().T@y)))/db)(x.ravel()/db),dtype=complex),1,which='LA',return_eigenvectors=False)[0]
    if L==3: # dense check
        A=np.diag(diag).astype(complex)+sum(C[i]*np.outer(V[:,i],V[:,i].conj()) for i in range(7))
        assert abs(np.linalg.eigvalsh(A)[0]-a)<1e-8
    return a,b,err
def K1(L,k,kap):
    n,p,d,lam,sm,W,Es,D=setup(L,k)
    G=(W/lam)@W.conj().T; u=D/np.linalg.norm(D); T=np.linalg.svd(np.eye(4)-np.outer(u,u.conj()))[0][:,:3]
    K=np.linalg.inv(np.eye(3)/kap+T.conj().T@G@T); w,vv=np.linalg.eigh(K); k2=(abs(D)**2).sum()
    v=T@vv[:,0]; f=w[0]*v; X=(W.conj()*f[:,None])/lam  # curl^2 X = W^* f
    cu=lam*(abs(X)**2).sum(0); j0=np.where(abs(n).sum(0)==0)[0][0]
    ex=(np.delete(cu*(1+np.log(1+(p**2).sum(0)*L*L)),j0)).sum()
    return (w/k2-1)/k2, cu.sum()/k2, ex/k2**2
if __name__=="__main__":
  for kap in (1.,.1):
    for k in ([0,0,0,0],[1e-3,0,0,0],[.5,.2,0,0],[np.pi,0,0,0],[np.pi]*4,[1,2,.5,3]):
        print(kap,np.round(k,2),[tuple(np.round(low(L,k,kap),6)) for L in (3,5,7,9,11)])
    for k in ([.05,0.02,0,0],[.2,.1,.3,0],[np.pi]*4): print('K1',kap,k,[ (np.round(a,4),round(b,4),round(c,5)) for a,b,c in (K1(L,k,kap) for L in (3,5,7,9,11))])
