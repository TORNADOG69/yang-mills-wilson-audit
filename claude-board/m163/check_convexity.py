# M163: sufficient condition (C) for the stronger next-defect majorization, checked on the 19 parameter sets Dot's DAG actually uses.
# p = a/n, q = b/n (q > p > 1), h = upper bound on the time-n excited mass nu(n).
# (G)  Dot's guard:      (p-1)/(q-1) >= (1+h) h^(q-p)
# (C)  convexity:        (p-1) - h^p >= (q-1) (1+h^p)^2 h^(q-p)
# (G) is checked by the verifier; (C) is what the proof (M163 Lemma 2) needs.
import json, math
rows=[json.loads(l) for l in open('../m161/rev_sector_params.jsonl')]
allok=True
for r in rows:
    n,a,b,h=r['n'],r['a'],r['b'],r['hi']; p,q=a/n,b/n
    G=(p-1)/(q-1) >= (1+h)*h**(q-p)
    C=(p-1)-h**p >= (q-1)*(1+h**p)**2*h**(q-p)
    marginC=((p-1)-h**p)/((q-1)*(1+h**p)**2*h**(q-p))
    allok &= G and C
    print(f"n={n} a={a} b={b} h={h:.5f}  guard {G}  (C) {C}  (C) ratio {marginC:.2f}")
print("all 19 satisfy guard and (C):",allok)
# high-precision recheck with h rounded up by a relative 1e-9 (the dump stores floats of exact BigInt values)
from mpmath import mp, mpf
mp.dps=50; ok=True; worst=None
for r in rows:
    n,a,b=r['n'],r['a'],r['b']; h=mpf(r['hi'])*(1+mpf('1e-9')); p,q=mpf(a)/n,mpf(b)/n
    lhs=(p-1)-h**p; rhs=(q-1)*(1+h**p)**2*h**(q-p); ok&= lhs>rhs; m=lhs/rhs; worst=m if worst is None or m<worst else worst
print("high-precision (C) on all 19 with h rounded up:",ok,"  smallest ratio",mp.nstr(worst,6))
# random sanity of the convexity lemma: D convex along random segments inside K when (C) holds
import numpy as np
rng=np.random.default_rng(9); bad=0; tested=0
for _ in range(20000):
    n=int(rng.integers(1,5)); a=n+int(rng.integers(1,5)); b=a+int(rng.integers(1,6)); p,q=a/n,b/n
    h=10**rng.uniform(-4,-0.7)
    if not ((p-1)-h**p >= (q-1)*(1+h**p)**2*h**(q-p)): continue
    k=int(rng.integers(1,8)); y1=rng.dirichlet(np.ones(k))*h*rng.uniform(0,1); y2=rng.dirichlet(np.ones(k))*h*rng.uniform(0,1)
    D=lambda y: (q/p)*math.log1p((y**p).sum())-math.log1p((y**q).sum())
    t=rng.uniform(); tested+=1
    if D(t*y1+(1-t)*y2) > t*D(y1)+(1-t)*D(y2)+1e-15: bad+=1
print("convexity along random segments under (C): tested",tested,"violations",bad)
