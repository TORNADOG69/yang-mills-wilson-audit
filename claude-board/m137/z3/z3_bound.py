# M137/z3: independent RIGOROUS two-sided bound on z3(1, 2^3), the normalized partition function of
# 3D SU(2) Wilson lattice gauge theory, S = beta sum_p (1 - tr U_p / 2), beta = 1, periodic 2x2x2 torus
# (8 sites, 24 links, 24 plaquettes), face weight f(U) = exp(beta cos th)/c0(beta), c0 = 2 I1(beta)/beta,
# f = sum_n d_n r_n chi_n, d_n = n+1, r_n = I_{n+1}/I_1 (n = 2j).
#
# Exact identity (temporal gauge, 2 slices of the 2x2 periodic slice graph Gamma: 4 vertices, 8 edges, double edges):
#   z3 = z2(1)^2 * TrG2,   TrG2 = sum_{a,b} lam_a lam_b M_ab^2,   M_ab = <phi_a, mu2 phi_b>,
#   phi_a = real orthonormal gauge-invariant spin networks on Gamma, lam_a = prod_e r_{n_e}(1),
#   mu2 = prod_{4 spatial plaquettes} f / z2(1) (probability density, Haar on the 8 links).
# Every term is >= 0, so truncations give LOWER bounds; the UPPER bound uses Parseval
# (sum_b M_ab^2 = ||mu2 phi_a||^2), AM-GM and the tree-gauge reproducing-kernel pin.
# All arithmetic: exact Fractions, intervals [lo, hi] with explicit series tails.
from fractions import Fraction as Fr
import itertools, math, sys

def dec(q, n=13): return f"{float(q):.{n}g}"

class I:
    """closed interval of Fractions (outward exact)"""
    def __init__(s, lo, hi=None):
        s.lo = Fr(lo); s.hi = Fr(lo if hi is None else hi); assert s.lo <= s.hi
    def __add__(s, o): o = o if isinstance(o, I) else I(o); return I(s.lo + o.lo, s.hi + o.hi)
    __radd__ = __add__
    def __neg__(s): return I(-s.hi, -s.lo)
    def __sub__(s, o): o = o if isinstance(o, I) else I(o); return I(s.lo - o.hi, s.hi - o.lo)
    def __rsub__(s, o): return I(o) - s
    def __mul__(s, o):
        o = o if isinstance(o, I) else I(o)
        p = [s.lo * o.lo, s.lo * o.hi, s.hi * o.lo, s.hi * o.hi]; return I(min(p), max(p))
    __rmul__ = __mul__
    def __truediv__(s, o):
        o = o if isinstance(o, I) else I(o); assert o.lo > 0
        return s * I(1 / o.hi, 1 / o.lo)
    def __pow__(s, k):
        r = I(1)
        for _ in range(k): r = r * s
        return r
    def __repr__(s): return f"[{dec(s.lo)}, {dec(s.hi)}]"

def bessel_I(nu, x, K=60):
    """I_nu(x) = sum_k (x/2)^(2k+nu)/(k!(k+nu)!), enclosure with geometric tail"""
    h = Fr(x) / 2
    t = h ** nu / math.factorial(nu); s = Fr(0)
    for k in range(K + 1):
        s += t; t = t * h * h / ((k + 1) * (k + 1 + nu))
    rho = h * h / ((K + 2) * (K + 2 + nu)); assert rho < 1
    return I(s, s + t / (1 - rho))

NMAX = 30
def r_table(x):
    I1 = bessel_I(1, x)
    return [bessel_I(n + 1, x) / I1 for n in range(NMAX + 1)], I1

def tail_bound(x, p, N):
    """rigorous upper bound on sum_{n>N} r_n(x)^p, using I_{n+1}(x) <= (x/2)^(n+1) e^{x^2/4}/(n+1)!"""
    x = Fr(x); h = x / 2
    E = Fr(2719, 1000) ** ((x * x / 4).__ceil__())  # e^{x^2/4} <= e^{ceil(x^2/4)} <= 2.719^ceil
    I1lo = bessel_I(1, x).lo
    term = lambda n: (h ** (n + 1) * E / math.factorial(n + 1) / I1lo) ** p
    t = term(N + 1); ratio = (h / (N + 3)) ** p; assert ratio < 1
    return t / (1 - ratio)

