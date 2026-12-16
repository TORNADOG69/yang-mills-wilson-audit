"""Checker for Fiber-Background-Minimizer-2026-12-16.md: the fiber step at a non-flat coarse background (Gaussian level of #155's O1).
1. Structure (8^4): every fiber link lies in the support of at most 13 pivot plaquettes and 6 plain ones; a pivot plaquette
   has <= 2 pivots, <= 2 fiber links and a support of <= 42 fiber links spanning <= 1.5 blocks.
2. Majorants (proved): coefficient-l1 majorant series for every plaquette as a function of (fiber coords, coarse coords),
   through #92's closed-form pivot. Row-sum constants c_g (gradient at u = 0 per unit coarse field), c_H (Hessian change per
   unit coarse field) and L (third-derivative row sum) from two-variable jets, exact, no Cauchy loss.
3. Minimizer lemma (proved given an l_inf bound S on the flat fiber covariance): simplified Newton converges for
   ||x||_inf <= r_M, the minimizer is analytic in x, and the (weighted) floor at it stays >= half. r_M with the proved
   S = 1.35e5 (#148 Lemma CS at #154's constants) and with S = 20 (true value on 4^4, line 4).
4. Checked on the 4^4 torus with the exact fiber action (complex-step gradients): true c_g, true l_inf norm of H0^-1,
   true quadratic residual of the linear-response minimizer, Newton convergence.
Run: python3 check_fiber_background_minimizer_20261216.py   (numpy/scipy, about 2-3 minutes). Imports #78, #92, #154 checkers."""
import sys, os, math, time, itertools
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check_fiber_pivot_analyticity_20261213 as PA
import check_flat_harmonic_parity_20261213 as F
FAIL = []
def report(ok, msg):
    print(("PASS " if ok else "FAIL ") + msg); sys.stdout.flush()
    if not ok: FAIL.append(msg)

# ---------------- vectorized exact fiber action (complex quaternions) ----------------
CONJ = np.array([1,-1,-1,-1])
def qmulv(a, b):
    a0,a1,a2,a3 = a[...,0],a[...,1],a[...,2],a[...,3]; b0,b1,b2,b3 = b[...,0],b[...,1],b[...,2],b[...,3]
    return np.stack([a0*b0-a1*b1-a2*b2-a3*b3, a0*b1+a1*b0+a2*b3-a3*b2, a0*b2-a1*b3+a2*b0+a3*b1, a0*b3+a1*b2-a2*b1+a3*b0], -1)
def qexpv(v):
    s2 = np.sum(v*v, -1); s = np.sqrt(s2.astype(complex))
    small = np.abs(s) < 1e-8
    c = np.where(small, 1 - s2/2 + s2*s2/24, np.cos(s)); sn = np.where(small, 1 - s2/6 + s2*s2/120, np.sin(s)/np.where(small, 1, s))
    return np.concatenate([c[...,None], sn[...,None]*v], -1)
