# X40: d=4 SU(2) Wilson, large-field (c-hole) block density at blocking factor 2 vs threshold 1/(2d)=1/8; vectorised checkerboard heat bath.
import numpy as np, sys, time
beta=float(sys.argv[1]); L=int(sys.argv[2]) if len(sys.argv)>2 else 8; d=4
rng=np.random.default_rng(int(sys.argv[3]) if len(sys.argv)>3 else 1)
def qmul(a,b):
    a0,a1,a2,a3=[a[...,i] for i in range(4)]; b0,b1,b2,b3=[b[...,i] for i in range(4)]
    return np.stack([a0*b0-a1*b1-a2*b2-a3*b3, a0*b1+a1*b0+a2*b3-a3*b2, a0*b2-a1*b3+a2*b0+a3*b1, a0*b3+a1*b2-a2*b1+a3*b0],-1)
cj=np.array([1,-1,-1,-1.])
def sh(A,mu,s): return np.roll(A,-s,axis=mu)   # sh(A,mu,1)[x] = A[x+mu]
U=np.zeros((d,)+(L,)*d+(4,)); U[...,0]=1
par=(np.indices((L,)*d).sum(0)%2)
def staple(U,mu):
    S=np.zeros((L,)*d+(4,))
    for nu in range(d):
        if nu==mu: continue
        # Re(U_mu(x) U_nu(x+mu) U_mu(x+nu)^ U_nu(x)^)  and  Re(U_mu(x) U_nu(x+mu-nu)^ U_mu(x-nu)^ U_nu(x-nu))
        S+=qmul(qmul(sh(U[nu],mu,1),sh(U[mu],nu,1)*cj),U[nu]*cj)
        S+=qmul(qmul(sh(sh(U[nu],mu,1),nu,-1)*cj,sh(U[mu],nu,-1)*cj),sh(U[nu],nu,-1))
    return S
def vmf(Kc,kap):
    n=len(kap); a0=np.empty(n); todo=np.arange(n)
    while len(todo):
        k=kap[todo]; r=rng.random(len(todo)); x=1+np.log1p(-r*(1-np.exp(-2*k)))/k
        acc=rng.random(len(todo))<np.sqrt(np.clip(1-x*x,0,1)); a0[todo[acc]]=x[acc]; todo=todo[~acc]
    v=rng.normal(size=(n,3)); v/=np.linalg.norm(v,axis=1,keepdims=True); v*=np.sqrt(1-a0**2)[:,None]
    return qmul(np.concatenate([a0[:,None],v],1),Kc)
def sweep(U):
    for mu in range(d):
        for p in (0,1):
            S=staple(U,mu); m=(par==p)
            Kc=(S*cj)[m]; k=np.linalg.norm(Kc,axis=1)
            U[mu][m]=vmf(Kc/k[:,None],beta*k)
def plaqs(U):
    out={}
    for mu in range(d):
        for nu in range(mu+1,d):
            out[(mu,nu)]=qmul(qmul(qmul(U[mu],sh(U[nu],mu,1)),sh(U[mu],nu,1)*cj),U[nu]*cj)[...,0]
    return out
def blockmax(B):  # B boolean on sites -> blocks of 2^4
    s=B.reshape(*[L//2,2]*d)
    return s.any(axis=tuple(range(1,2*d,2)))
t0=time.time()
for s in range(150): sweep(U)
res={c:[] for c in [0.0,0.25]}; cond={c:[] for c in res}; P0=[]
for n in range(30):
    for s in range(10): sweep(U)
    P=plaqs(U); P0.append(np.mean([v.mean() for v in P.values()]))
    for c in res:
        site=np.zeros((L,)*d,bool)
        for (mu,nu),v in P.items():
            neg=v<c
            for a in (0,1):
                for b in (0,1):
                    site|=sh(sh(neg,mu,-a),nu,-b)   # mark the 4 corners x+a mu+b nu of negative plaquettes at x
        hole=blockmax(site); res[c].append(hole.mean())
        nb=[]
        for m in range(d): nb.append(np.roll(hole,-1,axis=m)[hole])
        cond[c].append(np.concatenate(nb).mean() if hole.any() else np.nan)
print(f"d=4 beta={beta} L={L}: <plaq>={np.mean(P0):.4f} ({time.time()-t0:.0f}s)")
for c in res:
    print(f"  c={c}: hole density p = {np.mean(res[c]):.3f} ± {np.std(res[c])/np.sqrt(30):.3f}; P(neighbour hole | hole) = {np.nanmean(cond[c]):.3f}; threshold 1/8")
