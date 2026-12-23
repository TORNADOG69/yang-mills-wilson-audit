#!/usr/bin/env python3
"""X2 Lemma T check (exact enumeration). Nested deterministic block maps U=V0 -> V1 -> V2 -> V3 on a ring of 16 Ising-type spins with a
random nearest/next-nearest interaction; V_{j+1}(i) = V_j(2i) V_j(2i+1). Checks
  Cov(F,G | V_k) = sum_{j=1..k} E[ Cov(E[F|V_{j-1}], E[G|V_{j-1}] | V_j) | V_k ]
pointwise in V_k, for random F, G. Label V (identity) + this check."""
import numpy as np, itertools
rng = np.random.default_rng(7); N = 16
J1, J2 = rng.normal(0, .7, N), rng.normal(0, .4, N)
S = np.array(list(itertools.product([-1, 1], repeat=N)))
E = -(J1*S*np.roll(S, -1, 1)).sum(1) - (J2*S*np.roll(S, -2, 1)).sum(1)
w = np.exp(-E); w /= w.sum()
def blk(X): return X[:, 0::2]*X[:, 1::2]
V = [S]; 
for _ in range(3): V.append(blk(V[-1]))
def keys(X): return (((X + 1)//2) * (1 << np.arange(X.shape[1]))).sum(1)
K = [keys(v) for v in V]
def condE(f, j):  # E[f | V_j] as an array over configurations
    out = np.empty_like(f); 
    for k in np.unique(K[j]):
        m = K[j] == k; out[m] = (w[m]*f[m]).sum()/w[m].sum()
    return out
F = np.tanh(S[:, :3] @ rng.normal(size=3)) + S[:, 0]*S[:, 1]
G = np.cos(S[:, 9:13] @ rng.normal(size=4))
kmax = 3; worst = 0
lhs = condE(F*G, kmax) - condE(F, kmax)*condE(G, kmax)
rhs = np.zeros_like(lhs)
for j in range(1, kmax + 1):
    a, b = (F, G) if j == 1 else (condE(F, j - 1), condE(G, j - 1))
    c = condE(a*b, j) - condE(a, j)*condE(b, j)
    rhs += condE(c, kmax)
print("max |lhs - rhs| =", np.abs(lhs - rhs).max(), " max |lhs| =", np.abs(lhs).max())
