#!/usr/bin/env python3
"""Non-Gaussian half of the one-step fiber, first piece: small-field covariance decay.

Run:  python3 -W error::RuntimeWarning check_fiber_small_field_covariance_20261214.py   (~1 min, numpy + scipy)

Checks
 1. Proposition O (no global analyticity): a real fiber configuration with D_e < -1 for a pivot
    edge e, plus an explicit ball around it where D_e stays negative. On that open set the block-spin
    constraint has no real pivot, so the fiber density is 0 there, while it is > 0 near flat.
 2. Lemma W (weighting a local perturbation): for random range-1 E and random per-link PSD P on a
    Dirichlet box of the real kernel, ||psi E psi^-1||_S <= e^gamma ||E||_S, psi P psi^-1 = P, and
    lambda_min Sym psi (K + E + P) psi^-1 >= lambda_gamma - e^gamma ||E||_S.
 2b. Lemma W': RW1 also holds with psi = e^{gamma f}, f the circle distance of x_0 to a slice, on the
    periodic chain (so the torus with a seam needs no non-wrapping assumption).
 3. Theorem HS (weighted Helffer-Sjostrand) on an exactly solvable non-Gaussian toy: a 1D chain with
    non-convex cosine terms and a convex confining small-field cutoff (smooth, and the sharp limit).
    Exact transfer-matrix covariances obey |Cov(x_0, x_n)| <= e^{-gamma n}/lambda'(gamma) for every
    gamma with lambda'(gamma) > 0, at every n.
 4. Proposition D (decoupling of log Z): exact mixed second difference of log Z for two local
    perturbations at distance n on the toy vs the integrated covariance bound.
 5. Explicit constants for the Wilson fiber: with #117's (gamma, lambda_gamma) and #96's Theorem 1
    delta, the beta and small-field radius rho at which lambda' >= lambda_gamma/2 (flat and twisted).
"""
import itertools, sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check_fiber_pivot_analyticity_20261213 as G
import check_wilson_integer_flat_kernel_20261213 as K80

LAM = 2/121
FAIL = []
def report(ok, msg):
    print(("PASS " if ok else "FAIL ") + msg); sys.stdout.flush()
    if not ok: FAIL.append(msg)

# ---------------------------------------------------------------- 1. Proposition O
def haar(rng):
    q = rng.normal(size=4); return q/np.linalg.norm(q)

def check_obstruction():
    lat = G.Lat(4, 0.0)
    rng = np.random.default_rng(7)
    fib = set(lat.fiber)
    # structure: paths of edge e that miss its pivot contain no pivot link at all
    clean, maxlen, npath = True, 0, 0
    for e, p in lat.pivot.items():
        for pa in lat.paths[e]:
            ls = [l for l, _ in pa]
            if p not in ls:
                npath += 1; maxlen = max(maxlen, len(ls))
                if any(l in lat.piv for l in ls): clean = False
    report(clean, f"paths without their own pivot contain no pivot link (so D_e is a function of fiber links only); max length {maxlen}")
    best = None
    for trial in range(200):
        U = lat.U0.copy()
        for l in lat.fiber: U[l] = haar(rng)
        for e in lat.pivot:
            a, cnt = lat.pivot_split(e, U)
            ap = G.qmul(G.qconj(lat.Vt[e]), a)
            im = np.linalg.norm(ap[1:]); D = 4 - im**2
            if best is None or D < best[0]: best = (D, im, e, U.copy(), cnt)
        if best[0] < -1: break
    D, im, e, U, cnt = best
    npaths = sum(1 for k in cnt if k == 0)
    # Lipschitz: each path product changes by <= len * eps in quaternion norm if every fiber link moves by eps
    Lc = npaths*maxlen
    # largest eps with 2*(im + Lc eps)*Lc eps ... : D(eps) >= ... ; need 4 - (im - Lc eps)^2 < 0  <=> Lc eps < im - 2
    eps = 0.99*(im - 2)/Lc
    report(D < -1, f"witness: random fiber links give D_e = {D:.3f} (|Im a'| = {im:.3f}) at edge {e}")
    # verify on random perturbations of size eps (projected back to SU(2), distance <= eps)
    worst = -1e9
    for t in range(300):
        V = U.copy()
        for l in lat.fiber:
            d = rng.normal(size=4); d -= d.dot(V[l])*V[l]; d *= eps/np.linalg.norm(d)
            q = V[l] + d; V[l] = q/np.linalg.norm(q)          # chord distance <= eps
        a, _ = lat.pivot_split(e, V); ap = G.qmul(G.qconj(lat.Vt[e]), a)
        worst = max(worst, 4 - np.sum(ap[1:]**2))
    report(worst < 0, f"ball: every fiber link moved by <= eps = {eps:.2e} keeps D_e < 0 (proved by Lipschitz {npaths}x{maxlen}; worst sampled D_e = {worst:.3f})")
    # near flat the density is positive: D_e = 4 at the flat background
    a, _ = lat.pivot_split(e, lat.U0); ap = G.qmul(G.qconj(lat.Vt[e]), a)
    report(abs(4 - np.sum(ap[1:]**2) - 4) < 1e-12 and ap[0] > 0, "flat background: D_e = 4 and tr a' > 0, so the + root is real and the density is positive nearby")

