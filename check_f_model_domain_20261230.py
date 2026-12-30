"""Exact shape of D={|k|<1} for the F model: k=modulus of nome exp(-2 lam). Claim: the component at strong coupling is D={Re lam>0, |lam-i pi(n+1/2)|>pi/2 for all n};
in beta=1/lam it contains {Re beta>1/(4 pi), |Im beta|<1/pi} and its boundary there is |Im beta|=1/pi exactly.
Also the light-cone SU(2) lattice mass sinh(kappa/2)=1/sinh(pi Theta): Re kappa>0 iff |Im Theta|<1/2 (0<Re Theta)."""
import mpmath as mp, random
mp.mp.dps=20; random.seed(3)
def k(lam):
    Q=mp.exp(-2*mp.mpc(lam)); return mp.jtheta(2,0,Q)**2/mp.jtheta(3,0,Q)**2
bad=0;n=0;inside=0
while n<1500:
    l=mp.mpc(random.uniform(.12,2.5),random.uniform(-3.5,3.5)); d=min(abs(l-1j*mp.pi*(m+.5)) for m in range(-3,3))
    if abs(d-mp.pi/2)<1e-3: continue
    n+=1; a=abs(k(l)); bad+=(a>=1 and d>mp.pi/2); inside+=(a<1 and d<mp.pi/2)
print("lambda-plane description: %d random points, points of D with |k|>=1: %d; points inside the discs with |k|<1 (other components): %d"%(n,bad,inside))
bad=0
for _ in range(1500):
    b=mp.mpc(random.uniform(1/(4*mp.pi)+.001,3),random.uniform(-.6,.6))
    if abs(abs(b.imag)-1/mp.pi)<1e-3: continue
    bad+=((abs(k(1/b))<1)!=(abs(b.imag)<1/mp.pi))
print("beta=1/lambda strip: mismatches",bad)
bad=0
for _ in range(1500):
    t=mp.mpc(random.uniform(.05,2),random.uniform(-.95,.95))
    if abs(abs(t.imag)-.5)<1e-3: continue
    kap=2*mp.asinh(1/mp.sinh(mp.pi*t)); kap=kap if kap.real>=0 else -kap   # asinh has Re of the sign of its argument's real part
    r=mp.re(mp.asinh(1/mp.sinh(mp.pi*t))); bad+=((r>0)!=(abs(t.imag)<.5))
print("light-cone SU(2) strip: mismatches",bad)
