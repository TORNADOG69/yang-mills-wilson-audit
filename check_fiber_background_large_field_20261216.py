"""Checker for Fiber-Background-Large-Field-2026-12-16.md: #155's F4 and F5 at a coarse background x != 0.
1. Real-space linearization (scalar, flat, color-diagonal): fine curl A of the fiber with pivots solved, and JQ, the fine
   curvature of the coarse field entering through the pivots. A^T A = #78's build exactly.
2. Proved on Z^4 (FFT, double precision): the l_inf certificate for H = A^T A again from this symbol (same as #157), and
   l_inf bounds for the linear minimizer map u1 = -H^-1 A^T JQ x and the curvature map T = (I - A H^-1 A^T) JQ, via
   T = T~ - A (I - R)^-1 R G~ A^T JQ with T~ = JQ - A G~ A^T JQ of finite range computed exactly.
3. Checked on the 4^4-block torus: true l_inf norms of both maps, and T kills coarse gauge fields.
4. Checked with the exact fiber action (complex quaternions, #157's Vec) on 2^4 blocks: Newton minimizer at a random coarse
   field; its fine plaquettes agree with T x to second order.
5. F4 at x (proved): the cubic remainder of the action around u*(x) is within 1 + 4e-5 of the flat one (majorant tails).
6. F5 at x (proved constants): local convexity radius, minimizer curvature omega, tier-2 ratio eps2/omega >= 88.2.
7. Tier-1 action bound per bad block from local convexity, and the one-step threshold rerun with it (assumes the
   bound enters #96 as #93's did, which is open: note section 4.4).
Run: python3 check_fiber_background_large_field_20261216.py   (numpy/scipy, about 5 minutes, about 9 GB RAM)."""
import sys, os, math, time, itertools
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sla
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check_fiber_background_minimizer_20261216 as M
import check_flat_harmonic_parity_20261213 as F
FAIL = []
def report(ok, msg):
    print(("PASS " if ok else "FAIL ") + msg); sys.stdout.flush()
    if not ok: FAIL.append(msg)
LAM1 = 0.1047        # #151 proved flat floor
S_CERT = 24.997      # #157 line 1 (re-derived in line 2 here)

# ---------------- 1. real-space scalar linearization ----------------
class RS:
    def __init__(s, L):
        s.L = L; sites = list(itertools.product(range(L), repeat=4)); sid = {x: i for i, x in enumerate(sites)}
        lid = lambda x, m: 4*sid[tuple(c % L for c in x)] + m
        add = lambda x, m, k=1: tuple(c + (k if i == m else 0) for i, c in enumerate(x))
        nl = 4*len(sites); tree, pivot = set(), {}
        for Y in itertools.product(range(0, L, 2), repeat=4):
            for r in itertools.product(range(2), repeat=4):
                x = tuple(Y[i] + r[i] for i in range(4))
                for i in range(4):
                    if r[i] == 0 and sum(r[i+1:]) == 0: tree.add(lid(x, i))
            for m in range(4): pivot[(Y, m)] = lid(add(Y, m), m)
        piv = set(pivot.values()); fiber = [l for l in range(nl) if l not in tree and l not in piv]; col = {l: k for k, l in enumerate(fiber)}
        def comb(Y, r):
            out, x = [], Y
            for i in range(4):
                if r[i]: out.append(lid(x, i)); x = add(x, i)
            return out
        Pm = sp.lil_matrix((nl, len(fiber))); Qm = sp.lil_matrix((nl, len(pivot))); edges = list(pivot.keys())
        for l in fiber: Pm[l, col[l]] = 1
        for ei, (Y, m) in enumerate(edges):       # block spin tangent x_e = (1/16) sum over the 16 paths of the link tangents
            p = pivot[(Y, m)]; acc = {}
            for r in itertools.product(range(2), repeat=4):
                x = tuple(Y[i] + r[i] for i in range(4)); Y2 = add(Y, m, 2)
                path = [(l, 1) for l in comb(Y, r)] + [(lid(x, m), 1), (lid(add(x, m), m), 1)] + [(l, -1) for l in reversed(comb(Y2, r))]
                for l, sg in path: acc[l] = acc.get(l, 0) + sg/16
            w0 = acc[p]; Qm[p, ei] = 1/w0
            for l, w in acc.items():
                if l != p and l not in tree: Pm[p, col[l]] += -w/w0
        J = sp.lil_matrix((6*len(sites), nl)); prow = []
        for x in sites:
            for m, nu in itertools.combinations(range(4), 2):
                q = len(prow); J[q, lid(x, m)] += 1; J[q, lid(add(x, m), nu)] += 1; J[q, lid(add(x, nu), m)] -= 1; J[q, lid(x, nu)] -= 1
                prow.append((x, m, nu))
        J = J.tocsr(); s.Pm = Pm.tocsr(); s.Qm = Qm.tocsr(); s.A = (J @ s.Pm).tocsc(); s.JQ = (J @ s.Qm).tocsc(); s.piv = sorted(piv)
        s.sites, s.fiber, s.edges, s.prow, s.lid = sites, fiber, edges, prow, lid
        s.add = add