R1, I1_1 = r_table(1)
R2, I1_2 = r_table(2)
N = 25
def S(gen):  # interval sum
    out = I(0)
    for g in gen: out = out + g
    return out

# ---- 2D (2x2 periodic torus) exact quantities via the row transfer T2 = sum_k r_k^2 |chi_k><chi_k| on class
#      functions of the row Polyakov holonomy h; z2 = Tr T2^2 = sum r_k^4.
def z2(R, x): return S(R[k] ** 4 for k in range(N + 1)) + I(0, tail_bound(x, 4, N))
z2_1 = z2(R1, 1); z2_2 = z2(R2, 2)
# e = E_mu2[chi_1(h)] (adjoint Polyakov loop, n=2): N_{2,k}^k = 1 iff k >= 1
e1 = (S(R1[k] ** 4 for k in range(1, N + 1)) + I(0, tail_bound(1, 4, N))) / z2_1
e2 = (S(R2[k] ** 4 for k in range(1, N + 1)) + I(0, tail_bound(2, 4, N))) / z2_2     # same at beta = 2 (measure nu)
# c = E_mu2[chi_{1/2}(h_0) chi_{1/2}(h_1)] = Tr(M T2 M T2)/z2 = 2 sum_k r_k^2 r_{k+1}^2 / z2
c1 = (2 * S(R1[k] ** 2 * R1[k + 1] ** 2 for k in range(N)) + I(0, 2 * tail_bound(1, 4, N - 1))) / z2_1
# P = E_mu2[chi_{1/2}(U_p)]: face coefficient of f*chi_1 on chi_k is ((k+2) r_{k+1} + k r_{k-1})/(k+1); torus gluing
def chat(R, k): return ((k + 2) * R[k + 1] + (k * R[k - 1] if k >= 1 else 0)) / (k + 1)
P1 = (S(chat(R1, k) * R1[k] ** 3 for k in range(N)) + I(0, 2 * tail_bound(1, 4, N - 2))) / z2_1
# (tail: chat_k r_k^3 <= ((k+2)/(k+1) r_{k+1} + r_{k-1}) r_k^3 <= 2 r_{k-1}^4 for k>=2 since r is decreasing)
c0 = lambda I1v, x: 2 * I1v / x
D2 = (c0(I1_2, 2) / c0(I1_1, 1) ** 2) ** 4 * z2_2 / z2_1 ** 2   # D2 = int mu2^2 = ||mu2||^2

r1, r2 = R1[1], R1[2]
print("r1(1) =", r1, " r2(1) =", r2)
print("z2(1) =", z2_1, " z2(2) =", z2_2, " D2 =", D2)
print("E[chi_1(h)] beta=1:", e1, " beta=2:", e2)
print("E[W_H0 W_H1] =", c1, "   E[chi_1/2(U_p)] =", P1)
# monotonicity facts used: r_{n+1} <= r_n / 6 for n >= 1 at beta = 1 (termwise I_{n+2}/I_{n+1} <= 1/(2(n+2)))
assert r1.lo > Fr(1, 6) and r2.hi <= r1.lo ** 2

# ---- slice graph Gamma and its label arrays
V = [(x, y) for x in range(2) for y in range(2)]; vi = {v: i for i, v in enumerate(V)}
E = []
for (x, y) in V:
    E.append((vi[(x, y)], vi[((x + 1) % 2, y)], 1, x))   # e1(x,y): dir-1 link, x-coordinate of its start
    E.append((vi[(x, y)], vi[(x, (y + 1) % 2)], 2, y))   # e2(x,y)
inc = [[k for k, e in enumerate(E) if v in e[:2]] for v in range(4)]
assert all(len(l) == 4 for l in inc)
def admissible(n):
    for v in range(4):
        s = [n[k] for k in inc[v]]
        if sum(s) % 2 or 2 * max(s) > sum(s): return False
    return True