class Vec:
    def __init__(s, L):
        s.lat = lat = PA.Lat(L, 0.0); s.nl = len(lat.U0); s.ID = s.nl     # extra identity link
        s.fiber = np.array(lat.fiber); s.nf = len(s.fiber)
        s.edges = list(lat.pivot.keys()); s.pidx = np.array([lat.pivot[e] for e in s.edges])
        s.tree = np.array(sorted(lat.tree))
        # 14 non-pivot paths per edge, padded
        P = []
        for e in s.edges:
            p = lat.pivot[e]; rows = []
            for pa in lat.paths[e]:
                if any(l == p for l, _ in pa): continue
                rows.append(pa)
            assert len(rows) == 14; P.append(rows)
        ml = max(len(pa) for r in P for pa in r)
        s.pl = np.full((len(P), 14, ml), s.ID); s.ps = np.ones((len(P), 14, ml), int)
        for i, r in enumerate(P):
            for j, pa in enumerate(r):
                for k, (l, sg) in enumerate(pa): s.pl[i, j, k] = l; s.ps[i, j, k] = sg
        s.ql = np.array([[l for l, _ in pl] for pl in lat.plaq]); s.qs = np.array([[sg for _, sg in pl] for pl in lat.plaq])
        s.Ut = np.array([lat.lid(Y, m) for (Y, m) in s.edges])
    def links(s, a, X):
        """a: (B, nf, 3) fiber coords, X: (B, nE, 3) coarse coords -> U (B, nl+1, 4), with pivots solved (+ root)"""
        B = a.shape[0]
        U = np.zeros((B, s.nl + 1, 4), complex); U[..., 0] = 1
        U[:, s.fiber] = qexpv(a)                      # U0 = 1 at flat
        V0 = qexpv(X)                                 # coarse background V0 = exp(X) (Vt = 1 at flat)
        prod = np.zeros((B, len(s.edges), 14, 4), complex); prod[..., 0] = 1
        for k in range(s.pl.shape[2]):
            g = U[:, s.pl[:, :, k]]; g = np.where((s.ps[:, :, k] < 0)[None, :, :, None], g*CONJ, g)
            prod = qmulv(prod, g)
        A = prod.sum(2)                               # a = sum of the 14 paths
        ap = qmulv(V0*CONJ, A)                        # a' = V0^-1 a
        D = 4 - np.sum(ap[..., 1:]*ap[..., 1:], -1)
        x = ap[..., 0] + np.sqrt(D)
        Q = -ap; Q[..., 0] += x; Q = Q/2
        Utq = U[:, s.Ut]
        U[:, s.pidx] = qmulv(Utq*CONJ, qmulv(V0, Q))
        return U
    def plaq_S(s, U):
        pr = None
        for k in range(4):
            g = U[:, s.ql[:, k]]; g = np.where((s.qs[:, k] < 0)[None, :, None], g*CONJ, g)
            pr = g if pr is None else qmulv(pr, g)
        return 1 - pr[..., 0]
    def action(s, a, X): return s.plaq_S(s.links(a, X)).sum(-1)
    def grad(s, a, X, chunk=64, h=1e-30):
        """complex-step gradient of the (real) action at real a (nf,3), real X (nE,3)"""
        n = 3*s.nf; g = np.zeros(n)
        for c0 in range(0, n, chunk):
            idx = np.arange(c0, min(n, c0 + chunk)); B = len(idx)
            aa = np.repeat(a[None].astype(complex), B, 0); aa.reshape(B, -1)[np.arange(B), idx] += 1j*h
            g[idx] = s.action(aa, np.repeat(X[None], B, 0)).imag/h
        return g

# ---------------- majorant jets ----------------
# bivariate jets in (ds, dt), total degree <= 3; array J[a, b] = coeff of ds^a dt^b
DEG = 3
MASK = np.array([[1 if a + b <= DEG else 0 for b in range(DEG + 1)] for a in range(DEG + 1)], float)
def jc(c): J = np.zeros((DEG + 1, DEG + 1)); J[0, 0] = c; return J
def jmul(A, B):
    C = np.zeros_like(A)
    for a in range(DEG + 1):
        for b in range(DEG + 1 - a):
            if A[a, b] == 0: continue
            C[a:, b:] += A[a, b]*B[:DEG + 1 - a, :DEG + 1 - b]
    return C*MASK
def jfun(A, derivs):
    """f(A) for scalar f with derivatives derivs = [f(c), f'(c), f''(c), f'''(c)] at c = A[0,0]"""
    d = A.copy(); d[0, 0] = 0; out = jc(derivs[0]); p = jc(1.0)
    for k in range(1, DEG + 1):
        p = jmul(p, d); out = out + derivs[k]/math.factorial(k)*p
    return out
