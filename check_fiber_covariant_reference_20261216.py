#!/usr/bin/env python3
"""Checker for Fiber-Covariant-Reference-2026-12-16.md (stacked on #165).

Expand the background minimizer around the covariant reference (every crossing fine link of coarse face e equal to the
block spin V0_e, internal links 1). Its fine plaquettes are exactly 1 or a coarse plaquette, so the gradient there is
O(p) (p = largest coarse plaquette angle), not O(coarse link size). Linear response by exact finite-range kernels.

Lines:
  1. Structure (8^4 lattice data on the 4^4 torus, exact): at the covariant reference every fine plaquette is 1 or a corner
     plaquette carrying a coarse plaquette (24 of 96 per block), the pivots equal V0, and the gradient per link is at most
     6 sin(p) (count: <= 3 corner plaquettes through the link + pivot terms, pivot Jacobian 1/2 per path).
  2. Checked on the 4^4 torus with the exact fiber action: gradient at the covariant reference vs at #157's reference,
     Newton from the covariant reference, |u*| and omega (largest fine plaquette angle at u*) in units of p.
  3. Proved linear-response constants: ||D* E|| = 6, ||G~ D* E||, ||E - D G~ D* E||, ||D R|| as exact finite-range
     kernels (#157's G~ and R = I - G~ H0), so |u_lin| <= ||G~D*E||/(1 - ||R||) p, omega_lin <= (||E - DG~D*E|| + ||DR|| a_u) p.
     Also the true torus values with H0^-1.
  4. Nonlinear remainder (#157's constants, Lemma CC's local frame): omega(p) and |u*|(p).
  5. #162's route with these inputs: background step thresholds, flat and twisted.
Run: python3 check_fiber_covariant_reference_20261216.py   (about 5 minutes, about 8 GB of memory for line 3)
"""
import sys, os, math, time, itertools
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check_fiber_background_minimizer_20261216 as BM
import check_flat_harmonic_parity_20261213 as F
import check_fiber_floor_left_inverse_20261216 as FL
FAIL = []
def report(ok, msg):
    print(("PASS " if ok else "FAIL ") + msg); sys.stdout.flush()
    if not ok: FAIL.append(msg)

CONJ = BM.CONJ; qm = BM.qmulv; qe = BM.qexpv
def ang(w):
    w = np.real(w); return np.arctan2(np.linalg.norm(w[..., 1:], axis=-1), np.abs(w[..., 0]))
def logq(w):
    w = np.real(w); s = np.linalg.norm(w[1:]); th = math.atan2(s, w[0]); return w[1:]*(th/s if s > 0 else 1.0)