# ---------------------------------------------------------------- 2. Lemma W on the real kernel
KK = {d: np.array(A, float)/4 for d, A in K80.kernel4().items()}
def box_matrix(shape, ncol=3):
    sites = list(itertools.product(*[range(n) for n in shape])); idx = {s: i for i, s in enumerate(sites)}
    nb = 45*ncol; M = np.zeros((len(sites)*nb,)*2)
    I3 = np.eye(ncol)
    for s in sites:
        for d, Kd in KK.items():
            y = tuple(s[i]+d[i] for i in range(4))
            if y in idx:
                M[idx[y]*nb:(idx[y]+1)*nb, idx[s]*nb:(idx[s]+1)*nb] = np.kron(Kd, I3)
    return M, sites, idx, nb

def schur(A):
    B = np.abs(A); return max(B.sum(0).max(), B.sum(1).max())

def check_weight():
    rng = np.random.default_rng(3)
    shape = (3, 2, 2, 2); M, sites, idx, nb = box_matrix(shape)
    n = M.shape[0]
    report(np.linalg.eigvalsh(M).min() >= LAM - 1e-12, f"Dirichlet box {shape} with colors: lambda_min(K) = {np.linalg.eigvalsh(M).min():.5f} >= 2/121")
    # random symmetric range-1 E
    E = np.zeros_like(M)
    for s in sites:
        for t in sites:
            if max(abs(s[i]-t[i]) for i in range(4)) <= 1 and idx[s] <= idx[t]:
                B = rng.normal(size=(nb, nb))*(rng.random((nb, nb)) < 0.02)
                if s == t: B = (B + B.T)/2
                E[idx[s]*nb:(idx[s]+1)*nb, idx[t]*nb:(idx[t]+1)*nb] = B
                E[idx[t]*nb:(idx[t]+1)*nb, idx[s]*nb:(idx[s]+1)*nb] = B.T
    delta = 5e-4; E *= delta/schur(E)
    # per-link PSD 3x3 blocks (link = 3 consecutive colour coordinates)
    P = np.zeros_like(M)
    for k in range(0, n, 3):
        A = rng.normal(size=(3, 3)); P[k:k+3, k:k+3] = A @ A.T * rng.random()*5
    ok = True
    for g in (0.02, 0.2, 1.0):
        psi = np.repeat([np.exp(g*s[0]) for s in sites], nb)
        Ew = E*psi[:, None]/psi[None, :]; Pw = P*psi[:, None]/psi[None, :]
        ok &= schur(Ew) <= np.exp(g)*delta*(1+1e-12)
        ok &= np.allclose(Pw, P)
    report(ok, "psi E psi^-1 has Schur norm <= e^gamma ||E||_S and psi P psi^-1 = P (gamma = 0.02, 0.2, 1.0)")
    g = 0.02; lamg = LAM - 74*(np.cosh(g)-1)
    psi = np.repeat([np.exp(g*s[0]) for s in sites], nb)
    res = []
    for lab, A in (("K+E", M + E), ("K+E+P", M + E + P)):
        Z = A*psi[:, None]/psi[None, :]; res.append((lab, np.linalg.eigvalsh((Z + Z.T)/2).min()))
    report(all(r[1] >= lamg - np.exp(g)*delta for r in res), "lambda_min Sym psi(.)psi^-1: " + ", ".join(f"{l} {v:.5f}" for l, v in res) + f" >= lambda_gamma - e^g delta = {lamg - np.exp(g)*delta:.5f}")

