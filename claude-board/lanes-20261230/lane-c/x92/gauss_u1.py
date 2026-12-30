# X92: Gaussian (free / spin-wave) boundary influence D_G(L) for the X91/F15 block.
# Free abelian theory S = (beta/2) sum_{p touching V} (dA)_p^2 ; this is also the beta->inf
# limit of compact U(1) and (per colour) of SU(2) with dist = geodesic angle.
# Boundary data change at one boundary link b only shifts the mean (covariance fixed), so
# W1 modulo gauge at cube vertices = min_lambda || m + d lambda ||_1  (LP duality with
# divergence-free test currents c, |c_l|<=1; exact, see REPORT). Independent of beta.
# Usage: python3 -I gauss_u1.py L [maxreps]
import sys, itertools, numpy as np, scipy.sparse as sp
from scipy.sparse.linalg import splu
from scipy.optimize import linprog

L = int(sys.argv[1]); MAXR = int(sys.argv[2]) if len(sys.argv) > 2 else 10**9
lo, hi = -2, L + 1
def inC(x): return all(0 <= c <= L - 1 for c in x)
def inB(x): return all(lo <= c <= hi for c in x)
E = [tuple(int(i == m) for i in range(4)) for m in range(4)]
def add(x, e, s=1): return tuple(a + s * b for a, b in zip(x, e))
rng = range(lo, hi + 1)
links = {}
for x in itertools.product(rng, repeat=4):
    for m in range(4):
        y = add(x, E[m])
        if inB(y): links[(x, m)] = len(links)
isV = {l: (inC(l[0]) or inC(add(l[0], E[l[1]]))) for l in links}
plaqs = []
for x in itertools.product(rng, repeat=4):
    for m in range(4):
        for n in range(m + 1, 4):
            ls = [((x, m), 1), ((add(x, E[m]), n), 1), ((add(x, E[n]), m), -1), ((x, n), -1)]
            if all(l in links for l, _ in ls) and any(isV[l] for l, _ in ls):
                plaqs.append(ls)
Vl = sorted([l for l in links if isV[l]], key=lambda l: links[l])
Bl = sorted({l for p in plaqs for l, _ in p if not isV[l]}, key=lambda l: links[l])
vi = {l: i for i, l in enumerate(Vl)}; bi = {l: i for i, l in enumerate(Bl)}
nV, nB, nP = len(Vl), len(Bl), len(plaqs)
assert nV == 4 * L**3 * (L + 1) and nB == 24 * L**2 * (L + 1), (nV, nB)
rV, cV, dV_, rB, cB, dB_ = [], [], [], [], [], []
cnt = np.zeros(nB, int)
for k, p in enumerate(plaqs):
    for l, s in p:
        if isV[l]: rV.append(k); cV.append(vi[l]); dV_.append(s)
        else: rB.append(k); cB.append(bi[l]); dB_.append(s); cnt[bi[l]] += 1
assert cnt.min() == 1 and cnt.max() == 1  # each boundary link in exactly one plaquette touching V
BV = sp.csr_matrix((dV_, (rV, cV)), shape=(nP, nV))
BB = sp.csr_matrix((dB_, (rB, cB)), shape=(nP, nB))
Cv = [x for x in itertools.product(range(L), repeat=4)]; ci = {x: i for i, x in enumerate(Cv)}
rg, cg, dg = [], [], []
for l in Vl:
    x, m = l; y = add(x, E[m])
    if y in ci: rg.append(vi[l]); cg.append(ci[y]); dg.append(1.0)
    if x in ci: rg.append(vi[l]); cg.append(ci[x]); dg.append(-1.0)
G = sp.csr_matrix((dg, (rg, cg)), shape=(nV, len(Cv)))
K = (BV.T @ BV + G @ G.T).tocsc()
lu = splu(K)
# representatives on face x0=-1, orientation mu=1 (all faces/orientations equivalent by cube symmetry)
def canon(t):
    x1, x2, x3 = t; best = None
    for a in (x1, L - 2 - x1):
        for b in (x2, L - 1 - x2):
            for c in (x3, L - 1 - x3):
                for q in ((a, b, c), (a, c, b)):
                    best = q if best is None or q < best else best
    return best
reps = {}
for x1 in range(-1, L):
    for x2 in range(L):
        for x3 in range(L):
            k = canon((x1, x2, x3)); reps[k] = reps.get(k, 0) + 1
assert sum(reps.values()) == L * L * (L + 1)
A_ub = sp.vstack([sp.hstack([G, -sp.eye(nV)]), sp.hstack([-G, -sp.eye(nV)])]).tocsc()
cost = np.r_[np.zeros(len(Cv)), np.ones(nV)]
bounds = [(None, None)] * len(Cv) + [(0, None)] * nV
tot = 0.0; w = 0; out = []
for k, mult in sorted(reps.items())[:MAXR]:
    x = (-1, k[0], k[1], k[2]); b = ((x), 1)
    e = np.zeros(nB); e[bi[b]] = 1.0
    m = lu.solve(-(BV.T @ (BB @ e)))
    res = linprog(cost, A_ub=A_ub, b_ub=np.r_[-m, m], bounds=bounds, method='highs')
    D = res.fun; tot += mult * D; w += mult
    out.append((k, mult, D, np.abs(m).sum()))
    print(f"L={L} rep={k} mult={mult} D_G={D:.4f} |m|_1(Lorenz)={np.abs(m).sum():.4f}", flush=True)
if w == L * L * (L + 1):
    mean = tot / w
    print(f"RESULT L={L} meanD_G={mean:.4f} L/6={L/6:.4f} Gamma=6D/L={6*mean/L:.4f} meanD/L={mean/L:.4f}")