# ---------------- covariant reference on the 4^4 torus ----------------
class Cov:
    def __init__(s):
        s.v = v = BM.Vec(4); s.lat = v.lat; s.L = 4
        s.blocks = list(itertools.product(range(0, 4, 2), repeat=4)); s.eidx = {e: i for i, e in enumerate(v.edges)}
        s.fpos = {l: i for i, l in enumerate(v.fiber)}
    def links(s, b, Uf, X):
        """U = Uref exp(b) on fiber links (left-invariant coordinates b at the reference); pivots by #92 with V0 = exp(X)"""
        v = s.v; B = b.shape[0]
        U = np.zeros((B, v.nl + 1, 4), complex); U[..., 0] = 1
        U[:, v.fiber] = qm(Uf[None].astype(complex), qe(b))
        V0 = qe(X)
        prod = np.zeros((B, len(v.edges), 14, 4), complex); prod[..., 0] = 1
        for k in range(v.pl.shape[2]):
            g = U[:, v.pl[:, :, k]]; g = np.where((v.ps[:, :, k] < 0)[None, :, :, None], g*CONJ, g); prod = qm(prod, g)
        A = prod.sum(2); ap = qm(V0*CONJ, A)
        D = 4 - np.sum(ap[..., 1:]*ap[..., 1:], -1); x = ap[..., 0] + np.sqrt(D)
        Q = -ap; Q[..., 0] += x; Q = Q/2
        U[:, v.pidx] = qm(U[:, v.Ut]*CONJ, qm(V0, Q))
        return U
    def plaqs(s, U):
        v = s.v; pr = None
        for k in range(4):
            g = U[:, v.ql[:, k]]; g = np.where((v.qs[:, k] < 0)[None, :, None], g*CONJ, g); pr = g if pr is None else qm(pr, g)
        return pr
    def grad(s, b, Uf, X, chunk=96, h=1e-30):
        n = 3*s.v.nf; g = np.zeros(n)
        for c0 in range(0, n, chunk):
            idx = np.arange(c0, min(n, c0 + chunk)); B = len(idx)
            bb = np.repeat(b[None].astype(complex), B, 0); bb.reshape(B, -1)[np.arange(B), idx] += 1j*h
            g[idx] = (1 - s.plaqs(s.links(bb, Uf, np.repeat(X[None], B, 0)))[..., 0]).sum(-1).imag/h
        return g
    def wrap(s, Y): return tuple(c % s.L for c in Y)
    def coarse_field(s, t, p, rng):
        """V_e = g_Y exp(p n_e) g_{Y + 2 e_m}^-1: pure-gauge part of size t, curvature of size about p"""
        g = {Y: qe(t*rng.standard_normal(3)) for Y in s.blocks}
        V = np.zeros((len(s.v.edges), 4))
        for (Y, m), i in s.eidx.items():
            V[i] = np.real(qm(qm(g[Y], qe(p*rng.standard_normal(3))), np.real(g[s.wrap(s.lat.add(Y, m, 2))])*CONJ))
        return V
    def coarse_plaq(s, V):
        out = []
        for Y in s.blocks:
            for m, n in itertools.combinations(range(4), 2):
                a = V[s.eidx[(Y, m)]]; b = V[s.eidx[(s.wrap(s.lat.add(Y, m, 2)), n)]]
                c = V[s.eidx[(s.wrap(s.lat.add(Y, n, 2)), m)]]; d = V[s.eidx[(Y, n)]]
                out.append(ang(qm(qm(qm(a, b), c*CONJ), d*CONJ)))
        return max(out)
    def ref(s, V):
        """covariant reference: every crossing fiber link (x, m), x in block Y with x_m = Y_m + 1, set to V0_(Y, m)"""
        Uf = np.zeros((s.v.nf, 4)); Uf[:, 0] = 1
        for (Y, m), i in s.eidx.items():
            for r in itertools.product(range(2), repeat=4):
                if r[m] != 1: continue
                l = s.lat.lid(tuple(Y[k] + r[k] for k in range(4)), m)
                if l in s.fpos: Uf[s.fpos[l]] = V[i]
        return Uf

def check_structure(C):
    v = C.v; rng = np.random.default_rng(5)
    V = C.coarse_field(0.3, 1e-3, rng); X = np.array([logq(w) for w in V]); Uf = C.ref(V)
    U = C.links(np.zeros((1, v.nf, 3), complex), Uf, X[None])
    th = ang(C.plaqs(U))[0]; p = C.coarse_plaq(V); corner = th > 1e-9
    pv = np.abs(np.real(U[0, v.pidx]) - V).max()
    fset = set(v.fiber); kq = {}
    for ei in range(len(v.edges)):
        q = v.pidx[ei]
        for j in range(14):
            for l in v.pl[ei, j]:
                if l in fset: kq.setdefault(l, {}).setdefault(q, 0); kq[l][q] += 1
    nc = {}
    for P in np.nonzero(corner)[0]:
        for l in v.ql[P]: nc[l] = nc.get(l, 0) + 1
    gc = max(nc.get(l, 0) + sum(k/2*nc.get(q, 0) for q, k in kq.get(l, {}).items()) for l in v.fiber)
    ok = abs(th.max()/p - 1) < 1e-9 and corner.sum() == len(th)//4 and pv < 1e-12 and gc == 6
    report(ok, f"covariant reference (pure-gauge part 0.3, p = {p:.1e}): {corner.sum()} of {len(th)} fine plaquettes nontrivial (the corner "
               f"plaquettes, 24 per block), largest angle = p exactly (ratio {th.max()/p:.12f}); pivots equal V0 (error {pv:.0e}); "
               f"gradient count: <= 3 corner plaquettes through a link, pivot Jacobian 1/2 per path (k <= 2 paths), so |grad| <= {gc:.0f} sin p per link")

