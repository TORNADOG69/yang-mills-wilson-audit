"""Checker for Fiber-Floor-Left-Inverse-2026-12-16.md: a better certified floor for the flat one-step fiber Hessian.
1. H(k) = D(k)* D(k) exactly (D = plaquette curl symbol of #80, 96 plaquettes per cell).
2. A finite-range near-optimal left inverse B~ of D (Fourier truncation of H^-1 D*), remainder R = I - B~ D,
   r = || sum_u |R_u| || (abs-operator norm, dominates the symbol sup norm).
3. Grid certificate: sup_k ||B~(k)|| <= max over an n^4 grid + ((2 pi/n)^2/8) sum_i || sum_t t_i^2 |B_t| || (multilinear
   interpolation between the cell corners is a convex combination; its error is at most Delta^2/8 sup||d_ii B~||), hence
   H >= ((1 - r) / b)^2 on every Dirichlet set (flat background).
4. Shifted (weighted) floor: Herm e^{gamma x_mu} H e^{-gamma x_mu} = D_c* D_c - E* E exactly, so
   lambda_gamma >= (sqrt(lambda0) - (cosh gamma - 1) n_mu)^2 - sinh^2(gamma) n_mu^2.
5. New one-step threshold through #150's route, proved constants.
Run: python3 check_fiber_floor_left_inverse_20261216.py [n]   (numpy only; n = 32 is the certificate, a few minutes;
     smaller n is faster and gives a weaker floor). Imports #80, #148, #149, #150 checkers."""
import sys, os, math, itertools, time
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check_wilson_integer_flat_kernel_20261213 as K80
FAIL = []
def report(ok, msg):
    print(("PASS " if ok else "FAIL ") + msg); sys.stdout.flush()
    if not ok: FAIL.append(msg)
N = 45
# ---- 1. D symbol and H = D* D
ROWS = []
for x in K80.BITS:
    for mu, nu in itertools.combinations(range(4), 2):
        ROWS.append({(off, col): val/2 for off, col, val in K80.plaquette2(x, mu, nu)})
OFFS = sorted({o for r in ROWS for (o, c) in r}); OFF = np.array(OFFS, float)
DC = np.zeros((len(OFFS), len(ROWS), N))          # D(k) = sum_s DC[s] e^{-i k.s}
for p, r in enumerate(ROWS):
    for (o, c), v in r.items(): DC[OFFS.index(o), p, c] += v
KER = {d: np.array(A, float)/4 for d, A in K80.kernel4().items()}
DS = np.array(list(KER.keys()), float); AS = np.array([KER[tuple(int(a) for a in d)] for d in DS])
def Hk(K): return np.einsum('kd,dij->kij', np.exp(1j*K@DS.T), AS)
def Dk(K): return np.einsum('ks,spj->kpj', np.exp(-1j*K@OFF.T), DC)
def check_factor():
    K = np.random.default_rng(1).random((200, 4))*2*np.pi; Dm = Dk(K)
    err = np.abs(Dm.conj().transpose(0, 2, 1)@Dm - Hk(K)).max()
    report(err < 1e-12, f"H(k) = D(k)* D(k) for the {len(ROWS)}-plaquette curl symbol D (offsets in {{0,1}}^4, {len(OFFS)} of them), max error {err:.1e} at 200 random k")

# ---- 2. left inverse
def left_inverse(n=12, rad=4):
    g = np.arange(n)*2*np.pi/n; tl = list(range(-rad, rad+1)); sel = [v % n for v in tl]
    out = np.zeros((n, len(tl), len(tl), len(tl), N, len(ROWS)), complex)
    K3 = np.array(list(itertools.product(g, repeat=3)))
    for a, k0 in enumerate(g):
        K = np.column_stack([np.full(len(K3), k0), K3])
        B = np.linalg.solve(Hk(K), Dk(K).conj().transpose(0, 2, 1)).reshape(n, n, n, N, len(ROWS))
        out[a] = np.fft.fftn(B, axes=(0, 1, 2))[np.ix_(sel, sel, sel)]
    out = np.fft.fft(out, axis=0)[sel]/n**4
    Bt = {t: out[tuple(x + rad for x in t)].real.copy() for t in itertools.product(tl, repeat=4)}
    R = {}
    for t, v in Bt.items():
        for si, s in enumerate(OFF.astype(int)):
            u = tuple(int(x) for x in np.array(t) - s); R[u] = R.get(u, 0) + v@DC[si]
    R[(0, 0, 0, 0)] = R[(0, 0, 0, 0)] - np.eye(N)
    r = float(np.linalg.norm(sum(np.abs(v) for v in R.values()), 2))
    a2 = [float(np.linalg.norm(sum(t[i]**2*np.abs(v) for t, v in Bt.items()), 2)) for i in range(4)]
    return Bt, r, a2, rad