def check_circle_weight():
    """RW1 with psi = e^{gamma f}, f(x) = circle distance of x_0 to a slice: periodic chain in direction 0."""
    n = 10; worst = 1e9
    for kp in itertools.product(np.arange(3)*2*np.pi/3, repeat=3):
        k4 = [0.0, *kp]; A = {j: np.zeros((45, 45), complex) for j in (-1, 0, 1)}
        for d, Kd in KK.items():
            A[d[0]] += Kd*np.exp(1j*sum(k4[i]*d[i] for i in range(1, 4)))
        f = np.array([min(x, n-x) for x in range(n)], float)
        for g in (0.02, 0.05):
            Z = np.zeros((45*n, 45*n), complex)
            for x in range(n):
                for j in (-1, 0, 1):
                    y = (x+j) % n
                    Z[45*y:45*y+45, 45*x:45*x+45] += A[j]*np.exp(g*(f[y]-f[x]))
            lm = np.linalg.eigvalsh((Z + Z.conj().T)/2).min()
            worst = min(worst, lm - (LAM - 74*(np.cosh(g)-1)))
    report(worst >= -1e-12, f"RW1 with a circle-distance weight on the periodic chain (direction 0, 27 momenta, gamma 0.02/0.05): min margin {worst:.4f} >= 0")

# ---------------------------------------------------------------- 3./4. exact toy
class Chain:
    """W = sum m0 x^2/2 + eps cos x + phi(x)  +  sum k (x-y)^2/2 + eps2 cos(x-y);  |x| < rho + eta."""
    def __init__(s, m0, k, eps, eps2, rho, eta, ngrid=900, sharp=False):
        s.m0, s.k, s.eps, s.eps2 = m0, k, eps, eps2
        R = rho + (0 if sharp else eta)
        s.x = np.linspace(-R, R, ngrid+2)[1:-1]; h = s.x[1]-s.x[0]
        r = np.abs(s.x)
        if sharp: phi = np.zeros_like(r)
        else:
            u = np.clip((r-rho)/eta, 0, 1-1e-15)
            phi = np.where(u > 0, np.exp(-1/np.maximum(u, 1e-300))/(1-u), 0.0)   # convex, increasing, -> inf at rho+eta
        s.w = np.exp(-m0*s.x**2/2 - eps*np.cos(s.x) - phi)*h
        dx = s.x[:, None]-s.x[None, :]
        s.T = np.exp(-k*dx**2/2 - eps2*np.cos(dx))
    def lam(s, g):
        return s.m0 - 2*s.k*(np.cosh(g)-1) - abs(s.eps) - 2*abs(s.eps2)*(1+np.exp(g))
    def _run(s, n, avecs, bvecs):
        """sum over the open chain of n+1 sites of a(x_0) b(x_n) prod weights, all pairs, common scaling."""
        w, T = s.w, s.T; V = np.array([w*a for a in avecs]); sc = 0.0
        for _ in range(n-1):
            V = (T @ V.T).T*w; m = np.abs(V[0]).max(); V /= m; sc += np.log(m)
        TV = (T @ V.T).T
        return np.array([[(w*b) @ tv for b in bvecs] for tv in TV]), sc
    def cov(s, n):
        one = np.ones_like(s.x); S, _ = s._run(n, [one, s.x], [one, s.x])
        return S[1, 1]/S[0, 0] - (S[1, 0]/S[0, 0])*(S[0, 1]/S[0, 0])

def check_toy():
    ok_all = True; lines = []
    for sharp in (False, True):
        ch = Chain(m0=1.2, k=0.5, eps=0.3, eps2=0.1, rho=1.5, eta=0.5, sharp=sharp)
        gs = np.linspace(0.01, 3, 600); lams = np.array([ch.lam(g) for g in gs]); gs, lams = gs[lams > 0], lams[lams > 0]
        worst = 0
        for n in range(1, 13):
            c = ch.cov(n); bnd = np.min(np.exp(-gs*n)/lams)
            worst = max(worst, abs(c)/bnd); ok_all &= abs(c) <= bnd
            if n in (1, 4, 8, 12): lines.append(f"{'sharp' if sharp else 'smooth'} n={n}: |Cov| {abs(c):.2e} <= {bnd:.2e}")
        # non-Gaussian: single-site W has an inflection region (W'' = m0 - eps cos x changes) and the cosine bond
    report(ok_all, "Theorem HS on the toy (exact transfer matrix): " + "; ".join(lines))
    ch = Chain(m0=1.2, k=0.5, eps=0.3, eps2=0.1, rho=1.5, eta=0.5)
    # Gaussian comparison: covariance differs from the eps = eps2 = 0 chain (so the test is non-Gaussian)
    ch0 = Chain(m0=1.2, k=0.5, eps=0.0, eps2=0.0, rho=1.5, eta=0.5)
    report(abs(ch.cov(4)/ch0.cov(4) - 1) > 0.05, f"toy is genuinely non-Gaussian: Cov(x0,x4) = {ch.cov(4):.3e} vs {ch0.cov(4):.3e} without cosines")
    return ch

