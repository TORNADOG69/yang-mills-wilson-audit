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

# rho_1 CHECK: one-step temporal autocorrelation of centered local sources (time axis 3)
for _ in range(nsw//4): sweep()
acc={}
for s in range(nsw):
    sweep()
    d01=1-plaq(0,1)                     # spatial (0,1) plaquette deficit field
    ad=4*plaq(0,1)**2-1                 # adjoint character chi_1 (centered later)
    for name,F in [('d_p',d01),('chi1',ad)]:
        a=acc.setdefault(name,[0.,0.,0.,0.])
        a[0]+=F.mean(); a[1]+=(F*F).mean(); a[2]+=(F*np.roll(F,-1,axis=3)).mean()
        # spatially smeared source: 2x2 block average in the (0,1) plane
        G=(F+np.roll(F,-1,0)+np.roll(F,-1,1)+np.roll(np.roll(F,-1,0),-1,1))/4
        b=acc.setdefault(name+'_sm',[0.,0.,0.,0.])
        b[0]+=G.mean(); b[1]+=(G*G).mean(); b[2]+=(G*np.roll(G,-1,axis=3)).mean()
for k,(m,q,c,_) in acc.items():
    m/=nsw; q/=nsw; c/=nsw; v=q-m*m
    print(f"L={L} beta={beta} {k}: var={v:.3e} rho1(conn, 1 step)={(c-m*m)/v:.3f}", flush=True)
