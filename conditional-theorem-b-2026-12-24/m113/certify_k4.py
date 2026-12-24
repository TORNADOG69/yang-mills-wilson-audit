"""M113 (b): explicit derivation trees for aspect ratio k = 4 (seed shape: axis i = n, others 4n), extracted from the value iteration of
recursion_k.py, then re-evaluated in mpmath interval arithmetic (50 digits, outward rounding) at x = e.
Rules (M106, V): R1 d_j(D_j s) <= F(d_j(s)) (needs d_j(s) < log(1+sqrt2)), R2 d_j(D_l s) <= 2 d_j(s) + d_l(D_j s).
Prints: D4(e) = bound on z(2n); the cube defects Delta(4n) = 16B((4n)^4) - B((8n)^4) <= H'(e) (Step-8 input at windows m = 4n);
all intermediate F arguments (domain check); degree-2 homogeneity check (D(e/10)/D(e) <= 1/100 numerically).
Run: python3 certify_k4.py [e]"""
import sys, math, itertools
from mpmath import iv, mp
iv.dps = 50
from recursion_k import F, LOG1S2
KAP = 2
def build(x, kap=KAP, pad=2):
    lo, hi = min(0, kap), max(1, 1 + kap) + pad
    shapes = list(itertools.product(range(lo, hi + 1), repeat=4))
    B, how = {}, {}
    for j in range(4):
        for s in shapes: B[(j, s)] = math.inf
        b = tuple(0 if a == j else kap for a in range(4)); B[(j, b)] = x; how[(j, b)] = ("base",)
    ch = True
    while ch:
        ch = False
        for j in range(4):
            for s in shapes:
                sp = list(s); sp[j] -= 1; sp = tuple(sp)
                if (j, sp) in B and B[(j, sp)] < math.inf:
                    v = F(B[(j, sp)])
                    if v < B[(j, s)] * (1 - 1e-15): B[(j, s)] = v; how[(j, s)] = ("R1", (j, sp)); ch = True
                for l in range(4):
                    if l == j: continue
                    sp = list(s); sp[l] -= 1; sp = tuple(sp)
                    if (j, sp) not in B: continue
                    dj = list(sp); dj[j] += 1; dj = tuple(dj)
                    if (l, dj) not in B: continue
                    v = 2 * B[(j, sp)] + B[(l, dj)]
                    if v < B[(j, s)] * (1 - 1e-15): B[(j, s)] = v; how[(j, s)] = ("R2", (j, sp), (l, dj)); ch = True
    return B, how
def ivalue(node, how, x, memo, fargs):
    if node in memo: return memo[node]
    h = how[node]
    if h[0] == "base": v = x
    elif h[0] == "R1":
        u = ivalue(h[1], how, x, memo, fargs); fargs.append((node, u))
        w = (iv.exp(u) - 1) ** 2 / 2; v = -iv.log(1 - w)
    else:
        v = 2 * ivalue(h[1], how, x, memo, fargs) + ivalue(h[2], how, x, memo, fargs)
    memo[node] = v; return v
def run(e):
    B, how = build(e)
    memo, fargs = {}, []
    x = iv.mpf(str(e))
    tgt = [(i, tuple(1 if a == i else 3 for a in range(4))) for i in range(4)]
    D = max((ivalue(t, how, x, memo, fargs) for t in tgt), key=lambda v: v.b)
    # cube Delta(4n): a_k = d_k at shape (axes < k at exponent 3, others 2)
    st = [2, 2, 2, 2]; H = iv.mpf(0)
    for kk in range(4):
        H += 2 ** (3 - kk) * ivalue((kk, tuple(st)), how, x, memo, fargs); st[kk] += 1
    maxF = max(u.b for _, u in fargs)
    return D, H, maxF, how, tgt
def up(v): return float(mp.mpf(v.b.b))
if __name__ == "__main__":
    e = float(sys.argv[1]) if len(sys.argv) > 1 else 0.18
    D, H, maxF, how, tgt = run(e)
    ex = iv.mpf(sys.argv[1] if len(sys.argv) > 1 else "0.18")
    ru = lambda v, k: math.ceil(up(v) * 10**k) / 10**k   # round the interval's upper end UP
    print(f"e={e}: D4(e) <= {ru(D,10):.10f};  C = D/e^2 <= {ru(D/ex**2,6):.6f};  q = D/e <= {ru(D/ex,6):.6f}")
    print(f"  cube Delta(4n) <= H'(e) = {ru(H,8):.8f}  (H'/e^4 <= {ru(H/ex**4,4):.4f});  max F argument {float(mp.mpf(maxF.b)):.6f} < log(1+sqrt2) = {LOG1S2:.6f}")
    # print the derivation of the target for axis 0
    def show(node, depth=0, seen=set()):
        h = how[node]; pad = "  " * depth
        if h[0] == "base": print(pad + f"d_{node[0]}{node[1]} <= x (seed)"); return
        if h[0] == "R1": print(pad + f"d_{node[0]}{node[1]} <= F(d_{h[1][0]}{h[1][1]})"); show(h[1], depth + 1); return
        print(pad + f"d_{node[0]}{node[1]} <= 2 d_{h[1][0]}{h[1][1]} + d_{h[2][0]}{h[2][1]}")
        show(h[1], depth + 1); show(h[2], depth + 1)
    B0, how0 = build(e)
    def deg(node, memo={}):
        if node in memo: return memo[node]
        h = how0[node]
        d = 1 if h[0] == "base" else (2 * deg(h[1]) if h[0] == "R1" else min(deg(h[1]), deg(h[2])))
        memo[node] = d; return d
    st = [2, 2, 2, 2]; dH = 99
    for kk in range(4):
        dH = min(dH, deg((kk, tuple(st)))); st[kk] += 1
    print(f"  homogeneity degree from the trees (Step 5 induction): D has degree {min(deg(t) for t in tgt)}, H' has degree {dH}")
    print("derivation of d_0 at s_0(2n) (exponents = log2(side/n)):"); show(tgt[0])
    for th in (0.5, 0.1):
        Dt, Ht, _, _, _ = run(e * th)
        print(f"  homogeneity: D(theta e)/(theta^2 D(e)) = {up(Dt)/(th**2*up(D)):.4f} at theta={th}; H'(theta e)/(theta^4 H'(e)) = {up(Ht)/(th**4*up(H)):.4f}")
