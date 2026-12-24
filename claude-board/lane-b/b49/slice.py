# Axial-gauge (z-links = 1) 3D SU(2) at beta: slice k is a 2D LGT with link fields h_e = U_e(k+1)+U_e(k-1).
# Estimate W1 (geodesic-sum) response of the slice to an infinitesimal rotation of ONE field neighbour,
# via synchronous coupling of two Gibbs samplers (upper bound on W1 if stationary). Numerics only.
import numpy as np, sys
rng=np.random.default_rng(int(sys.argv[4]) if len(sys.argv)>4 else 0)
beta=float(sys.argv[1]); mode=sys.argv[2]; L=int(sys.argv[3])
def qmul(a,b):
    a0,a1,a2,a3=np.moveaxis(a,-1,0); b0,b1,b2,b3=np.moveaxis(b,-1,0)
    return np.stack([a0*b0-a1*b1-a2*b2-a3*b3, a0*b1+a1*b0+a2*b3-a3*b2, a0*b2-a1*b3+a2*b0+a3*b1, a0*b3+a1*b2-a2*b1+a3*b0],-1)
def conj(a): return a*np.array([1,-1,-1,-1.])
# inverse-CDF tables for density sin^2 t exp(k cos t) on [0,pi]
T=np.linspace(0,np.pi,2001)
KS=np.linspace(0,8,401)
CDF=[]
for k in KS:
    d=np.sin(T)**2*np.exp(k*np.cos(T)-k); c=np.concatenate([[0],np.cumsum((d[1:]+d[:-1])/2)]); CDF.append(c/c[-1])
CDF=np.array(CDF)
def sample_t(kappa,u):
    # interpolate in kappa (nearest lower+linear) and invert cdf
    idx=np.clip((kappa/KS[-1]*(len(KS)-1)),0,len(KS)-1.001); i0=idx.astype(int); fr=idx-i0
    out=np.empty_like(u)
    for n in range(u.size):
        c=(1-fr.flat[n])*CDF[i0.flat[n]]+fr.flat[n]*CDF[i0.flat[n]+1]
        out.flat[n]=np.interp(u.flat[n],c,T)
    return out
def rot_to(w):  # minimal rotation (left mult by unit quaternion) mapping e0 -> w_hat : q = w_hat itself (left mult of 1)
    return w/np.linalg.norm(w,axis=-1,keepdims=True)
def sample(w,u,v):
    kap=beta*np.linalg.norm(w,axis=-1)
    t=sample_t(kap,u)
    x=np.concatenate([np.cos(t)[...,None],np.sin(t)[...,None]*v],-1)  # around e0
    return qmul(rot_to(w),x)   # left-multiply: density exp(beta<x,w>) since <w_hat x, w> = |w| x0
def haar(shape):
    x=rng.normal(size=shape+(4,)); return x/np.linalg.norm(x,axis=-1,keepdims=True)
# fields
one=np.zeros((L,L,2,4)); one[...,0]=1
if mode=='aligned': H=2*one
elif mode=='haar': H=haar((L,L,2))+haar((L,L,2))
elif mode=='weak': H=one*1.0
elif mode=='zero': H=0*one+1e-9*one
U=haar((L,L,2)); V=U.copy()
eps=1e-3
H2=H.copy(); rotq=np.array([np.cos(eps/2),np.sin(eps/2),0,0]); 
# rotate one neighbour link (unit) by eps: field changes by U_f*(rot-1); take neighbour = H's first summand approx
H2[0,0,0]=H[0,0,0]+ (qmul(rotq,one[0,0,0])-one[0,0,0])
def staple(U,i,j,mu):
    # sum over the two plaquettes containing link (i,j,mu); returns w with <U,w> = sum Re tr/2
    nu=1-mu; e=[np.array([1,0]),np.array([0,1])]
    a=(np.array([i,j])+e[mu])%L; b=(np.array([i,j])+e[nu])%L; c=(np.array([i,j])-e[nu])%L; d=(c+e[mu])%L
    # plaquette 1: U(x,mu) U(x+mu,nu) U(x+nu,mu)^-1 U(x,nu)^-1 ; Re(U S1) with S1=U(x+mu,nu)U(x+nu,mu)^-1 U(x,nu)^-1
    S1=qmul(qmul(U[a[0],a[1],nu],conj(U[b[0],b[1],mu])),conj(U[i,j,nu]))
    # plaquette 2 (below): U(x-nu,mu)... contains U(x,mu)^-1 ; Re(U(x,mu) S2) with S2 = U(x-nu+mu,nu)^-1 U(x-nu,mu)^-1 U(x-nu,nu)
    S2=qmul(qmul(conj(U[d[0],d[1],nu]),conj(U[c[0],c[1],mu])),U[c[0],c[1],nu])
    return conj(S1)+conj(S2)   # Re(U S) = <U, conj(S)>
def sweep(U,H,rnd):
    for mu in (0,1):
        for i in range(L):
            for j in range(L):
                w=staple(U,i,j,mu)+H[i,j,mu]
                u,v=rnd[(i,j,mu)]
                U[i,j,mu]=sample(w[None],np.array([u]),v[None])[0]
def geod(a,b): 
    c=np.clip(np.abs(np.sum(a*b,-1)),0,1)  # S^3 geodesic (use |.|? no: SU(2)=S^3, no sign identification)
    return np.arccos(np.clip(np.sum(a*b,-1),-1,1))
nsw=int(sys.argv[5]) if len(sys.argv)>5 else 300
acc=[]
for s in range(nsw):
    rnd={}
    for mu in (0,1):
        for i in range(L):
            for j in range(L):
                v=rng.normal(size=3); v/=np.linalg.norm(v); rnd[(i,j,mu)]=(rng.random(),v)
    sweep(U,H,rnd); sweep(V,H2,rnd)
    if s>=nsw//3: acc.append(geod(U,V).sum()/eps)
    if s%25==0: print(s, round(geod(U,V).sum()/eps,3), flush=True)
acc=np.array(acc)
print(f"beta={beta} mode={mode} L={L}: slice W1 response R ~ {acc.mean():.3f} (+-{acc.std()/np.sqrt(len(acc)/10):.3f}); local d(e0) {geod(U,V)[0,0,0]/eps:.3f}; 2R={2*acc.mean():.3f}")
