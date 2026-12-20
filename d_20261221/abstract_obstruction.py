# Abstract nonlocal positive transfer T = Pi + delta (I - Pi), Pi = projector on constants,
# delta = exp(-c N), states = N bits, S = sigma_0 (local, centered, |S|=1).
# Shows D(nu_C||mu_C) ~ N log 2 (cut area) while the transfer is positive-definite with positive kernel.
import numpy as np, sys
def D_of(N, c, s, r):
    n = 1 << N; d = np.exp(-c * N)
    T = np.full((n, n), (1 - d) / n) + d * np.eye(n)
    S = ((np.arange(n) & 1) * 2 - 1).astype(float)
    pw = lambda k: np.linalg.matrix_power(T, k)
    K = pw(s + r); J = pw(s) @ (S[:, None] * pw(r)); Z = np.trace(K @ K)
    mu = K * K / Z; g = (J * J / Z) / ((J * J).sum() / Z) / mu
    return (mu * g * np.log(np.where(g > 0, g, 1))).sum()
for N in [2, 4, 6, 8, 10]:
    print(N, [round(D_of(N, c, 2, 2), 3) for c in (0.5, 1.0, 2.0)], 'N log2 =', round(N * np.log(2), 3))