# ---- 3. grid certificate
def grid_sup(Bt, rad, n):
    C = np.zeros((2*rad+1,)*4 + (N, len(ROWS)))
    for t, v in Bt.items(): C[tuple(x + rad for x in t)] = v
    g = np.arange(n)*2*np.pi/n; ph = np.exp(1j*np.outer(g, np.arange(-rad, rad+1)))
    best = 0.0; t0 = time.time()
    for j0 in range(n//2 + 1):                       # B_t real => ||B~(-k)|| = ||B~(k)||
        C0 = np.tensordot(ph[j0], C, axes=(0, 0))
        for j1 in range(n):
            C1 = np.tensordot(ph[j1], C0, axes=(0, 0))
            P = np.zeros((n, n, N, len(ROWS)), complex)
            for i2 in range(2*rad+1):
                for i3 in range(2*rad+1): P[(i2-rad) % n, (i3-rad) % n] = C1[i2, i3]
            Bk = (np.fft.ifftn(P, axes=(0, 1))*n*n).reshape(n*n, N, len(ROWS))
            best = max(best, float(np.linalg.eigvalsh(Bk@Bk.conj().transpose(0, 2, 1))[:, -1].max()))
        if n >= 32 and j0 % 6 == 0: print(f"     grid slice {j0}/{n//2}, {time.time()-t0:.0f} s", flush=True)
    return math.sqrt(best)

NMU = None
def check_floor(n):
    global NMU
    Bt, r, a, rad = left_inverse()
    report(r < 0.05, f"left inverse B~ of range {rad} (Fourier truncation of H^-1 D*): r = ||sum_u |R_u||| = {r:.5f}; second-derivative abs norms "
           + ", ".join(f"{x:.3f}" for x in a))
    bg = grid_sup(Bt, rad, n)
    b = bg*(1 + 1e-9) + 1e-9 + (2*math.pi/n)**2/8*sum(a)     # multilinear interpolation between grid corners
    lam0 = ((1 - r)/b)**2
    K = np.random.default_rng(2).random((4000, 4))*2*np.pi; true = float(np.linalg.eigvalsh(Hk(K))[:, 0].min())
    report(lam0 > 2/121, f"grid {n}^4: max ||B~(k)|| = {bg:.4f} on the grid, <= {b:.4f} everywhere; "
           f"certified floor H >= {lam0:.4f} (#98: 2/121 = {2/121:.4f}; sampled true floor {true:.4f})")
    NMU = max(float(np.linalg.norm(np.abs(DC[OFF[:, mu] == 1]).sum(0), 2)) for mu in range(4))
    return lam0

# ---- 4. shifted floor
def lam_rw(lam0, g):
    a = math.sqrt(lam0) - (math.cosh(g) - 1)*NMU
    return max(a*a - (math.sinh(g)*NMU)**2 if a > 0 else -1.0, lam0 - 74*(math.cosh(g) - 1))
def check_shift(lam0):
    rng = np.random.default_rng(3); err = 0.0
    for mu in range(4):
        for g in (0.03, 0.1):
            k = rng.random(4)*2*np.pi; w = OFF[:, mu]
            Hs = np.einsum('d,dij->ij', np.exp(1j*DS@k)*np.cosh(g*DS[:, mu]), AS)
            Dc_ = np.einsum('s,spj->pj', np.exp(-1j*OFF@k)*np.cosh(g*w), DC); E = np.einsum('s,spj->pj', np.exp(-1j*OFF@k)*np.sinh(g*w), DC)
            err = max(err, np.abs(Dc_.conj().T@Dc_ - E.conj().T@E - Hs).max())
    gs = (0.02, 0.03, 0.04, 0.05)
    report(err < 1e-12, f"Herm of the e^(gamma x_mu)-weighted Hessian = D_c* D_c - E* E (max error {err:.1e}); n_mu <= {NMU:.4f}; "
           "lambda_gamma: " + ", ".join(f"gamma {g}: {lam_rw(lam0, g):.4f}" for g in gs) + f" (RW1 with 2/121: {2/121 - 74*(math.cosh(0.02)-1):.5f} at 0.02)")

# ---- 5. threshold
def check_route(lam0):
    import check_fiber_symbol_decay_20261216 as S, check_fiber_strip_split_20261216 as SS
    import check_fiber_ng_bookkeeping_20261216 as NB
    m_old = 0.0177; bp = SS.lref_123(m_old, 1/(2/121 - 94.5*(math.cosh(m_old) - 1)), SS.DF)
    best = None
    for g in (0.05, 0.06, 0.07):
        for m in (0.038, 0.04, 0.042, 0.044):
            l1, l2 = lam_rw(lam0, g), lam0 - 94.5*(math.cosh(m) - 1)
            if l1 <= 0 or l2 <= 0: continue
            for rho in (0.03,):
                c = S.Consts('F', g, 1/l1, 1, m/2, m, 1/l2, 34.15 + SS.lref_123(m, 1/l2, SS.DF - rho) - bp, cs=True)
                res = NB.route_full(c, 2*c.d0 + 1, rho)
                if best is None or res['logb'] < best[0]['logb']: best = (res, g, m, 1/l1, 1/l2, 2*c.d0 + 1)
    res, g, m, K, K2, L = best
    report(res['nu'] <= 1e-7 and res['logb'] < 49.43,
           f"one step with the new floor: beta >= 10^{res['logb']:.2f} at RW1 rate {g} (K {K:.1f}), #120 rate {m} (K' {K2:.1f}), "
           f"absorbed cube L {L}, A_NG {res['ANG']:.1f}, d* {res['dstar']} (#150: 10^49.43)")

if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 32
    check_factor(); lam0 = check_floor(n); check_shift(lam0); check_route(lam0)
    print("\nALL PASS" if not FAIL else f"\n{len(FAIL)} FAIL")
    sys.exit(1 if FAIL else 0)
