import json
from mpmath import mp, mpf
from fractions import Fraction as F
mp.dps=120
L=[json.loads(l) for l in open('./err.jsonl') if 'guardcheck' not in l]
worst=None
for x in L:
    Q=int(x['Q']); n,a,b=x['n'],x['a'],x['b']
    h=mpf(int(x['hi']))/Q; p=mpf(a)/n; q=mpf(b)/n
    lhs=(p-1)-h**p; rhs=(q-1)*(1+h**p)**2*h**(q-p)
    G=(p-1)/(q-1) - (1+h)*h**(q-p)
    # exact integer check of code guard
    hiQ=int(x['hi'])
    m=lhs/rhs
    worst=m if worst is None or m<worst else worst
    gs=[(int(g),mpf(int(w))/Q) for g,w in x['gs']]
    print(f"n={n} m={x['m']} a={a} b={b} h={mp.nstr(h,8)} (C) ratio {mp.nstr(m,8)} (G) slack {mp.nstr(G,5)} gs={[(g,mp.nstr(w,4)) for g,w in gs]} mass/h={mp.nstr(mpf(int(x['mass']))/int(x['hi']),3)}")
print("min (C) ratio",mp.nstr(worst,10))