def check_decoupling(ch):
    # Proposition D: U1 = a cos(x_0) at site 0, U2 = a cos(x_n) at site n.  Mixed difference of log Z
    # = int_0^1 int_0^1 Cov_s(U1, U2) ds; bound sup|U'|^2 e^{-g n}/lambda'(s) with lambda' lowered by a.
    a = 0.05; ok = True; lines = []
    gs = np.linspace(0.01, 3, 600)
    one = np.ones_like(ch.x); f = np.exp(-a*np.cos(ch.x))
    for n in (1, 2, 3, 4, 5):
        S, _ = ch._run(n, [one, f], [one, f])
        mix = np.log1p((S[1, 1]*S[0, 0] - S[1, 0]*S[0, 1])/(S[1, 0]*S[0, 1]))
        lams = np.array([ch.lam(g) - a for g in gs]); m = lams > 0
        bnd = a*a*np.min(np.exp(-gs[m]*n)/lams[m])            # ||grad U_i||_{L2} <= a
        ok &= abs(mix) <= bnd; lines.append(f"n={n}: {abs(mix):.2e} <= {bnd:.2e}")
    report(ok, "Proposition D on the toy: |mixed difference of log Z| <= a^2 e^{-g n}/lambda': " + "; ".join(lines))

# ---------------------------------------------------------------- 5. constants
def jfun(t):
    u = 1.5*t/16; return (t*t/8)/(1-t*t/4) + 3*u/(1-u)

def check_constants():
    R, Mc = 0.0345, 4.424
    C_act = 3*379*54*Mc/R**2
    C_J = 3*42*2*jfun(0.5)*(R/4)**-2          # t <= 1/2 used in j(t + 1/2) <= j(1) only if t small; take t <= 1e-6
    C_J1 = 3*42*2*jfun(0.5+1e-6)*(R/4)**-2
    out = []
    for name, g, lamg in (("flat", 0.0200, None), ("twisted", 0.0169, None)):
        C = 74 if name == "flat" else 74*np.sqrt(2)
        Rr = R if name == "flat" else R/np.sqrt(2)          # #115's seam polydisc
        C_act = 3*379*54*Mc/Rr**2; C_J1 = 3*42*2*jfun(0.5+1e-6)*(Rr/4)**-2
        lamg = LAM - C*(np.cosh(g)-1)
        budget = lamg/2/np.exp(g)                 # delta <= budget gives lambda' >= lambda_gamma/2
        tmax = (budget/2)/C_act; tmax = tmax/(1+3*tmax)
        beta_J = C_J1/(budget/2)
        # small-field radius rho = t R sqrt(beta)/sqrt3; ask rho^2/1422 >= 10 (#93's per-block large-field cost)
        rho_need = np.sqrt(14220)
        beta_rho = (rho_need*np.sqrt(3)/(tmax*Rr))**2
        beta = max(beta_J, beta_rho)
        out.append((name, g, lamg, budget, tmax, beta_J, beta_rho, beta))
    for o in out:
        print(f"   {o[0]:8s} gamma={o[1]:.4f} lambda_gamma={o[2]:.5f} delta_max={o[3]:.3e} t_max={o[4]:.3e} beta(J)={o[5]:.2e} beta(rho)={o[6]:.2e} -> beta >= 10^{np.log10(o[7]):.2f}")
    report(all(o[2] > 0 and o[7] < 1e40 for o in out), f"constants: lambda' >= lambda_gamma/2 with rho^2/1422 >= 10 at beta >= 10^{np.log10(out[0][7]):.2f} flat, 10^{np.log10(out[1][7]):.2f} twisted (seam polydisc R/sqrt2)")

if __name__ == "__main__":
    check_obstruction()
    check_weight()
    check_circle_weight()
    ch = check_toy()
    check_decoupling(ch)
    check_constants()
    print(f"\n{'ALL PASS' if not FAIL else str(len(FAIL)) + ' FAIL'}")
    sys.exit(1 if FAIL else 0)
