"""Multiplicity of the #64 character eta (eta = e1 e2 on sign changes, +1 on swaps (12),(03))
on abelian raw labels of engineering degree 4: (i) quadratics in F, (ii) linear in second jets d d F
(off-shell, Bianchi imposed) and (iii) on-shell second jets (also d_mu F_mu nu = 0 and its derivatives).
Run: python3 -I ab_labels.py"""
import itertools, numpy as np
perms = [(0, 1, 2, 3), (0, 2, 1, 3), (3, 1, 2, 0), (3, 2, 1, 0)]
group = []
for p in perms:
    for eps in itertools.product((1, -1), repeat=4):
        g = np.zeros((4, 4))
        for i in range(4): g[p[i], i] = eps[i]
        group.append((g, eps[1]*eps[2]))
pairs = [(m, n) for m in range(4) for n in range(m+1, 4)]
def act2(g):  # action on antisymmetric F (6-dim coords F_mn, m<n)
    M = np.zeros((6, 6))
    for j, (a, b) in enumerate(pairs):
        F = np.zeros((4, 4)); F[a, b] = 1; F[b, a] = -1
        G = g @ F @ g.T
        for i, (m, n) in enumerate(pairs): M[i, j] = G[m, n]
    return M
def proj(rep):
    return sum(ch*rep(g) for g, ch in group)/len(group)
# (i) quadratics: symmetric products of the 6 F coordinates
quad = [(i, j) for i in range(6) for j in range(i, 6)]
def actQ(g):
    A = act2(g); M = np.zeros((21, 21))
    for c, (i, j) in enumerate(quad):
        v = np.outer(A[:, i], A[:, j]); v = v + v.T
        for r, (k, l) in enumerate(quad): M[r, c] = v[k, l] if k != l else v[k, l]/2
    return M
PQ = proj(actQ); print("quadratic labels: dim of eta-space =", round(np.trace(PQ)))
v = PQ @ np.eye(21); u, s, vt = np.linalg.svd(PQ); b = u[:, 0]
print("   spanning element (coeffs on F_a F_b):", {("F%d%d" % pairs[i] + "F%d%d" % pairs[j]): round(b[c]/b[np.argmax(abs(b))], 6) for c, (i, j) in enumerate(quad) if abs(b[c]) > 1e-9})
# (ii) second jets J[al,be,m,n] = d_al d_be F_mn, realised from third jets of A
def jet_from_T(T):  # T[a,b,c,n] symmetric in a,b,c
    J = np.zeros((4, 4, 4, 4))
    for a, b_, m, n in itertools.product(range(4), repeat=4): J[a, b_, m, n] = T[a, b_, m, n] - T[a, b_, n, m]
    return J
rng = np.random.default_rng(0); vecs = []
for _ in range(120):
    T = rng.normal(size=(4, 4, 4, 4)); T = sum(np.transpose(T, p + (3,)) for p in itertools.permutations(range(3)))/6
    vecs.append(jet_from_T(T).ravel())
Vb = np.array(vecs).T; U, s, _ = np.linalg.svd(Vb, full_matrices=False); V = U[:, s > 1e-8*s[0]]
print("off-shell second-jet space dim =", V.shape[1], "(expect 80-35=45)")
def actJ(g): return np.einsum('ai,bj,mk,nl->abmnijkl', g, g, g, g).reshape(256, 256)
PJ = proj(actJ)
dimJ = np.linalg.matrix_rank(PJ @ V, tol=1e-8)
print("linear d d F labels (off-shell): dim of eta-space =", dimJ)
# on-shell: sum_m J[al,m,m,n] = 0 for all al,n
C = np.zeros((16, 256))
for a, n in itertools.product(range(4), repeat=2):
    for m in range(4): C[4*a+n, np.ravel_multi_index((a, m, m, n), (4,)*4)] = 1
Wn = V @ np.linalg.svd(C @ V)[2][np.linalg.matrix_rank(C @ V, tol=1e-8):].T
print("on-shell second-jet space dim =", Wn.shape[1])
print("linear d d F labels (on-shell): dim of eta-space =", np.linalg.matrix_rank(PJ @ Wn, tol=1e-8))
