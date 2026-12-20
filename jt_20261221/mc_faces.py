# SU(2) Wilson heat bath on L^4 (weight exp(beta*sum_p ReTr U_p/2)); measures <d_p>, face-bad rates
# and pair ratios for the (i,j,t) 3-cubes f x [0,1] at t=0.  Sanity check only, not a proof.
import numpy as np, sys
rng=np.random.default_rng(int(sys.argv[4]) if len(sys.argv)>4 else 1)
def qm(a,b):
    a0,a1,a2,a3=np.moveaxis(a,-1,0); b0,b1,b2,b3=np.moveaxis(b,-1,0)
    return np.stack([a0*b0-a1*b1-a2*b2-a3*b3, a0*b1+a1*b0+a2*b3-a3*b2,
                     a0*b2-a1*b3+a2*b0+a3*b1, a0*b3+a1*b2-a2*b1+a3*b0],-1)
def cj(a): return a*np.array([1,-1,-1,-1.])
L=int(sys.argv[1]); beta=float(sys.argv[2]); nsw=int(sys.argv[3])
U=np.zeros((4,L,L,L,L,4)); U[...,0]=1
sh=lambda A,mu,s: np.roll(A,-s,axis=mu)   # A(x+s*mu)
par=np.indices((L,)*4).sum(0)%2
def staple(mu):
    S=np.zeros((L,)*4+(4,))
    for nu in range(4):
        if nu==mu: continue
        Un,Um=U[nu],U[mu]
        S+=qm(qm(sh(Un,mu,1),cj(sh(Um,nu,1))),cj(Un))
        b=sh(Un,nu,-1)
        S+=qm(qm(cj(sh(b,mu,1)),cj(sh(Um,nu,-1))),b)
    return S
def sample_a0(bk):
    a=np.empty_like(bk); todo=np.ones(bk.shape,bool)
    while todo.any():
        k=bk[todo]; x=rng.uniform(np.exp(-2*k),1.0)
        c=1+np.log(x)/k; acc=rng.uniform(size=k.shape)<np.sqrt(np.clip(1-c*c,0,1))
        idx=np.flatnonzero(todo); a.flat[idx[acc]]=c[acc]; todo.flat[idx[acc]]=False
    return a
def sweep():
    for mu in range(4):
        for p in (0,1):
            S=staple(mu)[par==p]; k=np.linalg.norm(S,axis=-1); V=S/k[:,None]
            a0=sample_a0(beta*k); v=rng.normal(size=(len(a0),3)); v/=np.linalg.norm(v,axis=1)[:,None]
            W=np.concatenate([a0[:,None],np.sqrt(1-a0**2)[:,None]*v],1)
            # weight exp(beta Re(U S)); with W=U V, U = W conj(V)... Re(U S)=k Re(W) if W=U*V? Re(U V)=Re(V U) ok
            Unew=qm(W,cj(V)); X=U[mu]; X[par==p]=Unew; U[mu]=X
def plaq(mu,nu):
    return qm(qm(qm(U[mu],sh(U[nu],mu,1)),cj(sh(U[mu],nu,1))),cj(U[nu]))[...,0]
for _ in range(nsw//4): sweep()
eps_list=[0.1,0.2,0.3,0.5]; acc={e:[0,0,0] for e in eps_list}; dsum=0; n=0
t=3 # time axis = 3 ; spatial 0,1,2 ; faces at t=0, cube f x [0,1]
for s in range(nsw):
    sweep()
    P={(m,v):1-plaq(m,v) for m in range(4) for v in range(m+1,4)}
    dsum+=np.mean([P[k].mean() for k in P]); n+=1
    for (i,j) in [(0,1),(0,2),(1,2)]:
        sl=lambda A: A.take(0,axis=t)
        cube=[sl(P[(i,j)]), sl(sh(P[(i,j)],t,1)), sl(P[(i,t)]), sl(sh(P[(i,t)],j,1)), sl(P[(j,t)]), sl(sh(P[(j,t)],i,1))]
        for e in eps_list:
            bad=np.any(np.stack(cube)>=e,0)
            acc[e][0]+=bad.mean(); acc[e][1]+=(bad&np.roll(bad,-1,axis=i)).mean(); acc[e][2]+=1
print(f"L={L} beta={beta} <d>={dsum/n:.5f} 3/(4beta)={3/(4*beta):.5f}")
for e in eps_list:
    p1=acc[e][0]/acc[e][2]; p2=acc[e][1]/acc[e][2]
    print(f" eps={e}: P(face bad)={p1:.3e}  P(adjacent pair bad)={p2:.3e}  pair/p1^2={p2/max(p1*p1,1e-300):.2f}")
