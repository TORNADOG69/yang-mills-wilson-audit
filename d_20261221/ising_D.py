# Toy CHECK: D(nu_C||mu_C) for the two-cut forecast h=J/K on a 2D Ising cylinder
# (transfer matrix on N-spin rows = "cut area" N). J = T^s S T^r, S = multiplication
# by a local centered observable at site 0 (sigma_0, or sigma_0 sigma_1 - mean).
# mu = K^2/Z on (C1,C2), nu = |J|^2/||J||_HS^2. Compares D with log Lambda_inf, Lambda_2 bound,
# and the log-convex rate bound  log(||S||^2_inf/g(0)) + tau*log(g(0)/g(1)).
import sys, numpy as np
def run(N, Kc, s, r, obs):
    n = 1 << N
    sp = ((np.arange(n)[:, None] >> np.arange(N)) & 1) * 2 - 1      # n x N spins
    hor = (sp * np.roll(sp, -1, axis=1)).sum(1)
    T = np.exp(Kc * sp @ sp.T + 0.5 * Kc * (hor[:, None] + hor[None, :]))
    T /= np.linalg.eigvalsh(T)[-1]
    if obs == 'sig':
        Sv = sp[:, 0].astype(float)
    else:
        Sv = (sp[:, 0] * sp[:, 1]).astype(float)
    def pw(k):
        M = np.eye(n)
        for _ in range(k): M = M @ T
        return M
    H = s + r
    K = pw(H); Ts = pw(s); Tr = pw(r)
    P = 2 * H
    Z = np.trace(K @ K)
    w0 = np.diag(pw(P)) / Z           # one-slice marginal (= law of the source slice)
    if obs != 'sig':
        Sv = Sv - (w0 * Sv).sum()
    J = Ts @ (Sv[:, None] * Tr)
    mu = K * K / Z
    hn2 = (J * J).sum() / Z           # ||h||^2_mu
    g = J * J / (Z * hn2) / mu        # dnu/dmu
    nu = mu * g
    D = (nu * np.log(np.where(g > 0, g, 1))).sum()
    Minf = g.max()
    ES2 = (w0 * Sv**2).sum(); Sinf2 = (Sv**2).max()
    # two-point g(tau) of S on the ring of period P
    def g2(tau):
        A = pw(tau); B = pw(P - tau)
        return np.trace((Sv[:, None] * A) @ (Sv[:, None] * B)) / Z
    g0, g1 = g2(0), g2(1)
    tau = 2 * r
    rate_bd = np.log(Sinf2 / g0) + tau * np.log(g0 / g1)
    k4 = (w0 * Sv**4).sum() / ES2**2
    lam2 = np.log(ES2 / hn2)
    return dict(N=N, K=Kc, s=s, r=r, D=D, logMinf=np.log(Minf), logLinf=np.log(Sinf2 / hn2),
                Lam2bd=2 * lam2 + np.log(k4), ratebd=rate_bd, rho1=g1 / g0)
if __name__ == '__main__':
    obs = sys.argv[1]
    for Kc in [0.3, 0.4407, 0.6]:
        for N in [4, 6, 8, 10]:
            for s in [2, 4]:
                d = run(N, Kc, s, s, obs)
                print(' '.join(f'{k}={v:.4g}' if isinstance(v, float) else f'{k}={v}' for k, v in d.items()), flush=True)