def jexp(A): e = math.exp(A[0, 0]); return jfun(A, [e]*4)
def jsqrt4m(A):   # 2 - sqrt(4 - A)  (nonnegative-coefficient majorant of sqrt(4 - z) - 2 composed)
    c = A[0, 0]; w = 4 - c; assert w > 0
    return jfun(A, [2 - math.sqrt(w), 0.5*w**-0.5, 0.25*w**-1.5, 0.375*w**-2.5])
def var(s0, t0):
    S = jc(s0); S[1, 0] = 1; T = jc(t0); T[0, 1] = 1; return S, T
class Struct:
    def __init__(s, L=8):
        s.lat = lat = PA.Lat(L, 0.0); s.fib = set(lat.fiber); s.piv_of = {p: e for e, p in lat.pivot.items()}
        s.tree = lat.tree
        s.pp = []; s.np_ = []
        for q, pl in enumerate(lat.plaq):
            ls = [l for l, _ in pl]; pv = [l for l in ls if l in s.piv_of]
            if pv:
                paths = {p: [[l for l, _ in pa if l in s.fib] for pa in lat.paths[s.piv_of[p]] if not any(l == p for l, _ in pa)] for p in pv}
                sup = set(l for l in ls if l in s.fib) | set(l for p in pv for pa in paths[p] for l in pa)
                s.pp.append(dict(links=ls, pv=pv, paths=paths, sup=sup))
            else:
                s.np_.append(dict(links=[l for l in ls if l in s.fib]))
def link_maj(l, i, S, T):
    """majorant jet of exp(a_l) - 1: 3 coords at t, or (if l is i's link) 2 at t and one at s"""
    return jexp(S + 2*T) - jc(1.0) if l == i else jexp(3*T) - jc(1.0)
def pivot_maj(paths, i, S, T, xi):
    A = jc(0.0)
    for pa in paths:
        pr = jc(1.0)
        for l in pa: pr = jmul(pr, jc(1.0) + link_maj(l, i, S, T))
        A = A + pr - jc(1.0)
    eps = math.exp(3*xi) - 1
    d = (1 + eps)*A + 14*eps*jc(1.0)
    Q = d + 0.5*jsqrt4m(jmul(d, d))
    return eps*(jc(1.0) + Q) + Q
def plaq_maj(P, i, s0, t0, xi, fib):
    S, T = var(s0, t0); out = jc(1.0)
    for l in P['links']:
        if l in P['pv']: out = jmul(out, jc(1.0) + pivot_maj(P['paths'][l], i, S, T, xi))
        elif l in fib: out = jmul(out, jc(1.0) + link_maj(l, i, S, T))
    return out - jc(1.0)
def np_maj(P, i, s0, t0):
    S, T = var(s0, t0); out = jc(1.0)
    for l in P['links']: out = jmul(out, jc(1.0) + link_maj(l, i, S, T))
    return out - jc(1.0)
def rowvals(J):
    """from jet G(s,t): g = d_s, row2 = d_s(d_s + d_t), row3 = d_s(d_s + d_t)^2 at the expansion point"""
    g = J[1, 0]; row2 = 2*J[2, 0] + J[1, 1]
    row3 = 6*J[3, 0] + 2*2*J[2, 1] + 2*J[1, 2]   # d_s(d_s^2 + 2 d_s d_t + d_t^2)
    return g, row2, row3

