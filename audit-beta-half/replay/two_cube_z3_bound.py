# Independent RIGOROUS (but cruder than Dot's) upper bound on z3(1, 2^3), M137.
# z3(1,2^3) = Tr(T^2), T = sqrt(V) K_G sqrt(V) on the 2x2 periodic slice (a multigraph: 4 vertices, 8 edges, double edges).
#   = z2(1)^2 Tr G^2, G = sqrt(mu2) K_G sqrt(mu2) = |u><u| + R, mu2 = normalized 2D density at beta=1.
#   Tr G^2 = 1 + 2<u,Ru> + ||R||_HS^2
#   <u,Ru> <= r1^4 (D2 - 1)               (only neutral modes have nonzero mean; neutral nonconstant modes have degree >= 4)
#   ||R||^2 <= int mu2^2 sum_{a != 0} lam_a^2 |phi_a|^2   (symmetric AM-GM)
#          <= D2 * [ 4 r1^4 (1 + 3 r2(4)^2)   (4 winding 2-cycles, expectation under the beta=2 2D measure)
#                   + sup-pin of degree >= 3 modes <= F2(w) - 1 - 4 w^2 ],  w >= r1^2 4^{(1-rho)}, rho = min rank(S)/|S|
#   D2 = int mu2^2 = (c0(2)/c0(1)^2)^4 z2(2)/z2(1)^2,  z2(b) = sum_n r_n(b)^4  (2D genus-one gluing)
from fractions import Fraction as Fr
import itertools, math, sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from seed_beta_half_bounds import bessel_I, r, sqrt_hi, sqrt_lo, dec  # noqa (re-runs that script's prints)

print("\n===== two-cube z3(1,2^3) independent bound =====")
# multigraph of the 2x2 periodic slice
V = [(x, y) for x in range(2) for y in range(2)]
vi = {v: i for i, v in enumerate(V)}
E = []
for (x, y) in V:
    E.append((vi[(x, y)], vi[((x + 1) % 2, y)]))   # dir-1 link at (x,y)
    E.append((vi[(x, y)], vi[(x, (y + 1) % 2)]))   # dir-2 link at (x,y)
assert len(E) == 8
# rank ratio over all nonempty edge subsets
def rank(S):
    parent = list(range(4))
    def f(a):
        while parent[a] != a: a = parent[a]
        return a
    rk = 0
    for e in S:
        a, b = f(E[e][0]), f(E[e][1])
        if a != b: parent[a] = b; rk += 1
    return rk
rho = min(Fr(rank(S), len(S)) for k in range(1, 9) for S in itertools.combinations(range(8), k))
print("min rank(S)/|S| over edge subsets:", rho)
chord = 1 - rho
# Hashimoto on directed edges of the multigraph
D = []
for k, (a, b) in enumerate(E): D.append((k, a, b)); D.append((k, b, a))
nD = len(D)
Bm = np.zeros((nD, nD), dtype=object)
for i, (k, a, b) in enumerate(D):
    for j, (k2, a2, b2) in enumerate(D):
        if a2 == b and k2 != k: Bm[i, j] = 1
traces = []; P = np.identity(nD, dtype=object)
for kk in range(1, 13):
    P = P.dot(Bm); traces.append(int(sum(P[i, i] for i in range(nD))))
f = [Fr(0)] * 13; f[0] = Fr(1)
c = [Fr(0)] + [Fr(traces[k - 1], 2 * k) for k in range(1, 13)]
for n in range(1, 13):
    f[n] = sum(Fr(k) * c[k] * f[n - k] for k in range(1, n + 1)) / n
print("multigraph Tr B^k:", traces)
print("F2 coefficients:", [str(x) for x in f])
A = np.zeros((4, 4))
for a, b in E: A[a, b] += 1; A[b, a] += 1
print("adjacency spectrum:", np.round(np.linalg.eigvalsh(A), 8))
# closed form F2(w) = (1-w^2)^{-(m-n)/2} prod (1 - lam w + 3 w^2)^{-1/2}, m-n = 4, lam = 4, 0, 0, -4
def F2_hi(w):
    return 1 / ((1 - w * w) ** 2 * sqrt_lo((1 - 4 * w + 3 * w * w) * (1 + 4 * w + 3 * w * w)) * (1 + 3 * w * w))
