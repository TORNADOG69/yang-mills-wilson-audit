import numpy as np
from scipy.special import iv
from scipy.optimize import brentq
r2=lambda b: iv(2,b)/iv(1,b)
print("SU2 beta at r=sqrt2-1:", brentq(lambda b: r2(b)-(np.sqrt(2)-1),.1,10))
bs=brentq(lambda b: r2(b)-iv(1,1.0111)/iv(0,1.0111),.1,10)
print("SU2 beta match", bs, "SU2 j=1 weight I3/I1", iv(3,bs)/iv(1,bs), " U1 n=2 weight I2/I0", iv(2,1.0111)/iv(0,1.0111), "r^2", r2(bs)**2)
b0=11*2/(48*np.pi**2); print("steps per unit beta 1/(8 b0 ln2)=",1/(8*b0*np.log(2)), "steps from 10^44.6:", 10**44.6/(8*b0*np.log(2)))
# area-law-shaped extrapolation of D11
l1,p1,l2,p2=2.14,.088,2.95,.057; B=np.log(p1/p2)/(l2**2-l1**2); A=np.log(p1)+B*l1**2
for p in [0.0136,0.00117]:
    l=np.sqrt((A-np.log(p))/B); print("quadratic-in-l extrapolation p=",p," l=",l, "steps from 2.5:",np.log2(l/.188))
# LC check: V_s for D*Omega=(1-T^b)A*Omega, versus Euclidean two-time observable
rng=np.random.default_rng(0); lam=np.concatenate([[0],rng.uniform(.2,5,40)]); c=rng.normal(size=41); c[0]=0.7
b=1.0; G=lambda t: np.sum(c[1:]**2*np.exp(-t*lam[1:]))
V=lambda s: np.sum(c[1:]**2*np.exp(-s*lam[1:])*(1-np.exp(-b*lam[1:]))**2)
print("V0",V(0),"G0-2Gb+G2b",G(0)-2*G(b)+G(2*b)," E|Y|^2 for Y=A_0-A_b:",2*G(0)-2*G(b))
print("2V0-2V1",2*V(0)-2*V(1)," vs E|Y_1-Y_0|^2 (Y two-time):", 2*(2*G(0)-2*G(b)) - 2*(2*G(1)-G(1+b)-G(b-1)))
# low-energy weight: V0 vs Var(A)
print("Var(A)",G(0),"V0",V(0),"bound Var-2G(b)",G(0)-2*G(b))
# threshold: ratio <= e^{-b D} + C e^{cs/w} e^{-D(l-b-l0)}; with l at note threshold, second term = 1/2 (C=1)
for bD in [0.3,0.69,1.0]: print("bDelta",bD," ratio bound at note's threshold:",np.exp(-bD)+0.5)