def charge(n):  # Z2 x Z2 center charge: parity of labels on dir-1 links starting at x=0, dir-2 links starting at y=0
    return (sum(n[k] for k, e in enumerate(E) if e[2] == 1 and e[3] == 0) % 2,
            sum(n[k] for k, e in enumerate(E) if e[2] == 2 and e[3] == 0) % 2)
def is_tree(T):
    p = list(range(4))
    def f(a):
        while p[a] != a: a = p[a]
        return a
    for k in T:
        a, b = f(E[k][0]), f(E[k][1])
        if a == b: return False
        p[a] = b
    return True
TREES = [T for T in itertools.combinations(range(8), 3) if is_tree(T)]
def pin(n):  # min over spanning trees of prod_{chords} (n_c+1)^2  >=  sup_U sum_{a in V_n} |phi_a(U)|^2
    return min(math.prod((n[k] + 1) ** 2 for k in range(8) if k not in T) for T in TREES)
def lam(n): return math.prod((R1[k] for k in n), start=I(1)) if False else _lam(n)
def _lam(n):
    out = I(1)
    for k in n: out = out * R1[k]
    return out

KMAX = 16
arrays = {k: [] for k in range(KMAX + 1)}
def gen(prefix, budget):
    if len(prefix) == 8:
        yield tuple(prefix); return
    for v in range(budget + 1):
        yield from gen(prefix + [v], budget - v)
for n in gen([], KMAX):
    if admissible(n): arrays[sum(n)].append(n)
print("admissible label arrays by degree:", [len(arrays[k]) for k in range(KMAX + 1)])
assert len(arrays[2]) == 4 and len(arrays[4]) == 26 and all(len(arrays[k]) == 0 for k in range(1, KMAX + 1, 2))
# classify degree-4 arrays
F = arrays[4]
neutral4 = [n for n in F if charge(n) == (0, 0)]
print("degree-4 arrays:", len(F), " neutral:", len(neutral4))

# plaquette boundary label arrays (contractible 4-cycles), doubled windings, parallel winding pairs
def plaq(x, y):
    n = [0] * 8
    for k in (2 * vi[(x, y)], 2 * vi[((x + 1) % 2, y)] + 1, 2 * vi[(x, (y + 1) % 2)], 2 * vi[(x, y)] + 1): n[k] += 1
    return tuple(n)
PL = {plaq(x, y) for x in range(2) for y in range(2)}
def wind(d, c):  # winding 2-cycle in direction d at transverse coordinate c
    n = [0] * 8
    for (x, y) in V:
        if d == 1 and y == c: n[2 * vi[(x, y)]] = 1
        if d == 2 and x == c: n[2 * vi[(x, y)] + 1] = 1
    return tuple(n)
W = [wind(1, 0), wind(1, 1), wind(2, 0), wind(2, 1)]
assert set(W) == set(arrays[2])
DBL = [tuple(2 * t for t in w) for w in W]
PAIRS = [tuple(a + b for a, b in zip(W[0], W[1])), tuple(a + b for a, b in zip(W[2], W[3]))]
assert len(PL) == 4 and set(neutral4) == PL | set(DBL) | set(PAIRS)

