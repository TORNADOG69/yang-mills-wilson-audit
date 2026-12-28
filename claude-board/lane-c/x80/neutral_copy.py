# B79 (N): spectral thresholds if the criterion saw only the neutral (e = 0) sector, with the same chain caps c(rho) (B75) and
# (a) glueballs 0++ 3.78, 2++ 5.45 (x5) with 3D momenta; (b) the ideal "one state only" bound e^{-T m0} <= c; vs B75's full (with flux).
import math, itertools
caps={1.1:.000435,1.2:.001813,1.3:.003829,1.4:.006272,1.5:.009034,1.8:.018721,2.0:.026036,2.5:.046381,3.0:.068204}
def nu0(T,L):
    s=0
    for m,g in [(3.78,1),(5.45,5)]:
        for n in itertools.product(range(-5,6),repeat=3):
            p2=(2*math.pi/L)**2*sum(x*x for x in n); s+=g*math.exp(-T*math.sqrt(m*m+p2))
    return s
print(" rho   c        neutral-only L (N)   one-state ideal L = rho*log(1/c)/3.78")
for r,c in caps.items():
    L=0.5
    while nu0(L/r,L)>c: L+=0.005
    print(f"{r:4.1f}  {c:.6f}   {L:.3f}               {r*math.log(1/c)/3.78:.3f}")
