# Lane B, B4 test: pointwise Bakry-Emery / Brascamp-Lieb floor for SU(2) Wilson at beta ~ 1.
# Computes, on heatbath configurations of the 4^4 torus, the spectrum of beta*Hess(S_W) + Ric (Ric = 1/2 per link, Haar metric with
# U -> exp(i x.sigma/2) U) on the HORIZONTAL subspace (orthogonal to gauge orbits). Usage: python3 -I b4_hess.py BETA L NCONF SEED
import sys, numpy as np, itertools
beta=float(sys.argv[1]); L=int(sys.argv[2]); NC=int(sys.argv[3]); seed=int(sys.argv[4]); rng=np.random.default_rng(seed)
D=4; V=L**D
def qmul(a,b):
    a0,a1,a2,a3=a; b0,b1,b2,b3=b
    return np.stack([a0*b0-a1*b1-a2*b2-a3*b3, a0*b1+a1*b0+a2*b3-a3*b2, a0*b2-a1*b3+a2*b0+a3*b1, a0*b3+a1*b2-a2*b1+a3*b0])
def qc(a): return np.stack([a[0],-a[1],-a[2],-a[3]])
# quaternion q = q0 + i q.sigma ; exp(i x.sigma/2) = (cos|x|/2, sin(|x|/2) x/|x|)  [convention: SU(2) elt q0 1 + i qk sigma_k]
def qexp(x):
    n=np.sqrt((x**2).sum(0)); s=np.where(n>1e-14, np.sin(n/2)/np.where(n>1e-14,n,1), 0.5)
    return np.concatenate([np.cos(n/2)[None], s*x])
# check multiplication convention: (i s1)(i s2) = -s1 s2 = -i s3 -> quaternion with this mult: (0,1,0,0)*(0,0,1,0) = (0,0,0,1)?? choose and verify tr consistency below
shape=(L,)*D
U=np.zeros((D,4)+shape); U[:,0]=1
def sh(a,mu,d): return np.roll(a,-d,axis=1+mu) if a.ndim==1+D else np.roll(a,-d,axis=mu)
par=np.indices(shape).sum(0)%2
def staple(mu):
    A=np.zeros((4,)+shape)
    for nu in range(D):
        if nu==mu: continue
        A+=qmul(qmul(sh(U[nu],mu,1),qc(sh(U[mu],nu,1))),qc(U[nu]))
        Ub=sh(U[nu],nu,-1)
        A+=qmul(qmul(qc(sh(Ub,mu,1)),qc(sh(U[mu],nu,-1))),Ub)
    return A
def heatbath():
    for mu in range(D):
        for p in (0,1):
            A=staple(mu); k=np.sqrt((A**2).sum(0)); m=(par==p)
            kk=beta*k[m]; n=qc(A)[:,m]/k[m]
            # sample a0 with density sqrt(1-a0^2) exp(kk a0)  (Kennedy-Pendleton style rejection on exp)
            N=kk.size; a0=np.empty(N); todo=np.ones(N,bool)
            while todo.any():
                idx=np.where(todo)[0]; u=rng.random(idx.size)
                x=1+np.log(u+(1-u)*np.exp(-2*kk[idx]))/kk[idx]
                acc=rng.random(idx.size)<np.sqrt(np.clip(1-x**2,0,1)); a0[idx[acc]]=x[acc]; todo[idx[acc]]=False
            r=rng.normal(size=(3,N)); r/=np.sqrt((r**2).sum(0)); s=np.sqrt(1-a0**2)
            X=np.concatenate([a0[None],s*r])
            new=qmul(X,n)  # U = X * A^dagger/|A|
            Um=U[mu].reshape(4,-1); Um[:,m.reshape(-1)]=new; U[mu]=Um.reshape((4,)+shape)
def plaq():
    s=0
    for mu in range(D):
        for nu in range(mu+1,D):
            s+=qmul(qmul(U[mu],sh(U[nu],mu,1)),qmul(qc(sh(U[mu],nu,1)),qc(U[nu])))[0].mean()
    return s/6
