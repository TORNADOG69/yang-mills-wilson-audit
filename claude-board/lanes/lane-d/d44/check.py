# D44 exact checks on random finite positive transfers (not SU(2)): (1) bracket sum w(1-x)^2/(1+nu)^2 <= C+ <= nu(1+nu);
# (2) conditional-Jensen bound K_cut + 1 <= E_{P+2d}|s|^4 / D_+^2 for a single-time insertion s = f(X) (Dot/Astra definitions).
import numpy as np
from scipy.linalg import expm
rng=np.random.default_rng(1); worst1=worst2=0; viol=0
for trial in range(3000):
    n=rng.integers(2,7); A=rng.normal(size=(n,n)); Hm=(A+A.T)/2*rng.uniform(.2,3)
    T=expm(-Hm); T=T/np.linalg.eigvalsh(T).max()
    if (T<=0).any(): continue                       # strictly positive kernel, positive definite
    lam=np.linalg.eigvalsh(T); lam=np.sort(lam)[::-1]
    P=2*int(rng.integers(3,10)); d=int(rng.integers(1,P//2)); h=P//2
    Z=lambda s: (lam**s).sum()
    Cp=Z(P+4*d)*Z(P)/Z(P+2*d)**2-1; Cm=Z(P+2*d)*Z(P-2*d)/Z(P)**2-1
    w=(lam[1:]/lam[0])**P; x=(lam[1:]/lam[0])**(2*d); nu=w.sum()
    lo=(w*(1-x)**2).sum()/(1+nu)**2; hi=nu*(1+nu)
    if not (lo<=Cp*(1+1e-9)+1e-15 and Cp<=hi*(1+1e-9)+1e-15): viol+=1
    worst1=max(worst1,Cp/hi) if hi>1e-8 else worst1
    # cut likelihood with a single-time mark f inside the source arc (arc length h+d on the stretched circle P+2d)
    f=rng.normal(size=n)*rng.choice([1,10],size=n); F=np.diag(f); mp=lambda k: np.linalg.matrix_power(T,k)
    i=int(rng.integers(0,h)); j=h-i
    N=mp(i)@F@mp(j+d); Kp=mp(h+d); Km=mp(h-d); Zp=Z(P+2*d)
    Hf=N/Kp; mu=Kp*Kp/Zp                           # forecast and stretched cut law (symmetric kernels)
    Dp=(mu*Hf**2).sum(); Kcut=(mu*Hf**4).sum()/Dp**2-1
    E4=np.trace(F**4@mp(P+2*d))/Zp
    if Kcut+1>E4/Dp**2*(1+1e-9): viol+=1
    worst2=max(worst2,(Kcut+1)/(E4/Dp**2))
    # also Dot's identity chi^2 = C_- : L = (Zp/Z(P)) Km/Kp, E_mu (L-1)^2
    L=(Zp/Z(P))*Km/Kp; chi=(mu*(L-1)**2).sum()
    if abs(chi-Cm)>1e-8*max(1,Cm): viol+=1
print("violations",viol," max C+/(nu(1+nu))",round(worst1,4)," max (K_cut+1)/(E|s|^4/D+^2)",round(worst2,4))