# check closed form against series at small w numerically
wt = 0.01
print("closed form vs series at w=.01:", float(F2_hi(Fr(1, 100))), float(sum(f[k] * Fr(1, 100) ** k for k in range(13))))

one, two, four = Fr(1), Fr(2), Fr(4)
r1 = r(1, one)[1]
# w >= r1^2 4^{chord} exactly: w^8 >= r1^16 4^5 when chord = 5/8
assert chord == Fr(5, 8)
w = Fr(13723, 100000)
assert w ** 8 >= r1 ** 16 * 4 ** 5
print("w =", float(w), " >= r1(1)^2 4^(5/8) =", float(r1) ** 2 * 4 ** (5 / 8))
tail = F2_hi(w) - 1 - 4 * w * w
print("degree>=3 sup-pin tail <=", dec(tail))

def z2(b, N=12):
    lo = sum(r(n, b)[0] ** 4 for n in range(N)); hi = sum(r(n, b)[1] ** 4 for n in range(N))
    # tail n>=N: r_n <= r1^n  -> geometric
    r1b = r(1, b)[1]
    hi += r1b ** (4 * N) / (1 - r1b ** 4)
    return lo, hi
z2_1 = z2(one); z2_2 = z2(two)
c0 = lambda lohi, b: (2 * lohi / b)
I1_1 = bessel_I(1, one); I1_2 = bessel_I(1, two)
ratio_hi = (2 * I1_2[1] / 2) / (2 * I1_1[0] / 1) ** 2
D2 = ratio_hi ** 4 * z2_2[1] / z2_1[0] ** 2
print("D2 <=", dec(D2), " (Dot: 2.471418180659)")
r2_4 = r(2, four)[1]
deg2 = 4 * r1 ** 4 * (1 + 3 * r2_4 ** 2)
R2 = D2 * (deg2 + tail)
uRu = r1 ** 4 * (D2 - 1)
TrG2 = 1 + 2 * uRu + R2
Z = z2_1[1] ** 2 * TrG2
print("2<u,Ru> <=", dec(2 * uRu), " ||R||^2 <=", dec(R2), " Tr G^2 <=", dec(TrG2))
Z = Fr(math.ceil(Z * 10 ** 15), 10 ** 15)  # round up
print("INDEPENDENT RIGOROUS z3(1,2^3) <=", dec(Z), " (Dot's sharper claim: 1.065142317390)")

# propagate to E with exponent 27/8 (rigorous monotonicity) and with exponent 4
from seed_beta_half_bounds import C81, pin45, E3
from seed_beta_half_bounds import tail as tail3
for expo in ("27/8", "4"):
    if expo == "4":
        Zp = Z ** 4
    else:
        a, b = Fr(1), Z ** 4
        for _ in range(80):
            cmid = (a + b) / 2
            if cmid ** 8 >= Z ** 27: b = cmid
            else: a = cmid
        Zp = b
    Dv = C81 * Zp
    Eh = Fr(math.ceil(Dv * (pin45 + tail3) * 10 ** 15), 10 ** 15)
    Ev = (sqrt_hi(E3, 20) + sqrt_hi(Eh, 20)) ** 2
    print(f"exponent {expo}: D <= {dec(Dv)}, Ehigh <= {dec(Eh)}, E <= {dec(Ev)}")
    if expo == "27/8":
        E_ind = Ev
from short_chain_2348 import chain
Hround = Fr(math.ceil(E_ind * 10 ** 9), 10 ** 9)
zz, out = chain([2, 3, 4, 8], Hround, verbose=False)
q = Fr(4304, 100) * zz
print(f"chain 2,3,4,8 from H={float(Hround)}: z(3,4) <= {float(out[0][1]):.12g}, z(4,8) <= {float(zz):.12g} < .0232: {zz < Fr(232,10000)}")
print(f"q = 43.04 z = {float(q):.9g}, gap >= log(1/q)/4 = {math.log(1/float(q))/4:.6g}")
