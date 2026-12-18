"""Checker for Section 5l of Fiber-Qn-Uniform-Decay-2026-12-16.md (Dec 17 follow-up).

Tree-extension Gram matrix G~_d and the multiscale floor (P).

Tests
  1. Exact contraction 16 sum_m H_m^* Qhat_m H_m = Qhat_parent (d = 1, 2).
  2. Autonomy: H_m is the Qhat-harmonic extension computed from the child Qhat alone
     (min sum_m y_m^* Qhat_m y_m on residual-free y with sum_m beta(p_m) y_m = Y).
  3. Law of total covariance for a nested block-average chain (random Gaussian, exact).
  4. The damped periodic frame V(k) = exp(-(i/4) w(k) sum_mu sin(k_mu) A_mu), w = prod cos^2(k/2):
     Hermitian, positive, 2 pi periodic, condition number <= e^{2 rho*} = 2.1975 (rho* = 0.39366 at cos k = 0.8), and it removes the
     imaginary O(k) part of T(I) - I.
  5. Supersolution: with F = sum_j c_j B_j in the frame, T F - F <= 0 on fresh points,
     d = 1 and d = 2 (checked, not certified).
  6. Depth-0 start: G~_0 <= lambda F_0 with lambda about 1.07.
  7. Qhat_d converges with depth (relative change per level).
  8. Units of Lemma FG on the full hierarchical operator H_n at n = 1, 2: the total-covariance identity, the top term
     (Var(x_n) = L^4/a exactly, extension norm = G~), the per-level variance (max 2.3232/b, a pure gauge mode), and
     lam_max Var(x_0)/L^2 <= G~_{n-1}/a + sum_j 4^{j-n} g_j v~_j at sampled momenta.
  9. Lemma LV: the level-1 conditional variance at n = 2 equals the one-step variance with W replaced by Q_1, and is at most
     the plain one-step variance (Q_1 >= W).
 10. Lemma V1: Fourier facts behind certify_fiber_one_step_variance_20261217.py (degree <= 3, real coefficients),
     the penalty inequality on samples, and a short certificate near k = 0 (the full run takes about an hour).
 11. Stable recursion through Lemma AU (no 16^{d+1} rescaling): agrees with the old one, and the supersolution margin
     near k = 0 scales like |k|^2 at depths 2 and 3 (Section 5l has the depth-4 sample).
 12. Second-order coefficient of F^{-1/2}(T F - F)F^{-1/2} at k = 0: the same at depths 1 and 2, and its top eigenvalue
     is <= -0.30 |v|^2 in every direction v (adaptive cover of the 3-sphere's cube faces with a Lipschitz bound).
 13. Lemma PB: the parent Qhat map is sandwiched between the two linearizations at the two minimizers, and Qhat_d increases.
 14. Lemma SH: the share bound (S_1) (children shifted by pi in direction mu carry at most sin^2(k_mu/4) of Qhat_1),
     P phi <= phi/2 for phi = sum sin^2(k_mu/2)/4, and the base ratio c_0/phi <= 1.54. Also Lemma SS (free scalar field,
     all depths): the two closed-form sums and the inequality on random (N, t, r).
 15. Lemma ML constants at depth 1: gamma, kappa, C_Q and P phi^2 <= phi^2/4.
 16. Lemma LR (Gamma_d = Qhat_d^+ obeys a linear recursion), Lemma SC (share comparison with kappa) and the
     Wilson-start share bound at d = 1, 2.
 17. Lemma BS (bootstrap): T(eps_0 Gamma_1) >= Gamma_1 - Gamma_2 and t_2 <= (1 + max eps_0) t_1 pointwise, A_2 = sup eps_2/phi
     and tau_3 = sup share/sin^2 at depth 3 on a few momenta, and the bootstrap arithmetic.
 18. Lemma WS: P(k) beta(p) = P(k) diag(a(p)), diag(a) gbar(p) = prod(e) gbar(k), Gamma^W_d = 16^-d P Delta_d P (Dirichlet sums),
     the three closed-form sums and G >= 0, the sinh inequality, and t^W <= sin^2(k_mu/4) at depths 1 to 4.
 19. Lemma EX: Gamma_0 = Gamma^W_1 and Gamma_1 = Gamma^W_2 (so Qhat_d is the comb-blocked Wilson form, explicit), and the explicit
     diagonal increment bounds max_m D_d/D_{d+1} - 1 <= A phi at d = 1, 2 on samples.
 20. Lemma GX: the one-step extension H is explicit (Landau conditional expectation of the free Wilson field plus one
     residual-free gauge mode), G~_d = G~^L_d + G~^g_d with G~^L_d = 4^(d+1) (P Delta P)^+ P Delta2 P (P Delta P)^+ explicit and
     G~^g_d >= 0; G~^L is monotone in depth and below its continuum limit on samples (corner 4.466); sup G~^g on samples.
 21. Theorem GU: Lemma LI (one step maps the Landau part onto the Landau part exactly), G~_0 = G~^L_0 + 4c kappa^* kappa,
     kappa(ghat) = 1/(c|g|), Lemma CG (c|g|^2/4 >= 1, so the pure gauge weight Psi_d <= 1), the Landau share bound
     t^L <= sin^2(k_mu/4) at depths 1 to 4 (explicit diagonal sums with s-hat^2), sigma = sup 4c mu/phi, and the bound.
 22. Lemma HK: the decimated sequence nu(q) = sum_k Skellam_s(k) hat_M(qM - k) is a Polya frequency sequence (Toeplitz
     minors of orders 2 to 4 on samples), so U(x) = sin^2 x sum_j exp(-4s sin^2 phi_j)/sin^2 phi_j decreases on (0, pi/2],
     and the heat share h(t) and the four share differences (SS, WS, Landau m != mu, m = mu) are >= 0 on random parameters.
 23. Lemma XB: explicit depth-uniform bounds 1 <= G~^L_d <= (pi/2)^10 on range P, P/|g|^2 >= Gamma^W_d and 16 Gamma^W_{d+1} >= 16 (2/pi)^12 P/|g|^2,
     the comb closed form beta = diag(a) - gbar(k) f^T, rho <= 9, the Cauchy-Schwarz bound on kappa_P and sigma <= 144 (pi/2)^12, so
     Theorem GU holds with no checked input (sup_d G~_d <= 3.5e7).
24. Lemma DR: Delta_{d+1}(k) = sum_a c_a(k) Delta_d(p_a) exactly, so e_d = 16 Delta_d - Delta_{d+1} obeys the same recursion with
     sum_a c_a <= 4; with e_0 <= 6 and phi Delta_{d+1} >= 16^{d+1} (2/pi)^10/(4 pi^2) this proves A_d <= 338.5 * 4^-d (A_0 certified).
 25. Lemma YP: Y_d (s -> 0 limit of the normalized a_d) is L o Ext_d; exact Landau formula, the bound chain (<= 118.8),
     the pure gauge identity and |P L Phi| <= 3 ||Phi||, so the transverse output is bounded at every depth.
 26. Lemma GO: row splitting ghat(k)^* beta(p) = (|g(k)|/|g(p)|) ghat(p)^* + rho^*, the exact Markov formula for gamma_d,
     R <= 2, omega <= 1, S_d <= 2 + 24 sum E|g(k_j)|, the Lyapunov certificate V on the fundamental domain (grid pi/40;
     FULL26=1 for pi/160, about 6 extra minutes), the eta recursion, and the supersolution W at d <= 2.
 27. Lemma YS: the finite-shift normalized A_d equals the same tree with complex-shifted combs beta(p^z) and a leaf
     difference quotient (vs Gam16, d <= 1); complex gauge covariance, sum_l prod |cos|^2 = cosh(Im p), complex row splitting;
     a_d(s)/a_d(0) at |s| = 0.05; small-|k| deviation linear in s; naive perturbation constant M > 2.
 28. Lemma FW and Theorem RS': the hand constants (||D beta(0)||, second-order constant, sigma-bar, K_W <= 1450, Q, xi_0 <= 3747)
     from the comb's exact coefficients; sampled K_W, sigma_0, |g_0|^2/|k|^2, the two hand inequalities on S, the remainder R
     against its bound at d = 0, and the closed recursion constants 0.1719 and 3793.
 29. Lemma YF: exact telescoping of the finite-shift tree into the s -> 0 tree plus insertion fields (d <= 2, s = +-0.05);
     L_1, L_00 from the comb's coefficients; insertion sizes, transverse output (truncated Gram Cauchy-Schwarz) and
     gauge-input response against their bounds; truncated Gram sizes; M_H; the bootstrap constants and nu_0 = 1.8e-11.
 30. Lemma VC: the well-conditioned Lyapunov V (cosine basis) certified by interval branch and bound
     (certify_fiber_lyapunov_v_20261217.py): point agreement, enclosure soundness, symmetry, and the certificate on a
     random 3% of the cells (FULL30=1 for all of them, about 8 extra minutes).
Needs numpy, scipy and check_fiber_qn_uniform_decay_20261216.py in the same folder.
Runtime: about 5 minutes on 4 cores with OMP_NUM_THREADS=1 (multithreaded BLAS can make test 10 much slower).
"""
import os, sys, time, itertools
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(HERE, 'check_fiber_qn_uniform_decay_20261216.py')).read().split('# ---------- one-step')[0])

LS = np.array(list(itertools.product(range(2), repeat=4)))
a = 16.0; nu = 0.05; E0 = np.array([1, 0, 0, 0.])
Hc = lambda X: np.conj(np.swapaxes(X, -1, -2))
herm = lambda X: (X + Hc(X)) / 2
cj = lambda P, X: Hc(P) @ X @ P


def resid_basis(rr):
    rr = rr - rr.mean(1, keepdims=True)
    return Hc(np.linalg.svd(rr, full_matrices=True)[2][:, 15:, :])


def base(P, s):
    """Depth-0 8x8 matrix [T; Y] H^-1 [T; Y]^* on divergence-free fields (Lemma RC)."""
    N = len(P); q = (P[:, None, :] + 2*np.pi*LS)/2; qz = (P[:, None, :] + 1j*s*E0 + 2*np.pi*LS)/2
    Bq = beta(q); Bz = beta(qz); W = Wc(q.astype(complex))
    Crow = np.zeros((N, 4, 64), complex); Trow = np.zeros((N, 4, 64), complex); M = np.zeros((N, 64, 64), complex)
    rr = np.zeros((N, 16, 64), complex); gq = np.exp(-1j*q) - 1
    for l in range(16):
        Crow[:, :, 4*l:4*l+4] = Bq[:, l]; Trow[:, :, 4*l:4*l+4] = (Bz[:, l] - Bq[:, l])*np.sqrt(a/16)
        M[:, 4*l:4*l+4, 4*l:4*l+4] = W[:, l]; rr[:, l, 4*l:4*l+4] = gq[:, l]
    M += a/16*Hc(Crow) @ Crow
    Nb = resid_basis(rr); Mt = herm(Hc(Nb) @ M @ Nb)
    R = np.concatenate([Trow, Crow], 1) @ Nb
    return herm(R @ np.linalg.solve(Mt, Hc(R))), (M, rr, Crow)


def up_full(P, s, Gc, d):
    """One step of Lemma RC; also returns H_m = E[y_m | Y] (the tree extension)."""
    N = len(P); ps = (P[:, None, :] + 2*np.pi*LS)/2; pz = (P[:, None, :] + 1j*s*E0 + 2*np.pi*LS)/2
    J = np.linalg.inv(Gc); J[:, :, 4:, 4:] -= a/16**d*np.eye(4); J = herm(J)
    Bz = beta(pz); Br = beta(ps); F = np.zeros((N, 128, 128), complex)
    Yr = np.zeros((N, 4, 128), complex); Tr = np.zeros((N, 4, 128), complex); Rc = np.zeros((N, 16, 128), complex)
    g = np.exp(-1j*ps) - 1
    for m in range(16):
        F[:, 8*m:8*m+8, 8*m:8*m+8] = J[:, m]; Yr[:, :, 8*m+4:8*m+8] = Br[:, m]; Tr[:, :, 8*m:8*m+4] = Bz[:, m]/4
        Rc[:, m, 8*m+4:8*m+8] = g[:, m]
    F += a/16**(d+1)*Hc(Yr) @ Yr
    Nb = resid_basis(Rc); Fc = herm(Hc(Nb) @ F @ Nb)
    Cov = Nb @ np.linalg.solve(Fc, Hc(Nb)); R = np.concatenate([Tr, Yr], 1)
    G = herm(R @ Cov @ Hc(R))
    CY = Cov @ Hc(Yr) @ np.linalg.inv(G[:, 4:, 4:])
    H = np.stack([CY[:, 8*m+4:8*m+8, :] for m in range(16)], 1)
    return G, H, Br


