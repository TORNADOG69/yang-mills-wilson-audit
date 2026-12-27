# B74 explicit model: Astra's ordered filtered reading on one shell of invariant mass m,
# Time variable t below is Astra's T = t_true - b (exponent e^{-TE}).
# G(t) = sum_alpha w_alpha * int_0^inf r^(alpha+1) f(r) chi^2(r) dr,  f = e^{-tE}(1-e^{-bE})^2/E, E = sqrt(m^2+r^2)  (TwoGrids.md).
# Checks: (1) R(t)=G(t+b)/G(t) nondecreasing, sup = e^{-b m}; (2) for m=0 the low-ball ratio -> 1 while the complement
# ratio stays <= e^{-bc} and the smallest-band fraction obeys (3e^2/7) delta^3: all of Astra's proven properties hold, no late q.
import numpy as np
from scipy.integrate import quad
b=1.0; c=1.0; C=2.0
def chi(r):
    if r<=c: return 1.0
    if r>=C: return 0.0
    th=(np.pi/2)*(r-c)/(C-c); return np.cos(th)
def G(t,m,filt,alphas=(1,3,5),w=None,cuts=None):
    if w is None: w=(m**4,(2/3)*m**2,4/45)   # Astra's spin-two density m^4 r + (2/3) m^2 r^3 + (4/45) r^5 (PhysicalCells l.43)
    tot=0
    for a,wa in zip(alphas,w):
        g=lambda r: r**(a+1)*np.exp(-t*np.sqrt(m*m+r*r))*(1-np.exp(-b*np.sqrt(m*m+r*r)))**2/max(np.sqrt(m*m+r*r),1e-300)*filt(r)
        ks=[0]+(cuts if cuts else [c,C])+[np.inf]
        tot+=wa*sum(quad(g,ks[i],ks[i+1],limit=400)[0] for i in range(len(ks)-1))
    return tot
W=lambda r: chi(r)**2; V=lambda r: 1-chi(r)**2; ONE=lambda r:1.0
for m in [0.0,0.3]:
    print("m =",m)
    prev=0
    for t in [5,10,20,40,80,160,320]:
        RW=G(t+b,m,W)/G(t,m,W); RV=G(t+b,m,V)/G(t,m,V); R=G(t+b,m,ONE)/G(t,m,ONE)
        assert RW>=prev-1e-12; prev=RW
        bd=(t/(t+b))**(29/4)
        print(f"  T={t:4d} R_low={RW:.5f} (<= (T/(T+b))^(29/4)={bd:.5f}? {RW<=bd+1e-12}) R_full={R:.5f} R_complement={RV:.5f} (<= e^-bc={np.exp(-b*c):.4f}? {RV<=np.exp(-b*c)+1e-12})  e^-bm={np.exp(-b*m):.5f}")
    T=40-b
    for d in [0.25,0.5,1.0]:
        frac=G(40,m,lambda r: 1.0 if r<=d/T else 0.0,cuts=[d/T])/G(40,m,ONE)
        print(f"  delta={d}: low-band fraction {frac:.3e} <= (3e^2/7)delta^3 = {3*np.e**2/7*d**3:.3e}: {frac<=3*np.e**2/7*d**3}")