def check_torus(C):
    v = C.v; rng = np.random.default_rng(3)
    H, nf = F.build(4, 0.0, sparse_out=True); Ci = np.linalg.inv(H.toarray())
    V = C.coarse_field(1e-2, 1e-6, rng); p = C.coarse_plaq(V); X = np.array([logq(w) for w in V])
    Uf = C.ref(V); b0 = np.zeros((v.nf, 3)); one = np.zeros((v.nf, 4)); one[:, 0] = 1
    g = C.grad(b0, Uf, X); gold = C.grad(b0, one, X)
    u = b0.copy()
    for it in range(5):
        Fg = C.grad(u, Uf, X); u = u - (Ci @ Fg).reshape(-1, 3)
    res = np.abs(C.grad(u, Uf, X)).max()
    om = ang(C.plaqs(C.links(u[None].astype(complex), Uf, X[None]))).max()
    ok = np.abs(g).max() < 6*p and np.abs(gold).max() > 1e3*np.abs(g).max() and res < 0.05*np.abs(g).max()
    report(ok, f"4^4 torus, exact fiber action, coarse field with pure-gauge part 1e-2 and p = {p:.2e} (|X| {np.abs(X).max():.1e}): gradient "
               f"{np.abs(g).max()/p:.2f} p at the covariant reference, {np.abs(gold).max()/np.abs(X).max():.0f} |X| at #157's reference; "
               f"Newton (5 steps, residual {res/np.abs(g).max():.1e} of the start): |u*| {np.linalg.norm(u, axis=1).max()/p:.2f} p, "
               f"omega {om/p:.2f} p")

