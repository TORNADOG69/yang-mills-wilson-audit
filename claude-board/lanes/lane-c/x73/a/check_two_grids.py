"""Exact finite alias and radial-loss tests. No floating Fourier tolerances."""
from fractions import Fraction as F
from math import gcd

count=0
for D in range(1,52,2):
    for n in range(-2*D,2*D+1):
        # Powers of a primitive Dth root. Group by order of the alias.
        order=D//gcd(n,D)
        bins=[0]*order
        for x in range(-(D//2),D//2+1):
            bins[(n*x//gcd(n,D))%order]+=1
        assert bins==[D//order]*order
        # For order>1 the grouped coefficients are a multiple of
        # 1+z+...+z^(order-1), zero at the primitive root.
        assert (order==1)==(n%D==0)
        count+=1
print(count,"uniform offset sums passed")

for j in range(1,1001):
    delta=F(j,1000)
    for alpha in (1,3,5):
        assert delta**(alpha+2)/(2**(alpha+2)-1)<=delta**3/7
for p in range(257):
    # Any real nested multiplier in [0,1] telescopes at the squared level.
    x=F(p,256)
    masks=[max(F(0),1-x*2**j) for j in range(12)]
    bands=[u*u-v*v for u,v in zip(masks,masks[1:])]
    assert min(bands)>=0 and sum(bands)+masks[-1]**2==masks[0]**2
print("3000 radial power checks and 257 nested spectrum tests passed")