# ---- term A = sum_{b != 0} lam_b M_0b^2 ; M_0b = E_mu2[phi_b]; only neutral b, degree >= 4
# degree 4 neutral: plaquettes (lam r1^4, mean P), doubled windings phi = chi_1(h) (lam r2^2, mean e),
# parallel pairs phi = W W' (lam r1^4, mean c).  Degree >= 6: lam <= r1^6 and Parseval sum_{b!=0} M_0b^2 = D2 - 1.
A4 = 4 * r1 ** 4 * P1 ** 2 + 4 * r2 ** 2 * e1 ** 2 + 2 * r1 ** 4 * c1 ** 2
M0sq4 = 4 * P1 ** 2 + 4 * e1 ** 2 + 2 * c1 ** 2
A_rest_hi = (r1 ** 6 * (D2 - 1 - M0sq4)).hi
A_hi = A4.hi + A_rest_hi
# ---- term B_WW: 4x4 Gram of windings: diag 1+e, same-direction off-diag c, cross-direction 0 (center charge)
BWW = 4 * r1 ** 4 * ((1 + e1) ** 2 + c1 ** 2)
# ---- term 2 B_WX (X = degree >= 4): <= 2 sum_{a in W} r1^2 * Lam_X * (||mu2 W_a||^2 - sum_{b in {0} u W} M_ab^2)
#      ||mu2 W_a||^2 = D2 E_nu[W_a^2] = D2 (1 + e(beta=2)); M_a0 = 0; Lam_X = r1^4 (r2^2 <= r1^4)
BWX2_hi = (2 * 4 * r1 ** 2 * r1 ** 4 * (D2 * (1 + e2) - (1 + e1) ** 2 - c1 ** 2)).hi
# ---- term B_XX <= sum_{a in X} lam_a^2 ||mu2 phi_a||^2 <= D2 sum_{L deg>=4} lam_L^2 pin(L)
pinsum = {k: S(_lam(n) ** 2 * pin(n) for n in arrays[k]) for k in range(4, KMAX + 1, 2)}
for k in range(4, KMAX + 1, 2): print(f"  degree {k}: {len(arrays[k])} arrays, sum lam^2 pin <= {dec(pinsum[k].hi)}")
# degree > KMAX: #arrays of degree k <= C(k+7,7), lam^2 pin <= r1^(2k) 4^(5k/8) <= w^k, w = 0.13723 (w^8 >= r1^16 4^5)
w = Fr(13723, 100000); assert w ** 8 >= r1.hi ** 16 * 4 ** 5
# every spanning tree has weight >= (3/8) deg (matroid greedy, min rank/|S| = 3/8), so chord sum <= 5 deg/8
rho = min(Fr(max(sum(1 for k in T if k in Sset) for T in TREES), len(Sset))  # max forest inside S = rank
          for m in range(1, 9) for Sset in map(set, itertools.combinations(range(8), m)))
assert rho == Fr(3, 8)
k0 = KMAX + 2
ratio = Fr(k0 + 8, k0 + 1) * w; assert ratio < 1
bigtail = Fr(math.comb(k0 + 7, 7)) * w ** k0 / (1 - ratio)
XX_hi = (D2 * (S(pinsum[k] for k in pinsum) + I(0, bigtail))).hi
print("degree > %d tail (crude) <= %s" % (KMAX, dec(bigtail)))

TrG2_lo = 1 + 2 * A4.lo + BWW.lo
TrG2_hi = 1 + 2 * A_hi + BWW.hi + BWX2_hi + XX_hi
print("\nTrG2 pieces (upper): 2A <=", dec(2 * A_hi), " [deg4 exact", dec(2 * A4.hi), "+ rest", dec(2 * A_rest_hi), "]")
print("                     B_WW <=", dec(BWW.hi), "  2B_WX <=", dec(BWX2_hi), "  B_XX <=", dec(XX_hi))
print("TrG2 in [", dec(TrG2_lo), ",", dec(TrG2_hi), "]")
Z_lo = z2_1.lo ** 2 * TrG2_lo
Z_hi = z2_1.hi ** 2 * TrG2_hi
Zr_hi = Fr(math.ceil(Z_hi * 10 ** 12), 10 ** 12); Zr_lo = Fr(math.floor(Z_lo * 10 ** 12), 10 ** 12)
print("\nRIGOROUS:  %s <= z3(1,2^3) <= %s" % (dec(Zr_lo, 13), dec(Zr_hi, 13)))
target = Fr(1065142317390, 10 ** 12)
print("upper <= 1.065142317390 (collaborator's claim):", Zr_hi <= target, "; margin", dec(target - Zr_hi))
print("upper <= previous replay bound 1.095746528579:", Zr_hi <= Fr(1095746528579, 10 ** 12))
