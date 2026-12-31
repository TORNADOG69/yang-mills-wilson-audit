"""N, model only: ideal gas of glueballs + Z2 flux loops on a cube of side 2t (units sqrt(sigma)=1).
How far does a weaker threshold for z shrink the box?  Also z of a compact U(1) Coulomb phase."""
import numpy as np, itertools
from math import pi,log,exp
def lognu(t,l,cut=9):
    tot=0; k=2*pi/l
    P=[(np.dot(p,p))*k*k for p in itertools.product(range(-cut,cut+1),repeat=3)]; P=np.array(P)
    for m,g in ((3.8,1),(5.6,5),(6.0,2)):     # 0++, 2++, a rough next group
        tot+=-g*np.log1p(-np.exp(-t*np.sqrt(m*m+P))).sum()
    # flux loops: Z2 flux in 3 directions, transverse+longitudinal momentum ignored longitudinally; at most counted singly/pairs
    e2=(l*l-2*pi/3)                            # Nambu-Goto ground state squared, d=4
    if e2<=0: return np.inf
    q=[(a*a+b*b)*k*k for a in range(-cut,cut+1) for b in range(-cut,cut+1)]
    tot+=3*np.sum(-np.log1p(-np.exp(-t*np.sqrt(e2+np.array(q)))))
    return tot
def z(t): l=2*t; return 2*lognu(t,l)-lognu(2*t,l)
def solve(c):
    a,b=.75,4.
    for _ in range(60):
        m=(a+b)/2
        if z(m)>c: a=m
        else: b=m
    return a
for c in (.022,.058,.13,log(2),1.94,5.65):
    t=solve(c); print(f'z={c:.3f}: t={t:.2f}  side={2*t:.2f}/sqrt(sigma) = {2*t*197.33/440:.2f} fm')
# U(1): photons on n x (2n)^3 with constant modes removed, plus flux sums, l=2t
def ph(tl,cut=14): return sum(-2*log(1-exp(-2*pi*tl*np.sqrt(np.dot(p,p)))) for p in itertools.product(range(-cut,cut+1),repeat=3) if any(p))
th=lambda x:sum(exp(-x*k*k) for k in range(-30,31))
phz=2*ph(.5,8)-ph(1.,8)
f=lambda g2:phz+2*3*(log(th(g2/4))+log(th(pi**2/g2)))-3*(log(th(g2/2))+log(th(2*pi**2/g2)))
print('photons',phz,'min over charge',min((f(g),g) for g in np.linspace(1,30,3000)))
