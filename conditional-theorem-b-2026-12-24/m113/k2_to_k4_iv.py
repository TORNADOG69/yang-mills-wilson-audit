"""M113 (b), interval version (review fix): Dot's k = 2 seed z^(2)(n) <= x  =>  bound on the k = 4 seed z^(4)(n) (axis i = n, others 4n).
Trees from certify_k4.build with kap = 1 (k = 2 base shapes), targets = k = 4 base shapes (axis i exponent 0, others 2); re-evaluated in
mpmath interval arithmetic with exact decimal x. Run: python3 k2_to_k4_iv.py"""
from mpmath import iv, mp
import math
from certify_k4 import build, ivalue
iv.dps = 50
for xs in ("0.0216", "0.022", "0.0232"):
    B, how = build(float(xs), kap=1, pad=2)
    memo, fargs = {}, []
    tg = [(i, tuple(0 if a == i else 2 for a in range(4))) for i in range(4)]
    v = max((ivalue(t, how, iv.mpf(xs), memo, fargs) for t in tg), key=lambda w: w.b)
    print(f"k=2 seed x={xs}: z4(n) <= {math.ceil(float(mp.mpf(v.b))*1e6)/1e6:.6f}; max F arg {float(mp.mpf(max(u.b for _,u in fargs))):.5f}")