def Gam(P, d, s, CH=4096):
    if d == 0:
        return np.concatenate([base(P[i:i+CH], s)[0] for i in range(0, len(P), CH)])
    N = len(P); out = np.zeros((N, 8, 8), complex); step = max(1, CH//16**min(d, 3))
    for i in range(0, N, step):
        Pc = P[i:i+step]; ch = ((Pc[:, None, :] + 2*np.pi*LS)/2).reshape(-1, 4)
        out[i:i+step] = up_full(Pc, s, Gam(ch, d-1, s/2, CH).reshape(len(Pc), 16, 8, 8), d)[0]
    return out


Qh = lambda X, e: 16**(e+1)*np.linalg.inv(X[..., 4:, 4:]) - a*np.eye(4)
sig = lambda q: np.sum(np.sin(q/2)**2, -1)
cw = lambda q, p: np.prod(np.cos(q/2)**p, -1)
I4 = np.eye(4)
def gg(q): v = np.exp(-1j*q) - 1; return v[..., :, None]*np.conj(v[..., None, :])

_A = []
for mu in range(4):
    e = np.zeros(4); e[mu] = 1; f = 1 - e; _A.append(np.outer(e, f) - np.outer(f, e))
_A = np.array(_A)
def V(k):
    """Damped periodic frame V(k) = exp(-(i/4) w(k) sum_mu sin(k_mu) A_mu), w = prod cos^2(k/2)."""
    k = np.asarray(k, float); sh = k.shape[:-1]; kk = k.reshape(-1, 4)
    wgt = np.prod(np.cos(kk/2)**2, -1)
    B = -0.25j*np.einsum('nm,mab->nab', np.sin(kk)*wgt[:, None], _A)
    w, U = np.linalg.eigh(B)
    return (U @ (np.exp(w)[:, :, None]*Hc(U))).reshape(sh + (4, 4))

NAMES = ['I', 'Q', 'Qc', 'ggc', 'ggc4', 'ggc8', 'sIc']
COEF = np.array([1.0, 0.327831503, 0.599835332, 1.56330570, -3.55214334, 2.71847414, -1.72635626e-03])
def basisval(nm, q, P, Q):
    sh = q.shape[:-1]
    if nm == 'I': return np.broadcast_to(I4, sh + (4, 4))
    if nm == 'Q': return herm(cj(P, Q))
    if nm == 'Qc': return herm(cj(P, Q))*cw(q, 2)[..., None, None]
    if nm == 'ggc': return cj(P, gg(q))*cw(q, 2)[..., None, None]
    if nm == 'ggc4': return cj(P, gg(q))*cw(q, 4)[..., None, None]
    if nm == 'ggc8': return cj(P, gg(q))*cw(q, 8)[..., None, None]
    if nm == 'sIc': return (sig(q)*cw(q, 2))[..., None, None]*I4
    raise ValueError(nm)
Fv = lambda q, P, Q: herm(sum(c*basisval(nm, q, P, Q) for c, nm in zip(COEF, NAMES)))


def sample(nn, rng):
    U = rng.normal(size=(nn, 4)); kind = rng.integers(0, 4, nn)
    K = rng.uniform(-np.pi, np.pi, (nn, 4))
    msk = rng.random((nn, 4)) < 0.35
    K = np.where(msk & (kind[:, None] == 1), rng.normal(scale=0.05, size=(nn, 4)), K)
    K = np.where(msk & (kind[:, None] == 2), np.pi - np.abs(rng.normal(scale=0.08, size=(nn, 4))), K)
    n3 = int((kind == 3).sum())
    K[kind == 3] = U[kind == 3]/np.linalg.norm(U[kind == 3], axis=1, keepdims=True)*np.exp(rng.uniform(np.log(1e-3), np.log(2.5), (n3, 1)))
    return np.mod(K + np.pi, 2*np.pi) - np.pi


RES = []
def report(name, ok, msg):
    RES.append(ok); print(('PASS ' if ok else 'FAIL ') + name + ': ' + msg, flush=True)

s = nu
rng = np.random.default_rng(2026_12_17)
Kfix = np.array([[1.5, -0.7, 2.2, 0.4], [2.356, -2.356, 2.356, -2.356], [0.3, 0.1, 0, 0], [3.0, 3.0, 3.0, 3.0]])

# 1 and 2: contraction identity and autonomy
t0 = time.time(); e1 = 0; e2 = 0
for d in (1, 2):
    N = len(Kfix); ps = (Kfix[:, None, :] + 2*np.pi*LS)/2
    Gc = Gam(ps.reshape(-1, 4), d-1, s/2).reshape(N, 16, 8, 8)
    G, H, Br = up_full(Kfix, s, Gc, d)
    Qc = Qh(Gc, d-1); Qp = Qh(G, d)
    e1 = max(e1, np.abs(16*np.einsum('nmji,nmjk,nmkl->nil', np.conj(H), Qc, H) - Qp).max()/np.abs(Qp).max())
    P = np.zeros((N, 64, 64), complex); Y = np.zeros((N, 4, 64), complex); rr = np.zeros((N, 16, 64), complex)
    g = np.exp(-1j*ps) - 1
    for m in range(16):
        P[:, 4*m:4*m+4, 4*m:4*m+4] = Qc[:, m]; Y[:, :, 4*m:4*m+4] = Br[:, m]; rr[:, m, 4*m:4*m+4] = g[:, m]
    Nb = resid_basis(rr)
    A = Hc(Nb) @ (P + Hc(Y) @ Y) @ Nb   # + Y^*Y is constant on {Y y = Y}; it only lifts the gauge zero modes
    Ci = Nb @ np.linalg.solve(A, Hc(Nb)); E = Ci @ Hc(Y) @ np.linalg.inv(Y @ Ci @ Hc(Y))
    H2 = np.stack([E[:, 4*m:4*m+4, :] for m in range(16)], 1)
    e2 = max(e2, np.abs(H - H2).max())
report('T1 contraction 16 sum H^* Qhat H = Qhat', e1 < 1e-7, 'max rel err %.1e (d = 1, 2)' % e1)
report('T2 autonomy (H = Qhat-harmonic extension)', e2 < 1e-7, 'max |H - H(child Qhat)| %.1e  (%.0fs)' % (e2, time.time()-t0))

# 3: law of total covariance on a nested chain x0 -> x1 = C1 x0 -> x2 = C2 x1
n0, n1, n2 = 24, 8, 3
M = rng.normal(size=(n0, n0)); Prec = M @ M.T + n0*np.eye(n0); S = np.linalg.inv(Prec)
C1 = rng.normal(size=(n1, n0)); C2 = rng.normal(size=(n2, n1)); C21 = C2 @ C1
def cond(S, Cmap):   # Var(x | C x) and the regression E[x | Cx] = Ext C x
    Ext = S @ Cmap.T @ np.linalg.inv(Cmap @ S @ Cmap.T); return S - Ext @ Cmap @ S, Ext
V02, _ = cond(S, C21); V01, E01 = cond(S, C1); S1 = C1 @ S @ C1.T; V12, _ = cond(S1, C2)
e3 = np.abs(V02 - (V01 + E01 @ V12 @ E01.T)).max()/np.abs(V02).max()
report('T3 total covariance Var(x0|x2) = Var(x0|x1) + Ext Var(x1|x2) Ext^*', e3 < 1e-10, 'rel err %.1e' % e3)

# 4: frame
G7 = np.array(list(itertools.product(np.linspace(-np.pi, np.pi, 9), repeat=4)))
G7 = np.concatenate([G7, np.array([[-1, 1, -1, 1], [1, -1, 1, -1]])*np.arccos(0.8)])
# exact spectral radius of the generator: (w/4) sqrt(4|s|^2 - (sum s)^2), s = sin k
sk = np.sin(G7); rho = np.prod(np.cos(G7/2)**2, -1)/4*np.sqrt(np.maximum(4*np.sum(sk**2, -1) - np.sum(sk, -1)**2, 0))
Vg = V(G7); sv = np.linalg.svd(Vg, compute_uv=False)
herr = np.abs(Vg - Hc(Vg)).max(); per = np.abs(V(G7 + 2*np.pi*np.array([1, 0, -1, 0])) - Vg).max()
cond_max = (sv[:, 0]/sv[:, -1]).max(); nrm = sv[:, 0].max(); pd = sv[:, -1].min() > 0
rho_err = np.abs(np.log(sv[:, 0]) - rho).max()
dirs = rng.normal(size=(6, 4)); dirs /= np.linalg.norm(dirs, axis=1, keepdims=True); kk = 1e-3*dirs
ps = (kk[:, None, :] + 2*np.pi*LS)/2
Gc = Gam(ps.reshape(-1, 4), 0, s/2).reshape(len(kk), 16, 8, 8); G, H, Br = up_full(kk, s, Gc, 1)
Pk = V(kk); Pc = V(ps); Hh = np.linalg.solve(Pc, H) @ Pk[:, None]
Tf = 4*np.einsum('nmji,nmjk->nik', np.conj(Hh), Hh); Tn = 4*np.einsum('nmji,nmjk->nik', np.conj(H), H)
im_f = np.abs(Tf.imag).max()/1e-3; im_n = np.abs(Tn.imag).max()/1e-3
report('T4 frame', rho_err < 1e-7 and herr < 1e-12 and per < 1e-12 and pd and cond_max <= 2.1975 and nrm <= 1.4824 and im_f < 1e-3 and im_n > 0.1,
       'log|V| = rho formula err %.0e, Hermitian err %.0e, periodic err %.0e, cond <= %.3f, |V| <= %.3f; |Im T(I)|/|k| at |k|=1e-3: %.1e in frame vs %.2f without'
       % (rho_err, herr, per, cond_max, nrm, im_f, im_n))

# 5: supersolution T F - F <= 0, fresh points
def check_super(d, K):
    worst = -1e9; wk = None; bmax = 0; fmin = 1e9
    for i0 in range(0, len(K), 64):
        Kb = K[i0:i0+64]; N = len(Kb); ps = (Kb[:, None, :] + 2*np.pi*LS)/2
        Gc = Gam(ps.reshape(-1, 4), d-1, s/2).reshape(N, 16, 8, 8); G, H, Br = up_full(Kb, s, Gc, d)
        Pk = V(Kb); Pc = V(ps); Hh = np.linalg.solve(Pc, H) @ Pk[:, None]
        Fp = Fv(Kb, Pk, Qh(G, d)); Fc = Fv(ps, Pc, Qh(Gc, d-1))
        Dm = herm(4*np.einsum('nmji,nmjk,nmkl->nil', np.conj(Hh), Fc, Hh)) - Fp
        w, U = np.linalg.eigh(Fp); L = U @ (w[:, :, None]**-0.5*Hc(U))
        r = np.linalg.eigvalsh(herm(L @ Dm @ L))[:, -1]
        if r.max() > worst: worst = r.max(); wk = Kb[r.argmax()]
        Pi = np.linalg.inv(Pk); bmax = max(bmax, np.linalg.eigvalsh(herm(Hc(Pi) @ Fp @ Pi))[:, -1].max())
        fmin = min(fmin, w[:, 0].min())
    return worst, wk, bmax, fmin
corners = np.pi*np.array(list(itertools.product([-1, 0, 1], repeat=4)))*0.9999 + 1e-4
vals = np.array([0, np.pi/2, -np.pi/2, np.pi])
mixed = vals[rng.integers(0, 4, (500, 4))] + rng.uniform(-0.5, 0.5, (500, 4))
for d, nn in ((1, 1500), (2, 120)):
    t0 = time.time(); K = np.concatenate([sample(nn, rng), corners if d == 1 else corners[:9], mixed if d == 1 else mixed[:30]])
    K = np.mod(K + np.pi, 2*np.pi) - np.pi
    w, wk, b, fmin = check_super(d, K)
    report('T5 supersolution d=%d' % d, w <= 1e-6 and fmin > 0,
           'N %d, max rel eig(T F - F) %.2e at %s, min eig F %.3f, sup lam_max(V^-* F V^-1) %.1f (%.0fs)'
           % (len(K), w, np.round(wk, 3), fmin, b, time.time()-t0))

# 6: depth-0 start. G~_0 = 4 Ext_0^* Ext_0 for the one-step tree extension of the Wilson fiber.
def baseG(P):
    _, (M, rr, Crow) = base(P, -nu); Nb = resid_basis(rr); Mt = herm(Hc(Nb) @ M @ Nb)
    Rz = Crow @ Nb; X = np.linalg.solve(Mt, Hc(Rz)); E = Nb @ X @ np.linalg.inv(Rz @ X)
    return 4*Hc(E) @ E
t0 = time.time(); K = np.concatenate([sample(4000, rng), corners]); lam = 0; gmax = 0
for i0 in range(0, len(K), 512):
    Kb = K[i0:i0+512]; Pk = V(Kb); Fp = Fv(Kb, Pk, Qh(Gam(Kb, 0, s), 0)); Gt = herm(baseG(Kb))
    w, U = np.linalg.eigh(Fp); L = U @ (w[:, :, None]**-0.5*Hc(U))
    lam = max(lam, np.linalg.eigvalsh(herm(L @ cj(Pk, Gt) @ L))[:, -1].max()); gmax = max(gmax, np.linalg.eigvalsh(Gt)[:, -1].max())
report('T6 depth-0 start', lam < 1.08, 'lambda = sup lam_max(F0^-1/2 V^* G~_0 V F0^-1/2) %.4f, sup lam_max G~_0 %.3f, N %d (%.0fs)'
       % (lam, gmax, len(K), time.time()-t0))

# 7: Qhat converges with depth
t0 = time.time(); prev = None; ch = []
for e in range(4):
    Q = Qh(Gam(Kfix, e, nu), e)
    if prev is not None: ch.append(float((np.abs(Q - prev).max(axis=(1, 2))/np.abs(Q).max(axis=(1, 2))).max()))
    prev = Q
report('T7 Qhat converges', ch[-1] < ch[0] and ch[-1] < 0.1, 'max rel change per level %s (%.0fs)' % (np.round(ch, 4), time.time()-t0))

# 8: units of Lemma FG on the full hierarchical operator H_n (a = b = theta = 1), n = 1, 2.
#    lam_max Var(x0)/L^2 <= G~_{n-1}(k)/a + sum_{j<n} 4^{j-n} g_j v~_j,  g_j = 4^j ||Ext_{0<-j}||^2, v~_j = lam_max Var(x_j|x_{j+1})/16^j.
_src = open(os.path.join(HERE, 'check_fiber_qn_uniform_decay_20261216.py')).read()
exec(_src[_src.index('# ---------- one-step'):_src.index('class Delta')])
def blockmaps(k, n):
    Lq = 2**n; ls = np.array(list(itertools.product(range(Lq), repeat=4))); q = (k + 2*np.pi*ls)/Lq
    Cj = np.broadcast_to(np.eye(4, dtype=complex), (len(q), 4, 4)).copy(); maps = []
    for j in range(n + 1):
        P = 2**(n - j); mid = np.ravel_multi_index((ls % P).T, (P,)*4); Mj = np.zeros((4*P**4, 4*len(q)), complex)
        for l in range(len(q)): Mj[4*mid[l]:4*mid[l]+4, 4*l:4*l+4] = Cj[l]
        maps.append(Mj); Cj = beta((2**j)*q) @ Cj
    return maps
def fg_units(k, n, bb=1.0):
    M = herm(Hz(k, n, 0.0, 1.0, bb, 1.0).dense()); Cov = herm(np.linalg.inv(M)); mp = blockmaps(k, n); Lq = 2**n
    def cv(A, B):
        SAB = A @ Cov @ Hc(B); return A @ Cov @ Hc(A) - SAB @ np.linalg.solve(B @ Cov @ Hc(B), Hc(SAB))
    ext = lambda j: Cov @ Hc(mp[j]) @ np.linalg.inv(mp[j] @ Cov @ Hc(mp[j]))
    lhs = cv(mp[0], mp[n]); rhs = sum(ext(j) @ cv(mp[j], mp[j+1]) @ Hc(ext(j)) for j in range(n))
    g = [4**j*np.linalg.norm(ext(j), 2)**2 for j in range(n + 1)]
    vt = [np.linalg.eigvalsh(herm(cv(mp[j], mp[j+1])))[-1]/16**j for j in range(n)]
    true = np.linalg.eigvalsh(Cov)[-1]/Lq**2; bound = g[n] + sum(4.0**(j - n)*g[j]*vt[j] for j in range(n))
    vn = np.linalg.eigvalsh(herm(mp[n] @ Cov @ Hc(mp[n])))[-1]/Lq**4
    return np.abs(lhs - rhs).max()/np.abs(lhs).max(), g, vt, true, bound, vn
t0 = time.time(); ok8 = True; worst_ratio = 0; vmax = 0; idmax = 0; vnerr = 0
for n in (1, 2):
    for kk in ([0.35, 0, 0, 0], [3, 3, 3, 3], [1.5, -0.7, 2.2, 0.4], [0.05, 0, 0, 0]):
        kq = np.array(kk, float) + 1e-4*np.array([1, 2, 3, 4]); ie, g, vt, true, bound, vn = fg_units(kq, n)
        idmax = max(idmax, ie); vmax = max(vmax, max(vt)); worst_ratio = max(worst_ratio, true/bound); vnerr = max(vnerr, abs(vn - 1))
gc1 = fg_units(np.array([3., 3, 3, 3]) + 1e-4*np.array([1, 2, 3, 4]), 1)[1][1]
v_b1 = fg_units(np.array([1e-5, 2e-5, 3e-5, 4e-5]), 1, 1.0)[2][0]; v_b2 = fg_units(np.array([1e-5, 2e-5, 3e-5, 4e-5]), 1, 2.0)[2][0]
report('T8 Lemma FG units', idmax < 1e-10 and worst_ratio <= 1 and vmax <= 2.3233 and vnerr < 1e-8 and abs(gc1 - 1.9926) < 1e-3
       and abs(v_b1 - 2.3232) < 1e-3 and abs(v_b1 - 2*v_b2) < 1e-6,
       'identity %.1e, lam_max Var(x_n) = L^4/a to %.0e, top g at corner %.4f (= G~_0), max v~ %.4f, v~(k->0) %.4f/b (b = 1, 2: %.4f, %.4f), max true/bound %.3f (%.0fs)'
       % (idmax, vnerr, gc1, vmax, v_b1, v_b1, v_b2, worst_ratio, time.time()-t0))

# 9: Lemma LV. Var(x_1 | x_2) at n = 2 (level units) equals the n = 1 one-step variance with W replaced by Q_1 (the blocked action),
#    so by Q_1 >= W (Corollary Q) it is at most the plain one-step variance.
def v_one(k, Wrep=None):
    Hh = Hz(k, 1, 0.0, 1.0, 1.0, 1.0)
    if Wrep is not None: Hh.W = Wrep((k + 2*np.pi*LS)/2)
    Cv = herm(np.linalg.inv(herm(Hh.dense()))); mp = blockmaps(k, 1)
    SAB = Cv @ Hc(mp[1]); return np.linalg.eigvalsh(herm(Cv - SAB @ np.linalg.solve(mp[1] @ Cv @ Hc(mp[1]), Hc(SAB))))[-1]
t0 = time.time(); e9 = 0; mono = True
for kk in ([0.35, 0, 0, 0], [3, 3, 3, 3], [1.5, -0.7, 2.2, 0.4]):
    kq = np.array(kk, float) + 1e-4*np.array([1, 2, 3, 4]); vt1 = fg_units(kq, 2)[2][1]
    vq = v_one(kq, lambda q: Qrec(q, 1)); vw = v_one(kq); e9 = max(e9, abs(vt1 - vq)/vq); mono &= vq <= vw + 1e-12
report('T9 Lemma LV (level-j variance = one-step variance of Q_j <= that of W)', e9 < 1e-8 and mono, 'rel err %.1e, monotone %s (%.0fs)' % (e9, mono, time.time()-t0))

# 10: Lemma V1. The one-step variance is certified (double precision) by certify_fiber_one_step_variance_20261217.py:
#     lambda_min(A + C^*C/8) >= 0.2 for all k, so sup v_1 <= 5 at b = 1. Here: the Fourier facts it uses, the penalty
#     inequality on samples, and a short certification of the box around k = 0 where the minimum sits.
t0 = time.time()
sys.path.insert(0, HERE)
import certify_fiber_one_step_variance_20261217 as cv
nF, ccF = cv.setup(); rng10 = np.random.default_rng(7); Kr = rng10.uniform(-np.pi, np.pi, (40, 4))
recF = np.abs(np.einsum('bn,nij->bij', np.exp(0.5j*Kr @ nF.T), ccF) - cv.Mmat(Kr)[0]).max()
pen_ok = (np.linalg.eigvalsh(cv.Mmat(Kr)[0])[:, 0] <= cv.restricted_min(Kr) + 1e-12).all()
ok10, tot10, lm10 = cv.certify(0.2, 4, lo=(0, -0.4, -0.4, -0.4), hi=(0.4,)*4, verbose=False)
report('T10 Lemma V1 (one-step variance certificate, local part)', np.abs(nF).max() <= 3 and np.abs(ccF.imag).max() < 1e-12 and recF < 1e-10 and pen_ok and ok10,
       '%d Fourier terms, degree <= 3, real, reconstruction %.1e, penalty <= restricted on samples, box near k = 0 certified >= 0.2 (%d boxes, min centre %.4f); full run: certify_fiber_one_step_variance_20261217.py (%.0fs)'
       % (len(nF), recF, tot10, lm10, time.time()-t0))

# 11: Stable (scale-free) recursion via Lemma AU. Qhat_parent = 16 sum_m H_m^* Qhat_m H_m with H the Qhat-harmonic extension,
#     no 16^{d+1} rescaling. Agrees with Qh(Gam) at moderate k; the supersolution margin near k = 0 scales like |k|^2.
def ext_au(K, Qc):
    N = len(K); ps = (K[:, None, :] + 2*np.pi*LS)/2; Br = beta(ps); g = np.exp(-1j*ps) - 1
    P = np.zeros((N, 64, 64), complex); Y = np.zeros((N, 4, 64), complex); rr = np.zeros((N, 16, 64), complex)
    for m in range(16):
        P[:, 4*m:4*m+4, 4*m:4*m+4] = Qc[:, m]; Y[:, :, 4*m:4*m+4] = Br[:, m]; rr[:, m, 4*m:4*m+4] = g[:, m]
    Nb = resid_basis(rr); A = herm(Hc(Nb) @ (P + Hc(Y) @ Y) @ Nb)
    Ci = Nb @ np.linalg.solve(A, Hc(Nb)); E = Ci @ Hc(Y) @ np.linalg.inv(Y @ Ci @ Hc(Y))
    H = np.stack([E[:, 4*m:4*m+4, :] for m in range(16)], 1)
    return H, herm(16*np.einsum('nmji,nmjk,nmkl->nil', np.conj(H), Qc, H))
def Qhat_au(K, d, CH=256):
    if d == 0: return herm(Qh(Gam(K, 0, s), 0))
    out = np.zeros((len(K), 4, 4), complex)
    for i in range(0, len(K), CH):
        Kb = K[i:i+CH]; ps = ((Kb[:, None, :] + 2*np.pi*LS)/2).reshape(-1, 4)
        out[i:i+CH] = ext_au(Kb, Qhat_au(ps, d-1, CH).reshape(len(Kb), 16, 4, 4))[1]
    return out
def super_au(K, d):
    N = len(K); ps = (K[:, None, :] + 2*np.pi*LS)/2
    Qc = Qhat_au(ps.reshape(-1, 4), d-1).reshape(N, 16, 4, 4); H, Qp = ext_au(K, Qc)
    Pk = V(K); Pc = V(ps); Hh = np.linalg.solve(Pc, H) @ Pk[:, None]
    Fp = Fv(K, Pk, Qp); Fc = Fv(ps, Pc, Qc)
    Dm = herm(4*np.einsum('nmji,nmjk,nmkl->nil', np.conj(Hh), Fc, Hh)) - Fp
    w, U = np.linalg.eigh(Fp); Lm = U @ (w[:, :, None]**-0.5*Hc(U)); return np.linalg.eigvalsh(herm(Lm @ Dm @ Lm))[:, -1]
t0 = time.time()
K11 = np.array([[0.7, 0.3, -0.2, 0.1], [3., 3, 3, 3], [0.3, 0.1, 0, 0], [1.5, -0.7, 2.2, 0.4]])
e11 = max(np.abs(Qh(Gam(K11, d, s), d) - Qhat_au(K11, d)).max()/np.abs(Qh(Gam(K11, d, s), d)).max() for d in (1, 2))
u11 = np.array([0.4, 0.8, -0.4, 0.2]); u11 /= np.linalg.norm(u11); rad = np.array([0.003, 0.03, 0.3])
c2 = super_au(rad[:, None]*u11, 2)/rad**2; c3 = super_au(rad[:2, None]*u11, 3)/rad[:2]**2
ok11 = e11 < 1e-8 and (c2 < 0).all() and (c3 < 0).all() and abs(c2[0] - c2[1]) < 0.01 and abs(c3[0] - c3[1]) < 0.01
report('T11 stable recursion (Lemma AU) and |k|^2 margin near k = 0', ok11,
       'new vs old Qhat %.1e; margin/|k|^2 at |k| = 0.003, 0.03, 0.3: d=2 %s, d=3 %s (%.0fs)'
       % (e11, np.round(c2, 3), np.round(c3, 3), time.time()-t0))

# 12: Second-order structure at k = 0. Write M(k) = F^{-1/2}(T F - F)F^{-1/2} at depth d. Its even part is
#     sum_{mu,nu} k_mu k_nu M_mu,nu + O(|k|^4); the coefficients agree at depths 1 and 2, and
#     lam_max(sum v_mu v_nu M_mu,nu) <= -0.30 |v|^2 for every v (adaptive cube-face cover with a Lipschitz bound).
def M_au(K, d):
    N = len(K); ps = (K[:, None, :] + 2*np.pi*LS)/2
    Qc = Qhat_au(ps.reshape(-1, 4), d-1).reshape(N, 16, 4, 4); H, Qp = ext_au(K, Qc)
    Pk = V(K); Pc = V(ps); Hh = np.linalg.solve(Pc, H) @ Pk[:, None]
    Fp = Fv(K, Pk, Qp); Fc = Fv(ps, Pc, Qc)
    Dm = herm(4*np.einsum('nmji,nmjk,nmkl->nil', np.conj(Hh), Fc, Hh)) - Fp
    w, U = np.linalg.eigh(Fp); Lm = U @ (w[:, :, None]**-0.5*Hc(U)); return herm(Lm @ Dm @ Lm)
def quad_coef(h, d):
    I4 = np.eye(4); prs = list(itertools.combinations(range(4), 2))
    pts = [h*I4[m] for m in range(4)] + [h*(I4[m] + I4[n]) for m, n in prs]; pts += [-q for q in pts]
    Ms = M_au(np.array(pts), d); n2 = len(pts)//2; Ms = (Ms[:n2] + Ms[n2:])/2/h**2
    Mc = np.zeros((4, 4, 4, 4), complex)
    for m in range(4): Mc[m, m] = Ms[m]
    for j, (m, n) in enumerate(prs): Mc[m, n] = Mc[n, m] = (Ms[4+j] - Ms[m] - Ms[n])/2
    return Mc
def cover_quadratic(Mc, a, EPS=1e-4, n0=16):
    nrm = np.array([[np.linalg.norm(Mc[m, n], 2) for n in range(4)] for m in range(4)])
    f = lambda W: np.linalg.eigvalsh(np.einsum('nm,nl,mlij->nij', W, W, Mc))[:, -1] + a*(W*W).sum(1)
    tot = 0; worst = -9.0; sh = np.array([[i, j, k] for i in (-1, 1) for j in (-1, 1) for k in (-1, 1)])
    for face in range(8):
        ax = face//2; sg = 1 - 2*(face % 2); free = [i for i in range(4) if i != ax]
        g = (np.arange(n0) + 0.5)/n0*2 - 1; C = np.array(np.meshgrid(g, g, g, indexing='ij')).reshape(3, -1).T; dl = 1.0/n0
        for dep in range(15):
            if not len(C): break
            W = np.zeros((len(C), 4)); W[:, ax] = sg; W[:, free] = C; D = np.zeros((len(C), 4)); D[:, free] = dl; A = np.abs(W)
            E = D[:, :, None]*(A[:, None, :] + D[:, None, :]) + A[:, :, None]*D[:, None, :]
            val = f(W); worst = max(worst, val.max()); tot += len(C)
            if val.max() >= 0: return False, tot, worst
            C = C[val + np.einsum('nml,ml->n', E, nrm) + a*(2*A*D + D*D).sum(1) + EPS >= 0]; dl /= 2
            C = (C[:, None, :] + dl*sh[None]).reshape(-1, 3)
        if len(C): return False, tot, worst
    return True, tot, worst
t0 = time.time()
M12 = [(4*quad_coef(2e-3, d) - quad_coef(4e-3, d))/3 for d in (1, 2)]
dd12 = np.abs(M12[0] - M12[1]).max()
ok12, tot12, w12 = cover_quadratic(M12[1], 0.30)
report('T12 second-order coefficient at k = 0 (depth-independent, negative definite)', ok12 and dd12 < 1e-6,
       'depth 1 vs 2 coefficients differ by %.1e; lam_max(M2(v)) <= -0.30|v|^2 on all directions (%d boxes, worst centre %.4f) (%.0fs)'
       % (dd12, tot12, w12 - 0.30, time.time()-t0))

# 13: Lemma PB. Phi(Q) - Phi(Q') lies between 16 sum H(Q)^*(Q - Q')H(Q) and 16 sum H(Q')^*(Q - Q')H(Q'), and Qhat_d increases with d.
t0 = time.time(); rng13 = np.random.default_rng(9)
K13 = np.vstack([rng13.uniform(-np.pi, np.pi, (40, 4)), 0.05*rng13.normal(size=(10, 4))])
ps13 = ((K13[:, None, :] + 2*np.pi*LS)/2).reshape(-1, 4)
Qa = Qhat_au(ps13, 1).reshape(len(K13), 16, 4, 4); Qb = Qhat_au(ps13, 0).reshape(len(K13), 16, 4, 4)
Ha, Pa = ext_au(K13, Qa); Hb, Pb = ext_au(K13, Qb); D13 = Pa - Pb
lo13 = herm(16*np.einsum('nmji,nmjk,nmkl->nil', np.conj(Ha), Qa - Qb, Ha)); hi13 = herm(16*np.einsum('nmji,nmjk,nmkl->nil', np.conj(Hb), Qa - Qb, Hb))
sc13 = np.abs(D13).max(axis=(1, 2)) + 1e-30
v13 = min((np.linalg.eigvalsh(D13 - lo13)[:, 0]/sc13).min(), (np.linalg.eigvalsh(hi13 - D13)[:, 0]/sc13).min())
m13 = min(np.linalg.eigvalsh(Qa - Qb).min(), np.linalg.eigvalsh(D13).min())
report('T13 Lemma PB (two-sided perturbation of the Qhat map) and monotone Qhat_d', v13 > -1e-9 and m13 > -1e-10,
       'sandwich violation %.1e (relative), min eig of increments %.1e (%.0fs)' % (-v13, m13, time.time()-t0))

# 14: Lemma SH. With shares S_m = 16 H_m^* Qhat_{d-1}(p_m) H_m (sum = Qhat_d), the share bound (S_1): the children with
#     l_mu = 1 carry at most sin^2(k_mu/4) of Qhat_1, for each mu. By Lemma SH this gives P phi <= phi/2 for
#     phi = sum_mu sin^2(k_mu/2)/4, so the relative increments c_d <= c_0-ratio * 2^-d * phi. Also the base ratio c_0/phi.
t0 = time.time(); rng14 = np.random.default_rng(14)
K14 = np.vstack([rng14.uniform(-np.pi, np.pi, (400, 4)), 0.1*rng14.normal(size=(80, 4))])
K14 = K14[np.linalg.norm(K14, axis=1) > 0.02]
ps14 = ((K14[:, None, :] + 2*np.pi*LS)/2).reshape(-1, 4)
Qc14 = Qhat_au(ps14, 0).reshape(len(K14), 16, 4, 4); H14, Q14 = ext_au(K14, Qc14)
S14 = 16*np.einsum('nmji,nmjk,nmkl->nmil', np.conj(H14), Qc14, H14)
w14, U14 = np.linalg.eigh(Q14); L14 = U14*np.where(w14 > 1e-3*w14[:, -1:], 1/np.sqrt(np.abs(w14) + 1e-300), 0)[:, None, :]
li14 = LS.astype(int); sh14 = 0
for mu in range(4):
    x = np.linalg.eigvalsh(herm(Hc(L14) @ S14[:, li14[:, mu] == 1].sum(1) @ L14))[:, -1]
    ok = np.abs(K14[:, mu]) > 0.05; sh14 = max(sh14, (x[ok]/np.sin(K14[ok, mu]/4)**2).max())
phi = lambda q: (np.sin(q/2)**2).sum(-1)/4
Pphi = np.linalg.eigvalsh(herm(Hc(L14) @ np.einsum('nm,nmij->nij', phi(ps14).reshape(len(K14), 16), S14) @ L14))[:, -1]/phi(K14)
Q0 = Qhat_au(K14, 0); w0, U0 = np.linalg.eigh(Q0); L0 = U0*np.where(w0 > 1e-3*w0[:, -1:], 1/np.sqrt(np.abs(w0) + 1e-300), 0)[:, None, :]
c0 = np.linalg.eigvalsh(herm(Hc(L0) @ (Q14 - Q0) @ L0))[:, -1]/phi(K14)
# Lemma SS (scalar share bound): closed-form sums and the inequality on random (N, t, r)
ss = 0; se = 0
for N_, t_, r_ in zip(2**rng14.integers(1, 7, 300), rng14.uniform(1e-3, np.pi, 300), np.concatenate([10**rng14.uniform(-4, 2, 299), [0.]])):
    th = (t_ + 2*np.pi*np.arange(N_))/N_; sg = np.sin(th/2)**2; al = np.arccosh(1 + r_/2)
    se = max(se, abs((1/sg).sum()*np.sin(t_/2)**2/N_**2 - 1))
    if r_ > 0: se = max(se, abs((1/(r_ + 4*sg)).sum()/(N_*np.sinh(N_*al)/(2*np.sinh(al)*(np.cosh(N_*al) - np.cos(t_)))) - 1))
    w_ = 1/(sg*(4*sg + r_)); ss = max(ss, w_[1::2].sum()/w_[::2].sum()/np.tan(t_/4)**2)
# curl part of the composed comb kernel splits by tan^2(k_mu/4) as an inequality (probe of the gauge case)
import itertools as _it
ck = 0
for D_ in (1, 2):
    Lg_ = np.array(list(_it.product(range(2**D_), repeat=4)))
    for _ in range(20):
        k_ = rng14.uniform(-np.pi, np.pi, 4); q_ = (k_[None, :] + 2*np.pi*Lg_)/2**D_
        B_ = np.broadcast_to(np.eye(4, dtype=complex), (len(q_), 4, 4)).copy()
        for i_ in range(D_): B_ = beta((2**i_)*q_) @ B_
        CB_ = Cop(k_[None, :].astype(complex))[0][None] @ B_; BB_ = CB_ @ Hc(CB_)
        for mu in range(4):
            KE_ = BB_[Lg_[:, mu] % 2 == 0].sum(0); KO_ = BB_[Lg_[:, mu] % 2 == 1].sum(0)
            w_, U_ = np.linalg.eigh(KE_); kp = w_ > 1e-9*w_[-1]; Li_ = U_[:, kp]/np.sqrt(w_[kp])
            ck = max(ck, np.linalg.eigvalsh(Hc(Li_) @ KO_ @ Li_)[-1]/np.tan(k_[mu]/4)**2)
report('T14 share bound (S_1), P phi <= phi/2, base ratio c_0/phi, scalar Lemma SS', se < 1e-9 and ss <= 1 + 1e-9 and ck <= 1 + 1e-6 and sh14 <= 1 + 1e-6 and Pphi.max() <= 0.5 + 1e-6 and c0.max() <= 1.54,
       'max high share / sin^2(k_mu/4) %.5f, max P phi/phi %.5f, max c_0/phi %.4f on %d momenta; scalar: sums %.1e, max ratio %.6f; curl comb kernel odd/even / tan^2 <= %.6f (%.0fs)'
       % (sh14, Pphi.max(), c0.max(), len(K14), se, ss, ck, time.time()-t0))

# 15: Lemma ML constants at depth 1: gamma (Q-energy over F-norm on the constraint-difference space), kappa, C_Q, P phi^2 <= phi^2/4.
t0 = time.time(); rng15 = np.random.default_rng(15)
u15 = [np.array(u)/np.linalg.norm(u) for u in ([1, 0, 0, 0], [1, 1, 0, 0], [1, 2, -1, .5])]
K15 = np.vstack([rng15.uniform(-np.pi, np.pi, (120, 4)), np.array([r*u for r in (0.01, 0.1, 1.0) for u in u15]), [[np.pi]*4, [0, 0, np.pi, np.pi]]])
N15 = len(K15); ps15 = (K15[:, None, :] + 2*np.pi*LS)/2
Qc15 = Qhat_au(ps15.reshape(-1, 4), 0).reshape(N15, 16, 4, 4); H15, Qp15 = ext_au(K15, Qc15)
Pc15 = V(ps15); Pk15 = V(K15); Fc15 = Fv(ps15, Pc15, Qc15); Fp15 = Fv(K15, Pk15, Qp15)
Ft15 = np.linalg.inv(Hc(Pc15)) @ Fc15 @ np.linalg.inv(Pc15)
Br15 = beta(ps15); g15 = np.exp(-1j*ps15) - 1
P15 = np.zeros((N15, 64, 64), complex); F15 = np.zeros((N15, 64, 64), complex); Y15 = np.zeros((N15, 4, 64), complex); rr15 = np.zeros((N15, 16, 64), complex)
for m in range(16):
    sl = slice(4*m, 4*m + 4); P15[:, sl, sl] = Qc15[:, m]; F15[:, sl, sl] = Ft15[:, m]; Y15[:, :, sl] = Br15[:, m]; rr15[:, m, sl] = g15[:, m]
Nb15 = resid_basis(rr15); Z15 = Nb15 @ Hc(np.linalg.svd(Y15 @ Nb15, full_matrices=True)[2][:, 4:, :])
w_, U_ = np.linalg.eigh(herm(Hc(Z15) @ F15 @ Z15)); L_ = U_/np.sqrt(w_)[:, None, :]
gam15 = np.linalg.eigvalsh(herm(Hc(L_) @ Hc(Z15) @ P15 @ Z15 @ L_))[:, 0].min()
def _kap(Pf, Q_, F_):
    w_, U_ = np.linalg.eigh(F_); L_ = U_/np.sqrt(w_)[..., None, :]
    return np.linalg.eigvalsh(herm(Hc(L_) @ Hc(Pf) @ Q_ @ Pf @ L_))[..., -1].max()
kap15 = max(_kap(Pk15, Qp15, Fp15), _kap(Pc15, Qc15, Fc15))
Hh15 = np.linalg.solve(Pc15, H15) @ Pk15[:, None]
G15 = (COEF[NAMES.index('Q')] + COEF[NAMES.index('Qc')]*cw(ps15, 2))[..., None, None]*herm(Hc(Pc15) @ Qc15 @ Pc15)
ph15 = (np.sin(ps15/2)**2).sum(-1)/4; phk = (np.sin(K15/2)**2).sum(-1)/4
w_, U_ = np.linalg.eigh(Fp15); Lp = U_/np.sqrt(w_)[:, None, :]
CQ15 = (np.linalg.eigvalsh(herm(Hc(Lp) @ (4*np.einsum('nm,nmji,nmjk,nmkl->nil', ph15, np.conj(Hh15), G15, Hh15)) @ Lp))[:, -1]/phk).max()
S15 = 16*np.einsum('nmji,nmjk,nmkl->nmil', np.conj(H15), Qc15, H15)
w_, U_ = np.linalg.eigh(Qp15); Lq = U_*np.where(w_ > 1e-3*w_[:, -1:], 1/np.sqrt(np.abs(w_) + 1e-300), 0)[:, None, :]
Pp2 = (np.linalg.eigvalsh(herm(Hc(Lq) @ np.einsum('nm,nmij->nij', ph15**2, S15) @ Lq))[:, -1]/phk**2).max()
L15 = CQ15 + np.sqrt(kap15/(4*gam15))
report('T15 Lemma ML constants at depth 1', gam15 > 0.8 and kap15 < 3.05 and CQ15 < 0.2 and Pp2 <= 0.25 + 1e-6,
       'gamma %.4f, kappa %.4f, C_Q %.4f, max P phi^2/phi^2 %.5f, L (A\' -> 0) %.3f on %d momenta (%.0fs)' % (gam15, kap15, CQ15, Pp2, L15, N15, time.time()-t0))

# 16: Lemma LR (propagator recursion is linear), Lemma SC (share comparison) and the Wilson-start share bound.
t0 = time.time(); rng16 = np.random.default_rng(16); LSi16 = LS.astype(int)
def _PT(q):
    gb = np.conj(np.exp(-1j*q) - 1); n2 = np.sum(np.abs(gb)**2, -1)
    return np.eye(4) - gb[..., :, None]*np.conj(gb[..., None, :])/n2[..., None, None], n2
def _Tstep(K, Gc):
    ps = (K[:, None, :] + 2*np.pi*LS)/2; Br = beta(ps); P, _ = _PT(K)
    return herm(P[:, None] @ np.einsum('nmab,nmbc,nmdc->nmad', Br, Gc, np.conj(Br)) @ P[:, None])/16
def _GW(q, d):
    if d == 0:
        P, n2 = _PT(q); return P/n2[..., None, None]
    ps = ((q[:, None, :] + 2*np.pi*LS)/2).reshape(-1, 4)
    return _Tstep(q, _GW(ps, d-1).reshape(len(q), 16, 4, 4)).sum(1)
def _share(K, X):
    tot = X.sum(1); w_, U_ = np.linalg.eigh(tot); L_ = U_*np.where(w_ > 1e-9*w_[:, -1:], 1/np.sqrt(np.abs(w_) + 1e-300), 0)[:, None, :]
    return np.array([np.linalg.eigvalsh(herm(Hc(L_) @ X[:, LSi16[:, mu] == 1].sum(1) @ L_))[:, -1]/np.sin(K[:, mu]/4)**2 for mu in range(4)]).T
pinv = lambda A: np.linalg.pinv(A, rcond=1e-9, hermitian=True)
K16 = rng16.uniform(-np.pi, np.pi, (40, 4)); K16[:10, 0] = np.exp(rng16.uniform(np.log(1e-3), 0, 10))
ps16 = ((K16[:, None, :] + 2*np.pi*LS)/2).reshape(-1, 4)
lr = 0
for d in (1, 2):
    Gc = pinv(Qhat_au(ps16, d-1)).reshape(len(K16), 16, 4, 4); Gp = pinv(Qhat_au(K16, d))
    lr = max(lr, np.abs(_Tstep(K16, Gc).sum(1) - Gp).max()/np.abs(Gp).max())
    if d == 1: Xt1 = _Tstep(K16, Gc); Gc1 = Gc
gb16 = np.conj(np.exp(-1j*ps16) - 1).reshape(len(K16), 16, 4); P16, _ = _PT(K16)
gauge = np.abs(np.einsum('nab,nmbc,nmc->nma', P16, beta((K16[:, None, :] + 2*np.pi*LS)/2), gb16)).max()
GW0 = _GW(ps16, 0).reshape(len(K16), 16, 4, 4); XW1 = _Tstep(K16, GW0)
w_, U_ = np.linalg.eigh(GW0); R_ = U_*np.where(w_ > 1e-9*w_[..., -1:], np.sqrt(np.abs(w_)), 0)[..., None, :]
ev = np.linalg.eigvalsh(herm(Hc(R_) @ pinv(Gc1) @ R_))[..., 1:]; kap0 = ev.max()/ev.min()
tT, tW = _share(K16, Xt1), _share(K16, XW1); sc = (tT - kap0*tW).max()
tW2 = _share(K16[:20], _Tstep(K16[:20], _GW(ps16[:320], 1).reshape(20, 16, 4, 4)))
report('T16 Lemmas LR, SC and the Wilson-start share bound', lr < 1e-10 and gauge < 1e-12 and sc <= 1e-9 and tW.max() <= 1 and tW2.max() <= 1,
       'linear recursion vs Lemma AU rel err %.1e (d = 1, 2), P beta gbar %.1e, kappa_0 on these children %.3f, max(t - kappa_0 t^W) %.2e, '
       'Wilson-start share/sin^2 max %.4f (d = 1), %.4f (d = 2) (%.0fs)' % (lr, gauge, kap0, sc, tW.max(), tW2.max(), time.time()-t0))

# 17: Lemma BS (bootstrap): one LR step contracts eps/phi by lambda(C) and moves the shares by at most (1 + sup eps).
t0 = time.time(); rng17 = np.random.default_rng(17)
def _eps(K, d):   # smallest eps(k) with Gamma_d <= (1 + eps) Gamma_{d+1}, i.e. Qhat_{d+1} <= (1 + eps) Qhat_d
    Qa, Qb = Qhat_au(K, d), Qhat_au(K, d+1); w_, U_ = np.linalg.eigh(Qa)
    L_ = U_*np.where(w_ > 1e-9*w_[:, -1:], 1/np.sqrt(np.abs(w_) + 1e-300), 0)[:, None, :]
    return np.linalg.eigvalsh(herm(Hc(L_) @ Qb @ L_))[:, -1] - 1
_phi = lambda q: (np.sin(q/2)**2).sum(-1)/4
# (a) the one-step inequalities at depth 1 -> 2, pointwise in k
K17 = rng17.uniform(-np.pi, np.pi, (12, 4)); ps17 = ((K17[:, None, :] + 2*np.pi*LS)/2).reshape(-1, 4)
e0c = _eps(ps17, 0).reshape(12, 16)
G1c = pinv(Qhat_au(ps17, 1)).reshape(12, 16, 4, 4); G0c = pinv(Qhat_au(ps17, 0)).reshape(12, 16, 4, 4)
X2 = _Tstep(K17, G1c); X1 = _Tstep(K17, G0c); G1, G2 = X1.sum(1), X2.sum(1)
D = np.einsum('nm,nmab->nab', e0c, X2) - (G1 - G2)          # T(eps_0 Gamma_1) - (Gamma_1 - Gamma_2) >= 0 (Lemma LR + T positive)
w_, U_ = np.linalg.eigh(G2); L_ = U_*np.where(w_ > 1e-9*w_[:, -1:], 1/np.sqrt(np.abs(w_) + 1e-300), 0)[:, None, :]
dmin = np.linalg.eigvalsh(herm(Hc(L_) @ D @ L_)).min()
t1, t2 = _share(K17, X1), _share(K17, X2); scb = (t2 - (1 + e0c.max(1))[:, None]*t1).max()
# (b) the two finite-depth inputs: A_2 = sup eps_2/phi (attained at the corner) and tau_3 = sup t/sin^2 at depth 3
Kc = np.vstack([np.pi*np.ones(4), np.pi - 0.05*np.ones(4), rng17.uniform(-np.pi, np.pi, (4, 4))])
A2 = (_eps(Kc, 2)/_phi(Kc)).max()
K3 = rng17.uniform(-np.pi, np.pi, (3, 4)); K3[0, 0] = np.pi - 0.02; K3[1, 0] = 0.05
ps3 = ((K3[:, None, :] + 2*np.pi*LS)/2).reshape(-1, 4)
tau3 = _share(K3, _Tstep(K3, pinv(Qhat_au(ps3, 2)).reshape(3, 16, 4, 4))).max()
# (c) the bootstrap arithmetic with the measured sup values (A_2 0.0956 on 196 momenta, tau_3 0.9997 on 45, both checked, not certified)
A2s, tau3s = max(A2, 0.0956), max(tau3, 0.9997); C17 = 2.0
for _ in range(60):
    lam17 = max(0.5, (1 + C17)/4); C17 = tau3s*np.exp(A2s/(1 - lam17))
tail17 = lam17*A2s/(1 - lam17); Ap = np.exp(tail17) - 1
L17 = 0.1798 + np.sqrt(3.0018*(1 + 0.928*Ap*3.0018)/(4*0.9146))   # Lemma ML constants at depth 3 (checked Dec 17)
report('T17 Lemma BS (bootstrap from one finite depth)', dmin > -1e-10 and scb <= 1e-9 and A2 < 0.177 and tau3 <= 1 + 1e-9 and C17 < 3 and Ap*L17 < 0.28,
       'T(eps_0 Gamma_1) - (Gamma_1 - Gamma_2) min eig %.1e, max(t_2 - (1 + max eps_0) t_1) %.2e; A_2 here %.4f, tau_3 here %.4f; '
       'fixed point C %.3f, lambda %.3f, tail sum of eps from depth 3 %.3f phi, A\'L %.3f < 0.28 (%.0fs)' % (dmin, scb, A2, tau3, C17, lam17, tail17, Ap*L17, time.time()-t0))

# 18: Lemma WS (Wilson-start share bound at every depth): the comb's transverse part is diagonal, Gamma^W = 16^-d P Delta P,
# and the m = mu Dirichlet inequality via three classical sums.
t0 = time.time(); rng18 = np.random.default_rng(18)
def _amat(p):
    e = (1 + np.exp(1j*p))/2; return 2*e*np.prod(e, -1, keepdims=True)
K18 = rng18.uniform(-np.pi, np.pi, (100, 4)); pp18 = (K18[:, None, :] + 2*np.pi*LS)/2; P18, _ = _PT(K18)
ea = np.abs(P18[:, None] @ beta(pp18) - P18[:, None] @ (_amat(pp18)[..., :, None]*np.eye(4))).max()
gk18 = np.conj(np.exp(-1j*K18) - 1); gp18 = np.conj(np.exp(-1j*pp18) - 1)
eb = np.abs(_amat(pp18)*gp18 - np.prod((1 + np.exp(1j*pp18))/2, -1)[..., None]*gk18[:, None]).max()
def _Delta(k, d, hi=None):
    N = 2**d; n = np.array(list(itertools.product(range(N), repeat=4))); q = (k[:, None, :] + 2*np.pi*n)/N
    s2 = np.sin(q/2)**2; w = (np.prod(np.sin(k/2)**2, -1)[:, None]/np.prod(N**2*s2, -1)/(4*s2.sum(-1)))[..., None]*(np.sin(k/2)**2)[:, None, :]/s2
    if hi is not None: w = w*(n[:, hi] % 2 == 1)[None, :, None]
    return w.sum(1)
ed = 0
for d in (1, 2):
    Kd = K18[:20]; M = _PT(Kd)[0] @ (_Delta(Kd, d)[..., :, None]*np.eye(4)) @ _PT(Kd)[0]
    ed = max(ed, np.abs(_GW(Kd, d) - M/16**d).max()/np.abs(_GW(Kd, d)).max())
tws = []
for d, n_ in ((1, 400), (2, 200), (3, 60), (4, 8)):
    Kd = rng18.uniform(-np.pi, np.pi, (n_, 4)); Kd[:n_//4, 0] = np.pi - np.exp(rng18.uniform(-6, 0, n_//4)); Kd[n_//4:n_//2, 0] = np.exp(rng18.uniform(-6, 0, n_//2 - n_//4))
    Dl = _Delta(Kd, d); tws.append(max((_Delta(Kd, d, hi=mu)/Dl).max(1).__truediv__(np.sin(Kd[:, mu]/4)**2).max() for mu in range(4)))
cs, gmin = 0, np.inf
for _ in range(3000):
    Np = 2**rng18.integers(0, 6); t = rng18.uniform(0, np.pi); r = np.exp(rng18.uniform(-3, 4)); n = np.arange(2*Np)
    sg = np.sin((t + 2*np.pi*n)/(4*Np))**2; w = 1/(sg**2*(4*sg + r))
    s_, c_ = np.sin(t/4)**2, np.cos(t/4)**2; y = c_ - s_; al = np.arccosh(1 + r/2); X = np.cosh(Np*al); C = Np*np.sinh(Np*al)/(2*np.sinh(al))
    ev = (r*Np**4/s_**2 - (2/3)*r*(Np**4 - Np**2)/s_ - 4*Np**2/s_ + 16*C/(X - y))/r**2
    od = (r*Np**4/c_**2 - (2/3)*r*(Np**4 - Np**2)/c_ - 4*Np**2/c_ + 16*C/(X + y))/r**2
    cs = max(cs, abs(ev - w[n % 2 == 0].sum())/ev, abs(od - w[n % 2 == 1].sum())/od)
    gmin = min(gmin, (r*Np**4*(X**2 - y**2) - 4*C*(X - 1)*(1 - y**2))/(r*Np**4*X**2))
b = np.exp(np.linspace(-6, 3, 4001)); sh = ((b**3*np.cosh(b)**2 - 2*np.sinh(b)*(np.cosh(b) - 1))/(b**3*np.cosh(b)**2)).min()
report('T18 Lemma WS (Wilson-start share bound, every depth)', ea < 1e-12 and eb < 1e-12 and ed < 1e-12 and cs < 1e-9 and gmin >= 0 and sh >= 0 and max(tws) <= 1,
       'P beta = P diag(a) %.1e, diag(a) gbar(p) = prod(e) gbar(k) %.1e, Gamma^W = 16^-d P Delta P %.1e, closed-form sums %.1e, min G/scale %.1e, '
       'min sinh margin %.1e, max t^W/sin^2(k_mu/4) at d = 1..4: %s (%.0fs)' % (ea, eb, ed, cs, gmin, sh, np.round(tws, 5), time.time()-t0))

# 19: Lemma EX: Gamma_0 = Gamma^W_1 exactly, so Gamma_d = Gamma^W_{d+1} = 16^-(d+1) P Delta_{d+1} P for every d (explicit Dirichlet sums),
# the true shares are Wilson-start shares (Lemma WS applies at every depth), and the increments are explicit diagonal ratios.
t0 = time.time(); rng19 = np.random.default_rng(19)
K19 = rng19.uniform(-np.pi, np.pi, (60, 4)); K19[:10] *= 1e-2
e19a = np.abs(pinv(Qhat_au(K19, 0)) - _GW(K19, 1)).max()/np.abs(_GW(K19, 1)).max()
e19b = np.abs(pinv(Qhat_au(K19[:20], 1)) - _GW(K19[:20], 2)).max()/np.abs(_GW(K19[:20], 2)).max()
Kr = rng19.uniform(-np.pi, np.pi, (3000, 4)); Kr[:600] *= np.exp(rng19.uniform(-7, 0, (600, 1))); ph19 = (np.sin(Kr/2)**2).sum(-1)/4
Dd = {d: _Delta(Kr, d)/16**d for d in (1, 2, 3)}
r01 = ((Dd[1]/Dd[2]).max(1) - 1)/ph19; r12 = ((Dd[2]/Dd[3]).max(1) - 1)/ph19
report('T19 Lemma EX (Qhat_d is the blocked Wilson form, explicit)', e19a < 1e-10 and e19b < 1e-10 and r01.max() < 2.5 and r12.max() < 0.55 and min(r01.min(), r12.min()) > -1e-9,
       'Gamma_0 vs Gamma^W_1 rel err %.1e, Gamma_1 vs Gamma^W_2 %.1e; explicit increment bounds max_m D_d/D_{d+1} - 1 over phi: sup %.3f (d = 1), %.3f (d = 2) on %d momenta (%.0fs)'
       % (e19a, e19b, r01.max(), r12.max(), len(Kr), time.time()-t0))

# 20: Lemma GX: explicit extension and the split of G~ into a Landau part (explicit diagonal sums) and a gauge part.
t0 = time.time(); rng20 = np.random.default_rng(20)
def _GWp(q, d, pw):
    if d == 0:
        P, n2 = _PT(q); return P/n2[..., None, None]**pw
    ps = ((q[:, None, :] + 2*np.pi*LS)/2).reshape(-1, 4)
    return _Tstep(q, _GWp(ps, d-1, pw).reshape(len(q), 16, 4, 4)).sum(1)
def _pinvh(X): return np.linalg.pinv(herm(X), hermitian=True, rcond=1e-10)
def _Hx(K, d):   # one-step extension at depth d (d = 0: from the fine Wilson field), children carry Gamma^W_d
    N = len(K); p = (K[:, None, :] + 2*np.pi*LS)/2; B = beta(p); Pk, _ = _PT(K); _, n2 = _PT(p)
    Gc = _GWp(p.reshape(-1, 4), d, 1).reshape(N, 16, 4, 4); gb = np.conj(np.exp(-1j*p) - 1)
    Mp = Pk @ _pinvh(Pk @ np.einsum('nlab,nlbc,nldc->nad', B, Gc, np.conj(B)) @ Pk) @ Pk
    XL = np.einsum('nlab,nlcb,ncd->nlad', Gc, np.conj(B), Mp)
    v = np.einsum('nlab,nlb->na', B, gb/n2[..., None]); R = np.eye(4)[None] - np.einsum('nlab,nlbc->nac', B, XL)
    kap = np.einsum('na,nab->nb', np.conj(v), R)/np.sum(np.abs(v)**2, -1)[:, None]
    return XL + (gb/n2[..., None])[..., None]*kap[:, None, None, :], np.abs(R - v[:, :, None]*kap[:, None, :]).max()
def _Gt(K, d):
    H, r = _Hx(K, d); res20.append(r)
    if d == 0: return herm(4*np.einsum('nmji,nmjk->nik', np.conj(H), H))
    N = len(K); Gc = _Gt(((K[:, None, :] + 2*np.pi*LS)/2).reshape(-1, 4), d-1).reshape(N, 16, 4, 4)
    return herm(4*np.einsum('nmji,nmjk,nmkl->nil', np.conj(H), Gc, H))
def _GtL(K, d):
    W = _pinvh(_GWp(K, d+1, 1)); return herm(W @ _GWp(K, d+1, 2) @ W)/4**(d+1)
res20 = []; K20 = np.vstack([rng20.uniform(-np.pi, np.pi, (12, 4)), [[3., 3, 3, 3], [0.03, 0.01, 0, 0], [np.pi, 0, 0, 0]]])
eH = 0
for d in (1, 2):
    Kd = K20[:6]; ps = ((Kd[:, None, :] + 2*np.pi*LS)/2).reshape(-1, 4)
    Ha, _ = ext_au(Kd, Qhat_au(ps, d-1).reshape(len(Kd), 16, 4, 4)); eH = max(eH, np.abs(_Hx(Kd, d)[0] - Ha).max()/np.abs(Ha).max())
eG0 = np.abs(_Gt(K20, 0) - herm(baseG(K20))).max()
gneg = 0; gL = []; gg = []; gtot = []
for d in (0, 1, 2):
    G = _Gt(K20, d); GL = _GtL(K20, d); Gg = herm(G - GL)
    gneg = min(gneg, np.linalg.eigvalsh(Gg)[:, 0].min()); gL.append(np.linalg.eigvalsh(GL)[:, -1].max())
    gg.append(np.linalg.eigvalsh(Gg)[:, -1].max()); gtot.append(np.linalg.eigvalsh(G)[:, -1].max())
def _Dv(k, n, pw):
    N = 2**n; g = np.array(list(itertools.product(range(N), repeat=4))); q = (k + 2*np.pi*g)/N; s2 = np.sin(q/2)**2
    w = (np.prod(np.sin(k/2)**2)/np.prod(N**2*s2, -1))[:, None]*np.sin(k/2)**2/s2; return (w/(4*s2.sum(-1))[:, None]**pw).sum(0)
_r = np.arange(-8, 8); _Z = np.stack(np.meshgrid(_r, _r, _r, _r, indexing='ij'), -1).reshape(-1, 4)
def _Di(k, pw):
    q = k + 2*np.pi*_Z; w = np.prod(np.sin(k/2)**2/(q/2)**2, -1)[:, None]*np.sin(k/2)**2/(q/2)**2; return (w/((q**2).sum(-1))[:, None]**pw).sum(0)
def _gl(k, D, D2, sc):
    gb = np.conj(np.exp(-1j*k) - 1); P = np.eye(4) - np.outer(gb, gb.conj())/np.vdot(gb, gb).real
    A = np.linalg.pinv(P @ np.diag(D) @ P, hermitian=True, rcond=1e-10); X = sc*A @ P @ np.diag(D2) @ P @ A
    return np.linalg.eigvalsh((X + X.conj().T)/2)[-1]
mono = True; gap = -1; eD = 0
for k in np.vstack([rng20.uniform(0, np.pi, (15, 4)), [[np.pi - 1e-9]*4, [3.1, 3.1, 0.5, 0.2]]]):
    vals = [_gl(k, _Dv(k, n, 1), _Dv(k, n, 2), 4**n) for n in (1, 2, 3)]
    mono = mono and bool(np.all(np.diff(vals) >= -1e-12)); gap = max(gap, max(vals) - _gl(k, _Di(k, 1), _Di(k, 2), 1.0))
eD = abs(_gl(K20[0], _Dv(K20[0], 2, 1), _Dv(K20[0], 2, 2), 16) - np.linalg.eigvalsh(_GtL(K20[:1], 1))[0, -1])
corner = _gl(np.array([np.pi - 1e-9]*4), _Di(np.array([np.pi - 1e-9]*4), 1), _Di(np.array([np.pi - 1e-9]*4), 2), 1.0)
report('T20 Lemma GX (explicit extension; G~ = explicit Landau part + gauge part)',
       eH < 1e-10 and eG0 < 1e-10 and max(res20) < 1e-10 and gneg > -1e-10 and eD < 1e-10 and mono and gap <= 0 and max(gg) < 1.3,
       'H explicit vs Lemma AU %.1e, G~_0 vs baseG %.1e, gauge-mode fit %.1e, min eig G~^g %.1e, sup lam_max G~ %s = Landau %s + gauge <= %s; '
       'Landau part monotone in depth %s, max(finite - continuum) %.4f, continuum corner %.3f (%.0fs)'
       % (eH, eG0, max(res20), gneg, np.round(gtot, 3), np.round(gL, 3), np.round(gg, 3), mono, gap, corner, time.time()-t0))

# 21: Theorem GU: depth-uniform bound on G~. (a) Lemma LI: one step maps the Landau part onto the Landau part exactly;
# (b) G~_0 = G~^L_0 + 4 c kappa^* kappa with kappa(ghat) = 1/(c|g|); (c) Lemma CG: c(k)|g(k)|^2/4 >= 1, so the pure gauge weight Psi_d <= 1;
# (d) Landau share bound t^L_mu <= sin^2(k_mu/4) (explicit diagonal sums with s-hat^2, d = 1..4; checked); (e) sigma = sup 4 c mu / phi.
t0 = time.time(); rng21 = np.random.default_rng(21)
def _T1(K, d, Fc):
    N = len(K); H, _ = _Hx(K, d); C = Fc(((K[:, None, :] + 2*np.pi*LS)/2).reshape(-1, 4)).reshape(N, 16, 4, 4)
    return herm(4*np.einsum('nmji,nmjk,nmkl->nil', np.conj(H), C, H))
K21 = np.vstack([rng21.uniform(-np.pi, np.pi, (6, 4)), [[3., 3, 3, 3], [0.03, 0.01, 0, 0]]])
eLI = max(np.abs(_T1(K21, d, lambda p: _GtL(p, d-1)) - _GtL(K21, d)).max()/np.abs(_GtL(K21, d)).max() for d in (1, 2))
def _kap(K, d):   # kappa from H: ghat_m^* H_m = kappa/|g_m| for every child m (use m = 0)
    H, _ = _Hx(K, d); p0 = K/2; gb = np.conj(np.exp(-1j*p0) - 1); n0 = np.sum(np.abs(gb)**2, -1)
    return np.sqrt(n0)[:, None]*np.einsum('na,nab->nb', np.conj(gb/np.sqrt(n0)[:, None]), H[:, 0])
n2f21 = lambda q: 4*np.sum(np.sin(q/2)**2, -1)
def _c21(K): return (1/n2f21((K[..., None, :] + 2*np.pi*LS)/2)).sum(-1)
Kb = np.vstack([rng21.uniform(-np.pi, np.pi, (40, 4)), rng21.normal(size=(10, 4))*0.05])
kb = _kap(Kb, 0); c_b = _c21(Kb); gk = np.conj(np.exp(-1j*Kb) - 1); nk = np.sum(np.abs(gk)**2, -1)
eK = np.abs(np.abs(np.einsum('na,na->n', kb, gk/np.sqrt(nk)[:, None]))*c_b*np.sqrt(nk) - 1).max()
eB = np.abs(_Gt(Kb, 0) - _GtL(Kb, 0) - 4*c_b[:, None, None]*np.conj(kb)[:, :, None]*kb[:, None, :]).max()
eK1 = np.abs(np.abs(np.einsum('na,na->n', _kap(Kb[:10], 1), (gk/np.sqrt(nk)[:, None])[:10]))*c_b[:10]*np.sqrt(nk[:10]) - 1).max()
Kc = np.vstack([rng21.uniform(-np.pi, np.pi, (200000, 4)), rng21.normal(size=(20000, 4))*np.exp(rng21.uniform(-8, 0, (20000, 1)))])
cgmin = (_c21(Kc)*n2f21(Kc)/4).min()
def _Psi(K, j):
    p = (K[..., None, :] + 2*np.pi*LS)/2; n2p = n2f21(p); c = (1/n2p).sum(-1); nk_ = n2f21(K)
    return 4/(c*nk_) if j == 0 else 4*(_Psi(p, j-1)/n2p).sum(-1)/(c**2*nk_)
psimax = max(_Psi(rng21.uniform(-np.pi, np.pi, (n_, 4))*s_, j).max() for j, n_ in ((0, 4000), (1, 1000), (2, 200), (3, 20)) for s_ in (1.0, 0.02))
def _Delta2(k, d, hi=None):
    N = 2**d; n = np.array(list(itertools.product(range(N), repeat=4))); q = (k[:, None, :] + 2*np.pi*n)/N
    s2 = np.sin(q/2)**2; w = (np.prod(np.sin(k/2)**2, -1)[:, None]/np.prod(N**2*s2, -1)/(4*s2.sum(-1))**2)[..., None]*(np.sin(k/2)**2)[:, None, :]/s2
    if hi is not None: w = w*(n[:, hi] % 2 == 1)[None, :, None]
    return w.sum(1)
tLs = []
for d, n_ in ((1, 400), (2, 200), (3, 60), (4, 8)):
    Kd = rng21.uniform(-np.pi, np.pi, (n_, 4)); Kd[:n_//4, 0] = np.pi - np.exp(rng21.uniform(-6, 0, n_//4)); Kd[n_//4:n_//2, 0] = np.exp(rng21.uniform(-6, 0, n_//2 - n_//4))
    Dl = _Delta2(Kd, d); tLs.append(max((_Delta2(Kd, d, hi=mu)/Dl).max(1).__truediv__(np.sin(Kd[:, mu]/4)**2).max() for mu in range(4)))
def _sig(K, d):
    kp = _kap(K, d); Pk, _ = _PT(K); kP = np.einsum('na,nab->nb', kp, Pk)
    mu = np.einsum('na,nab,nb->n', kP, _pinvh(_GtL(K, d)), np.conj(kP)).real; return 4*_c21(K)*mu/((np.sin(K/2)**2).sum(-1)/4)
Ks = np.vstack([rng21.uniform(-np.pi, np.pi, (1500, 4)), rng21.normal(size=(300, 4))*0.5, rng21.normal(size=(100, 4))*0.05])
sig = max(_sig(Ks, 0).max(), _sig(Ks[::6], 1).max())
# Landau share bound: closed forms of G_A (entries m != mu, proved monotone) and G_B (entry m = mu, monotone checked in 50 digits)
import mpmath as _mp
def _GAB(M, t, al, lib=np):
    s = lib.sin(t/4)**2; c = lib.cos(t/4)**2; y = c - s; r = 2*lib.cosh(al) - 2; X = lib.cosh(M*al); C = M*lib.sinh(M*al)/(2*lib.sinh(al))
    GA = 4*C*y*(X - 1)/(r*c*(X**2 - y**2)); return GA, (y*M**4/(c**2*s) - 4*GA)/r, r
ecf = 0
for _ in range(200):
    M = int(2**rng21.integers(0, 5)); t_ = rng21.uniform(0.01, np.pi - 0.01); al = np.exp(rng21.uniform(-3, 2)); n = np.arange(2*M)
    GA, GB, r = _GAB(M, t_, al); sg = np.sin((t_ + 2*np.pi*n)/(4*M))**2; tau = np.tan(t_/4)**2
    w1 = 1/(sg*(4*sg + r)); w2 = 1/(sg**2*(4*sg + r))
    ecf = max(ecf, abs(tau*w1[n % 2 == 0].sum() - w1[n % 2 == 1].sum() - GA)/w1.sum(), abs(tau*w2[n % 2 == 0].sum() - w2[n % 2 == 1].sum() - GB)/w2.sum())
_mp.mp.dps = 50; incA = incB = -1.0
for M in (1, 2, 8, 64, 1024):
    for t_ in (1e-3, 0.1, 1.0, 2.0, 3.0, np.pi - 1e-3):
        v = [_GAB(M, _mp.mpf(t_), _mp.mpf(10)**(_mp.mpf(k)/20), _mp) for k in range(-120, 81, 2)]
        incA = max(incA, max(float((v[i+1][0] - v[i][0])/abs(v[i][0])) for i in range(len(v) - 1)))
        incB = max(incB, max(float((v[i+1][1] - v[i][1])/abs(v[i][1])) for i in range(len(v) - 1)))
Lam = 4.47; M21 = np.sqrt(sig*Lam)/(1 - 2**-0.5); B21 = np.linalg.eigvalsh(np.array([[Lam + M21**2, M21], [M21, 1.0]]))[-1]
report('T21 Theorem GU (depth-uniform bound on G~)',
       eLI < 1e-10 and eK < 1e-10 and eK1 < 1e-10 and eB < 1e-10 and cgmin >= 1 - 1e-12 and psimax <= 1 + 1e-12 and max(tLs) <= 1 + 1e-9 and sig < 4.05 and ecf < 1e-10 and incA < 0 and incB < 0,
       'Lemma LI rel err %.1e; kappa(ghat) c|g| = 1 to %.1e (d = 0), %.1e (d = 1); G~_0 - G~^L_0 - 4c kappa*kappa %.1e; min c|g|^2/4 %.6f on %d momenta; '
       'max Psi_j (j <= 3) %.6f; max t^L/sin^2(k_mu/4) at d = 1..4: %s; closed forms G_A, G_B %.1e, max relative step along alpha (50 digits) G_A %.1e, G_B %.1e; sigma = sup 4c mu/phi %.3f; bound sup_d lam_max G~_d <= %.0f (%.0fs)'
       % (eLI, eK, eK1, eB, cgmin, len(Kc), psimax, np.round(tLs, 5), ecf, incA, incB, sig, B21, time.time()-t0))

# ---------------- T22: Lemma HK (heat-kernel share bound) ----------------
import mpmath as mp
_t0=time.time()
# T22: Lemma HK. (i) nu = decimated Skellam * hat is PF: Toeplitz minors up to order 4 nonnegative.
mp.mp.dps=50
def _nu(M,s,Q):
    out={}
    for q in range(-Q,Q+1):
        tot=mp.mpf(0)
        for k in range(q*M-M+1,q*M+M):
            tot+=mp.besseli(k,2*s)*(1-mp.mpf(abs(q*M-k))/M)
        out[q]=tot*mp.e**(-2*s)
    return out
_minmin=mp.inf; _rng=np.random.default_rng(22)
for M,s in [(2,0.3),(3,1.0),(4,2.5),(5,6.0)]:
    Q=8; v=_nu(M,s,Q)
    for o in (2,3,4):
        for _ in range(150):
            rows=sorted(_rng.choice(np.arange(-4,5),o,replace=False)); cols=sorted(_rng.choice(np.arange(-4,5),o,replace=False))
            A=mp.matrix(o,o)
            for a,i in enumerate(rows):
                for b,j in enumerate(cols):
                    A[a,b]=v.get(int(i-j),mp.mpf(0))
            d=mp.det(A); scale=mp.mpf(1)
            for a,i in enumerate(rows): scale*=max(abs(A[a,b]) for b in range(o)) or 1
            _minmin=min(_minmin,d/scale)
# (ii) consequence: U(x)=sin^2x sum_j exp(-4s sin^2 phi_j)/sin^2 phi_j decreasing on (0,pi/2]
_inc=-1.0
for M in [1,2,3,4,8,16,64]:
    x=np.linspace(1e-6,np.pi/2,4001); j=np.arange(M)[:,None]; ph=(x[None,:]+np.pi*j)/M
    for s in [0,0.1,1,10,100]:
        U=np.sin(x)**2*(np.exp(-4*s*np.sin(ph)**2)/np.sin(ph)**2).sum(0)
        _inc=max(_inc,np.nanmax(np.diff(U)/np.abs(U[:-1])))
# (iii) heat share h(t) >= 0 and the four share differences (SS, WS, Landau m != mu, m = mu) on random parameters
_hmin=np.inf; _smin=np.inf
for _ in range(400):
    M=int(2**_rng.integers(0,6)); t0=_rng.uniform(1e-3,np.pi); N=2*M; n=np.arange(N)
    sg=np.sin((t0+2*np.pi*n)/(2*N))**2; tau=np.tan(t0/4)**2; ev=n%2==0
    for tt in np.exp(_rng.uniform(-4,6,5)):
        f=np.exp(-4*sg*tt)/sg; h=tau*f[ev].sum()-f[~ev].sum(); _hmin=min(_hmin,h/f.sum())
    r=np.exp(_rng.uniform(-6,4))
    for w in (1/(sg*(4*sg+r)),1/(sg**2*(4*sg+r)),1/(sg*(4*sg+r)**2),1/(sg**2*(4*sg+r)**2)):
        _smin=min(_smin,(tau*w[ev].sum()-w[~ev].sum())/w.sum())
report('T22 Lemma HK (heat-kernel share bound)',
       (_minmin > -1e-30) and (_inc < 1e-12) and (_hmin > -1e-12) and (_smin > -1e-12),
       'Toeplitz minors of nu (decimated Skellam*hat), orders 2 to 4, min normalized %.2e; U(x) max relative increase on (0, pi/2] %.1e; '
       'h(t) min %.1e; SS, WS, Landau m != mu and m = mu share differences min %.1e (%.0f s)' % (float(_minmin), _inc, _hmin, _smin, time.time()-_t0))

# ---------------- T23: Lemma XB (explicit depth-uniform bounds; Theorem GU with no checked input) ----------------
t0 = time.time(); rng23 = np.random.default_rng(23)
K23 = np.vstack([rng23.uniform(-np.pi, np.pi, (240, 4)), rng23.normal(size=(40, 4))*0.05, [[np.pi - 1e-7]*4, [np.pi - 1e-7, 0.01, 0.003, 0.02]]])
def _sums23(k, N):
    n = np.array(list(itertools.product(range(N), repeat=4))); q = (k[:, None, :] + 2*np.pi*n)/N; s2 = np.sin(q/2)**2
    w = (np.prod(np.sin(k/2)**2, -1)[:, None]/np.prod(N**2*s2, -1))[..., None]*(np.sin(k/2)**2)[:, None, :]/s2; X = (4*s2.sum(-1))[..., None]
    return (w/X).sum(1), (w/X**2).sum(1), w.sum(1)
eS4 = 0; gLlo = 9.0; gLhi = 0.0
for d in (0, 1, 2, 3):
    N = 2**(d+1); Kd = K23 if d < 3 else K23[::6]; D, D2, Wd = _sums23(Kd, N); Pk, _ = _PT(Kd)
    eS4 = max(eS4, np.abs(Wd - (N**2 - (2/3)*(N**2 - 1)*np.sin(Kd/2)**2)).max()/N**2)
    for i in range(len(Kd)):
        A = _pinvh(Pk[i] @ np.diag(D[i]) @ Pk[i]); ev = np.linalg.eigvalsh(herm(N**2*A @ Pk[i] @ np.diag(D2[i]) @ Pk[i] @ A))
        gLlo = min(gLlo, ev[1]); gLhi = max(gLhi, ev[-1])
e23f = 0; up23 = lo23 = 9.0
pp23 = K23/2; ee = (1 + np.exp(1j*pp23))/2; aa = 2*ee*np.prod(ee, -1, keepdims=True); ff = np.stack([0.5*np.prod(ee[:, :i], -1) for i in range(4)], -1)
e23f = np.abs(beta(pp23) - (aa[:, :, None]*np.eye(4) - (np.exp(1j*K23) - 1)[:, :, None]*ff[:, None, :])).max()
for d in (0, 1, 2):
    G = _GWp(K23, d, 1); S = 16*_GWp(K23, d+1, 1); P, n2 = _PT(K23)
    up23 = min(up23, min(np.linalg.eigvalsh(n2[i]*(P[i]/n2[i] - G[i]))[0] for i in range(len(K23))))
    lo23 = min(lo23, min(np.linalg.eigvalsh(n2[i]*(S[i] - 16*(2/np.pi)**12*P[i]/n2[i]))[0] for i in range(len(K23))))
pr = np.vstack([rng23.uniform(-np.pi, np.pi, (100000, 4)), rng23.normal(size=(10000, 4))*np.exp(rng23.uniform(-8, 0, (10000, 1)))])
g2 = np.exp(2j*pr) - 1; vv = np.einsum('nab,na->nb', np.conj(beta(pr)), g2); Pr, n2r = _PT(pr)
rho23 = (np.abs(np.einsum('nab,nb->na', Pr, vv))**2).sum(-1)/(n2r*(np.abs(g2)**2).sum(-1))
# the Cauchy-Schwarz bound on kappa_P and the final sigma at depths 0, 1
sCS = 0; sTrue = 0; cs_ok = True
for d in (0, 1):
    Kd = K23[:120] if d == 1 else K23; N_ = len(Kd); p = (Kd[:, None, :] + 2*np.pi*LS)/2; gk = np.exp(1j*Kd) - 1; nk = np.sum(np.abs(gk)**2, -1)
    tau = np.einsum('na,nmab->nmb', np.conj(gk), beta(p)); Gd = _GWp(p.reshape(-1, 4), d, 1).reshape(N_, 16, 4, 4)
    F1 = np.einsum('nma,nmab,nmb->n', tau, Gd, np.conj(tau)).real; S = 16*_GWp(Kd, d+1, 1)
    lam = np.array([np.linalg.eigvalsh(_pinvh(S[i]))[-1] for i in range(N_)]); c = _c21(Kd); ph = (np.sin(Kd/2)**2).sum(-1)/4
    kp = _kap(Kd, d); Pk, _ = _PT(Kd); kP = np.einsum('na,nab->nb', kp, Pk); k2 = (np.abs(kP)**2).sum(-1)
    cs_ok = cs_ok and bool(np.all(k2 <= F1*lam/(c*nk)**2*(1 + 1e-9)))
    sCS = max(sCS, (4*c*F1*lam/(c*nk)**2/ph).max()); sTrue = max(sTrue, (4*c*k2/ph).max())
LamP = (np.pi/2)**10; sigP = 144*(np.pi/2)**12; M23 = np.sqrt(sigP*LamP)/(1 - 2**-0.5)
B23 = np.linalg.eigvalsh(np.array([[LamP + M23**2, M23], [M23, 1.0]]))[-1]
report('T23 Lemma XB (explicit depth-uniform bounds: Theorem GU with no checked input)',
       eS4 < 1e-12 and gLlo >= 1 - 1e-9 and gLhi <= LamP and e23f < 1e-12 and up23 > -1e-9 and lo23 > -1e-9 and rho23.max() <= 9 and cs_ok and sCS <= sigP,
       'S4 closed form %.1e; G~^L_d eigenvalues on range P in [%.4f, %.3f] (d <= 3; proved [1, (pi/2)^10 = %.1f]); comb closed form %.1e; '
       '|g|^2 Gamma^W_d <= P (min eig margin %.1e) and |g|^2 16 Gamma^W_{d+1} >= 16 (2/pi)^12 P (%.1e); rho max %.4f (proved <= 9); '
       'kappa_P Cauchy-Schwarz bound holds %s; sigma: true %.3f, Cauchy-Schwarz %.2f, proved <= %.0f; sup_d G~_d <= %.3g (%.0f s)'
       % (eS4, gLlo, gLhi, LamP, e23f, up23, lo23, rho23.max(), cs_ok, sTrue, sCS, sigP, B23, time.time() - t0))

# 24: Lemma DR: the Dirichlet sums obey an exact one-step recursion, so the explicit increment e_d = 16 Delta_d - Delta_{d+1}
# satisfies e_d(k) = sum_a c_a(k) e_{d-1}(p_a) with sum_a c_a <= 4; with e_0 <= 6 (elementary) and phi Delta_{d+1} >= 16^{d+1} (2/pi)^10/(4 pi^2)
# (one Fejer term), A_d <= 338.5 * 4^-d. This certifies A_0 (no numerical input) and gives geometric convergence at rate 1/4.
t0 = time.time(); rng24 = np.random.default_rng(24)
AA24 = np.array(list(itertools.product(range(2), repeat=4)))
def _c24(k):
    p = (k[:, None, :] + 2*np.pi*AA24)/2; return p, 4*np.cos(p/2)**2*np.prod(np.cos(p/2)**2, -1, keepdims=True)
K24 = rng24.uniform(-np.pi, np.pi, (400, 4)); K24[:100] *= np.exp(rng24.uniform(-7, 0, (100, 1))); K24[100:140, 0] = np.pi - np.exp(rng24.uniform(-7, 0, 40))
K24[140] = np.pi; K24[141] = np.pi - 1e-6
ph24 = (np.sin(K24/2)**2).sum(-1)/4
D24 = {d: _Delta(K24, d) for d in range(4)}
rec24 = max(np.abs(np.abs((_c24(K24)[1]*_Delta(_c24(K24)[0].reshape(-1, 4), d).reshape(len(K24), 16, 4)).sum(1))/D24[d+1] - 1).max() for d in (0, 1, 2))
e24rec = 0
for d in (1, 2):
    p, c = _c24(K24); pr_ = p.reshape(-1, 4)
    rhs = (c*(16*_Delta(pr_, d-1) - _Delta(pr_, d)).reshape(len(K24), 16, 4)).sum(1)
    e24rec = max(e24rec, (np.abs(rhs - (16*D24[d] - D24[d+1]))/(16*D24[d])).max())
csum = np.abs(_c24(K24)[1].sum(1) - 4*(np.cos(K24/4)**4 + np.sin(K24/4)**4)).max()
# e_0 <= 6 on a large sample, including the algebraic one-term bound
Pz = np.vstack([rng24.uniform(-np.pi, np.pi, (100000, 4)), rng24.normal(size=(20000, 4))*np.exp(rng24.uniform(-8, 0, (20000, 1)))])
e0 = 16*_Delta(Pz, 0) - _Delta(Pz, 1); u = np.sin(Pz/4)**2
one = 1/(u*(1 - u)).sum(-1, keepdims=True) - (1 - u)*np.prod(1 - u, -1, keepdims=True)/u.sum(-1, keepdims=True)
e0ok = bool(np.all(e0 - one <= 1e-12*16*_Delta(Pz, 0))) and one.max() <= 6
lb24 = min((ph24[:, None]*D24[d+1]).min()/16**(d+1) for d in range(3)); LB = (2/np.pi)**10/(4*np.pi**2)
Ad = [((16*D24[d+1]/D24[d+2]).max(1) - 1).__truediv__(ph24).max() for d in (0, 1)]
Aprov = 6*4/(16*LB*16)   # = sup e_1 / (16^2 LB) = 338.5
report('T24 Lemma DR (Dirichlet-sum recursion: A_0 proved, A_d <= 338.5 * 4^-d)',
       rec24 < 1e-12 and e24rec < 1e-12 and csum < 1e-12 and e0ok and lb24 >= LB and Ad[0] <= Aprov and Ad[1] <= Aprov/4 and min(e0.min(), (16*D24[1] - D24[2]).min()) > 0,
       'recursion rel err %.1e, increment recursion %.1e, sum c_a closed form %.1e; e_0 in [%.3f, %.3f] (one-term bound max %.3f, proved <= 6); '
       'min phi Delta_{d+1}/16^{d+1} %.4f (proved >= %.2e); explicit ratio sup %.3f (d = 0), %.3f (d = 1), proved <= %.1f, %.1f (%.0f s)'
       % (rec24, e24rec, csum, e0.min(), e0.max(), one.max(), lb24, LB, Ad[0], Ad[1], Aprov, Aprov/4, time.time() - t0))


# ---------------- T25: Lemma YP (explicit a_d; transverse output bounded at every depth) ----------------
# A_d / s -> Y_d = L o Ext_d as s -> 0 (normalized as a_d), L(q) = (i/2) C_top(q) d_0 beta(q).  Landau part:
# P Y^L P = P F P (P Delta P)^+ exactly, F = sum_q (i/2) D_top d_0 beta(q) A(q)^* / |g(q)|^2.  Pure gauge leaves:
# L(q) gbar(q) = -e^{i q_0} eps(q) C_top(q) e_0 - (1/4) e^{i q_0} gbar(k), |eps| <= 1.5 |g(q)|, sum_q |D_top,0|^2 <= 16 4^d.
t0 = time.time()
_s25 = open(os.path.join(HERE, 'check_fiber_qn_uniform_decay_20261216.py')).read(); a14 = 16.0
exec(_s25[_s25.index('def base16'):_s25.index('lmax16 = ')])
def _Hx25(K, d):   # as _Hx, but also returns the Landau piece XL (Lemma GX)
    N = len(K); p = (K[:, None, :] + 2*np.pi*LS)/2; B = beta(p); Pk, _ = _PT(K); _, n2 = _PT(p)
    Gc = _GWp(p.reshape(-1, 4), d, 1).reshape(N, 16, 4, 4); gb = np.conj(np.exp(-1j*p) - 1)
    Mp = Pk @ _pinvh(Pk @ np.einsum('nlab,nlbc,nldc->nad', B, Gc, np.conj(B)) @ Pk) @ Pk
    XL = np.einsum('nlab,nlcb,ncd->nlad', Gc, np.conj(B), Mp)
    v = np.einsum('nlab,nlb->na', B, gb/n2[..., None]); R = np.eye(4)[None] - np.einsum('nlab,nlbc->nac', B, XL)
    kap = np.einsum('na,nab->nb', np.conj(v), R)/np.sum(np.abs(v)**2, -1)[:, None]
    return XL + (gb/n2[..., None])[..., None]*kap[:, None, None, :], XL
def _db25(q):   # d/dq_0 beta(q)
    ph = 1j*TD[:, 0]*np.exp(1j*q@TD.T)*TC; B = np.zeros(q.shape[:-1] + (4, 4), complex)
    for t in range(len(TERMS)): B[..., TM[t], TI[t]] += ph[..., t]
    return B
def _Y25(K, d, part='full'):   # s -> 0 limit of the normalized A_d, built down the explicit tree (Lemma GX)
    N = len(K); H, HL = _Hx25(K, d); H = H if part == 'full' else HL; p = (K[:, None, :] + 2*np.pi*LS)/2
    if d == 0: return 0.5j*np.einsum('nlab,nlbc->nac', _db25(p), H)
    Yc = _Y25(p.reshape(-1, 4), d-1, part).reshape(N, 16, 4, 4); return np.einsum('nlab,nlbc,nlcd->nad', beta(p), Yc, H)
def _av25(p):
    e = (1 + np.exp(1j*p))/2; return 2*e*np.prod(e, -1, keepdims=True)
def _lv25(k, d):
    N = 2**(d+1); return (k + 2*np.pi*np.array(list(itertools.product(range(N), repeat=4))))/N
def _ex25(k, d):   # explicit Landau formula and the bound chain of Lemma YP
    q = _lv25(k, d); A = np.ones(q.shape, complex)
    for j in range(d+1): A *= _av25(2**j*q)
    Dt = A/_av25(q); g2 = _PT(q)[1]; Pk = _PT(k[None])[0][0]
    F = 0.5j*np.einsum('na,nab,nb->ab', Dt, _db25(q), np.conj(A)/g2[:, None]); Dl = (np.abs(A)**2/g2[:, None]).sum(0)
    dl = np.exp(1j*q[:, 0])/(1 + np.exp(1j*q[:, 0])); dl = np.abs(dl)[:, None]*(1 + (np.arange(4) == 0))
    E = (np.abs(A)**2*dl**2/(4*g2[:, None])).sum(0); Er = (np.abs(Dt[:, 0])**2/g2).sum()
    ev = np.linalg.eigvalsh(Pk@np.diag(Dl)@Pk)[1:]; th = np.sqrt(E/Dl).max()
    return Pk@F@Pk@_pinvh(Pk@np.diag(Dl)@Pk), th, ev[-1]/ev[0], np.sqrt(Er/ev[0]), (np.abs(Dt[:, 0])**2).sum()/4**d
K25 = np.array([[3., 3, 3, 3], [0.01, 0, 0, 0], [1.5, -0.7, 2.2, 0.4]])
lim25 = 0
for d in (0, 1, 2):   # (a) Y_d is the s -> 0 limit of the normalized A_d (entry moduli; the phase convention differs)
    for s in (-1e-3,):
        An = split16(Gam16(K25, d, s))[1]*2**d/(abs(s)*np.sqrt(a14/16**(d+1))); lim25 = max(lim25, np.abs(np.abs(An) - np.abs(_Y25(K25, d))).max())
rng25 = np.random.default_rng(25); KR = np.vstack([rng25.uniform(-np.pi, np.pi, (30, 4)), np.pi*rng25.integers(0, 2, (10, 4)) + rng25.normal(0, 1e-2, (10, 4)),
                                                  rng25.normal(0, 1e-3, (4, 4)), [[np.pi]*4, [3, 3, 3, 3]]])
fe25 = 0; chain = []; dsum = 0; trueP = 0
for d in (0, 1, 2):   # (b) exact Landau formula, (c) the bound chain
    for i, k in enumerate(KR if d < 2 else KR[::3]):
        Ye, th, cd, r1, ds = _ex25(k, d); dsum = max(dsum, ds); trueP = max(trueP, np.linalg.norm(Ye, 2))
        if i < 6:
            Pk = _PT(k[None])[0][0]; fe25 = max(fe25, np.abs(Ye - Pk@_Y25(k[None], d, 'L')[0]@Pk).max())
        chain.append((d, th, cd, r1, th*np.sqrt(cd) + r1))
chain = np.array(chain); cmax = [chain[chain[:, 0] == d, 4].max() for d in (0, 1, 2)]
qg = rng25.uniform(-np.pi, np.pi, (2000, 4)); gq = np.exp(1j*qg) - 1; e = (1 + np.exp(1j*qg))/2   # (d) pure gauge identity
lhs = np.einsum('nab,nb->na', _db25(qg), gq); g2q = np.exp(2j*qg) - 1
ep = np.exp(1j*qg[:, 0]) - e[:, 0]*np.prod(e, -1)
rhs = 2j*(np.exp(1j*qg[:, 0])*ep)[:, None]*(np.arange(4) == 0) + 0.5j*np.exp(1j*qg[:, 0])[:, None]*g2q
idg = np.abs(lhs - rhs).max(); epsr = (np.abs(ep)/np.linalg.norm(gq, axis=1)).max()
gl = 0; gr = 0
for k in K25[[0, 2]]:   # (e) |P(k) L Phi| <= 3 ||Phi|| on the actual gauge leaves of Ext_1 (two levels composed by hand)
    k1 = k[None]; Pk = _PT(k1)[0][0]; H, HL = _Hx25(k1, 1); p = (k1[:, None, :] + 2*np.pi*LS)/2
    H0, HL0 = _Hx25(p.reshape(-1, 4), 0); q = ((p.reshape(-1, 4)[:, None, :] + 2*np.pi*LS)/2)
    for v in np.eye(4):
        full = np.einsum('mlab,mb->mla', H0, H[0]@v); land = np.einsum('mlab,mb->mla', HL0, HL[0]@v); Phi = (full - land).reshape(-1, 4)
        qq = q.reshape(-1, 4); gqq = np.conj(np.exp(-1j*qq) - 1)
        par = np.abs(Phi - gqq*(np.einsum('na,na->n', np.conj(gqq), Phi)/np.einsum('na,na->n', np.conj(gqq), gqq))[:, None]).max()
        Lq = 0.5j*np.einsum('nab,nbc->nac', beta(2*qq), _db25(qq)); out = Pk@np.einsum('nab,nb->a', Lq, Phi)
        nPhi = np.sqrt(4**2*(np.abs(Phi)**2).sum()); gl = max(gl, np.linalg.norm(out)/max(nPhi, 1e-300)); gr = max(gr, par/np.abs(Phi).max())
Bprov = (np.pi/2)**10/np.sqrt(2) + 4*np.sqrt(2)*(np.pi/2)**5
ok25 = lim25 < 2e-3 and fe25 < 1e-10 and idg < 1e-12 and epsr <= 1.5 and dsum <= 16 + 1e-9 and gl <= 3 and gr < 1e-8 and max(cmax) <= Bprov and trueP < max(cmax)
report('T25 Lemma YP (a_d explicit; transverse output bounded at every depth)', ok25,
       'Y_d vs normalized A_d at s = -1e-3: %.1e (O(s)); Landau formula %.1e; pure gauge identity %.1e, max |eps|/|g| %.3f (<= 1.5), '
       'sum |D_top,0|^2/4^d max %.3f (<= 16); gauge leaves parallel to gbar %.0e, |P L Phi|/||Phi|| max %.3f (<= 3); '
       'bound chain max %.3f, %.3f, %.3f (d = 0, 1, 2; proved <= %.1f), true sup %.3f (%.0f s)'
       % (lim25, fe25, idg, epsr, dsum, gr, gl, cmax[0], cmax[1], cmax[2], Bprov, trueP, time.time() - t0))

# ---------------- T26: Lemma GO (gauge output of a_d; a_d bounded at every depth, s -> 0 limit) ----------------
t0 = time.time()
V26 = [16.430587, 212.66254, 36.889047, 317.476672, 5.584742, 48.443139, -479.626535, -1.24378, -0.044691, -88.657411, -1000.0, -149.343412, 467.986861, -7.834625, -19.69423, 605.019237, 1.963228, -0.096968, 20.509021]   # Lyapunov function of the gauge Markov chain (19 features, featsV26)
W26 = [0.011422, 0.595122, -21.614889, 63.687864, -72.047017, -161.961098, 583.87759, 42.204752, 14.738885, 659.308557, -18.089727, 100.991566, 1.998078, -3.70059, 60.450024, -130.912991, 51.498629, 24.126231, -388.748032, -38.223578, -5.283901, -172.76308, 14.760169, -6.263001]   # supersolution of the Landau transfer (24 features, featsW26)
def _gb26(q): return np.exp(1j*q) - 1          # gbar(q)
def _s26(x): return np.sin(x/2)**2
def _base26(s):
    p1 = s.sum(-1); p2 = (s**2).sum(-1); p3 = (s**3).sum(-1); p4 = (s**4).sum(-1)
    return [np.ones_like(p1), p1, p2, p1**2, p3, p1*p2, p1**3, p4, p2**2, p1**4], p1
def featsV26(x):
    B, p1 = _base26(_s26(x)); g = 2*np.sqrt(p1); return np.stack([g*b for b in B] + [p1*b for b in B[1:]], -1), g
def featsW26(x):
    s = _s26(x); B, p1 = _base26(s); B = B + [(s**5).sum(-1), p1**5]; g = 2*np.sqrt(p1); return np.stack(B + [g*b for b in B], -1), g
def _ch26(x):   # children and gauge Markov weights Lambda_l = 1/(c |g(p_l)|^2)
    p = (x[:, None, :] + 2*np.pi*LS)/2; w = 1/(4*_s26(p).sum(-1)); return p, w/w.sum(1, keepdims=True), w.sum(1)
def _TV26(x):
    p, w, _ = _ch26(x); Fp, _ = featsV26(p.reshape(-1, 4)); return (w[:, :, None]*Fp.reshape(len(x), 16, -1)).sum(1)
def _TW26(K, d):   # Landau transfer: m_l = (|g(k)|/|g(p_l)|) ||XL_l|| at depth d
    H, XL = _Hx25(K, d); p, _, _ = _ch26(K); gk = np.linalg.norm(_gb26(K), axis=1); gl = np.linalg.norm(_gb26(p), axis=-1)
    m = gk[:, None]/gl*np.linalg.norm(XL, ord=2, axis=(2, 3)); Fp, _ = featsW26(p.reshape(-1, 4))
    return np.einsum('nl,nlf->nf', m, Fp.reshape(len(K), 16, -1)), m, XL, H
def _tree26(k, d):   # path probabilities P(q) of the gauge chain and rows u(q) = ghat(k)^* beta(k_1)...beta(k_d)
    Kc = k[None]; Pp = np.ones(1); g = _gb26(Kc); U = np.conj(g)/np.linalg.norm(g); E = []
    for lev in range(d + 1):
        E.append((Pp*np.linalg.norm(_gb26(Kc), axis=1)).sum())
        p, w, _ = _ch26(Kc); Pp = (Pp[:, None]*w).reshape(-1); pf = p.reshape(-1, 4); U = np.repeat(U, 16, axis=0)
        if lev < d: U = np.einsum('na,nab->nb', U, beta(pf))
        Kc = pf
    return Kc, Pp, U, E
rng26 = np.random.default_rng(26)
# (a) row splitting: ghat(k)^* beta(p) = (|g(k)|/|g(p)|) ghat(p)^* + rho^*, rho transverse at p, |rho| <= 3|g(p)|; transverse rows stay transverse
ka = rng26.uniform(-np.pi, np.pi, (300, 4)); p, _, _ = _ch26(ka); gk = _gb26(ka); gp = _gb26(p); ngk = np.linalg.norm(gk, axis=1); ngp = np.linalg.norm(gp, axis=-1)
row = np.einsum('na,nlab->nlb', np.conj(gk)/ngk[:, None], beta(p)); gcoef = np.einsum('nlb,nlb->nl', row, gp)/ngp
rho = row - gcoef[..., None]*np.conj(gp)/ngp[..., None]
ra = np.abs(gcoef - ngk[:, None]/ngp).max(); rr = (np.linalg.norm(rho, axis=-1)/ngp).max()
Pk = _PT(ka)[0]; tr = np.einsum('nab,nlbc,nlc->nla', Pk, beta(p), gp); tl = np.abs(tr).max()
# (c) one-line bounds: R <= 2, E|g(p)|^2 <= 4|g|^2, omega <= 1
kc = np.vstack([rng26.uniform(-np.pi, np.pi, (20000, 4)), rng26.normal(size=(5000, 4))*np.exp(-rng26.uniform(0, 8, (5000, 1)))])
p, w, c = _ch26(kc); gk = np.linalg.norm(_gb26(kc), axis=1); gp = np.linalg.norm(_gb26(p), axis=-1)
Rm = ((w*gp).sum(1)/gk).max(); E2 = ((w*gp**2).sum(1)/gk**2).max(); om = ((w*np.abs(_av25(p)).max(-1)*gp).sum(1)/gk).max()
cg = (c*gk**2).min()
# (b) gamma_d identity, (d) S_d <= 2 + 24 sum E|g(k_j)| and |gamma_d| <= 1/4 + 1.5 S_d
KB = np.vstack([rng26.uniform(-np.pi, np.pi, (8, 4)), [[np.pi]*4, [3, 3, 3, 3], [1.1]*4, [0.05, 0.01, 0, 0]]])
gid = 0; sl1 = np.inf; sl2 = np.inf; gmx = []
for d in (0, 1, 2):
    KK = KB if d < 2 else KB[::3]; Yv = _Y25(KK, d); gK = _gb26(KK); gh = gK/np.linalg.norm(gK, axis=1)[:, None]
    gam = np.einsum('na,nab,nb->n', np.conj(gh), Yv, gh); gmx.append(np.abs(gam).max())
    for i, k in enumerate(KK):
        q, Pq, U, E = _tree26(k, d); e = (1 + np.exp(1j*q))/2; eps = np.exp(1j*q[:, 0]) - e[:, 0]*np.prod(e, -1); ngk = np.linalg.norm(_gb26(k))
        gf = -0.25*(Pq*np.exp(1j*q[:, 0])).sum() - (Pq*np.exp(1j*q[:, 0])*eps*U[:, 0]).sum()/ngk
        if d < 2: gid = max(gid, abs(gf - gam[i]))
        S = (Pq*np.linalg.norm(_gb26(q), axis=1)*np.linalg.norm(U, axis=1)).sum()/ngk
        sl1 = min(sl1, 0.25 + 1.5*S - abs(gam[i])); sl2 = min(sl2, 2 + 24*sum(E[:d]) - S)
# (e) Lyapunov certificate V - T V >= delta |g| on the fundamental domain 0 <= k_1 <= ... <= k_4 <= pi (T is invariant under sign flips and permutations)
m26 = 160 if os.environ.get('FULL26') else 40; h26 = np.pi/m26; ax = np.arange(m26 + 1)*h26
G = ax[np.array(list(itertools.combinations_with_replacement(range(m26 + 1), 4)))]; G = G[G.max(1) > 0]
vmn = np.inf; vmx = 0; vg = np.inf; V26a = np.array(V26)
for i in range(0, len(G), 300000):
    Z = G[i:i + 300000]; Fz, gz = featsV26(Z); Vz = Fz@V26a; vmn = min(vmn, ((Vz - _TV26(Z)@V26a)/gz).min()); vmx = max(vmx, Vz.max()); vg = min(vg, (Vz/gz).min())
# (f) eta recursion at d = 1, kappa bound, K1
KF = np.vstack([rng26.uniform(-np.pi, np.pi, (10, 4)), [[np.pi]*4, [0.05, 0.02, 0, 0]]])
def _parts26(K, d):
    Yv = _Y25(K, d); g = _gb26(K); gh = g/np.linalg.norm(g, axis=1)[:, None]; P = _PT(K)[0]; rw = np.einsum('na,nab->nb', np.conj(gh), Yv)
    return np.linalg.norm(np.einsum('na,nab->nb', rw, P), axis=1), np.abs(np.einsum('na,na->n', rw, gh)), np.linalg.norm(P@Yv, ord=2, axis=(1, 2))
_, m1, XL, H = _TW26(KF, 1); p, _, c = _ch26(KF); pf = p.reshape(-1, 4); gk = np.linalg.norm(_gb26(KF), axis=1); gl = np.linalg.norm(_gb26(p), axis=-1)
e1, g1, P1 = [x.reshape(len(KF), 16) for x in _parts26(pf, 0)]; e, _, _ = _parts26(KF, 1); Pk = _PT(KF)[0]
kap = np.array([np.linalg.norm((H - XL)[i, 0]@Pk[i])*gl[i, 0] for i in range(len(KF))]); nXL = np.linalg.norm(XL, ord=2, axis=(2, 3))
bnd = (m1*e1).sum(1) + gk*(g1/gl**2).sum(1)*kap + (3*gl*P1*(nXL + kap[:, None]/gl)).sum(1)
esl = (bnd - e).min(); kr = (kap*c/(3*(np.pi/2)**6)).max(); K1 = ((gl*nXL).sum(1)/gk).max()
# (g) supersolution W - T_d W >= delta' |g| at depths 0, 1, 2 on fresh points; base eta_0/W
W26a = np.array(W26); wmn = []
for d, n in ((0, 300), (1, 100), (2, 8)):
    Z = np.vstack([rng26.uniform(-np.pi, np.pi, (n, 4)), np.pi*np.sign(rng26.normal(size=(2, 4))) + rng26.normal(0, 0.1, (2, 4)), rng26.normal(size=(2, 4))*1e-3])
    Fz, gz = featsW26(Z); wmn.append(((Fz@W26a - _TW26(Z, d)[0]@W26a)/gz).min())
Z = np.vstack([rng26.uniform(-np.pi, np.pi, (300, 4)), rng26.normal(size=(50, 4))*np.exp(-rng26.uniform(0, 9, (50, 1)))])
e0, _, _ = _parts26(Z, 0); Fz, gz = featsW26(Z); Wz = Fz@W26a; eW = (e0/Wz).max()
ok26 = (ra < 1e-10 and rr <= 3 and tl < 1e-10 and Rm <= 2 and E2 <= 4 + 1e-9 and om <= 1 + 1e-9 and cg >= 4 - 1e-9 and gid < 1e-10 and sl1 > 0 and sl2 > 0
        and vmn > 0.9 and vg > 0 and esl > 0 and kr <= 1 and K1 <= 2.5 and min(wmn) > 0.9 and Wz.min() > 0)
report('T26 Lemma GO (gauge output of a_d; a_d bounded at every depth in the s -> 0 limit)', ok26,
       'row split %.0e, max |rho|/|g(p)| %.3f (<= 3), transverse leak %.0e; max R %.3f (<= 2), E|g|^2/|g|^2 %.3f (<= 4), omega %.4f (<= 1), min c|g|^2 %.4f; '
       'gamma identity %.1e, |gamma_d| max %.3f, %.3f, %.3f (d = 0..2), slack of |gamma| <= 1/4 + 1.5 S %.3f, of S <= 2 + 24 sum E|g| %.3f; '
       'V grid m = %d: min (V - TV)/|g| %.4f, max V %.3f, min V/|g| %.3f; eta recursion slack %.3f, kappa c/(3 (pi/2)^6) %.4f, K1 %.3f; '
       'W drift min %.4f, %.4f, %.4f (d = 0, 1, 2), min W %.4f, max eta_0/W %.3f (%.0f s)'
       % (ra, rr, tl, Rm, E2, om, cg, gid, gmx[0], gmx[1], gmx[2], sl1, sl2, m26, vmn, vmx, vg, esl, kr, K1, wmn[0], wmn[1], wmn[2], Wz.min(), eW, time.time() - t0))

# ---------------- T27: Lemma YS (finite shift s: the same tree with complex-shifted combs) ----------------
t0 = time.time()
_E27 = np.array([1., 0, 0, 0])
def _Ys27(K, d, s):   # finite-s normalized A_d: complex combs beta(p^z), p^z = (K + i s e_1 + 2 pi l)/2, leaf difference quotient, H independent of s
    N = len(K); H, _ = _Hx25(K, d); p = (K[:, None, :] + 2*np.pi*LS)/2; pz = p + 0.5j*s*_E27
    if d == 0: return np.einsum('nlab,nlbc->nac', (beta(pz) - beta(p))/s, H)
    Yc = _Ys27(p.reshape(-1, 4), d-1, s/2).reshape(N, 16, 4, 4); return np.einsum('nlab,nlbc,nlcd->nad', beta(pz), Yc, H)
rng27 = np.random.default_rng(27)
# (i) exact identity against the direct finite-s computation (Gam16 regression)
K27 = np.vstack([rng27.uniform(-np.pi, np.pi, (2, 4)), [[3., 3, 3, 3], [0.01, 0, 0, 0]]]); yid = 0
for d in (0, 1):
    for s in (-0.05, 0.05):
        An = split16(Gam16(K27, d, s))[1]*2**d/(abs(s)*np.sqrt(a14/16**(d+1))); yid = max(yid, np.abs(np.abs(An) - np.abs(_Ys27(K27, d, s))).max())
# (ii) complex gauge covariance beta(p^z) gbar(p^z) = gbar(k^z); sum_l prod |cos(p_l^z/2)|^2 = cosh(Im p); complex row splitting
kc = rng27.uniform(-np.pi, np.pi, (300, 4)) + 0.025j*_E27; p = (kc[:, None, :] + 2*np.pi*LS)/2; B = beta(p); gp = _gb26(p); gk = _gb26(kc)
cov = np.abs(np.einsum('nlab,nlb->nla', B, gp) - gk[:, None]).max()
csum = np.abs(np.prod(np.abs(np.cos(p/2))**2, -1).sum(1) - np.cosh(0.0125)).max()
ngk = np.linalg.norm(gk, axis=1); ngp = np.linalg.norm(gp, axis=-1); row = np.einsum('na,nlab->nlb', np.conj(gk)/ngk[:, None], B)
gco = np.einsum('nlb,nlb->nl', row, gp)/ngp; rho = row - gco[..., None]*np.conj(gp)/ngp[..., None]
rsp = np.abs(gco - ngk[:, None]/ngp).max(); rr27 = (np.linalg.norm(rho, axis=-1)/ngp).max()
# (iii) size of the shift effect: a_d(s)/a_d(0) at |s| = 0.05, and the small-|k| scaling (deviation linear in s, uniform in |k|/s)
KR = np.vstack([rng27.uniform(-np.pi, np.pi, (10, 4)), [[np.pi]*4], rng27.normal(size=(3, 4))*1e-4, rng27.normal(size=(3, 4))*0.03]); rlo, rhi = np.inf, 0
for d in (0, 1):
    a0 = np.linalg.norm(_Y25(KR, d), 2, axis=(1, 2))
    for s in (-0.05, 0.05):
        r = np.linalg.norm(_Ys27(KR, d, s), 2, axis=(1, 2))/a0; rlo = min(rlo, r.min()); rhi = max(rhi, r.max())
u27 = np.array([[0.6, -0.3, 0.5, 0.55]])/np.linalg.norm([0.6, -0.3, 0.5, 0.55]); dv = []
for s in (0.05, 0.005):
    a0 = np.linalg.norm(_Y25(1e-6*u27, 1), 2, axis=(1, 2))[0]
    dv.append(max(abs(np.linalg.norm(_Ys27(t*s*u27, 1, s), 2, axis=(1, 2))[0] - a0) for t in (1e-3, 1, 10))/s)
# (iv) naive operator perturbation constant M = sup sum_l ||beta(p_l)|| ||H_l|| (> 2, so Delta-insertion at level j summed with 2^-j does not converge naively)
KM = np.vstack([rng27.uniform(-np.pi, np.pi, (200, 4)), [[2.737, 3.003, -2.752, 3.117]]]); p = (KM[:, None, :] + 2*np.pi*LS)/2
H, _ = _Hx25(KM, 0); M27 = (np.linalg.norm(beta(p), 2, axis=(2, 3))*np.linalg.norm(H, 2, axis=(2, 3))).sum(1).max()
ok27 = (yid < 1e-8 and cov < 1e-12 and csum < 1e-12 and rsp < 1e-10 and rr27 <= 3 and 0.9 < rlo and rhi < 1.1 and dv[1] < 1.5*dv[0] + 0.05)
report('T27 Lemma YS (finite shift s: complex-comb tree identity, exact transfers, size of the shift)', ok27,
       'identity vs Gam16 %.1e (d <= 1, s = +-0.05); complex covariance %.0e, sum prod|cos|^2 - cosh %.0e, complex row split %.0e, max |rho|/|g(p^z)| %.3f (<= 3); '
       'a_d(s)/a_d(0) in [%.4f, %.4f] (d <= 1, |s| = 0.05); small-k deviation/s %.3f (s = 0.05), %.3f (s = 0.005); naive M %.2f (> 2) (%.0f s)'
       % (yid, cov, csum, rsp, rr27, rlo, rhi, dv[0], dv[1], M27, time.time() - t0))
# ---------------- T28: Lemma FW + Theorem RS' (the Lemma RS reduction made rigorous, given a_* < infinity) ----------------
t0 = time.time()
nu28, c1_28, c2_28, c3_28 = 0.05, 2.1081, 0.6513, 0.1719          # nu and the certified comb sums of Lemma CC
def _cons28(K):   # children q_l, constraint rows (Y: sum_l beta(q_l) y_l; residual: gbar(q_l)^* y_l minus the mean) and block Wilson forms
    N = len(K); q = (K[:, None, :] + 2*np.pi*LS)/2; W = Wc(q.astype(complex)); Bq = beta(q); g = np.exp(-1j*q) - 1
    Mw = np.zeros((N, 64, 64), complex); C = np.zeros((N, 20, 64), complex)
    for l in range(16):
        Mw[:, 4*l:4*l + 4, 4*l:4*l + 4] = W[:, l]; C[:, :4, 4*l:4*l + 4] = Bq[:, l]; C[:, 4 + l, 4*l:4*l + 4] = g[:, l]
    C[:, 4:] -= C[:, 4:].mean(1, keepdims=True); return q, Mw, C
def _KW28(K):   # K_W(k) = a / lambda_min of the block Wilson form on S(k) = ker C
    _, Mw, C = _cons28(K); out = []
    for n in range(len(K)):
        _, S, Vh = np.linalg.svd(C[n]); Nb = np.conj(Vh[(S > 1e-10*S[0]).sum():].T); Mt = np.conj(Nb.T)@Mw[n]@Nb
        out.append(a14/np.linalg.eigvalsh((Mt + np.conj(Mt.T))/2)[0])
    return np.array(out)
# (a) constants from the comb's exact trigonometric coefficients
Dm = np.zeros((4, 4, 4), complex); S2 = np.zeros((4, 4))
for t in range(len(TERMS)):
    Dm[:, TM[t], TI[t]] += 1j*TD[t]*TC[t]; S2[TM[t], TI[t]] += abs(TC[t])*np.sum(TD[t]**2)
nD = np.sqrt(sum(np.linalg.norm(Dm[m], 2)**2 for m in range(4))); L2 = np.sqrt(S2.sum(0).max()*S2.sum(1).max())
B2 = 64*c1_28; rr = np.linspace(0.05, 0.6, 1101); sg = 2*np.cos(rr/4)**2 - nD*rr/2 - L2*rr**2/8
mm = np.maximum(1/(0.2026*rr**2), np.where(sg > 0, B2/(2*np.maximum(sg, 1e-9)**2), np.inf)); i28 = mm.argmin(); r28, sb28, m28 = rr[i28], sg[i28], mm[i28]
Kbar = a14*(36.5 + m28)
Q28 = 0.
for i in range(4):
    for j in range(4):
        cls = {}
        for t in range(len(TERMS)):
            if TM[t] == i and TI[t] == j:
                key = tuple(np.mod(np.round(TD[t]).astype(int), 2)); cls[key] = cls.get(key, 0) + abs(TC[t])*abs(TD[t][0])/2*np.exp(nu28*abs(TD[t][0])/2)
        Q28 += 16*sum(v**2 for v in cls.values())
X0b = (a14/16)*Q28*(6 + np.sqrt(0.5 + m28))**2
# (b) samples: K_W <= Kbar; sigma_0 >= sigma-bar on |k| <= r; |g_0|^2 >= 0.2026 |k|^2; the two hand inequalities on random v in S
rng28 = np.random.default_rng(28)
KS = np.vstack([rng28.uniform(-np.pi, np.pi, (150, 4)), [[np.pi]*4, [np.pi, 0, 0, 0], [1e-3, 0, 0, 0], [0.454, -0.281, -3.085, 0.121]]]); kw = _KW28(KS)
Kr = rng28.normal(size=(4000, 4)); Kr *= r28*rng28.uniform(0, 1, (4000, 1))**0.25/np.linalg.norm(Kr, axis=1)[:, None]
PTk = _PT(Kr)[0]; PT0 = _PT(Kr/2)[0]; sig0 = np.linalg.svd(PTk@beta(Kr/2)@PT0, compute_uv=False)[:, 2].min()
Kg = rng28.uniform(-np.pi, np.pi, (4000, 4)); g0r = (4*np.sum(np.sin(Kg/4)**2, 1)/np.sum(Kg**2, 1)).min()
worst1 = worst2 = 0.
for n, k in enumerate(KS[:40]):
    q, Mw, C = _cons28(k[None]); _, S, Vh = np.linalg.svd(C[0]); Nb = np.conj(Vh[(S > 1e-10*S[0]).sum():].T)
    gb = _gb26(q[0]); gn = np.linalg.norm(gb, axis=1); cc = np.sum(1/gn**2); gk = np.linalg.norm(_gb26(k))
    s0 = np.linalg.svd(_PT(k[None])[0][0]@beta(q[0, :1])[0]@_PT(q[0, :1])[0][0], compute_uv=False)[2]
    mk = min(1/gn[0]**2, B2/(2*s0**2))
    for _ in range(20):
        v = (Nb@(rng28.normal(size=Nb.shape[1]) + 1j*rng28.normal(size=Nb.shape[1]))).reshape(16, 4); E = np.real(np.einsum('la,lab,lb->', np.conj(v), Mw[0].reshape(16, 4, 16, 4)[np.arange(16), :, np.arange(16), :], v))
        cl = np.einsum('la,la->l', np.conj(gb/gn[:, None]), v); t = v - cl[:, None]*gb/gn[:, None]; kap = cl*gn
        worst1 = max(worst1, np.abs(kap[0])**2*cc/E/36); worst2 = max(worst2, np.sum(np.abs(t)**2)/E/(0.5 + mk))
# (c) the R bound at d = 0 (Lemma RS 3) and the depth-0 Schur bound, pointwise
KC = np.vstack([[[np.pi]*4, [0.01, 0, 0, 0]], rng28.uniform(-np.pi, np.pi, (4, 4))]); kwc = _KW28(KC); rmx = 0.; xmx = 0.
for s in (nu28, -nu28):
    ch = ((KC[:, None, :] + 2*np.pi*LS)/2).reshape(-1, 4); Gc = Gam16(ch, 0, s/2); Xc, Ac, _ = split16(Gc)
    Xp, _, _ = split16(up16(KC, s, Gc.reshape(len(KC), 16, 8, 8), 1)); pz = (KC[:, None, :] + 1j*s*np.array([1, 0, 0, 0.]) + 2*np.pi*LS)/2; Bz = beta(pz)
    R = Xp - np.einsum('nmab,nmbc,nmdc->nad', Bz, Xc.reshape(len(KC), 16, 4, 4), np.conj(Bz))/16
    bnd = (16*kwc/a14)*(np.linalg.norm(Bz, 2, axis=(2, 3))**2*np.linalg.norm(Ac.reshape(len(KC), 16, 4, 4), 2, axis=(2, 3))**2).sum(1)/16
    rmx = max(rmx, (np.linalg.eigvalsh(R)[:, -1]/bnd).max())
    X0, _, _ = split16(base16(KC, s)); xmx = max(xmx, (np.linalg.eigvalsh(X0)[:, -1]/s**2).max())
# (d) the closed recursion X_{d+3} <= c_3 X_d + Kbar c_1 (c_2 + c_1/4 + 1/16) a_*^2 4^-d
rho28 = Kbar*c1_28*(c2_28 + c1_28/4 + 1/16)
ok28 = (Kbar < 2000 and kw.max() <= Kbar and sig0 >= sb28 and g0r >= 0.2026 and worst1 <= 1 and worst2 <= 1 and rmx <= 1 and xmx <= X0b and Q28 < 25)
report("T28 Lemma FW and Theorem RS' (the Lemma RS reduction, rigorous given a_*)", ok28,
       '||D beta(0)|| <= %.3f, second-order const %.2f; r = %.3f, sigma-bar %.3f (sampled min %.3f), m <= %.2f; K_W <= %.0f (sampled max %.2f); '
       'hand inequalities |kappa|^2 c / 36E max %.3f, sum|t|^2 / (0.5 + m)E max %.3f; min |g_0|^2/|k|^2 %.4f (>= 0.2026); '
       'R / bound max %.3f; Q %.3f, xi_0 <= %.0f (sampled %.3f); X_{d+3} <= %.4f X_d + %.0f a_*^2 4^-d (%.0f s)'
       % (nD, L2, r28, sb28, sig0, m28, Kbar, kw.max(), worst1, worst2, g0r, rmx, Q28, X0b, xmx, c3_28, rho28, time.time() - t0))

# ---------- T29: Lemma YF (finite shift: telescoping, insertion sizes, truncated Gram, carried bounds, bootstrap) ----------
t0 = time.time(); rng29 = np.random.default_rng(29)
_TD29 = np.array(TD); _TC29 = np.array(TC); _x29 = np.abs(_TD29[:, 0]); nu29 = 0.05
def _schur29(w):
    M = np.zeros((4, 4))
    for t in range(len(_TC29)): M[TM[t], TI[t]] += abs(_TC29[t])*w[t]
    return np.sqrt(M.sum(1).max()*M.sum(0).max())
L1_29 = _schur29(_x29*np.exp(nu29*_x29/2)); L00_29 = _schur29(_x29**2*np.exp(nu29*_x29/2))
def _ch29(K): return (K[:, None, :] + 2*np.pi*LS)/2
def _T29(K, d, i, Ff):   # real tree on the top i levels applied to a field at level i
    if i == 0: return Ff(K, d)
    N = len(K); H, _ = _Hx25(K, d); p = _ch29(K)
    return np.einsum('nlab,nlbc,nlcd->nad', beta(p), _T29(p.reshape(-1, 4), d-1, i-1, Ff).reshape(N, 16, 4, 4), H)
def _E29(s, i):
    sg = s/2**i
    def F(q, dr):
        N = len(q); H, _ = _Hx25(q, dr); p = _ch29(q); pz = p + 0.5j*sg*_E27
        return np.einsum('nlab,nlbc,nlcd->nad', beta(pz) - beta(p), _Ys27(p.reshape(-1, 4), dr-1, sg/2).reshape(N, 16, 4, 4), H)
    return F
def _D29(s, d):
    sg = s/2**d
    def F(q, dr):
        H, _ = _Hx25(q, dr); p = _ch29(q); pz = p + 0.5j*sg*_E27
        return np.einsum('nlab,nlbc->nac', (beta(pz) - beta(p))/sg - 0.5j*_db25(p), H)
    return F
def _Gtr29(K, d, i):
    if i == 0: return np.broadcast_to(np.eye(4), (len(K), 4, 4)).astype(complex)
    N = len(K); H, _ = _Hx25(K, d); p = _ch29(K).reshape(-1, 4)
    return herm(4*np.einsum('nlba,nlbc,nlcd->nad', np.conj(H), _Gtr29(p, d-1, i-1).reshape(N, 16, 4, 4), H))
def _lev29(K, j): return K if j == 0 else _lev29(_ch29(K).reshape(-1, 4), j-1)
K29 = np.vstack([rng29.uniform(-np.pi, np.pi, (2, 4)), [[np.pi]*4, [0.03, 0.01, 0, 0.02]]])
tel = 0.; rat = 0.; d29 = 2
for s in (0.05, -0.05):
    for d in (1, 2):
        Y = _Ys27(K29, d, s); tot = _Y25(K29, d) + _T29(K29, d, d, _D29(s, d)) + sum(_T29(K29, d, i, _E29(s, i)) for i in range(d))
        tel = max(tel, np.abs(tot - Y).max())
# insertion sizes and the three carried bounds at d = 2, s = 0.05 (A = 0.7 as a sampled stand-in for sup ||Y||, checked below)
s = 0.05; Amax = max(np.linalg.norm(_Ys27(K29, d, s/2**j), 2, axis=(1, 2)).max() for d in (0, 1) for j in (1, 2, 3))
Pk = _PT(K29)[0]; gk = _gb26(K29); gh = gk/np.linalg.norm(gk, axis=1)[:, None]; MH = 0.; tg = 0.
for i in range(d29 + 1):
    F = _E29(s, i) if i < d29 else _D29(s, d29); sg = s/2**i; Q = _lev29(K29, i); FQ = F(Q, d29 - i)
    phi = np.linalg.norm(FQ, 2, axis=(1, 2)).max(); psi = (np.linalg.norm(np.einsum('nab,nb->na', FQ, _gb26(Q)), axis=1)/np.linalg.norm(_gb26(Q), axis=1)).max()
    phib, psib = ((sg/2)*L1_29*2.83*Amax, sg*L1_29*Amax) if i < d29 else ((sg/8)*L00_29*2.83, (sg/4)*L00_29)
    TF = _T29(K29, d29, i, F); Gt = _Gtr29(K29, d29, i)
    tr = (np.linalg.norm(Pk@TF, 2, axis=(1, 2))/(2*np.sqrt(np.linalg.eigvalsh(Gt)[:, -1])*phi)).max()
    gi = (np.linalg.norm(np.einsum('nab,nb->na', TF, gh), axis=1)/psi).max()
    rat = max(rat, phi/phib, psi/psib, tr, gi/3704)
# truncated Gram sizes and M_H
for d in (1, 2):
    for i in range(1, d + 2): tg = max(tg, np.linalg.eigvalsh(_Gtr29(K29, d, i))[:, -1].max())
KM = np.vstack([rng29.uniform(-np.pi, np.pi, (300, 4)), [[np.pi]*4], 1e-3*rng29.normal(size=(3, 4))])
for d in (0, 1): MH = max(MH, np.linalg.norm(_Hx25(KM, d)[0], 2, axis=(-2, -1)).sum(1).max())
# bootstrap arithmetic
GU29 = 3.47e7; Sb = 2 + 24*154.2; Pi29 = 2*np.sqrt(GU29); pi6 = (np.pi/2)**6
cphi = Pi29 + (64.1/0.98)*3*Pi29*(2.06 + 48*pi6); cpsi = (1 + Sb) + (64.1/0.98)*3*pi6*(1 + Sb)
KE = 2*(cphi*0.5*L1_29*2.83 + cpsi*L1_29); KD = cphi*L00_29*2.83/8 + cpsi*L00_29/4; nu0 = 1.8e-11; A0 = 2.6e9
ok29 = (tel < 1e-12 and rat <= 1 and tg < 10 and MH <= 2.83 and cphi <= 1.672e9 and cpsi <= 1.093e7 and KE*nu0 < 0.5 and A0 + KD*nu0 + KE*nu0*(2*A0 + 1) <= 2*A0 + 1)
report("T29 Lemma YF (finite shift: A_* < infinity for |s| <= 1.8e-11)", ok29,
       'telescoping residual %.1e; L_1 %.4f, L_00 %.4f; worst sample/bound over insertion sizes and carried bounds %.3f; truncated Gram max %.3f; M_H sampled %.3f; '
       'B = %.4g phi + %.4g psi; A_D <= A_0 + %.3g nu + %.4g nu A_{D-1}; factor at nu_0 = 1.8e-11: %.4f (%.0f s)'
       % (tel, L1_29, L00_29, rat, tg, MH, cphi, cpsi, KD, KE, KE*nu0, time.time() - t0))

# ---------------- T30: Lemma VC (the Lyapunov V of Lemma GO (e), certified in interval arithmetic) ----------------
t0 = time.time()
import importlib.util
_sp30 = importlib.util.spec_from_file_location('certify_fiber_lyapunov_v_20261217', os.path.join(HERE, 'certify_fiber_lyapunov_v_20261217.py'))
VC30 = importlib.util.module_from_spec(_sp30); sys.modules['certify_fiber_lyapunov_v_20261217'] = VC30; _sp30.loader.exec_module(VC30)
AL30 = VC30.parts(3); na30 = len(AL30); C30 = VC30.COEF
def _M30(K, a):
    O = np.array(VC30.orbit(a)); return np.mean([np.prod(np.cos(o[None, :]*K), 1) for o in O], 0)
def _V30(K):   # V = |g| A + (|g|^2/4) B, plain floating point
    g = np.linalg.norm(_gb26(K), axis=1); M = np.stack([_M30(K, a) for a in AL30], -1)
    return g*(M @ C30[:na30]) + g**2/4*(M @ C30[na30:]), g
def _F30(K):   # (V - TV)/|g| with the gauge chain of Lemma GO
    V, g = _V30(K); p, w, _ = _ch26(K); Vp, _ = _V30(p.reshape(-1, 4)); return (V - (w*Vp.reshape(len(K), 16)).sum(1))/g
rng30 = np.random.default_rng(30)
# (a) the 0/0-free interval formula agrees with the direct formula at points
Kp = np.sort(rng30.uniform(0, np.pi, (500, 4)), 1)
with np.errstate(all='ignore'): Fp = VC30.Fbox(Kp, Kp, C30)
agree30 = np.abs(Fp.lo - _F30(Kp)).max()
# (b) soundness: random boxes of four sizes, 20 interior points each, value inside the enclosure and above the lower bound
slack30 = np.inf
for w in (0.3, 0.05, 0.01, 1e-3):
    c = np.sort(rng30.uniform(0, np.pi, (300, 4)), 1); kl = np.clip(c - w/2, 0, np.pi); kh = np.clip(c + w/2, 0, np.pi)
    with np.errstate(all='ignore'):
        lb, Fn, _ = VC30.lower(kl, kh, C30)
    P = kl[:, None, :] + rng30.uniform(0, 1, (300, 20, 4))*(kh - kl)[:, None, :]; v = _F30(P.reshape(-1, 4)).reshape(300, 20)
    fin = np.isfinite(Fn.hi); slack30 = min(slack30, (v - lb[:, None]).min(), (Fn.hi[:, None] - v)[fin].min())
# symmetry of T under sign flips and permutations
Ks = rng30.uniform(-np.pi, np.pi, (200, 4)); sym30 = np.abs(_F30(Ks) - _F30(np.sort(np.abs(Ks), 1))).max()
# (c) the branch and bound: a random 3% of the pi/64 cells by default, every cell with FULL30=1 (about 8 min on 4 cores)
frac30 = 1.0 if os.environ.get('FULL30') else 0.03
ok30, mlb30, mvg30, mV30, nb30 = VC30.certify(frac=frac30, seed=30, verbose=False)
Kg = np.sort(rng30.uniform(0, np.pi, (20000, 4)), 1); smin30 = _F30(Kg).min()
chain30 = 82.96/0.75
ok30all = (agree30 < 1e-9 and slack30 >= 0 and sym30 < 1e-9 and ok30 and mlb30 >= 0.75 and mvg30 > 0 and mV30 <= 82.96 and chain30 <= 154.2)
report('T30 Lemma VC (Lyapunov V certified: V - TV >= 0.75|g|, 0 <= V <= 82.96, interval branch and bound)', ok30all,
       'point agreement %.1e; enclosure slack on 1200 boxes x 20 points %.2e (>= 0); symmetry %.1e; branch and bound on %s of the cells: '
       '%s, %d boxes, (V-TV)/|g| >= %.4f, V/|g| >= %.2f, V <= %.3f; sampled min (V-TV)/|g| %.4f; chain sum <= %.1f (GO used 154.2) (%.0f s)'
       % (agree30, slack30, sym30, 'all' if frac30 == 1 else '3%', 'certified' if ok30 else 'NOT certified', nb30, mlb30, mvg30, mV30, smin30, chain30, time.time() - t0))

# ---------------- T31: Lemma WC (the Landau supersolution W of Lemma GO (g) certified at every depth) ----------------
t0 = time.time()
_sp31 = importlib.util.spec_from_file_location('certify_fiber_landau_w_20261218', os.path.join(HERE, 'certify_fiber_landau_w_20261218.py'))
WC31 = importlib.util.module_from_spec(_sp31); sys.modules['certify_fiber_landau_w_20261218'] = WC31; _sp31.loader.exec_module(WC31)
from ivjet2_20261218 import orbit as _orbit31
AL31 = WC31.AL; na31 = len(AL31); C31 = WC31.COEF
def _W31(K):   # W = A + |g| B in the cosine basis, plain floating point
    g = np.linalg.norm(_gb26(K), axis=1)
    M = np.stack([np.mean([np.prod(np.cos(np.array(o)[None, :]*K), 1) for o in _orbit31(a)], 0) for a in AL31], -1)
    return M @ C31[:na31] + g*(M @ C31[na31:]), g
def _Phi31(K, d):   # true Phi_d = W - T_d W - TGT |g| with the exact Landau transfer of Lemma GO (f)
    W, g = _W31(K); _, m, _, _ = _TW26(K, d); p, _, _ = _ch26(K); Wp, _ = _W31(p.reshape(-1, 4))
    return W - (m*Wp.reshape(len(K), 16)).sum(1) - WC31.TGT*g
def _pt31(K, cfg):
    with np.errstate(all='ignore'): return WC31.lower(K, K, configs=(cfg,))[0][cfg]
rng31 = np.random.default_rng(31)
# (a) each configuration bounds the true Phi_d from below at points (M_l >= m_l, and the box [L16, hat Delta_1] holds hat Delta_d)
dom31 = np.inf; tight31 = []
for cfg, ds, n in (('0', (0,), 200), ('1', (1,), 200), ('B', (2, 3), 12)):
    K = np.sort(rng31.uniform(0, np.pi, (n, 4)), 1); K = K[np.linalg.norm(K, axis=1) > WC31.R0]
    pc = _pt31(K, cfg)
    for d in ds:
        if d == 3: K, pc = K[:5], pc[:5]
        tr = _Phi31(K, d); dom31 = min(dom31, (tr - pc).min()); tight31.append(np.median(tr - pc))
# (b) soundness of the box lower bounds: random boxes, 12 interior points each, lower bound below the point value
slack31 = np.inf
for w in (0.2, 0.05, 0.01):
    c = np.sort(rng31.uniform(0.3, np.pi, (60, 4)), 1); kl = np.clip(c - w/2, 0, np.pi); kh = np.clip(c + w/2, 0, np.pi)
    P = (kl[:, None, :] + rng31.uniform(0, 1, (60, 12, 4))*(kh - kl)[:, None, :]).reshape(-1, 4)
    with np.errstate(all='ignore'): lbs = WC31.lower(kl, kh)[0]
    for cfg in ('0', '1', 'B'):
        v = _pt31(P, cfg).reshape(60, 12); lb = lbs[cfg]; fin = np.isfinite(lb)
        slack31 = min(slack31, (v[fin] - lb[fin, None]).min())
# (c) the branch and bound: a random 0.03% of the pi/32 cells by default; FULL31=<dir> aggregates a full run
#     (python3 certify_fiber_landau_w_20261218.py run W 4 <dir> for W = 0..3, then this)
if os.environ.get('FULL31'):
    ag31 = WC31.aggregate(os.environ['FULL31']); bb31 = {c: ag31[c] for c in ('0', '1', 'B')}
    full31 = ag31['chunks'] == ag31['of']; ncell31 = ag31['cells']
else:
    r31, ncell31 = WC31.sample(0.0003, 31); bb31 = {c: (r31[c][0], r31[c][1], len(r31[c][2])) for c in r31}; full31 = False
okbb31 = all(bb31[c][2] == 0 and bb31[c][0] >= 0 for c in bb31)
# (c') the same branch and bound for K_1 <= 3.5 and M_H <= X + R(1 + 3|g|K_1) <= 40 (Lemma WC (g)); FULL31K1 / FULL31MH = <dir>
kx31 = {}
for w31 in ('K1', 'MH'):
    WC31.WHAT = w31
    if os.environ.get('FULL31' + w31):
        ag = WC31.aggregate(os.environ['FULL31' + w31]); kx31[w31] = (ag['chunks'] == ag['of'], {c: ag[c] for c in ('0', '1', 'B')})
    else:
        r, _ = WC31.sample(0.0003, 32); kx31[w31] = (False, {c: (r[c][0], r[c][1], len(r[c][2])) for c in r})
WC31.WHAT = 'phi'
okkx31 = all(v[2] == 0 and v[0] >= 0 for w31 in kx31 for v in kx31[w31][1].values())
sbK131, sbX31 = WC31.smallball_k1x(); sbMH31, sbR31 = WC31.smallball_mh()
# (d) e_0 >= 0 (hat Delta_0 >= hat Delta_1) off the analytic ball, the small ball, two-sided W bounds
e031 = WC31.e0cert(); oke031 = all(e031[i][0] > 0 for i in e031)
Fs31, _ = WC31.smallball(); wb31 = WC31.wbounds(0.95, 300.1)
# (e) the downstream constants of Lemmas GO and YF with the certified W
p631 = (np.pi/2)**6; K131 = WC31.K1T; MH31 = WC31.MHT; L131 = 5.544; L0031 = 9.904
# sharper kappa downstream (Dec 18): |kappa_P| c <= 3 K_1 replaces 3 (pi/2)^6 in Theorem GU (sigma <= 144 K_1^2), Lemma YP (e), Lemma GO (f)
Lam31 = (np.pi/2)**10; sig31 = 144*K131**2; M31_ = np.sqrt(sig31*Lam31)/(1 - 2**-0.5)
GU31 = np.linalg.eigvalsh(np.array([[Lam31 + M31_**2, M31_], [M31_, 1.0]]))[-1]; Pi31 = 118.8 + 3*np.sqrt(GU31); tr31 = 2*np.sqrt(GU31)   # (g): K_1 <= K1T = 3.5, M_H <= MHT = 40 (sharper kappa bound |kappa_P| <= 3 K_1/c)
del31 = min(WC31.TGT, Fs31); Wmx31 = 300.1; Wmn31 = 0.95
Sb31 = 2 + 24*82.96/0.75; Gm31 = 0.25 + 1.5*Sb31; Cc31 = 3*K131*(Gm31 + 49*Pi31)
A31 = max(Cc31/del31, (L131/2)*MH31/Wmn31); A031 = Pi31 + A31*Wmx31 + Gm31
f31 = Wmx31/del31; b131 = tr31*(1 + 147*f31*K131); b231 = (1 + Sb31)*(1 + 3*f31*K131)
c231 = 2*L131*(b131*MH31/2 + b231); c131 = b131*L0031*MH31/8 + b231*L0031/4; nu31 = 0.4745/c231
boot31 = A031 + c131*nu31 + c231*nu31*(2*A031 + 1) <= 2*A031 + 1
ok31 = (dom31 >= -1e-9 and slack31 >= 0 and okbb31 and okkx31 and sbK131 <= WC31.K1T and sbMH31 <= WC31.MHT and oke031 and Fs31 >= 0.70 and wb31['lower'][0] >= 0.95
        and wb31['upper'][0] <= 300.1 and boot31)
report('T31 Lemma WC (Landau supersolution W certified at every depth: W - T_d W >= 0.70|g|, 0.95 <= W <= 300.1; K_1 <= 3.5, M_H <= 40)', ok31,
       'configs below true Phi_d at points: min gap %.2e (median %s); box soundness slack %.2e; branch and bound on %s (%d cells): %s; '
       'K_1 / M_H branch and bound %s; small ball K_1 <= %.4f, X <= %.4f, M_H <= %.4f; e_0 >= 0 off |p| <= 1 (min lb %.1e); small ball F >= %.4f; W in [%.4f, %.3f]; delta %.2f, eta_d <= %.3g, a_d <= %.3g, '
       'sup Gtilde <= %.3g, Pi <= %.4g, C = %.3g, strip nu_0 = %.3g, A_* <= %.3g (%.0f s)'
       % (dom31, ', '.join('%.3f' % t for t in tight31), slack31, 'every cell' if full31 else 'a 0.03% sample', ncell31,
          {c: (round(float(bb31[c][0]), 4), bb31[c][1], bb31[c][2]) for c in bb31},
          {w: ('all' if kx31[w][0] else 'sample', {c: (round(float(v[0]), 3), v[2]) for c, v in kx31[w][1].items()}) for w in kx31},
          sbK131, sbX31, sbMH31, min(e031[i][0] for i in e031), Fs31,
          wb31['lower'][0], wb31['upper'][0], del31, A31*Wmx31, A031, GU31, Pi31, Cc31, nu31, 2*A031 + 1, time.time() - t0))


# ---------------- T32: local pieces of (R) at theta = 1 grow like sqrt(n) on the top extension mode (Section 5m) ----------------
t0 = time.time()
_s32 = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'check_fiber_qn_uniform_decay_20261216.py')).read()
_N32 = {}; exec(_s32[:_s32.index('ok_all = True')], _N32)
import scipy.sparse.linalg as _spl32, scipy.linalg as scl
def _top32(k, n, th, nu=0.05):
    """local-piece ratios on the 4-dim top-extension subspace u = H^-1 C_n^* y (energy y^* S^-1 y, S = C_n H^-1 C_n^*)."""
    H = _N32['Hz'](k, n, 0.0, 16.0, 1.0, th); N = 4*H.NA
    op = _spl32.LinearOperator((N, N), matvec=H.mv, dtype=complex)
    Cs = H.Csharp(); Cr = H.Crow()
    Z = np.stack([_spl32.cg(op, Cs[:, c].copy(), rtol=1e-11, maxiter=20000)[0] for c in range(4)], 1)
    S = Cr@Z; S = (S + S.conj().T)/2
    D = _N32['Delta'](k, n, nu, 16.0, 1.0, th); out = []; tot = np.zeros((4, 4), complex)
    for j in range(n):
        j_, mid, NM, cid, NC = D.lev[j]; G = np.zeros((4, 4), complex); Y = []
        for c in range(4):
            U = Z[:, c].reshape(H.NA, 4); zz = np.zeros(NM, complex); np.add.at(zz, mid, np.einsum('li,li->l', D.dT[j], U))
            zc = np.zeros(NC, complex); np.add.at(zc, cid, zz); Y.append(zz - zc[cid]/16)
        Y = np.stack(Y, 1); G = Y.conj().T@Y; tot += G
        out.append(np.sqrt(scl.eigh((G + G.conj().T)/2, S, eigvals_only=True)[-1])/nu)
    Yc = np.einsum('lri,lic->lrc', D.dC, Z.reshape(H.NA, 4, 4)).reshape(-1, 4); tot += Yc.conj().T@Yc
    loc = np.sqrt(scl.eigh((tot + tot.conj().T)/2, S, eigvals_only=True)[-1])/nu
    return out, loc
k32 = np.array([0.01, 0, 0, 0]); r32 = {n: _top32(k32, n, 1.0) for n in (1, 2, 3)}
lev32 = [v for n in r32 for v in r32[n][0]]
ok32 = max(lev32)/min(lev32) < 1.02                                  # every level, every n: the same value
sl32 = [r32[n][1]**2 for n in (1, 2, 3)]; inc32 = np.diff(sl32)
ok32 &= abs(inc32[1]/inc32[0] - 1) < 0.05 and inc32.min() > 0.05      # loc^2 grows by a fixed amount per level
r32b = _top32(k32, 3, 0.7)[0]; ratio32 = [r32b[i]/r32b[i + 1] for i in range(2)]
ok32 &= all(abs(q - np.sqrt(0.7)) < 0.02 for q in ratio32)          # theta < 1: level j weighted by theta^((n-1-j)/2)
report('T32 Section 5m (theta = 1: top extension mode gives r_loc^2 growing linearly in n; theta < 1 weights it geometrically)', ok32,
       'per-level top-mode ratios %.4f..%.4f (n <= 3, theta = 1); r_loc^2 = %s, increments %s; theta = 0.7 level ratios %s vs sqrt(0.7) = %.4f (%.0f s)'
       % (min(lev32), max(lev32), np.round(sl32, 4), np.round(inc32, 4), np.round(ratio32, 4), np.sqrt(0.7), time.time() - t0))

print('%d/%d PASS' % (sum(RES), len(RES)))
sys.exit(0 if all(RES) else 1)
