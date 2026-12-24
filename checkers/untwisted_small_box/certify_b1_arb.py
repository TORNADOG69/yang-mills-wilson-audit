#!/usr/bin/env python3
"""ONE-LOOP (outer-region BO) barrier: B_1(c) = sum_{q=+-1} sum_{ALL k} [e(k+qc/K) - e(k)] = W(c) + 2 e(c/K), the exact quadratic zero-point of nonconstant AND charged-constant modes
(the latter are fast in the outer region |C| >= g^{1/6}). Exactly center-periodic. Certify B_1 >= kappa c_max on [0,pi+w]^3. The k = 0 term 2e(c/K) is monotone in each |c_mu| and is
bounded at the lower corner (no Taylor through its cone point).
Previous docstring: B_v(c) = max(c1+c2+c3, 2 c_max) + W(c) >= kappa * c_max on the cube [0, pi+w]^3 (covers the gluing slabs).
mode 'H': fast energies K f (Kogut-Susskind); mode 'T': 2K asinh(f/2) (Wilson transfer). Arb intervals throughout; no float decisions in margins.
The valid constant-mode bounds are h >= sum|x_i| (sigma a 3-cycle) and h >= 2|x|_max (sigma(2)=sigma(3)=1, dropping T_1), each an operator inequality."""
import itertools, sys
from flint import arb, ctx
ctx.prec=80
K=int(sys.argv[1]); mode=sys.argv[2]; kappa=arb(sys.argv[3]); n=int(sys.argv[4]); w=arb(sys.argv[5])
PI=arb.pi(); R=PI+w     # cube side
ks=[[i,j,l] for i in range(K) for j in range(K) for l in range(K) if (i,j,l)!=(0,0,0)]
def s2(x): return 4*(x/2).sin()**2
shift=R/K
H=arb(0)
for q in (1,-1):
    for kk in ks:
        f2=arb(0)
        for km in kk:
            if km==0: continue
            p=2*PI*km/K; lo=p-shift; hi=p+shift
            # [lo,hi] inside (0,2pi) since shift < 2pi/K (R < 2pi): min of 4 sin^2(p/2) at an endpoint
            assert (lo>0) and (hi<2*PI)
            f2+=min(s2(lo).lower(),s2(hi).lower())
        f=f2.sqrt()
        H+= (2/f)/K if mode=='H' else (2/f+1)/K
def Wg(c0):
    Wv=arb(0); g=[arb(0)]*3
    for q in (1,-1):
        for kk in ks:
            p=[2*PI*kk[m]/K+q*c0[m]/K for m in range(3)]; p0=[2*PI*kk[m]/K for m in range(3)]
            f=sum(s2(x) for x in p).sqrt(); f0=sum(s2(x) for x in p0).sqrt()
            if mode=='H': Wv+=K*(f-f0); den=f
            else: Wv+=2*K*((f/2).asinh()-(f0/2).asinh()); den=f*(1+f*f/4).sqrt()
            g=[g[m]+q*p[m].sin()/den for m in range(3)]
    return Wv,g
def amax(xs):
    m=xs[0].upper()
    for x in xs[1:]:
        u=x.upper()
        if u>m: m=u
    return m
# small-c: W >= -H|c|^2/2 >= -1.5 H c_max^2 ; B_v >= 2c_max - 1.5 H c_max^2 >= kappa c_max for c_max <= (2-kappa)/(1.5H)
# small c: the k=0 term 2e(c/K) >= 2 c_max * 0.99 for c_max <= 0.1 (sin and asinh concavity: 2K sin(c/2K) >= c(1 - c^2/24K^2), asinh(x) >= x(1 - x^2/6)), so
# B_1 >= 1.98 c_max - 1.5 H c_max^2 >= kappa c_max for c_max <= (1.98 - kappa)/(1.5 H)
r0=((arb('1.98')-kappa)/(arb(1.5)*H)).lower(); assert r0 < arb('0.1')
fails=0; leaves=0; worst=None
def check(lo,hi,depth=0):
    global fails,leaves,worst
    # fundamental domain 0<=c3<=c2<=c1: skip boxes with hi[0] < lo[1] or hi[1] < lo[2] (rigorous: compare exact endpoints)
    if (hi[0].upper()<lo[1].lower()) or (hi[1].upper()<lo[2].lower()): return
    if amax(hi)<=r0: return
    c0=[(lo[m]+hi[m])/2 for m in range(3)]; hw=amax([(hi[m]-lo[m])/2 for m in range(3)])
    Wv,g=Wg(c0); Wlo=Wv-sum(abs(x) for x in g)*hw-arb(1.5)*H*hw*hw
    fl=sum(s2(x/K) for x in lo).sqrt()
    e0=K*fl if mode=='H' else 2*K*(fl/2).asinh()
    blo=(2*e0).lower()   # k = 0 charged constant modes: 2 polarizations x 1/2 x 2 charges = weight 1 per q
    m=blo+Wlo-kappa*amax(hi)
    if m>0:
        leaves+=1
        if worst is None or m.lower()<worst: worst=m.lower()
        return
    if depth>=9: fails+=1; return
    for s in itertools.product((0,1),repeat=3):
        l2=[lo[i]+s[i]*(hi[i]-lo[i])/2 for i in range(3)]; h2=[l2[i]+(hi[i]-lo[i])/2 for i in range(3)]
        check(l2,h2,depth+1)
for i,j,l in itertools.product(range(n),repeat=3):
    check([R*i/n,R*j/n,R*l/n],[R*(i+1)/n,R*(j+1)/n,R*(l+1)/n])
print(f"K={K} mode={mode} kappa={float(kappa)} cube [0,pi+{float(w)}]: H<={float(H):.3f} r0={float(r0):.4f} leaves {leaves} failures {fails} worst margin {float(worst) if worst is not None else None:+.5f} -> {'CERTIFIED (Arb)' if fails==0 else 'NOT certified'}",flush=True)
