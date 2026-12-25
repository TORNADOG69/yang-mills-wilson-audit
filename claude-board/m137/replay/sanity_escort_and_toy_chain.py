# Sanity (not a proof): (i) random test of the binary-escort extremizer lemma;
# (ii) toy 4D "partition function" with positive transfer in every axis, checking the chain bound is an upper bound.
import mpmath as mp, random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
mp.mp.dps = 40
random.seed(1)
worst = -1e9; trials = 0
for _ in range(20000):
    L = random.randint(2, 8)
    p = [random.random() ** random.choice([1, 3, 8, 20]) for _ in range(L)]
    p.sort(reverse=True); p[0] += random.random() * 5
    p = [mp.mpf(x) for x in p]; S = sum(p); p = [x / S for x in p]
    r = mp.mpf(random.choice([1.2, 1.5, 4 / 3., 2, 3])); s = mp.mpf(random.choice([1.1, 4 / 3., 1.5, 2, 3]))
    P = sum(x ** r for x in p)
    d_r = -mp.log(P)
    if d_r >= (r - 1) * mp.log(2): continue
    g = lambda nu: r * mp.log(1 + nu) - mp.log(1 + nu ** r) - d_r
    lo, hi = mp.mpf(0), mp.mpf(1)
    for _ in range(140):
        mid = (lo + hi) / 2
        if g(mid) >= 0: hi = mid
        else: lo = mid
    nu = hi
    lhs = s * mp.log(P) - mp.log(sum(x ** (r * s) for x in p))
    rhs = s * mp.log(1 + nu ** r) - mp.log(1 + nu ** (r * s))
    worst = max(worst, float(lhs - rhs)); trials += 1
print("binary escort lemma random trials:", trials, " max(lhs - rhs) =", worst, "(must be <= ~0)")

# toy model: B(n) = sum_i (prod_{l!=i} n_l) * log(sum_j lam_j^{n_i})
from short_chain_2348 import chain
from fractions import Fraction as Fr
def toy(lams):
    lams = [mp.mpf(x) for x in lams]
    def B(n):
        tot = mp.mpf(0)
        for i in range(4):
            pr = 1
            for l in range(4):
                if l != i: pr *= n[l]
            tot += pr * mp.log(sum(x ** n[i] for x in lams))
        return tot
    return B
for lams in ([1, 0.0128], [1, 0.012, 0.004, 0.003], [1, 0.0105, 0.0105], [1, 0.02]):
    B = toy(lams)
    # h_t for axis-0 transfer with transverse 3^3 : (sum (lam/lam0)^t)^27 - 1
    h2 = (sum((mp.mpf(x) / lams[0]) ** 2 for x in lams)) ** 27 - 1
    def d(r, i, x):
        y = list(x); y[i] = int(y[i] * r); return r * B(x) - B(y)
    z34 = max(d(mp.mpf(4) / 3, i, [4 if l != i else 3 for l in range(4)]) for i in range(4))
    z48 = max(d(mp.mpf(2), i, [8 if l != i else 4 for l in range(4)]) for i in range(4))
    H = Fr(str(mp.nstr(h2 * (1 + mp.mpf(10) ** -12), 20)))
    zb, out = chain([2, 3, 4, 8], H, verbose=False)
    print(f"toy lams={lams}: h2={float(h2):.6g}  true z(3,4)={float(z34):.6g} bound {float(out[0][1]):.6g} | true z(4,8)={float(z48):.6g} bound {float(zb):.6g}",
          "OK" if float(z34) <= float(out[0][1]) and float(z48) <= float(zb) else "VIOLATION")
