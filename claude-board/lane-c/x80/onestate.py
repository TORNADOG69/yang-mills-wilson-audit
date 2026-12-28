import math
caps={1.1:.000435,1.2:.001813,1.3:.003829,1.4:.006272,1.5:.009034,1.8:.018721,2.0:.026036}
E1=lambda L: math.sqrt(max(L*L-math.pi/3,0))
best=(9,0)
for r,c in caps.items():
    L=1.05
    while (L/r)*min(3.78,2*E1(L))<math.log(1/c): L+=0.001
    best=min(best,(L,r)); print(f"rho {r}: one-state L with E_min=min(m0,2E1) = {L:.3f}  (2E1 there {2*E1(L):.2f})")
print("min",best)
