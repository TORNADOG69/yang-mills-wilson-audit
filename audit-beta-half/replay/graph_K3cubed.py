# Independent check (M137 replay) of the graph facts for the periodic 3^3 lattice = K3 x K3 x K3.
# - 27 vertices, 81 edges, 6-regular, simple
# - simple cycle counts of lengths 3,4,5
# - Hashimoto (non-backtracking) traces Tr B^k, series of det(I-wB)^(-1/2)
# - Ihara-Bass determinant formula vs direct exact determinant at rational w
# - adjacency spectrum
from fractions import Fraction as Fr
import itertools, sys
import numpy as np

V = [(a, b, c) for a in range(3) for b in range(3) for c in range(3)]
idx = {v: i for i, v in enumerate(V)}
E = set()
for v in V:
    for d in range(3):
        for s in (1, 2):
            w = list(v); w[d] = (w[d] + s) % 3; w = tuple(w)
            E.add(tuple(sorted((idx[v], idx[w]))))
E = sorted(E)
nV, nE = len(V), len(E)
deg = [0] * nV
for a, b in E: deg[a] += 1; deg[b] += 1
print("vertices", nV, "edges", nE, "degrees", set(deg))
adj = [[] for _ in range(nV)]
for a, b in E: adj[a].append(b); adj[b].append(a)

# adjacency spectrum
A = np.zeros((nV, nV))
for a, b in E: A[a, b] = A[b, a] = 1
ev = np.round(np.linalg.eigvalsh(A), 8)
vals, cnt = np.unique(ev, return_counts=True)
print("adjacency spectrum", dict(zip(vals.tolist(), cnt.tolist())))

# simple cycles by length (each cycle counted once: start at min vertex, fix direction)
def count_cycles(L):
    tot = 0
    def dfs(start, cur, path, visited):
        nonlocal tot
        if len(path) == L:
            if start in adj[cur]:
                tot += 1
            return
        for nx in adj[cur]:
            if nx > start and nx not in visited:
                visited.add(nx); path.append(nx)
                dfs(start, nx, path, visited)
                path.pop(); visited.discard(nx)
    for s in range(nV):
        dfs(s, s, [s], {s})
    return tot // 2  # each cycle found in 2 directions
for L in (3, 4, 5, 6):
    print("simple cycles of length", L, ":", count_cycles(L))

# Hashimoto matrix on 162 directed edges
D = []
for a, b in E: D.append((a, b)); D.append((b, a))
didx = {e: i for i, e in enumerate(D)}
nD = len(D)
B = np.zeros((nD, nD), dtype=object)
for (a, b), i in didx.items():
    for c in adj[b]:
        if c != a:
            B[i, didx[(b, c)]] = 1
K = 14
traces = []
P = np.identity(nD, dtype=object)
for k in range(1, K + 1):
    P = P.dot(B)
    traces.append(int(sum(P[i, i] for i in range(nD))))
print("Tr B^k, k=1..%d:" % K, traces)

# series of F(w) = exp( (1/2) sum_k Tr(B^k) w^k / k )
def exp_series(c, N):
    # c[0]=0; returns coefficients of exp(sum c_k w^k) up to w^N
    f = [Fr(0)] * (N + 1); f[0] = Fr(1)
    # f' = (sum k c_k w^{k-1}) f
    for n in range(1, N + 1):
        f[n] = sum(Fr(k) * c[k] * f[n - k] for k in range(1, n + 1)) / n
    return f
c = [Fr(0)] + [Fr(traces[k - 1], 2 * k) for k in range(1, K + 1)]
Fser = exp_series(c, K)
print("F coefficients from traces 0..%d:" % K, [str(x) for x in Fser])

# Ihara-Bass closed form: det(I-wB) = (1-w^2)^(m-n) prod_j (1 - lam_j w + 5 w^2)^{m_j}
spec = {6: 1, 3: 6, 0: 12, -3: 8}
def poly_mul(p, q, N):
    r = [Fr(0)] * (N + 1)
    for i, x in enumerate(p):
        if x == 0 or i > N: continue
        for j, y in enumerate(q):
            if i + j > N: break
            r[i + j] += x * y
    return r
def log_series_of_poly(p, N):
    # log p(w), p[0]=1
    # (log p)' = p'/p
    inv = [Fr(0)] * (N + 1); inv[0] = Fr(1)
    for n in range(1, N + 1):
        inv[n] = -sum(p[k] * inv[n - k] for k in range(1, min(n, len(p) - 1) + 1))
    dp = [Fr(k) * p[k] for k in range(1, len(p))] + [Fr(0)] * (N + 1)
    lp = [Fr(0)] * (N + 1)
    q = poly_mul(dp, inv, N)
    for n in range(1, N + 1):
        lp[n] = q[n - 1] / n
    return lp
N = K
logdet = [Fr(0)] * (N + 1)
for k, v in enumerate(log_series_of_poly([Fr(1), Fr(0), Fr(-1)], N)):
    logdet[k] += (nE - nV) * v
for lam, mult in spec.items():
    for k, v in enumerate(log_series_of_poly([Fr(1), Fr(-lam), Fr(5)], N)):
        logdet[k] += mult * v
cIB = [-x / 2 for x in logdet]
FIB = exp_series(cIB, N)
print("F coefficients from Ihara-Bass 0..%d:" % N, [str(x) for x in FIB])
print("series agree:", FIB == Fser)

# direct exact determinant check at a rational w
def det_frac(M):
    M = [row[:] for row in M]; n = len(M); d = Fr(1)
    for i in range(n):
        p = next((r for r in range(i, n) if M[r][i] != 0), None)
        if p is None: return Fr(0)
        if p != i: M[i], M[p] = M[p], M[i]; d = -d
        d *= M[i][i]
        inv = 1 / M[i][i]
        for r in range(i + 1, n):
            if M[r][i] != 0:
                f = M[r][i] * inv
                M[r] = [x - f * y for x, y in zip(M[r], M[i])]
    return d
for w in (Fr(1, 7), Fr(39235, 1000000)):
    M = [[(Fr(1) if i == j else Fr(0)) - w * int(B[i, j]) for j in range(nD)] for i in range(nD)]
    lhs = det_frac(M)
    rhs = (1 - w * w) ** (nE - nV)
    for lam, mult in spec.items():
        rhs *= (1 - lam * w + 5 * w * w) ** mult
    print("Ihara-Bass exact det check at w=%s:" % w, lhs == rhs)
