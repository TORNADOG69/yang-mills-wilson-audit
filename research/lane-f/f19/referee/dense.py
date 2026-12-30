import numpy as np,subprocess,sys
from my import *
D,L=3,4
def exq(v):
    n=np.linalg.norm(v,axis=-1,keepdims=True)+1e-300; return np.concatenate([np.cos(n),np.sin(n)/n*v],-1)
def act(U): return -plaq(U,D)*D*(D-1)/2*L**D   # S up to const
def toflat(U): return np.array([U[m][tuple(x)] for x in [((i%L),(i//L)%L,(i//L//L)) for i in range(L**D)] for m in range(D)])
def Vec(z): # flat index -> field
    F=np.zeros((D,)+(L,)*D+(3,))
    for i in range(L**D):
        for m in range(D): F[m][i%L,(i//L)%L,i//L//L]=z[(i*D+m)*3:(i*D+m)*3+3]
    return F
def run(U,t):
    s=f"{D} {L}\n"+"\n".join(" ".join("%.17g"%a for a in q) for q in toflat(U))
    out=subprocess.run(["./driver",str(t)],input=s,capture_output=True,text=True).stdout.split("\n")
    lam=out[0]; fl=np.array([[float(a) for a in l.split()] for l in out[1:1+D*L**D]])
    W=np.zeros_like(U)
    for i in range(L**D):
        for m in range(D): W[m][i%L,(i//L)%L,i//L//L]=fl[i*D+m]
    N=3*D*L**D
    # gradient by staple, second variation along geodesic exp(u)U: Hess(symmetrised) via FD of action along pairs, using gradient FD
    def grad(z): # derivative of S wrt left-invariant frame at point exp(z)U
        X=mul(exq(Vec(z)),W); g=np.zeros(N)
        for m in range(D):
            p=mul(X[m],staple(X,m,D))[...,1:]
            for i in range(L**D): g[(i*D+m)*3:(i*D+m)*3+3]=p[i%L,(i//L)%L,i//L//L]
        return g
    h=1e-4;H=np.zeros((N,N))
    for j in range(N):
        z=np.zeros(N);z[j]=h;H[:,j]=(grad(z)-grad(-z))/(2*h)
    H=(H+H.T)/2   # antisym part is the frame commutator term
    # gauge directions by finite difference of gauge transforms, own construction
    B=[]
    for i in range(L**D):
        for a in range(3):
            w=np.zeros((L,)*D+(3,));w[i%L,(i//L)%L,i//L//L][a]=1
            v=np.zeros(N)
            for m in range(D):
                gx=np.concatenate([np.zeros((L,)*D+(1,)),w],-1); d=gx-mul(mul(W[m],np.roll(gx,-1,m)),W[m]*C)
                for k in range(L**D): v[(k*D+m)*3:(k*D+m)*3+3]=d[k%L,(k//L)%L,k//L//L][1:]
            B.append(v)
    q,sg,_=np.linalg.svd(np.array(B).T,full_matrices=True);r=(sg>1e-9).sum();T=q[:,r:]
    ev=np.linalg.eigvalsh(T.T@H@T); return lam,ev[:3],r
U=rng.normal(size=(D,)+(L,)*D+(4,));U/=np.linalg.norm(U,axis=-1,keepdims=True)
print("random",run(U,0))
U,_=therm(4,4,2.4,30); S=U[:3,:,:,:,0].copy()
print("thermal raw",run(S,0)); print("thermal flowed",run(S,1.125))