# ---------------- 3. linear response by exact kernels ----------------
def check_linear():
    N = FL.N; NP = len(FL.ROWS); DC = FL.DC; OFF = FL.OFF.astype(int)
    rows = [(x, mu, nu) for x in FL.K80.BITS for mu, nu in itertools.combinations(range(4), 2)]
    corner = [i for i, (x, mu, nu) in enumerate(rows) if x[mu] == 1 and x[nu] == 1]
    def grid(ker, n, shape):
        A = np.zeros((n, n, n, n) + shape)
        for t, M in ker.items(): A[tuple(c % n for c in t)] += M
        return A
    sym = lambda A, n: np.fft.ifftn(A, axes=(0, 1, 2, 3))*n**4          # X(k) = sum_t X_t e^{ikt}
    kern = lambda S, n: np.fft.fftn(S, axes=(0, 1, 2, 3)).real/n**4
    rowsum = lambda K: np.abs(K).sum((0, 1, 2, 3)).sum(-1).max()
    Dk = {tuple(o): DC[i] for i, o in enumerate(OFF)}
    Hker = {}
    for a, Da in Dk.items():
        for b, Db in Dk.items():
            t = tuple(np.array(b) - np.array(a)); Hker[t] = Hker.get(t, 0) + Da.T@Db
    n = 12; Gs = np.linalg.inv(sym(grid(Hker, n, (N, N)), n)); G = kern(Gs, n); del Gs     # #157's G~, n = 12, range 4
    Gt = {t: G[tuple(c % n for c in t)].copy() for t in itertools.product(range(-4, 5), repeat=4)}; del G
    gG = np.abs(np.array(list(Gt.values()))).sum(0).sum(1).max()
    n = 14                                                                                  # all products below have range <= 6 < 7
    E = np.zeros((NP, len(corner))); E[corner, np.arange(len(corner))] = 1
    Ds = sym(grid(Dk, n, (NP, N)), n); Gs = sym(grid(Gt, n, (N, N)), n); Hs = sym(grid(Hker, n, (N, N)), n)
    Rs = (np.eye(N)[None] - Gs.reshape(-1, N, N)@Hs.reshape(-1, N, N)).reshape(Gs.shape); del Hs
    r = rowsum(kern(Rs, n))
    DtE = np.conj(np.swapaxes(Ds, -1, -2))@E; ag = rowsum(kern(DtE, n))
    A1 = Gs@DtE; a1 = rowsum(kern(A1, n))
    A2 = E[None, None, None, None] - Ds@A1; a2 = rowsum(kern(A2, n)); del A1, A2, Gs
    A3 = Ds@Rs; del Rs; a3 = rowsum(kern(A3, n)); del A3
    dn = rowsum(kern(Ds, n))
    Hi = np.linalg.inv(sym(grid(Hker, n, (N, N)), n)); U = Hi@DtE; del Hi
    tu = rowsum(kern(U, n)); W = E[None, None, None, None] - Ds@U; del U; tw = rowsum(kern(W, n)); del W, Ds, DtE
    au = a1/(1 - r); aw = a2 + a3*au
    report(abs(gG - 22.2375) < 1e-3 and abs(r - 0.1104) < 1e-4 and abs(ag - 6) < 1e-9 and au < 3.5 and aw < 5.5,
           f"linear response (exact finite-range kernels, #157's G~ with ||G~|| {gG:.4f}, ||R|| {r:.4f}): ||D*E|| = {ag:.3f} (= the count), "
           f"||G~ D*E|| {a1:.4f}, ||E - D G~ D*E|| {a2:.4f}, ||D R|| {a3:.4f}, ||D|| {dn:.1f}; so |u_lin| <= {au:.4f} p and "
           f"omega_lin <= {aw:.4f} p per link / plaquette (Euclidean, any corner data with |c| <= p). True values with H0^-1 on the 14^4 "
           f"block torus: {tu:.4f} and {tw:.4f}")
    return ag, au, aw, dn

# ---------------- 4. nonlinear remainder ----------------
S_, CG, CH, L3 = 24.997, 603.0, 3.756e4, 6.81e4   # #157: certified ||H0^-1||_inf, majorant constants (per component)
J2 = 1100.0                                      # plaquette second-derivative row sum (estimate: product rule, 30^2 + pivot terms)
def pieces(p, ag, au, aw, dn):
    """Lemma CC's local axial frame: coarse links <= 18 p, reference fiber coordinates <= 18 p (#157 coordinates).
    u* - u_lin = -H0^-1 [(g_ref - D*E c) + (H(ref) - H0) u* + R2(u*)]; Hessian change sqrt3 (c_H + L) 18 p."""
    xi = 18*p; dH = math.sqrt(3)*(CH + L3)*xi; us = au*p
    for _ in range(60):
        d = S_*(ag*J2*xi*p + dH*us + math.sqrt(3)*L3/2*us*us); us = au*p + d
        if us > 1e-3: return dict(xi=xi, us=math.inf, d=math.inf, om=math.inf, ust=math.inf, kap=math.inf)   # outside #157's ball
    om = aw*p + dn*d + J2*xi*us + J2*us*us/2
    return dict(xi=xi, us=us, d=d, om=om, ust=xi + us, kap=S_*(dH + math.sqrt(3)*L3*us))
def check_remainder(lin):
    rows = [(p, pieces(p, *lin)) for p in (1e-11, 5e-11, 1e-10)]
    ok = all(q['kap'] < 0.02 and q['om'] < 7*p for p, q in rows)
    report(ok, "nonlinear remainder (#157's constants in the local frame; J2 = 1100 an estimate): " + "; ".join(
        f"p {p:.0e}: |u* - u_lin| {q['d']/p:.3f} p, |u*| {q['us']/p:.2f} p, omega {q['om']/p:.2f} p, Newton contraction {q['kap']:.1e}"
        for p, q in rows))

