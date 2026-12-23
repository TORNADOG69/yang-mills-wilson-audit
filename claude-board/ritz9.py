# Rayleigh-Ritz for h = 1/2|p|^2 + V, V = 1/2 sum_{i<j}|C_i x C_j|^2 on R^9 (C: 3x3, rows spatial i, cols color), color-singlet channels.
# Basis: phi = poly(invariants) * exp(-alpha |C|^2/2 - gam * sum_i r_i^2/2) ; matrix elements by importance sampling.
import numpy as np, sys
rng=np.random.default_rng(int(sys.argv[1])); NS=int(sys.argv[2])
def V(C):
    c12=np.cross(C[:,0],C[:,1]); c23=np.cross(C[:,1],C[:,2]); c13=np.cross(C[:,0],C[:,2])
    return 0.5*((c12**2).sum(-1)+(c23**2).sum(-1)+(c13**2).sum(-1))
def inv(C):
    r=(C**2).sum(-1); s12=(C[:,0]*C[:,1]).sum(-1); s23=(C[:,1]*C[:,2]).sum(-1); s13=(C[:,0]*C[:,2]).sum(-1)
    R=r.sum(-1); Q=(r**2).sum(-1); S=s12**2+s23**2+s13**2; D=np.linalg.det(C)
    return r,s12,s23,s13,R,Q,S,D
def basis(C,ch,alpha,gam):
    r,s12,s23,s13,R,Q,S,D=inv(C)
    g=np.exp(-alpha*R/2-gam*Q/2)
    A=[np.ones_like(R),R,R**2,Q,S,D**2,R**3,R*Q,R*S]
    if ch=='A1': pre=[1]
    if ch=='E': pre=[r[:,0]-r[:,1]]
    if ch=='T2': pre=[s12]
    return np.array([p*a*g for p in pre for a in A])
def mats(ch,alpha,gam):
    sig=1/np.sqrt(alpha) # sample from Gaussian exp(-alpha|C|^2) i.e. std 1/sqrt(2 alpha)
    C=rng.normal(scale=1/np.sqrt(2*alpha),size=(NS,3,3))
    w=np.exp(alpha*(C**2).sum((1,2)))           # 1/density up to const
    B=basis(C,ch,alpha,gam); nb=B.shape[0]
    h=1e-4; G=np.zeros((nb,NS,9))
    for k in range(9):
        i,a=divmod(k,3); Cp=C.copy(); Cp[:,i,a]+=h; Cm=C.copy(); Cm[:,i,a]-=h
        G[:,:,k]=(basis(Cp,ch,alpha,gam)-basis(Cm,ch,alpha,gam))/(2*h)
    S=(B[:,None]*B[None]*w).mean(-1)
    T=0.5*((G[:,None]*G[None]).sum(-1)*w).mean(-1)
    U=(B[:,None]*B[None]*V(C)*w).mean(-1)
    H=T+U
    # generalized eigen with regularization
    ev,U_=np.linalg.eigh(S); keep=ev>1e-10*ev.max(); X=U_[:,keep]/np.sqrt(ev[keep])
    e=np.linalg.eigvalsh(X.T@H@X); return np.sort(e)
for alpha in [float(x) for x in sys.argv[3].split(",")]:
    for gam in [0.0]:
        out={ch:mats(ch,alpha,gam)[:2] for ch in ['A1','E','T2']}
        print(f"alpha={alpha} gam={gam}: A1 {np.round(out['A1'],3)}  E {np.round(out['E'][:1],3)}  T2 {np.round(out['T2'][:1],3)}",flush=True)