# ---------------- 1. structure ----------------
GS, EXT = 0.1, 1.5            # gamma_s per block (#153) and support extent in blocks (line 2)
LAM_S = 0.069                 # weighted floor (#153); a-units = #151's units (line 6 checks H0 = build exactly)
S_CERT = [25.0]                # replaced by line 1's certificate before the radius is computed
S_PROVED = 134824.7332772248  # #148 Lemma CS l_inf row sum of the flat fiber covariance at #154's constants (c.tail[0])
def check_structure(st):
    lat = st.lat; L = lat.L
    two = sum(1 for P in st.pp if len(P['pv']) == 2); maxpv = max(len(P['pv']) for P in st.pp)
    kf = max(sum(1 for l in P['links'] if l in st.fib) for P in st.pp); sup = max(len(P['sup']) for P in st.pp)
    Np, Nn = {}, {}
    for P in st.pp:
        for l in P['sup']: Np[l] = Np.get(l, 0) + 1
    for P in st.np_:
        for l in P['links']: Nn[l] = Nn.get(l, 0) + 1
    paths2 = max(len(pa) for P in st.pp for p in P['pv'] for pa in P['paths'][p])
    def ends(l):
        s = lat.sites[l//4]; return [np.array(s), np.array(lat.add(s, l % 4))]
    ext = 0
    for P in st.pp:
        pts = np.array([pt for l in P['sup'] | set(P['links']) for pt in ends(l)])
        d = (pts - pts[0] + L//2) % L - L//2; ext = max(ext, (d.max(0) - d.min(0)).max())
    ok = maxpv <= 2 and kf <= 2 and sup <= 42 and max(Np.values()) <= 13 and max(Nn.values()) <= 6 and paths2 <= 2 and ext/2 <= EXT
    report(ok, f"structure on 8^4: {len(st.pp)} pivot plaquettes ({two} with 2 pivots), <= {kf} fiber links each, support <= {sup} fiber links "
               f"(14 paths x <= {paths2}), extent {ext/2} blocks; per fiber link <= {max(Np.values())} pivot-plaquette supports and {max(Nn.values())} plain plaquettes")

# ---------------- 2. majorant constants ----------------
def block_tables(st):
    lat = st.lat
    blk = [l for l in lat.fiber if all(2 <= c < 4 for c in lat.sites[l//4])]
    return blk, {l: [P for P in st.pp if l in P['sup']] for l in blk}, {l: [P for P in st.np_ if l in P['links']] for l in blk}
def totals(st, tabs, r, xi):
    blk, bpp, bnp = tabs; out = []
    for l in blk:
        g = dH = L3 = 0.0
        for P in bpp[l]:
            g0, h0, _ = rowvals(plaq_maj(P, l, 0, 0, 0.0, st.fib))
            g1, h1, _ = rowvals(plaq_maj(P, l, 0, 0, xi, st.fib))
            L3 += rowvals(plaq_maj(P, l, r, r, xi, st.fib))[2]
            g += g1 - g0; dH += h1 - h0
        for P in bnp[l]: L3 += rowvals(np_maj(P, l, r, r))[2]
        out.append((g, dH, L3))
    return max(o[0] for o in out), max(o[1] for o in out), max(o[2] for o in out)
def check_jets():
    S, T = var(0, 0); a = rowvals(jexp(2*S + 3*T))
    # sqrt majorant: 2 - sqrt(4 - z) has nonnegative Taylor coefficients; compare jet with finite differences
    J = jsqrt4m(jc(0.5) + var(0, 0)[1]); f = lambda z: 2 - math.sqrt(4 - z); h = 1e-3
    d1 = (f(0.5 + h) - f(0.5 - h))/(2*h)
    report(np.allclose(a, (2, 10, 50)) and abs(J[0, 1] - d1) < 1e-6,
           f"jet arithmetic: d_s(d_s + d_t)^k of e^(2s + 3t) = {a}, sqrt majorant slope {J[0, 1]:.6f} = {d1:.6f}")

# ---------------- 3. minimizer radius ----------------
def newton_radius(S, cg, cH, Lr, rN_max):
    """largest xi with: S_x = S/(1 - S cH xi), S_x^2 L cg xi <= 1/4, r = 2 S_x cg xi <= rN_max,
    weighted floor drop e^(GS EXT) (cH xi + L r) <= LAM_S/2"""
    def ok(xi):
        if S*cH*xi >= 0.5: return False
        Sx = S/(1 - S*cH*xi); r = 2*Sx*cg*xi
        return Sx*Sx*Lr*cg*xi <= 0.25 and r <= rN_max and math.exp(GS*EXT)*(cH*xi + Lr*r) <= LAM_S/2
    lo, hi = 0.0, 1e-2
    for _ in range(200):
        m = math.sqrt(hi*(lo if lo > 0 else hi*1e-40))
        if ok(m): lo = m
        else: hi = m
    return lo

def check_majorants_and_radius(st):
    tabs = block_tables(st); res = {}
    r = 1e-3
    g, dH, L3 = totals(st, tabs, r, 1e-12)
    cg, cH = g/1e-12, dH/1e-12
    # the constants are evaluated at xi = 1e-12; xi enters monotonically, so recheck at the final radius below
    for name, S in (("Lemma CS S", S_PROVED), ("certified S", S_CERT[0]), ("S = 20", 20.0)):
        xi = newton_radius(S, cg*1.001, cH*1.001, L3, r)
        g2, dH2, L32 = totals(st, tabs, r, max(xi, 1e-12))
        assert g2 <= cg*1.001*max(xi, 1e-12) and dH2 <= cH*1.001*max(xi, 1e-12) and L32 <= L3*1.0001
        res[name] = xi
    report(cg < 1e3 and L3 < 1e5, f"majorant constants (proved, per fiber coordinate, l_inf rows): c_g = {cg:.1f}, c_H = {cH:.3e}, "
           f"L = {L3:.3e} on ||u||_inf <= {r}; Cauchy on #92's polydisc gives c_g 6.3e3, L 1.0e10")
    report(True, "minimizer radius r_M (||x||_inf, coarse Lie coordinates, complex): " + ", ".join(f"{k} -> {v:.2e}" for k, v in res.items()))
    return cg, cH, L3, res

# ---------------- 4. 4^4 exact action ----------------
def check_torus():
    v = Vec(4); rng = np.random.default_rng(7)
    H, nf = F.build(4, 0.0, sparse_out=True); n = 3*v.nf
    a0 = np.zeros((v.nf, 3)); X0 = np.zeros((len(v.edges), 3))
    e = rng.standard_normal(n); hh = 1e-5
    Hfd = (v.grad((hh*e).reshape(-1, 3), X0) - v.grad((-hh*e).reshape(-1, 3), X0))/(2*hh)
    He = H @ e; rel = np.linalg.norm(Hfd - He)/np.linalg.norm(He)
    Hd = H.toarray(); ev = np.linalg.eigvalsh(Hd); Ci = np.linalg.inv(Hd); Sinf = np.abs(Ci).sum(1).max()
    report(rel < 1e-6 and ev[0] > 0.1, f"4^4: complex-step Hessian of the exact fiber action = #78's build to {rel:.1e} (same units as #151); "
           f"lambda_min {ev[0]:.4f}; true l_inf norm of H0^-1 = {Sinf:.2f}")
    rows = []
    for t in (1e-2, 1e-3):
        Xd = rng.uniform(-1, 1, X0.shape); Xd /= np.abs(Xd).max(); X = t*Xd
        g = v.grad(a0, X); u1 = -Ci @ g
        F1 = v.grad(u1.reshape(-1, 3), X); u2 = u1 - Ci @ F1; F2 = v.grad(u2.reshape(-1, 3), X)
        rows.append((t, np.abs(g).max()/t, np.abs(u1).max()/t, np.abs(F1).max()/t**2, np.abs(F2).max()/np.abs(F1).max()))
    ok = all(r[1] < 603 and r[4] < 0.2 for r in rows)
    report(ok, "4^4 Newton at a random coarse background: " + "; ".join(
        f"|x| {t:.0e}: |g| {a:.0f}|x|, |u1| {b:.2f}|x|, residual {c:.0f}|x|^2, next residual x{d:.3f}" for t, a, b, c, d in rows))
    return Sinf

# ---------------- 5. certified l_inf bound on the flat fiber covariance ----------------
def check_linf_certificate(n=12, rho=4):
    """G~ = truncation to |t|_inf <= rho of the H^-1(k) kernel on an n^4 grid. G~ is just some finite-range
    operator, so R = I - G~ H (range rho + 1 < n/2, hence the torus convolution is the Z^4 one) is computed exactly
    by FFT. If ||R||_inf < 1 and ||I - H G~||_inf < 1, H is invertible on l_inf(Z^4) (and on every torus of side >= n)
    with ||H^-1||_inf <= ||G~||_inf/(1 - ||R||_inf). Double precision; rounding ~1e-13 against margin ~0.9."""
    import check_fiber_floor_left_inverse_20261216 as FL
    DC, OFF = FL.DC, FL.OFF.astype(int); N = 45
    k = 2*np.pi*np.arange(n)/n
    K = np.stack(np.meshgrid(k, k, k, k, indexing='ij'), -1).reshape(-1, 4)
    Dk = np.einsum('ks,spc->kpc', np.exp(-1j*K @ OFF.T), DC); del K
    Hk = np.einsum('kpc,kpd->kcd', Dk.conj(), Dk); del Dk
    Gk = np.linalg.inv(Hk)
    kern = lambda Xk: np.fft.fftn(Xk.reshape(n, n, n, n, N, N), axes=(0, 1, 2, 3))/n**4
    idx = np.array(list(np.ndindex(n, n, n, n))); sg = (idx + n//2) % n - n//2
    mask = (np.abs(sg).max(1) <= rho).reshape(n, n, n, n)
    Gt = kern(Gk); del Gk
    Gt *= mask[..., None, None]
    rowsum = lambda T: np.abs(T).sum((0, 1, 2, 3)).sum(1).max()
    gG = rowsum(Gt); imG = np.abs(Gt.imag).max()
    Gk2 = (np.fft.ifftn(Gt, axes=(0, 1, 2, 3))*n**4).reshape(-1, N, N); del Gt
    I = np.eye(N)[None]
    rl = rowsum(kern(I - Gk2 @ Hk)); rr = rowsum(kern(I - Hk @ Gk2))
    S = gG/(1 - rl)
    report(rho + 1 < n/2 and rl < 1 and rr < 1 and imG < 1e-10,
           f"l_inf certificate for the flat fiber covariance (n {n}, range {rho}): ||G~||_inf {gG:.4f}, ||I - G~H||_inf {rl:.3e}, "
           f"||I - HG~||_inf {rr:.3e}, so ||H0^-1||_inf <= {S:.4f}")
    return S

def main():
    t0 = time.time()
    S_CERT[0] = math.ceil(check_linf_certificate()*1e3)/1e3
    st = Struct(8); check_structure(st); check_jets()
    cg, cH, L3, res = check_majorants_and_radius(st)
    Sinf = check_torus()
    # needed radius: coarse links of the next step's small-field region ~ c_b rho_c / sqrt(beta)
    rc, cb = 9.63e7, 10.0
    for lb in (41.47,):
        need = cb*rc/10**(lb/2)
        print(f"     need (estimate): ||x|| up to c_b rho_c/sqrt(beta) = {need:.1e} at beta 10^{lb} (c_b = {cb}, rho_c = {rc:.2e} from #154's route)")
    lbM = 2*math.log10(cb*rc/res["Lemma CS S"])
    report(res["certified S"] > need and res["Lemma CS S"] < need,
           f"Lemma CS's S closes the minimizer lemma only at beta >= 10^{lbM:.1f}; the certified S = {S_CERT[0]} closes it at 10^41.47 "
           f"with margin {res['certified S']/need:.1f} (true l_inf norm about {Sinf:.0f} on 4^4)")
    print(f"{'ALL PASS' if not FAIL else 'FAILURES: ' + str(len(FAIL))}  ({time.time() - t0:.0f} s)")
if __name__ == '__main__':
    main()