# ---------------- 5. #162's route ----------------
def check_route(lin):
    import check_fiber_case_a_radius_20261216 as CA
    LC, BR = CA.LC, CA.BR; LC.patch(); MI, S = LC.MI, LC.S
    p0 = 3e-10; q0 = pieces(p0, *lin); K = BR.check_constants(q0['xi'], q0['ust']); ga = CA.lemma_G(K, q0['ust'])
    def at(lb, r, pf, SG):
        eta = r['rc']/math.sqrt(10**lb)
        if pf*eta > p0: return False, None, None
        q = pieces(pf*eta, *lin); shareG = 0.0
        for it in range(4):
            c = CA.costs(q['xi'], q['om'], q['ust'], K, eta, shareG)
            shareG = c['CB']*BR.NC_96*math.sqrt(3)*ga/math.sqrt(10**lb)/r['rc']
        ok = (c['netA'] >= eta**2/c['CB'] and c['dBB'] < 0.01 and shareG < SG and c['nl'] < 0.01 and r['logb'] <= lb
              and q['kap'] < 0.5 and pf*eta <= p0)
        return ok, c, dict(lb=lb, lr=r['logb'], om=q['om'], keptA=c['keptA'], dBB=c['dBB'], C=c['Ceff'], sG=shareG)
    out = {}
    for pf in (1.0, 29*math.sqrt(3)):
        for SG in (0.05, 0.5):
            for R, nm in ((0.0345, 'flat'), (0.0345/math.sqrt(2), 'twisted')):
                C = 6.566
                for rnd in range(6):
                    base = S.C_bad; S.C_bad = C; r = MI.route_dt(0.04, 0.0, R)[0]; S.C_bad = base
                    lo, hi = 25.0, 45.0
                    for _ in range(40):
                        m = (lo + hi)/2
                        if at(m, r, pf, SG)[0]: hi = m
                        else: lo = m
                    ok, c, info = at(hi, r, pf, SG)
                    if abs(c['Ceff'] - C) < 1e-4*C: break
                    C = c['Ceff']
                out[(pf, SG, nm)] = (ok, info)
    good = all(o for o, _ in out.values())
    f = lambda k: out[k][1]
    report(good and f((1.0, 0.05, 'twisted'))['lb'] < 37.65,
           "#162's route with omega(p), |u*|(p), coarse links 18 p (self-consistent C_bad, eta = rho_c/sqrt(beta)): " + "; ".join(
           f"p <= {pf:.1f} eta, Lemma G share <= {SG}: 10^{f((pf, SG, 'flat'))['lb']:.2f} flat / 10^{f((pf, SG, 'twisted'))['lb']:.2f} twisted "
           f"(KP route 10^{f((pf, SG, 'twisted'))['lr']:.2f}, C_bad {f((pf, SG, 'twisted'))['C']:.2f}, omega {f((pf, SG, 'twisted'))['om']:.1e}, "
           f"kept Case A {f((pf, SG, 'twisted'))['keptA']:.3f}, Case B {f((pf, SG, 'twisted'))['dBB']:.1e}, Lemma G {f((pf, SG, 'twisted'))['sG']:.3f})"
           for pf in (1.0, 29*math.sqrt(3)) for SG in (0.05, 0.5))
           + ". #165: 10^39.11 (p <= eta) / 10^42.52; #162 (c_b = 10 guess): 10^37.65")
    return out

if __name__ == "__main__":
    t0 = time.time()
    C = Cov(); check_structure(C); check_torus(C); del C
    lin = check_linear()
    check_remainder(lin)
    check_route(lin)
    print(f"\n{'ALL PASS' if not FAIL else str(len(FAIL)) + ' FAIL'}  ({time.time() - t0:.0f} s)")
    sys.exit(1 if FAIL else 0)
