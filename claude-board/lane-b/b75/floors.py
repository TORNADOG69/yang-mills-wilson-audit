# B75 floors. (1) Flux floor (C, uses E1(L) <= sigma L and M124 (i)): L sqrt(sigma) >= sqrt(rho log(3/c(rho))), rho = L/T.
# (2) Spectral plausibility (N): nu(T;L^3) ~ flux (3 windings, torelon E1 = sigma L - pi/(3L), transverse momenta 2pi n/L in 2D)
#     + glueballs 0++ (3.78 sqrt(sigma), mult 1) and 2++ (5.45, mult 5) with momenta 2pi n/L in 3D; smallest L with nu <= c(rho).
import math, itertools
caps={1.1:.000435,1.2:.001813,1.3:.003829,1.4:.006272,1.5:.009034,1.8:.018721,2.0:.026036,2.5:.046381,3.0:.068204,4.0:.110562,6.0:.175971}
def nu(T,L):
    s=0; E1=L-math.pi/(3*L)
    if E1<=0: return float('inf')
    R=range(-6,7)
    for n1,n2 in itertools.product(R,R):
        p2=(2*math.pi/L)**2*(n1*n1+n2*n2); s+=3*math.exp(-T*math.sqrt(E1*E1+p2))
    for m,g in [(3.78,1),(5.45,5)]:
        for n in itertools.product(range(-5,6),repeat=3):
            p2=(2*math.pi/L)**2*sum(x*x for x in n); s+=g*math.exp(-T*math.sqrt(m*m+p2))
    return s
print(" rho   cap c     flux floor (C)   spectral threshold L (N)   T there   flux share")
for rho,c in caps.items():
    ff=math.sqrt(rho*math.log(3/c))
    L=1.0
    while nu(L/rho,L)>c: L+=0.005
    T=L/rho; E1=L-math.pi/(3*L); fl=3*math.exp(-T*E1)
    print(f"{rho:4.1f}  {c:.6f}   {ff:.3f}            {L:.3f}                    {T:.3f}     {fl/nu(T,L):.2f}")
