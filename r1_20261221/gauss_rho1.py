# Gaussian (linearized / free lattice Maxwell, temporal gauge) one-step ring autocorrelation of
# the spatial field strength F_12 and of the centered quadratic :F_12^2: (leading term of the SU(2)
# plaquette deficit and adjoint character). Exact mode sums; beta cancels exactly.
# Ring of period P, spatial torus L^3. C_P(t) = (1/L^3) sum_{k!=0} (s1+s2) cosh(w(P/2-t))/(2 sinh w sinh(wP/2)),
# cosh w = 1 + (s1+s2+s3)/2, s_i = 4 sin^2(k_i/2).  rho1(F)=C(1)/C(0); rho1(:F^2:)=(C(1)/C(0))^2 (Wick).
# Bound (Prop FF): rho1 >= exp(-k w_max), w_max = arccosh 7 (k = degree).
import numpy as np, sys
wmax=np.arccosh(7.0)
def C(L,P,t):
    k=2*np.pi*np.arange(L)/L; s=4*np.sin(k/2)**2
    s1,s2,s3=np.meshgrid(s,s,s,indexing='ij'); m=s1+s2+s3; msk=m>1e-12
    w=np.arccosh(1+m[msk]/2); num=(s1+s2)[msk]
    if np.isinf(P): val=num*np.exp(-w*t)/(2*np.sinh(w))
    else: val=num*np.cosh(w*(P/2-t))/(2*np.sinh(w)*np.sinh(w*P/2))
    return val.sum()/L**3
print(f"w_max=arccosh7={wmax:.4f}; bounds: deg1 e^-w={np.exp(-wmax):.4f}, deg2 e^-2w={np.exp(-2*wmax):.4f}")
for L in [4,6,8,12,16,24,32]:
    for P in [L, np.inf]:
        r=C(L,P,1)/C(L,P,0)
        print(f"L={L:3d} P={str(P):>4s}: rho1(F)={r:.4f}  rho1(:F^2:)={r*r:.4f}   ratio to bound {r*r/np.exp(-2*wmax):.2f}")
# 2x2 smear of the LINEAR field F (not the MC smear of the composite; see gauss_smear.py) (form factor |(1+e^{ik1})(1+e^{ik2})/4|^2), and Lemma J value e^{-eps}
def Cs(L,P,t,smear,deriv=False):
    k=2*np.pi*np.arange(L)/L; s=4*np.sin(k/2)**2; ff=np.abs((1+np.exp(1j*k))/2)**2
    s1,s2,s3=np.meshgrid(s,s,s,indexing='ij'); f1,f2,_=np.meshgrid(ff,ff,ff,indexing='ij')
    m=s1+s2+s3; msk=m>1e-12; w=np.arccosh(1+m[msk]/2); num=((s1+s2)*(f1*f2 if smear else 1))[msk]
    base=num*np.cosh(w*(P/2-t))/(2*np.sinh(w)*np.sinh(w*P/2))
    if deriv: base=base*(-w*np.tanh(w*(P/2-t)))
    return base.sum()/L**3
for L in [6,16]:
    for sm in [False,True]:
        c0,c1,d0=Cs(L,L,0,sm),Cs(L,L,1,sm),Cs(L,L,0,sm,True)
        eps=-2*d0/c0   # -(log C^2)'(0); note C_P'(0)=-sum w tanh(wP/2)... thermal ring
        print(f"L=P={L} smear={sm}: rho1(:F^2:)={(c1/c0)**2:.4f}  LemmaJ e^-eps={np.exp(-eps):.4f}")
