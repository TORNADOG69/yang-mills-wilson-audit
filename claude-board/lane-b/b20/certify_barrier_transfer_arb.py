#!/usr/bin/env python3
"""TRANSFER-MATRIX version: fast energies 2K asinh(f/2) (isotropic Wilson transfer at fixed K) instead of K f. Per-mode Hessian bound (1/K)(2/f + 1) (V). Arb intervals."""
import numpy as np, itertools, sys
from flint import arb, ctx
ctx.prec=80
K=int(sys.argv[1]); kappa=arb(sys.argv[2]); wn=float(sys.argv[3])
PI=arb.pi()
ks=[[i,j,l] for i in range(K) for j in range(K) for l in range(K) if (i,j,l)!=(0,0,0)]
def s2(x): return 4*(x/2).sin()**2
# Hessian bound H = sum_{q,k} 2/(K fmin): fmin^2 = sum_mu min over p in [k_mu*2pi/K - pi/K, +pi/K] of 4 sin^2(p/2)
H=arb(0)
for q in (1,-1):
    for kk in ks:
        f2=arb(0)
        for km in kk:
            if km==0: f2+=0; continue
            lo=2*PI*km/K-PI/K; hi=2*PI*km/K+PI/K
            # interval [lo,hi] lies strictly inside (0,2pi) for km in 1..K-1, so min of 4 sin^2(p/2) is at an endpoint
            a,b=s2(lo),s2(hi); f2+= a if (a<b) else (b if (b<a) else arb(min(float(a.lower()),float(b.lower()))))
        H+=(2/f2.sqrt()+1)/K
H=arb(H.upper())
def Wg(c0):
    Wv=arb(0); g=[arb(0)]*3
    for q in (1,-1):
        for kk in ks:
            p=[2*PI*kk[m]/K+q*c0[m]/K for m in range(3)]; p0=[2*PI*kk[m]/K for m in range(3)]
            f=sum(s2(x) for x in p).sqrt(); f0=sum(s2(x) for x in p0).sqrt()
            Wv+=2*K*((f/2).asinh()-(f0/2).asinh())
            den=f*(1+f*f/4).sqrt()
            g=[g[m]+q*p[m].sin()/den for m in range(3)]
    return Wv,g
r0=(2-kappa)/(arb(1.5)*H)
n=int(np.ceil(np.pi/wn)); fails=0; leaves=0; worst=None
def check(lo,hi,depth=0):
    global fails,leaves,worst
    lof=[float(x) for x in lo]; hif=[float(x) for x in hi]
    if not (hif[0]>=lof[1] and hif[1]>=lof[2]): return
    if max(hif)<=float(r0.lower()): return
    c0=[(lo[m]+hi[m])/2 for m in range(3)]; hw=max((hi[m]-lo[m])/2 for m in range(3))
    Wv,g=Wg(c0); Wlo=Wv-sum(abs(x) for x in g)*hw-arb(1.5)*H*hw*hw
    a=sorted(lo,key=float,reverse=True); m=2*a[0]+a[1]+Wlo-kappa*max(hi,key=float)
    if m>0: leaves+=1; worst=m if worst is None or float(m.lower())<float(worst.lower()) else worst; return
    if depth>=8: fails+=1; return
    for s in itertools.product((0,1),repeat=3):
        l2=[lo[i]+s[i]*(hi[i]-lo[i])/2 for i in range(3)]; h2=[l2[i]+(hi[i]-lo[i])/2 for i in range(3)]
        check(l2,h2,depth+1)
for i,j,l in itertools.product(range(n),repeat=3):
    lo=[PI*i/n,PI*j/n,PI*l/n]; hi=[PI*(i+1)/n,PI*(j+1)/n,PI*(l+1)/n]; check(lo,hi)
print(f"K={K}: H <= {float(H):.3f}, r0 >= {float(r0.lower()):.4f}; leaves {leaves}, failures {fails}, worst margin lower bound {float(worst.lower()):+.5f} -> {'TRANSFER CERTIFIED (Arb intervals)' if fails==0 else 'NOT certified'}")