def check_realspace():
    out = {}
    for L in (4, 8):
        s = RS(L); H = (s.A.T @ s.A).tocsc(); Hb, _ = F.build(L, 0.0, sparse_out=True)
        out[L] = (s, abs(H - Hb[0::3, 0::3]).max())
    s = out[8][0]
    aA = abs(s.A).sum(1).max(); aQ = abs(s.JQ).sum(1).max(); aP = abs(s.Pm[s.piv]).sum(1).max()
    aH = abs((s.A.T @ s.A).tocsr()).sum(1).max()
    report(out[4][1] < 1e-12 and out[8][1] < 1e-12, f"real-space scalar linearization: A^T A = #78's build (color 0) exactly on 4^4 and 8^4 "
           f"(max diff {max(out[4][1], out[8][1]):.0e}); l_inf row sums ||A|| = {aA:.1f}, ||JQ|| = {aQ:.1f}, ||H|| = {aH:.1f}, "
           f"pivot rows of the fiber-to-pivot map {aP:.1f}")
    return out[4][0], out[8][0], aA, aP

# ---------------- 2. Z^4 certificates by FFT ----------------
def kernels(s):
    blk = lambda x: tuple(c//2 for c in x)
    ploc = [(blk(x), (tuple(c % 2 for c in x), m, nu)) for (x, m, nu) in s.prow]
    pkeys = sorted({v[1] for v in ploc}); pidx = {k: j for j, k in enumerate(pkeys)}
    f0 = [l for l in s.fiber if blk(s.sites[l//4]) == (0, 0, 0, 0)]; e0 = [i for i, (Y, m) in enumerate(s.edges) if Y == (0, 0, 0, 0)]
    col = {l: k for k, l in enumerate(s.fiber)}
    def extract(Mat, cols):
        K = {}
        for j, c in enumerate(cols):
            cv = Mat[:, c].tocoo()
            for i, v in zip(cv.row, cv.data):
                b, k = ploc[i]; t = tuple(((x + 1) % 4) - 1 for x in b)
                K.setdefault(t, np.zeros((len(pkeys), len(cols))))[pidx[k], j] += v
        return K
    return extract(s.A, [col[l] for l in f0]), extract(s.JQ, e0), f0, e0
def sym(K, n, shape):
    X = np.zeros((n, n, n, n) + shape, complex)
    for t, v in K.items(): X[tuple(x % n for x in t)] += v
    return np.fft.fftn(X, axes=(0, 1, 2, 3))
kern = lambda Xk: np.fft.ifftn(Xk, axes=(0, 1, 2, 3))
def signed(n): i = np.arange(n); return (i + n//2) % n - n//2
def rowsum(Kt): return np.abs(Kt).sum((0, 1, 2, 3)).sum(-1).max()
def check_z4(s, aA):
    AK, QK, f0, e0 = kernels(s); N = len(f0)
    n, rho = 12, 4
    Ak = sym(AK, n, (96, N)); Hk = np.einsum('...pi,...pj->...ij', Ak.conj(), Ak); del Ak
    Gt = kern(np.linalg.inv(Hk)); a_ = np.abs(signed(n))
    mask = np.maximum(np.maximum(a_[:, None, None, None], a_[None, :, None, None]), np.maximum(a_[None, None, :, None], a_[None, None, None, :])) <= rho
    Gt *= mask[..., None, None]; imG = np.abs(Gt.imag).max(); Gt = Gt.real
    Gk2 = np.fft.fftn(Gt, axes=(0, 1, 2, 3)); I = np.eye(N)
    rl = rowsum(kern(I - Gk2 @ Hk).real); rr = rowsum(kern(I - Hk @ Gk2).real); gG = rowsum(Gt); S = gG/(1 - rl)
    sg = signed(n); Gker = {tuple(int(sg[i]) for i in t): Gt[tuple(t)].copy() for t in np.argwhere(mask)}
    del Hk, Gk2, Gt
    n = 16
    Gk = sym(Gker, n, (N, N)); Ak = sym(AK, n, (96, N)); Qk = sym(QK, n, (96, 4))
    Ck = Gk @ (np.swapaxes(Ak.conj(), -1, -2) @ Qk); del Gk
    Tt = kern(Qk - Ak @ Ck).real; Ct = kern(Ck).real; del Ak
    ss = signed(n); nz = np.argwhere(np.abs(Tt).max((-1, -2)) > 1e-12); rngT = max(np.abs(ss[t]).max() for t in nz)
    tT = rowsum(Tt); cC = rowsum(Ct); q = rl/(1 - rl)
    Tb = tT + aA*q*cC; Ub = cC/(1 - rl)
    report(rl < 1 and rr < 1 and imG < 1e-10 and rngT <= 7 and S <= S_CERT,
           f"Z^4 (FFT): certificate from this symbol ||G~|| {gG:.4f}, left/right remainders {rl:.4f}/{rr:.4f}, ||H^-1||_inf <= {S:.4f}; "
           f"T~ has range {rngT} (< 8), ||T~|| {tT:.4f}, ||G~ A^T JQ|| {cC:.4f}; so ||u1 map||_inf <= {Ub:.3f} and "
           f"||T||_inf <= {tT:.3f} + {aA:.0f} x {q:.4f} x {cC:.3f} = {Tb:.3f}")
    return Tb, Ub

# ---------------- 3. torus: true norms and gauge invariance ----------------
def check_torus(s):
    A, JQ = s.A, s.JQ; H = (A.T @ A).tocsc(); lu = sla.splu(H)
    e0 = [i for i, (Y, m) in enumerate(s.edges) if Y == (0, 0, 0, 0)]
    B = (A.T @ JQ[:, e0]).toarray(); U1 = -lu.solve(B); T = JQ[:, e0].toarray() + A @ U1
    # translation invariance: row sums over all edges = column-block sums of |kernel| (per local row type)
    def rs(Mat, rowkey):
        acc = {}
        for i in range(Mat.shape[0]):
            k = rowkey(i); acc[k] = acc.get(k, 0) + np.abs(Mat[i]).sum()
        return max(acc.values())
    tr = rs(T, lambda i: (tuple(c % 2 for c in s.prow[i][0]), s.prow[i][1], s.prow[i][2]))
    ur = rs(U1, lambda i: (tuple(c % 2 for c in s.sites[s.fiber[i]//4]), s.fiber[i] % 4))
    # coarse gauge field: lambda at block Y0 = 0 -> x_e = +1 on edges ending at 0, -1 on edges starting there
    bl = list(itertools.product(range(0, s.L, 2), repeat=4)); lam = {Y: 0.0 for Y in bl}; lam[(0, 0, 0, 0)] = 1.0
    xg = np.array([lam[tuple(c % s.L for c in s.add(Y, m, 2))] - lam[Y] for (Y, m) in s.edges])
    Bg = A.T @ (JQ @ xg); Tg = JQ @ xg - A @ lu.solve(Bg)
    report(abs(Tg).max() < 1e-10 and tr < 10 and ur < 10, f"4^4-block torus: true ||u1 map||_inf = {ur:.3f}, true ||T||_inf = {tr:.3f}; "
           f"T on a coarse gauge field = {abs(Tg).max():.0e}")
    return tr

# ---------------- 4. exact action: minimizer plaquettes vs T x ----------------
def check_exact(s4):
    v = M.Vec(4); rng = np.random.default_rng(11); t = 1e-4
    X = t*rng.uniform(-1, 1, (len(v.edges), 3)); a = np.zeros((v.nf, 3))
    H, _ = F.build(4, 0.0, sparse_out=True); lu = sla.splu(H.tocsc())
    g = v.grad(a, X)
    for _ in range(3): a = a - lu.solve(g).reshape(-1, 3); g = v.grad(a, X)
    U = v.links(a[None].astype(complex), X[None])[0]; pr = None
    for k in range(4):
        gg = U[v.ql[:, k]]; gg = np.where((v.qs[:, k] < 0)[:, None], gg*M.CONJ, gg); pr = gg if pr is None else M.qmulv(pr, gg)
    W = pr[:, 1:].real                                   # vector part = Lie coordinate to first order
    # linear prediction on the same 4^4 torus, plaquette order matched through the links
    A, JQ = s4.A, s4.JQ; Hs = (A.T @ A).tocsc(); lus = sla.splu(Hs)
    Tx = np.stack([JQ @ X[:, c] - A @ lus.solve(A.T @ (JQ @ X[:, c])) for c in range(3)], 1)
    key = {(s4.lid(x, m), s4.lid(x, nu)): i for i, (x, m, nu) in enumerate(s4.prow)}
    order = [key[(pl[0][0], pl[3][0])] for pl in v.lat.plaq]
    err = np.abs(W - Tx[order]).max(); sc = np.abs(Tx).max()
    report(err < 1e-3*sc and np.abs(g).max() < 1e-12, f"exact action on 2^4 blocks, random coarse field |x| {t:.0e}: Newton residual {np.abs(g).max():.0e}; "
           f"minimizer fine plaquettes = T x to {err:.1e} (|T x| up to {sc:.1e}, second order)")

# ---------------- 5, 6. F4 and F5 at a background ----------------
def check_majorant_side(Tb, Ub, aA):
    st = M.Struct(8); blk, bpp, bnp = M.block_tables(st)
    PP = [P for P in st.pp if P['sup'] & set(blk)]; NP = [P for P in st.np_ if set(P['links']) & set(blk)]
    cg, cH = 603.0, 3.756e4                              # #157 line 4
    def J(P, r, xi, pp=True): return M.plaq_maj(P, None, r, r, xi, st.fib) if pp else M.np_maj(P, None, r, r)
    # F4: tails
    def tail(P, R, d, xi, pp):
        J0 = J(P, d, xi, pp); h0, h1, h2 = J0[0, 0], J0[1, 0] + J0[0, 1], J0[2, 0] + J0[1, 1] + J0[0, 2]
        return J(P, d + R, xi, pp)[0, 0] - h0 - h1*R - h2*R*R
    res = []
    for xi in (1.8e-12, 3.0e-12, 4.0e-12):
        Sx = S_CERT/(1 - S_CERT*cH*xi); ust = 2*Sx*cg*xi    # #157 bound on |u*|
        rat = max(sum(tail(P, R, ust, xi, 1) for P in PP)/sum(tail(P, R, 0, 0, 1) for P in PP) for R in (0.01, 0.02))
        # convexity radius: Hessian change row sum dH(r) <= LAM1/2 on ||u||_inf <= r (r includes |u*|)
        def dH(r):
            return max(sum(M.rowvals(M.plaq_maj(P, l, r, r, xi, st.fib))[1] - M.rowvals(M.plaq_maj(P, l, 0, 0, 0.0, st.fib))[1] for P in bpp[l])
                       + sum(M.rowvals(M.np_maj(P, l, r, r))[1] - M.rowvals(M.np_maj(P, l, 0, 0))[1] for P in bnp[l]) for l in blk)
        lo, hi = 0.0, 1e-4
        for _ in range(40):
            m = (lo + hi)/2
            if dH(m) <= LAM1/2: lo = m
            else: hi = m
        rconv = lo - ust
        # minimizer curvature: |W_p - 1| <= sqrt3 (||T|| xi + ||A|| |e|) + R2, e = u* - u1 (Kantorovich from u1)
        r1 = Ub*xi*1.001
        # order >= 2 part of phi(lam) = majorant at (lam r, lam xi): phi has nonnegative Taylor coefficients in lam, so with
        # D = phi(Lam) - phi(0), d = (phi(h) - phi(0))/h >= phi'(0) and rem(h) <= (h/Lam)^2 rem(Lam):
        # rem(1) <= rem(Lam)/Lam^2 <= (D - Lam d)/((1 - h/Lam) Lam^2). Large Lam avoids cancellation at r ~ 1e-11.
        def ord2(f, r, x, Lam=1e8, h=1e4):
            f0 = f(0, 0); D = f(Lam*r, Lam*x) - f0; d = (f(h*r, h*x) - f0)/h
            return max(D - Lam*d, 0.0)/((1 - h/Lam)*Lam*Lam)
        Nn = max(sum(ord2(lambda r, x: M.rowvals(M.plaq_maj(P, l, r, r, x, st.fib))[0], r1, xi) for P in bpp[l])
                 + sum(ord2(lambda r, x: M.rowvals(M.np_maj(P, l, r, r))[0], r1, 0) for P in bnp[l]) for l in blk)
        e = 2*Sx*Nn; rs_ = r1 + e
        R2 = max(ord2(lambda r, x: J(P, r, x)[0, 0], rs_, xi) for P in PP)
        om = math.sqrt(3)*(Tb*xi + aA*e) + R2
        eps2 = 0.99*(rconv - math.sqrt(3)*ust)/12
        # tier 1: |rem_p| <= kappa |Delta|_inf, kappa = J01(r_conv + |u*|) - J01(0) over pivot plaquettes
        kap = max(J(P, rconv + ust, xi)[0, 1] - J(P, 0, 0)[0, 1] for P in PP)
        res.append((xi, rat, rconv, ust, e, om, eps2, kap))
    ok = res[0][6] >= 88.2*res[0][5] and res[0][4] >= 0 and all(r[7] < 1 for r in res)
    xi, rat, rconv, ust, e, om, eps2, kap = res[0]
    report(all(r[1] < 1 + 1e-4 for r in res), f"F4 at x: cubic-remainder tails around u*(x) within x{max(r[1] for r in res):.6f} of flat "
           f"(R = 0.01, 0.02; |x| up to {res[-1][0]:.1e})")
    report(ok, "F5 at x: " + "; ".join(f"|x| {r[0]:.1e}: r_conv {r[2]:.3e}, |u*| <= {r[3]:.1e}, |u* - u1| <= {r[4]:.1e}, "
           f"omega <= {r[5]:.2e}, eps2 {r[6]:.3e} = {r[6]/r[5]:.0f} omega (need 88.2), kappa {r[7]:.1e}" for r in res)
           + " (the needed radius is 1.8e-12): tier-2 cost per bad block beta (eps2^2 - 7776 omega^2)/2 > 0")
    return res

def check_tier1(aP, res):
    """Tier 1 (every fiber coordinate within r_conv of u*): S - S* >= (lam1/4)|u - u*|_2^2 by local convexity. A block is
    tier-1 bad if one of its fiber coordinates moves by more than eta/(aP + 1); good blocks then have fiber and pivot links
    within eta of the background (pivot Lipschitz aP + nonlinear < aP + 1 on the ball). Distinct blocks own distinct fiber
    coordinates, so the cost is beta lam1 eta^2/(4 (aP+1)^2) per bad block, against #93's beta eta^2/576. The one-step
    route (#155's twisted delta 0.04, tau 0 choice) is rerun with C_bad scaled by that ratio."""
    import check_fiber_multistep_interface_20261216 as MI
    Sm = MI.S; base = Sm.C_bad; c1 = 4*(aP + 1)**2/LAM1; f = c1/576
    piv_nl = max(r[7] for r in res)   # increment of the pivot's Lipschitz constant on the ball: the pivot majorant is a
                                      # nonnegative part of each pivot plaquette's majorant, so kappa (line 6) bounds it
    out = []
    for ff in (1.0, f):
        Sm.C_bad = base*ff
        a = MI.route_dt(0.04, 0.0, 0.0345)[0]; b = MI.route_dt(0.04, 0.0, 0.0345/math.sqrt(2))[0]
        out.append((a['logb'], b['logb'], b['rc']))
    Sm.C_bad = base
    xi_need = 10*out[1][2]/math.sqrt(10**out[1][1])     # #157 line 8: c_b rho_c/sqrt(beta), c_b = 10
    report(abs(out[0][1] - 41.47) < 0.01 and piv_nl < 1 and xi_need < 9.73e-12,
           f"tier 1: cost beta eta^2/{c1:.0f} per bad block (#93 flat: /576, ratio {f:.2f}); one step reruns at 10^{out[0][0]:.2f} / 10^{out[0][1]:.2f} "
           f"-> 10^{out[1][0]:.2f} flat / 10^{out[1][1]:.2f} twisted (rho_c {out[0][2]:.3g} -> {out[1][2]:.3g}); needed coarse radius there "
           f"{xi_need:.2e} < 9.73e-12 (#157)")

def main():
    t0 = time.time()
    s4, s8, aA, aP = check_realspace()
    Tb, Ub = check_z4(s8, aA)
    check_torus(s8)
    check_exact(s4)
    res = check_majorant_side(Tb, Ub, aA)
    check_tier1(aP, res)
    print(f"{'ALL PASS' if not FAIL else 'FAILURES: ' + str(len(FAIL))}  ({time.time() - t0:.0f} s)")
if __name__ == '__main__':
    main()
