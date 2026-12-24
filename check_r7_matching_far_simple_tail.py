# Exact rational finite-graph bound via DJPR matching partition / Bregman.
# This is a high-simple tail bound ONLY, not all mixed labels or a gap proof.
from fractions import Fraction as F
from math import comb,factorial

def ceil_root(n,d,p):
    lo,hi=0,1
    while hi**p*d<n:hi*=2
    while hi-lo>1:
        m=(lo+hi)//2
        if m**p*d>=n:hi=m
        else:lo=m
    return hi

def m_bound(k):
    # rational fugacity grid, 8 equally spaced between dyadic scales
    best=comb(192,k)
    for a in range(-14,15):
        for b in range(8,16):
            t=F(b,8)*F(2)**a
            z=sum(F(comb(6,j)**2*factorial(j))*t**j for j in range(7))
            # Z_G(t) <= Z_K66(t)^(64/12) = z^(16/3)
            u=z**16/t**(3*k)
            best=min(best,ceil_root(u.numerator,u.denominator,3))
    if k==32: best=min(best,ceil_root(factorial(6)**32,1,6))
    return best
# r1 at actual beta=1 independently bounded .2402; variance χ²<=4 (pointwise).
r=F(1201,5000)
rows=[]
for l in range(20,65,2):
    k=l//2;m=m_bound(k); b=ceil_root(factorial(5)**k,1,5)
    # Each unoriented simple cycle is two ordered pairs of edge-disjoint k-matchings.
    n=(m*b+1)//2
    # also universal nonbacktracking upper, 64*6*5^(l-2) walk prefixes / 2l
    n=min(n,(64*6*5**(l-2)+2*l-1)//(2*l))
    # actual simple-loop variance ≤ 1+3 r2(4)^m if mask size≥ceil(l/Δ+1).
    # Every edge belongs to four plaquettes on 3D torus; opposite edges at most 4.
    # Adjacent coplaquette conflicts share one endpoint, hence at most 2 on simple cycle.
    # Maximum conflict degree <=6, independent mask >= ceil(l/7) <=10.
    # Actual unconditional marginal L22 r2 <=.275, Holder for k<=10; not pointwise.
    mask=(l+6)//7; v=1+3*F(275,1000)**mask
    trace=n*r**l*v
    rows.append((l,n,trace))
    print(l,n,format(float(trace),'.9g'))
for l in range(20,65,2):
    tr=sum(t for d,n,t in rows if d>=l)
    print('tail',l,'trace <=',format(float(tr),'.9g'),'HS2 <=',format(float(tr*tr),'.9g'))

for l,num,den in [(56,715,10**6),(58,18,10**6),(60,28,10**8)]:
    tr=sum(t for d,n,t in rows if d>=l); assert tr<F(num,den),(l,tr)
print("exact rational far-tail guards PASS")