# index of link coordinate: (mu, site, a) -> ((mu*V+site)*3+a)
sites=np.arange(V).reshape(shape)
def lid(mu,site): return mu*V+site
def hessian():
    E=D*V; H=np.zeros((3*E,3*E)); h=1e-4
    for mu in range(D):
        for nu in range(mu+1,D):
            # plaquette links: l1=U_mu(x), l2=U_nu(x+mu), l3=U_mu(x+nu) (dagger), l4=U_nu(x) (dagger)
            Ls=[U[mu],sh(U[nu],mu,1),sh(U[mu],nu,1),U[nu]]
            ids=[lid(mu,sites), lid(nu,sh(sites,mu,1)), lid(mu,sh(sites,nu,1)), lid(nu,sites)]
            Ls=[l.reshape(4,-1) for l in Ls]; ids=[i.reshape(-1) for i in ids]; P=Ls[0].shape[1]
            def f(x):  # x: (12,P) -> (1/2)Re tr U_p = quaternion real part
                q=[qmul(qexp(x[3*j:3*j+3]),Ls[j]) for j in range(4)]
                return qmul(qmul(q[0],q[1]),qmul(qc(q[2]),qc(q[3])))[0]
            Hl=np.zeros((12,12,P))
            for i in range(12):
                for j in range(i,12):
                    def e(si,sj):
                        x=np.zeros((12,P)); x[i]+=si*h; x[j]+=sj*h; return f(x)
                    v=(e(1,1)-e(1,-1)-e(-1,1)+e(-1,-1))/(4*h*h)
                    Hl[i,j]=v; Hl[j,i]=v
            # action S = sum (1 - Re tr/2... ) -> Hess(beta S) = -beta * Hess f
            for i in range(12):
                gi=3*ids[i//3]+i%3
                for j in range(12):
                    gj=3*ids[j//3]+j%3
                    np.add.at(H,(gi,gj),-beta*Hl[i,j])
    return H
def gauge_dirs():
    # X_{x,mu} = omega_x - Ad(U_{x,mu}) omega_{x+mu}  (left-coordinate variation under g_x = exp(i w.sigma/2))
    E=D*V; G=np.zeros((3*E,3*V)); h=1e-6
    for mu in range(D):
        Um=U[mu].reshape(4,-1); xs=sites.reshape(-1); xp=sh(sites,mu,1).reshape(-1)
        for a in range(3):
            w=np.zeros((3,V)); w[a]=1
            # Ad(U) e_a: U exp(i e_a s/2) U^dag  -> derivative
            ep=qexp(h*np.eye(3)[a][:,None]*np.ones((3,V)))
            AdU=qmul(qmul(Um,ep),qc(Um))[1:]/np.sin(h/2)   # coordinate of Ad(U) e_a
            for b in range(3):
                G[3*(mu*V+xs)+b, 3*xs+a]+= (1 if a==b else 0)
                G[3*(mu*V+xs)+b, 3*xp+a]+= -AdU[b]
    return G
for s in range(150): heatbath()
print(f"beta={beta} L={L} plaq={plaq():.4f}",flush=True)
out=[]
for c in range(NC):
    for s in range(20): heatbath()
    H=hessian(); G=gauge_dirs()
    # check gauge invariance: H G should be ~ symmetric-consistent; gauge directions are flat directions of S: G^T H G ~ 0 only at critical pts; S invariant => H G = -(dS/dX derivative terms). Use projection.
    Q,_=np.linalg.qr(G); # columns span gauge space (rank 3V-3)
    sv=np.linalg.svd(G,compute_uv=False); r=(sv>1e-8*sv[0]).sum()
    Q=Q[:, :]; Pg=Q@Q.T
    Ph=np.eye(H.shape[0])-Pg
    Hh=Ph@H@Ph
    w=np.linalg.eigvalsh(Hh)
    # drop the gauge-space zeros: horizontal dim = 3E - rank
    wz=np.sort(w); nh=H.shape[0]-r
    # eigenvalues on horizontal: remove r values closest to 0 that belong to gauge subspace -> compute in basis
    B=np.linalg.svd(Ph)[0][:, :nh]; Hb=B.T@H@B; wb=np.linalg.eigvalsh(Hb)
    lam=wb+0.5
    out.append(lam)
    print(f"conf {c}: plaq={plaq():.4f} gauge rank={r}  horizontal dim={nh}  lmin(beta Hess S + Ric)={lam.min():.3f}  "
          f"#neg={(lam<0).sum()}  frac neg={(lam<0).mean():.3f}  quantiles 1%,10%,50%: {np.quantile(lam,[.01,.1,.5]).round(3)}",flush=True)
np.save(f"lam_b{beta}_L{L}.npy",np.array(out))
