# M38 check: block-constrained adjoint 1-form operator Q = |d_U A|^2 + |d_U^* A|^2 on Z_L^3,
# SU(2) 't Hooft twist m=(1,1,1) background (seam gauge, Omega_mu = i sigma_mu) vs trivial background,
# vs block-diagonal operator with inter-block plaquette/vertex terms dropped.
import numpy as np, itertools, sys
L=int(sys.argv[1]) if len(sys.argv)>1 else 4; M=int(sys.argv[2]) if len(sys.argv)>2 else 2
D=3
sig=[np.array([[0,1],[1,0]],complex),np.array([[0,-1j],[1j,0]]),np.array([[1,0],[0,-1]],complex)]
def Ad(U): # SO(3) matrix of SU(2) element
    return np.array([[0.5*np.trace(sig[a]@U@sig[b]@U.conj().T).real for b in range(3)] for a in range(3)])
I2=np.eye(2,dtype=complex)
def link(x,mu,twist):
    if twist and x[mu]==L-1: return Ad(1j*sig[mu])
    return np.eye(3)
sites=list(itertools.product(range(L),repeat=D)); idx={s:i for i,s in enumerate(sites)}
def lid(x,mu): return (idx[tuple(x)]*D+mu)*3
n=len(sites)*D*3
def sh(x,mu,s=1): y=list(x); y[mu]=(y[mu]+s)%L; return tuple(y)
blk=lambda x: tuple(c//M for c in x)
def build(twist,drop):
    Q=np.zeros((n,n))
    # plaquette terms
    for x in sites:
        for mu in range(D):
            for nu in range(mu+1,D):
                pts=[x,sh(x,mu),sh(x,nu),sh(sh(x,mu),nu)]
                if drop and len({blk(p) for p in pts})>1: continue
                row=np.zeros((3,n))
                Umu=link(x,mu,twist); Unu=link(x,nu,twist)
                row[:,lid(x,mu):lid(x,mu)+3]+=np.eye(3)
                row[:,lid(sh(x,mu),nu):lid(sh(x,mu),nu)+3]+=Umu
                row[:,lid(sh(x,nu),mu):lid(sh(x,nu),mu)+3]-=Unu
                row[:,lid(x,nu):lid(x,nu)+3]-=np.eye(3)
                Q+=row.T@row
    # covariant divergence at each vertex
    for x in sites:
        pts=[x]+[sh(x,mu,-1) for mu in range(D)]
        if drop and len({blk(p) for p in pts})>1: continue
        row=np.zeros((3,n))
        for mu in range(D):
            y=sh(x,mu,-1)
            row[:,lid(x,mu):lid(x,mu)+3]+=np.eye(3)
            row[:,lid(y,mu):lid(y,mu)+3]-=link(y,mu,twist).T
        Q+=row.T@row
    return Q
# block constraints: average of A_mu^a over links of direction mu starting in block (background trivial inside blocks)
C=[]
for b in itertools.product(range(L//M),repeat=D):
    for mu in range(D):
        for a in range(3):
            v=np.zeros(n)
            for x in sites:
                if blk(x)==b: v[lid(x,mu)+a]=1
            C.append(v/np.linalg.norm(v))
C=np.array(C)
_,s,Vt=np.linalg.svd(C,full_matrices=True)
N=Vt[len(C):].T
res={}
for name,tw,dr in [("trivial",0,0),("twist",1,0),("dropped",0,1),("twist_dropped",1,1)]:
    Q=build(tw,dr); ev=np.linalg.eigvalsh(N.T@Q@N); res[name]=ev[:4]
    full=np.linalg.eigvalsh(Q)[:3] if not dr else None
    print(f"L={L} M={M} {name:14s} constrained lam_min*M^2 = {ev[0]*M*M:.4f}  next {ev[1]*M*M:.4f}" + (f"   unconstrained lowest {full[0]:.4f}" if full is not None else ""))
