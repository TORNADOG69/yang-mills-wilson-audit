"""M113 (b): Dot's doubling recursion for aspect ratio k = 2^kap (seed shape: axis i = n, other three axes = k n).
Rules (all V in M106): (R1) d_j(D_j s) <= F(d_j(s)),  F(u) = -log(1 - (e^u - 1)^2/2), valid for u < log(1+sqrt 2);
(R2) d_j(D_l s) <= 2 d_j(s) + d_l(D_j s)  (exact cross identity minus a nonnegative term).
Base: d_j(s_j(n)) <= x for every j (s_j(n): exponent 0 on axis j, kap elsewhere; exponents are log2(side/n)).
Value iteration (least fixed point = best bound over all finite derivation trees inside the exponent box) for
  D_k(x) = bound on d_i(s_i(2n))           (the next-level seed)
  H_k(x) = 8a1 + 4a2 + 2a3 + a4, the telescoped Delta_k(2n) = 16 B(s(2n)) - B(s(4n)) along axes 1..4 (the Step 8 input)
Threshold e_k = sup{e : D_k(e) < e}; constant C_k = D_k(e)/e^2. Run: python3 recursion_k.py"""
import math, itertools, sys
LOG1S2 = math.log(1 + math.sqrt(2))
def F(u):
    if u >= LOG1S2: return math.inf
    w = (math.exp(u) - 1) ** 2 / 2
    return -math.log1p(-w)

def bounds(x, kap, pad=2, lo=None):
    lo = min(0, kap) if lo is None else lo
    hi = max(1, 1 + kap) + pad
    rng = range(lo, hi + 1)
    shapes = list(itertools.product(rng, repeat=4))
    B = {}
    for j in range(4):
        for s in shapes: B[(j, s)] = math.inf
        base = tuple(0 if a == j else kap for a in range(4))
        B[(j, base)] = x
    changed = True; it = 0
    while changed and it < 200:
        changed = False; it += 1
        for j in range(4):
            for s in shapes:
                best = B[(j, s)]
                # R1: s = D_j s'
                sp = list(s); sp[j] -= 1; sp = tuple(sp)
                if (j, sp) in B and B[(j, sp)] < math.inf:
                    v = F(B[(j, sp)]); best = min(best, v)
                # R2: s = D_l s', l != j: d_j(s) <= 2 d_j(s') + d_l(D_j s')
                for l in range(4):
                    if l == j: continue
                    sp = list(s); sp[l] -= 1; sp = tuple(sp)
                    if (j, sp) not in B: continue
                    djs = list(sp); djs[j] += 1; djs = tuple(djs)
                    if (l, djs) not in B: continue
                    v = 2 * B[(j, sp)] + B[(l, djs)]
                    best = min(best, v)
                if best < B[(j, s)] * (1 - 1e-15):
                    B[(j, s)] = best; changed = True
    return B

def DH(x, kap, pad=2):
    B = bounds(x, kap, pad)
    tgt = lambda i: tuple(1 if a == i else 1 + kap for a in range(4))
    D = max(B[(i, tgt(i))] for i in range(4))
    # Delta_k(2n): from s(2n) = (2n; 2kn...) [time axis 4 short] to s(4n), doubling axes 1,2,3,4 in order;
    # Delta = 16 B(s(2n)) - B(s(4n)) = sum_k 2^(4-k) a_k, a_k = d_k at shape with axes < k doubled.
    st = [1 + kap, 1 + kap, 1 + kap, 1]
    H = 0.0
    for kk in range(4):
        H += 2 ** (3 - kk) * B[(kk, tuple(st))]
        st[kk] += 1
    return D, H

def threshold(kap, pad=2):
    lo, hi = 1e-6, 0.88
    for _ in range(60):
        mid = (lo + hi) / 2
        D, _ = DH(mid, kap, pad)
        if D < mid: lo = mid
        else: hi = mid
    return lo

if __name__ == "__main__":
    for kap in (-1, 0, 1, 2, 3):
        k = 2.0 ** kap
        for pad in (1, 2):
            e = threshold(kap, pad)
            ee = e * 0.95
            D, H = DH(ee, kap, pad)
            Ds, _ = DH(ee / 100, kap, pad)
            print(f"k={k:5.2f} pad={pad}: threshold e_k={e:.5f}; at 0.95e_k={ee:.5f}: D={D:.3e} (C=D/x^2={D/ee**2:.2f}), "
                  f"H/x^2={H/ee**2:.2f}; small-x C={Ds/(ee/100)**2:.2f}")
    # Dot's own constants check (k = 2, x = 0.022): expect D <= 0.0204758, H <= 0.0353399
    D, H = DH(0.022, 1)
    print(f"check k=2, x=0.022: D={D:.7f} H={H:.7f} (M106: 0.0204758, 0.0353399)")
