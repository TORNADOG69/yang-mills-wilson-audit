# Free (g=0) twisted-box SU(2) -> three abelian colors; color a periodic in direction a, antiperiodic in the other two (P = 1).
# Zero-momentum shear source T12 = -sum_a (E1E2 + B1B2) creates pairs (k,-k). C(t) = sum_pairs |M|^2 e^{-2 omega t}.
import numpy as np, itertools
def pol(k):
    k=np.asarray(k,float); n=k/np.linalg.norm(k)
    a=np.array([1.,0,0]) if abs(n[0])<0.9 else np.array([0,1.,0])
    e1=np.cross(n,a); e1/=np.linalg.norm(e1); e2=np.cross(n,e1); return [e1,e2]
def amp(k,e,ep):
    w=np.linalg.norm(k)
    def m(e,ep):  # E1E2 + B1B2 term for a+_{k,e} a+_{-k,ep}, both orderings of (1,2)
        kx=np.cross(k,e); kxp=np.cross(k,ep)
        t=lambda i,j: -(w/2)*e[i]*ep[j] + kx[i]*kxp[j]/(2*w)   # sign from (ik x e)(-ik x e') = (k x e)(k x e')
        return t(0,1)+t(1,0)
    return -(m(e,ep)+m(ep,e))/2   # symmetrize over exchanging the two quanta
def C(t,nmax=12):
    tot=0.0; lowest=None
    for a in range(3):
        shift=np.array([0.5,0.5,0.5]); shift[a]=0.0
        for n in itertools.product(range(-nmax,nmax+1),repeat=3):
            k=2*np.pi*(np.array(n)+shift)
            if np.allclose(k,0): continue
            if tuple(-(np.array(n)+2*shift).astype(int)) < tuple(np.array(n)): pass
            w=np.linalg.norm(k); P=pol(k); Q=pol(-k)
            wt=sum(amp(k,e,ep)**2 for e in P for ep in Q)
            tot+=0.5*wt*np.exp(-2*w*t)   # 1/2: each unordered pair {k,-k} counted twice
            if wt>1e-12 and (lowest is None or w<lowest[0]-1e-9): lowest=(w,wt)
    return tot,lowest
for t in [0.25,0.5,1.0,1.5,2.0]:
    c,low=C(t); print(f"t={t}: C(t)={c:.6e}")
print("lowest pair energy 2w =",2*low[0],"(2*sqrt2*pi =",2*np.sqrt(2)*np.pi,") weight",low[1])
c05=C(0.5)[0]
for s in [1.0,1.5,2.0]: print(f"free retention ratio C({s})/C(0.5) = {C(s)[0]/c05:.4e};  lowest-pair-only bound {low[1]*0.5*np.exp(-2*low[0]*s)/c05:.4e}")
