"""M112: free 4D Maxwell (2 pol, k != 0): z_S(t) = 2 log Tr T^t - log Tr T^{2t} on a FIXED spatial torus S^3.
(i) nonincreasing in t at fixed S (V: log Tr T^t convex in t); (ii) increasing in S at fixed t, roughly like |S| (thermal pressure).
Run: python3 z_fixed_shape.py"""
import math, itertools
def zS(t,S):
    s=0.0
    for ks in itertools.product(range(S),repeat=3):
        if not any(ks): continue
        w=2*math.asinh(math.sqrt(sum(math.sin(math.pi*k/S)**2 for k in ks)))
        s+=2*(-2*math.log1p(-math.exp(-t*w))+math.log1p(-math.exp(-2*t*w)))
    return s
print("fixed S=8, varying t:", [round(zS(t,8),4) for t in (1,2,3,4,6,8)])
print("fixed t=2, varying S:", [(S,round(zS(2,S),3)) for S in (4,8,12,16,24)])
