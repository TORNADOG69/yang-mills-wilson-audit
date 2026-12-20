# Gaussian comparison: block-conditional covariance of F_12 at t=0,1 given all links outside a box (Dirichlet).
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as spl, itertools, sys
a=int(sys.argv[1]); dense = len(sys.argv)>2
lo=np.array([-a,-a,-a,-a]); hi=np.array([1+a,1+a,1+a,a])   # (t,x,y,z) box, symmetric about t=1/2
E=np.eye(4,dtype=int)
inbox=lambda s: np.all(s>=lo) and np.all(s<=hi)
links={}
for s in itertools.product(*[range(lo[i],hi[i]+1) for i in range(4)]):
    s=np.array(s)
    for mu in range(4):
        if inbox(s+E[mu]): links[(tuple(s),mu)]=len(links)
nB=len(links)
def plaq(s,mu,nu):
    s=np.array(s); v={}
    for (ss,m,sg) in [(s,mu,1),(s+E[mu],nu,1),(s+E[nu],mu,-1),(s,nu,-1)]:
        key=(tuple(ss),m)
        if key in links: v[links[key]]=v.get(links[key],0)+sg
    return v
rows=[];cols=[];vals=[]
for s in itertools.product(*[range(lo[i]-1,hi[i]+1) for i in range(4)]):
    for mu in range(4):
        for nu in range(mu+1,4):
            v=plaq(s,mu,nu)
            for i,x in v.items():
                for j,y in v.items(): rows.append(i);cols.append(j);vals.append(x*y)
Q=sp.csr_matrix((vals,(rows,cols)),shape=(nB,nB))
# interior-site gauge directions
gr=[];gc=[];gv=[];ng=0
for s in itertools.product(*[range(lo[i]+1,hi[i]) for i in range(4)]):
    s=np.array(s)
    for mu in range(4):
        gr.append(links[(tuple(s),mu)]);gc.append(ng);gv.append(-1)
        gr.append(links[(tuple(s-E[mu]),mu)]);gc.append(ng);gv.append(1)
    ng+=1
G=sp.csr_matrix((gv,(gr,gc)),shape=(nB,ng))
M=(Q+G@G.T).tocsc()
def vec(v):
    x=np.zeros(nB)
    for i,y in v.items(): x[i]=y
    return x
c0=vec(plaq((0,0,0,0),1,2)); c1=vec(plaq((1,0,0,0),1,2))
x0=spl.spsolve(M,c0)
CB00=c0@x0; CB01=c1@x0
if dense:
    Qd=Q.toarray().astype(float); w=np.linalg.eigvalsh(Qd); print("zero modes",np.sum(w<1e-9),"ng",ng); Qp=np.linalg.pinv(Qd,rcond=1e-10); print('dense check',c0@Qp@c0, c1@Qp@c0)
C00=0.5; C01=0.0688747457
D00=C00-CB00; D01=C01-CB01
EV=2*CB00**2+4*CB00*D00; EC=2*CB01**2+4*CB01*D01; VS=2*C00**2
bound_full=(EV+EC)/VS-1            # = rho_B - delta_B(1+rho_B), exact Gaussian value of the block bound
bound_local=(CB00**2+CB01**2)/C00**2-1   # D-terms dropped (worst-case-local lower bound on Var(Y|G))
print(f"a={a} nB={nB} ng={ng} CB00={CB00:.6f} CB01={CB01:.6f} capture={CB00/C00:.5f} delta_B={(D00/C00)**2:.3e} "
      f"rho_B={EC/EV:.5f} bound_full={bound_full:.5f} bound_local={bound_local:.5f} rho_G={(C01/C00)**2:.5f}")
