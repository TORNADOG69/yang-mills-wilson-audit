# Linear-response LOWER bound on the 2x2x2 block Dobrushin-Shlosman coefficient (3D SU(2), beta*1/2 tr U_p),
# chordal link metric; boundary = cold (all outside links = 1) or a thermal sample. MC, not rigorous.
import numpy as np, itertools, sys
rng=np.random.default_rng(int(sys.argv[3]) if len(sys.argv)>3 else 1)
beta=float(sys.argv[1]); nsamp=int(sys.argv[2]); bc=sys.argv[4] if len(sys.argv)>4 else 'cold'
def qmul(a,b):
    a0,a1,a2,a3=a; b0,b1,b2,b3=b
    return np.array([a0*b0-a1*b1-a2*b2-a3*b3,a0*b1+a1*b0+a2*b3-a3*b2,a0*b2-a1*b3+a2*b0+a3*b1,a0*b3+a1*b2-a2*b1+a3*b0])
def qc(a): return a*np.array([1,-1,-1,-1])
N=6;d=3
U={}
for x in itertools.product(range(N),repeat=d):
    for mu in range(d): U[(x,mu)]=np.array([1.,0,0,0])
def sh(x,mu,k=1): y=list(x); y[mu]=(y[mu]+k)%N; return tuple(y)
def plaq_links(x,mu,nu): # oriented links of plaquette (x,mu,nu): (link,sign)
    return [((x,mu),1),((sh(x,mu),nu),1),((sh(x,nu),mu),-1),((x,nu),-1)]
P=[(x,mu,nu) for x in itertools.product(range(N),repeat=d) for mu in range(d) for nu in range(mu+1,d)]
def hol(p,Ud):
    r=np.array([1.,0,0,0])
    for (l,s) in plaq_links(*p): r=qmul(r,Ud[l] if s==1 else qc(Ud[l]))
    return r
inB=lambda x:all(1<=c<=2 for c in x)
B=[(x,mu) for x in itertools.product(range(N),repeat=d) for mu in range(d) if inB(x) and inB(sh(x,mu))]
Bset=set(B)
link_plaqs={}
for p in P:
    for (l,s) in plaq_links(*p): link_plaqs.setdefault(l,[]).append(p)
Pb=sorted({p for l in B for p in link_plaqs[l]})
dB=sorted({l for p in Pb for (l,s) in plaq_links(*p) if l not in Bset})
faces=[p for p in Pb if all(l in Bset for (l,s) in plaq_links(*p))]
print("block links",len(B),"boundary links",len(dB),"block plaqs",len(Pb),"faces",len(faces))
def staple(l):
    # V such that sum_{p ni l} 1/2 tr U_p = <U_l, V> (R^4 inner product)
    V=np.zeros(4)
    for p in link_plaqs[l]:
        ls=plaq_links(*p); i=[k for k,(m,s) in enumerate(ls) if m==l][0]
        rot=ls[i:]+ls[:i]; s0=rot[0][1]
        r=np.array([1.,0,0,0])
        for (m,s) in rot[1:]: r=qmul(r,U[m] if s==1 else qc(U[m]))
        # 1/2 tr(U^{s0} r) ; for s0=1: <U, qc(r)>; for s0=-1: 1/2tr(U^-1 r)=<U,r>
        V+= qc(r) if s0==1 else r
    return V
TG=np.linspace(-1,1,2001)
def draw(V):
    k=beta*np.linalg.norm(V); Vh=V/np.linalg.norm(V) if k>1e-12 else np.array([1.,0,0,0])
    dens=np.exp(k*(TG-1))*np.sqrt(np.clip(1-TG**2,0,None))
    cdf=np.concatenate([[0],np.cumsum((dens[1:]+dens[:-1])/2*np.diff(TG))]); cdf/=cdf[-1]
    t=np.interp(rng.random(),cdf,TG); n=rng.normal(size=3); n/=np.linalg.norm(n)
    w=np.array([t,*(np.sqrt(max(0,1-t*t))*n)])
    # sample U with <U,Vh> = t: U = w in frame where Vh=1, i.e. U = Vh * w? <Vh*w,Vh>=w0 ok (left mult isometry)
    return qmul(Vh,w)
if bc=='thermal':
    allL=list(U.keys())
    for sw in range(150):
        for l in allL: U[l]=draw(staple(l))
for l in B: U[l]=draw(staple(l))
taus=[np.array([0,1.,0,0]),np.array([0,0,1.,0]),np.array([0,0,0,1.])]
def dH(j,tau):
    # derivative of beta*sum_{p ni j} 1/2 tr U_p under U_j -> exp(eps tau) U_j  ; d/deps <tau*U_j, V_j>
    return beta*np.dot(qmul(tau,U[j]),staple(j))
for sw in range(200):
    for l in B: U[l]=draw(staple(l))
nB=len(B)
Xs=np.zeros((nsamp,nB,4)); Fs=np.zeros((nsamp,len(faces))); Ds=np.zeros((nsamp,len(dB),3))
for s in range(nsamp):
    for l in B: U[l]=draw(staple(l))
    for i,l in enumerate(B): Xs[s,i]=U[l]
    for i,p in enumerate(faces): Fs[s,i]=hol(p,U)[0]
    for i,j in enumerate(dB):
        for a,t in enumerate(taus): Ds[s,i,a]=dH(j,t)
Xc=Xs-Xs.mean(0); Dc=Ds-Ds.mean(0); Fc=Fs-Fs.mean(0)
cov=np.einsum('sbk,sja->jabk',Xc,Dc)/nsamp       # d/deps E[U_b] (4-vector)
resp=np.linalg.norm(cov,axis=3).sum(2)            # sum over block links of |dE U_b|, per (j,a)
cj=resp.max(1)
covF=np.abs(np.einsum('sp,sja->jap',Fc,Dc)/nsamp).sum(2).max(1)
# noise floor: same with shuffled D
Dsh=Dc[rng.permutation(nsamp)]
noise=np.linalg.norm(np.einsum('sbk,sja->jabk',Xc,Dsh)/nsamp,axis=3).sum(2).max(1)
print(bc,"beta",beta,"alpha_B lower (link chordal) =",cj.sum()/nB,"noise",noise.sum()/nB)
print(" gauge-inv face response sum_j sum_p |dE chi_p| /|B| =",covF.sum()/nB, " per-j max",covF.max())
