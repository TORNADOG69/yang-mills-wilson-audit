# Reviewer checks for D44 sec 4.
# (a) general width-w signed kernel D=[K_b,X] (X generic Hermitian of width wx): Jensen with minimal path function S=D/K_w
#     (two-time function of slab endpoints) -> K_cut+1 <= E|S|^4/D_+^2, where E|S|^4 carries 1/K_w^3 (inverse kernel at source width).
# (b) Dot's sec-6 commutator comparator: R4/kappa^2 with S=D/K_w, versus book kurtosis K_cut+1.
import numpy as np
from scipy.linalg import expm
mp=np.linalg.matrix_power
rng=np.random.default_rng(7); viol=0; tested=0
for t in range(4000):
    n=int(rng.integers(2,6)); A=rng.normal(size=(n,n)); T=expm(-(A+A.T)/2*rng.uniform(.2,2))
    if (T<=0).any(): continue
    T/=np.linalg.eigvalsh(T).max(); tested+=1
    b=int(rng.integers(1,3)); wx=int(rng.integers(1,3)); w=b+wx
    Y=rng.normal(size=(n,n)); X=(Y+Y.T)/2*mp(T,wx)   # generic Hermitian kernel of width wx (no positivity / product form)
    D=mp(T,b)@X-X@mp(T,b)
    i=int(rng.integers(0,3)); j=int(rng.integers(1,4)); d=int(rng.integers(0,j+1)); h=i+w+j; P=2*h
    Kw=mp(T,w); S=D/Kw
    N=mp(T,i)@D@mp(T,j+d); Kp=mp(T,h+d); Zp=np.trace(mp(T,P+2*d))
    H=N/Kp; mu=Kp*Kp.T/Zp; Dp=(mu*H**2).sum(); Kc=(mu*H**4).sum()/Dp**2-1
    # E|S|^4 on stretched circle: sum_{x,y} K_i-arc-free since S depends only on slab endpoints: law of (X_i, X_{i+w}) = Kw(x,y) K_{P+2d-w}(y,x)/Zp
    E4=(S**4*Kw*mp(T,P+2*d-w).T).sum()/Zp; E2=(S**2*Kw*mp(T,P+2*d-w).T).sum()/Zp
    if Kc+1>E4/Dp**2*(1+1e-9): viol+=1
print("(a) tested",tested,"violations",viol)
for k in [2,3,4,6,8]:
    n=2*k*k; eps=n**-2.; u=np.ones(n)/np.sqrt(n); v=np.zeros(n); v[0]=1/np.sqrt(2); v[1]=-1/np.sqrt(2)
    Pu=np.outer(u,u); T=Pu+eps*(np.eye(n)-Pu); i=1; b=1
    X=(np.outer(u,v)+np.outer(v,u))/((1-eps**b)*eps**i)
    D=mp(T,b)@X-X@mp(T,b); h=2*i+2; w=h-2*i; P=2*h
    M=mp(T,i)@D@mp(T,i); Kh=mp(T,h); Z=np.trace(mp(T,P))
    H=M/Kh; mu=Kh*Kh.T/Z; Dp=(mu*H**2).sum(); book=(mu*H**4).sum()/Dp**2
    Kw=mp(T,w); S=D/Kw; L=Kw*mp(T,P-w).T/Z; E2=(L*S**2).sum(); E4=(L*S**4).sum()
    print("(b) k",k,"n",n,"book K_cut+1 %.3g"%book,"R4 %.3g"%(E4/E2**2),"kappa %.3g"%(Dp/E2),"R4/kappa^2 %.3g"%(E4/Dp**2))
# (c) Dot's comparator at fixed n=8, eps -> 0 (gap grows): K_cut+1 stays bounded, kappa -> 0, so R4/kappa^2 -> infinity.
for eps in [1e-1,1e-2,1e-3,1e-4]:
    n=8; u=np.ones(n)/np.sqrt(n); v=np.zeros(n); v[0]=1/np.sqrt(2); v[1]=-1/np.sqrt(2)
    Pu=np.outer(u,u); T=Pu+eps*(np.eye(n)-Pu); i=1; b=1; X=np.outer(u,v)+np.outer(v,u)
    D=mp(T,b)@X-X@mp(T,b); h=2*i+2; w=h-2*i; P=2*h
    M=mp(T,i)@D@mp(T,i); Kh=mp(T,h); Z=np.trace(mp(T,P)); H=M/Kh; mu=Kh*Kh.T/Z; Dp=(mu*H**2).sum(); book=(mu*H**4).sum()/Dp**2
    Kw=mp(T,w); S=D/Kw; L=Kw*mp(T,P-w).T/Z; E2=(L*S**2).sum(); E4=(L*S**4).sum()
    print("(c) eps %.0e"%eps,"K_cut+1 %.3g"%book,"R4 %.3g"%(E4/E2**2),"kappa %.3g"%(Dp/E2),"R4/kappa^2 %.3g"%(E4/Dp**2))
