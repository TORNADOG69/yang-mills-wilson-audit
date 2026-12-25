# B66: independent replay of Dot's odd-3^3 mixed-aspect chain with mpmath interval arithmetic (rigorous outward rounding).
# Recursion (Dot's 2026-12-24 mixed-aspect note + binary escort + first-cross cancellation):
#  step (n,m,k): u_0 = z; for axis i=0..3: pick t with (m/n)log(1+t^n) - log(1+t^m) >= u_i (and u_i < (m/n-1)log2),
#  a_i = (k/m)log(1+t^m) - log(1+t^k);  u_{i+1} = (k/m)u_i + a_i;  z(m,k) <= a_3.
#  first step: u_1 = (k/n)log(1+h_n) directly (cancellation), axes 1..3 as above.
import sys
from mpmath import iv, mp, mpf, log as flog, findroot
iv.dps=50; mp.dps=50
def I(x): return iv.mpf(x)
def run(h2, seq, verbose=True):
    z=None
    for j in range(len(seq)-2):
        n,m,k=seq[j:j+3]
        if j==0:
            u=I(k)/n*iv.log(1+I(h2)); start=1; a=[None]
        else:
            u=z; start=0; a=[]
        for i in range(start,4):
            assert u.b < (I(m)/n-1)*iv.log(2), "log2 guard"
            # numeric t solving g(t)=u (g decreasing in t? g increases with t on (0,1)); find smallest t with g(t)>=u
            g=lambda t: (mpf(m)/n)*flog(1+t**n)-flog(1+t**m)
            lo,hi=mpf(0),mpf(1)
            for _ in range(200):
                mid=(lo+hi)/2
                if g(mid)>=u.b: hi=mid
                else: lo=mid
            t=hi*(1+mpf(10)**-30)   # step slightly outward
            tI=I(t)
            gI=(I(m)/n)*iv.log(1+tI**n)-iv.log(1+tI**m)
            assert gI.a >= u.b, "g guard"
            ai=(I(k)/m)*iv.log(1+tI**m)-iv.log(1+tI**k)
            a.append(ai); u=(I(k)/m)*u+ai
        z=iv.mpf(a[3].b)
        if verbose: print((n,m,k), "z(m,k) <=", mp.nstr(z.b,15))
    return z.b
seqA=[2,3,4,6,9,13,19,28,41,63,83,166]
seqB=[2,3,4,6,9,13,19,27,39,57,83,121,182,240,480]
seqC=[2,3,4,6,9,13,20,26,52]
print("h2=.0087 chain A:"); zA=run('0.0087',seqA)
print("h2=.00875 chain B:"); zB=run('0.00875',seqB)
print("h2=.0085 chain C:"); zC=run('0.0085',seqC)
print("terminal (Lane B):", mp.nstr(zA,13), mp.nstr(zB,13), mp.nstr(zC,13), " Dot: .012673900404 .018214894767 .019536741251; threshold .0232")
