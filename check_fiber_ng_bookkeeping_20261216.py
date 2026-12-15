"""Checker for Fiber-NG-Bookkeeping-2026-12-16.md: rigorous forest bookkeeping across units for #147's (NG1)/(NG2).
1. #147's far series sum_m Bell(m+1)(2m+2)!((2m+2)/(kp e))^(2m+2) q^m diverges for every q > 0 (it was truncated at m < 10).
2. Lemma SC: Mobius differences of the conditioned covariance and mean over absent units equal the
   Schur-complement unit-sequence sums (exact toy, 22x22 range-1 lattice, 3 units).
3. Lemma TV: int |phi_Sigma| <= exp(1.75 ||Delta||_tr) for ||Delta||_op <= 1/4 (random complex symmetric Delta).
4. Lemma T: mixed t-derivatives of a Gaussian expectation are bounded by sup over a polydisc x prod 1/r_P,
   with the sup controlled by the strip norm and Lemma TV (exact closed form on trigonometric H).
5. New per-block constants (localized radii) and the one-step threshold, proved and checked routes, vs #149.
Run: python3 check_fiber_ng_bookkeeping_20261216.py   (numpy only, under a minute; imports #148 and #149's checkers)"""
import sys, os, math, itertools
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check_fiber_symbol_decay_20261216 as S
import check_fiber_strip_split_20261216 as SS
FAIL = []
def report(ok, msg):
    print(("PASS " if ok else "FAIL ") + msg)
    if not ok: FAIL.append(msg)
rng = np.random.default_rng(20261216)

# ---- 1. divergence of #147's far series
def check_divergence():
    """Lower bound each term by dropping Bell(m+1) >= 1; find the first m past which every term exceeds 1."""
    kp = 0.009; res = []
    lt = lambda m, lq: math.lgamma(2*m+3) + (2*m+2)*math.log((2*m+2)/(kp*math.e)) + m*lq*math.log(10)
    for lq in (-10, -50, -200, -1000):
        # lt is convex in m for m >= 1: find its minimum, then bisect for the zero on the increasing side
        lo, hi = 1.0, 1e300
        for _ in range(3000):
            m1 = lo + (hi - lo)/3; m2 = hi - (hi - lo)/3
            if lt(m1, lq) < lt(m2, lq): hi = m2
            else: lo = m1
        mmin = lo; a, b = mmin, mmin*4
        while lt(b, lq) < 0: b *= 4
        for _ in range(400):
            c = (a + b)/2
            if lt(c, lq) < 0: a = c
            else: b = c
        res.append((lq, mmin, b, lt(4*b, lq) > max(0.0, lt(b, lq))))
    report(all(r[3] for r in res), "#147's far series sum_m Bell(m+1)(2m+2)!((2m+2)/(0.009e))^(2m+2) q^m diverges for every q > 0: "
           + "; ".join(f"q = 1e{lq}: terms shrink until m ~ {mm:.1e}, then exceed 1 for m >= {mb:.1e}" for lq, mm, mb, _ in res)
           + ". #147 summed m < 10 only; replaced below")

# ---- 2. Lemma SC exact toy
def check_sc():
    N = 22; V = [(i, j) for i in range(N) for j in range(N)]; idx = {v: k for k, v in enumerate(V)}
    A = np.zeros((N*N, N*N))
    for (i, j) in V:
        for di in (-1, 0, 1):
            for dj in (-1, 0, 1):
                k = (i+di, j+dj)
                if (di, dj) == (0, 0) or k not in idx: continue
                w = rng.uniform(0.5, 1.5); a, b = idx[(i, j)], idx[k]
                if a < b: A[a, b] -= w; A[b, a] -= w; A[a, a] += w; A[b, b] += w
    A += np.diag(rng.uniform(0.6, 1.0, N*N)); C = np.linalg.inv(A)
    units = [(3, 3, 5), (3, 13, 4), (13, 8, 5)]
    def box(u, pad):
        i0, j0, s = u; return [idx[(i, j)] for i in range(i0-pad, i0+s+pad) for j in range(j0-pad, j0+s+pad) if (i, j) in idx]
    I = [set(box(u, 0)) for u in units]; R = [sorted(set(box(u, 1)) - I[k]) for k, u in enumerate(units)]
    b = [rng.uniform(-1, 1, len(r)) for r in R]
    xs = [idx[(19, 19)], idx[(20, 2)], idx[(10, 20)]]
    vals = {}
    for r in range(4):
        for T in itertools.combinations(range(3), r):
            rem = set().union(*[I[j] | set(R[j]) for j in T]) if T else set()
            E = [k for k in range(N*N) if k not in rem]; e = {k: n for n, k in enumerate(E)}
            G = np.linalg.inv(A[np.ix_(E, E)]); m = np.zeros(len(E))
            for j in T: m -= G@A[np.ix_(E, R[j])]@b[j]          # harmonic extension of boundary data b on R_j
            vals[T] = (np.array([[G[e[x], e[y]] for y in xs] for x in xs]), np.array([m[e[x]] for x in xs]))
    Dinv = [np.linalg.inv(C[np.ix_(r, r)]) for r in R]
    def seqsum(P, nmax=40):
        cv = np.zeros((3, 3)); mv = np.zeros(3)
        Lc = {(j, frozenset([j])): C[np.ix_(xs, R[j])]@Dinv[j] for j in P}
        for _ in range(nmax):
            for (j, vis), M in Lc.items():
                if vis == frozenset(P): cv -= M@C[np.ix_(R[j], xs)]; mv += M@b[j]
            new = {}
            for (j, vis), M in Lc.items():
                for k in P:
                    if k != j:
                        key = (k, vis | {k}); new[key] = new.get(key, 0) - M@C[np.ix_(R[j], R[k])]@Dinv[k]
            Lc = new
        return cv, mv
    worst = 0
    for r in (1, 2, 3):
        for P in itertools.combinations(range(3), r):
            cv = sum((-1)**(len(P)-len(T))*vals[T][0] for q in range(len(P)+1) for T in itertools.combinations(P, q))
            mv = sum((-1)**(len(P)-len(T))*vals[T][1] for q in range(len(P)+1) for T in itertools.combinations(P, q))
            sc, sm = seqsum(P)
            worst = max(worst, np.abs(cv-sc).max()/np.abs(cv).max(), np.abs(mv-sm).max()/np.abs(mv).max())
    DO = max(np.linalg.norm(Dinv[j], 2)*sum(np.linalg.norm(C[np.ix_(R[j], R[k])], 2) for k in range(3) if k != j) for j in range(3))
    lmax = np.linalg.eigvalsh(A).max(); dmax = max(np.linalg.norm(d, 2) for d in Dinv)
    report(worst < 1e-6 and dmax <= lmax,
           f"Lemma SC: Mobius differences over all 7 unit subsets equal the unit-sequence sums (worst rel. error {worst:.1e}); "
           f"||D_j^-1|| <= {dmax:.2f} <= lambda_max(A) = {lmax:.2f} (Cauchy interlacing, the 176 of the fiber); link norm {DO:.2f}")

# ---- 3. Lemma TV
def log_int_abs(Dl):
    M = np.eye(len(Dl)) + Dl
    return -0.5*(np.linalg.slogdet(M)[1] + np.linalg.slogdet(np.linalg.inv(M).real)[1])
def check_tv():
    w1 = 0.0
    th = np.linspace(0, 2*np.pi, 2001)
    for r in np.linspace(1e-4, 0.25, 500):
        z = r*np.exp(1j*th); w1 = max(w1, float((-0.5*np.log(np.abs(1+z)*np.real(1/(1+z)))/r).max()))
    w2 = 0.0
    for _ in range(3000):
        n = int(rng.integers(1, 9)); X = rng.normal(size=(n, n)) + 1j*rng.normal(size=(n, n)); X = X + X.T
        if rng.random() < 0.3: X = 1j*X.real
        X *= rng.uniform(1e-3, 0.25)/np.linalg.norm(X, 2)
        w2 = max(w2, log_int_abs(X)/np.linalg.svd(X, compute_uv=False).sum())
    report(max(w1, w2) <= 1.75,
           f"Lemma TV: log int|phi_Sigma| / ||Delta||_tr <= {max(w1, w2):.3f} (scalar worst {w1:.3f}, 3000 random complex symmetric Delta {w2:.3f}); proved constant 1.75")

# ---- 4. Lemma T
def check_T():
    a, rho = 0.5, 0.7; n = 4
    ks = np.array(list(itertools.product((-1, 0, 1), repeat=n)), float); cs = (a/2)**np.abs(ks).sum(1)
    quad = lambda S: np.einsum('ki,ij,kj->k', ks, S, ks)
    E = lambda S, m: np.sum(cs*np.exp(1j*ks@m - 0.5*quad(S)))
    wT = wS = 0.0
    for _ in range(300):
        p = int(rng.integers(1, 4))
        X = rng.normal(size=(n, n)); S = X@X.T/n + 0.5*np.eye(n); m = rng.normal(size=n)
        dS = [(lambda Y: (Y + Y.T)/2)(rng.normal(size=(n, n)))*rng.uniform(0.05, 1) for _ in range(p)]
        dm = [rng.normal(size=n)*rng.uniform(0.05, 1) for _ in range(p)]
        w, V = np.linalg.eigh(S); Sih = V@np.diag(w**-0.5)@V.T
        DP = [Sih@d@Sih for d in dS]
        op = [np.linalg.norm(d, 2) for d in DP]; trn = [np.abs(np.linalg.eigvalsh(d)).sum() for d in DP]
        r = [min(0.25/(p*op[P]), rho/(p*np.abs(dm[P]).max())) for P in range(p)]
        exact = abs(np.sum(cs*np.exp(1j*ks@m - 0.5*quad(S))*np.prod([1j*ks@dm[P] - 0.5*quad(dS[P]) for P in range(p)], axis=0)))
        strip = (1 + a*math.cosh(rho))**n*math.exp(1.75*sum(r[P]*trn[P] for P in range(p)))
        sup = max(abs(E(S + sum(t*d for t, d in zip(tt, dS)), m + sum(t*d for t, d in zip(tt, dm))))
                  for tt in ([r[P]*np.exp(2j*np.pi*rng.random()) for P in range(p)] for _ in range(40)))
        wS = max(wS, sup/strip); wT = max(wT, exact*np.prod(r)/strip)
    report(wS <= 1 and wT <= 1,
           f"Lemma T: exact mixed t-derivative <= prod(1/r_P) x strip norm x e^(1.75 tr) (worst ratio {wT:.3f}); "
           f"|E| on the polydisc <= strip norm x Lemma TV (worst {wS:.3f}); 300 random cases, up to 3 parameters")

# ---- 5. constants and threshold
D, Dm = S.D, S.Dm
def consts_B(c, L, rho, rc, th, ds, epsp=0.2):
    gam, K = c.gam, c.K; kap = 176*K; gp = (1-epsp)*gam
    nn = np.arange(3, 4000); cnt = (nn + 2.0)**4
    Se = float(np.sum(cnt*np.exp(-gam*epsp*(nn-1)*ds/2))); Seh = float(np.sum(cnt*np.exp(-gam*epsp*(nn-1)*ds/4)))
    r1 = 2*kap*Se; r2 = 2*math.sqrt(kap)*Seh
    if not (r1 < 0.5 and r2 < 0.5): raise AssertionError
    eta = sum((n+1)*r1**n for n in range(1, 60)); eta2 = sum((n+1)*r2**n for n in range(1, 60))
    src = 2*rc*math.sqrt(45*((L+2)**4 - L**4))
    ed = np.exp(-gam*D); edp = np.exp(-gp*D)
    NL = np.where(D == 0, 0.0, (L + 2*D)**4 - (L + 2*D - 2)**4)
    Ntail = np.cumsum((NL*ed)[::-1])[::-1]; Ntailp = np.cumsum((NL*edp)[::-1])[::-1]
    c0 = K*176*src/rho; cop = 4*176*K*K*176; ctr = 1.75*176*45*K*K*176/th
    B = np.maximum.reduce([c0*(ed + eta*edp), cop*(ed*Ntail + eta*edp*Ntailp), ctr*(ed*ed + eta*edp*edp)])
    Bp = np.maximum.reduce([c0*edp, cop*edp*Ntailp, ctr*edp*edp])
    beta2 = np.sqrt(Bp)*eta2
    return B, (np.sqrt(B) + beta2, beta2), NL
def nu_ng2(B, betas, L, dn, ds, kpe, NL):
    beta, beta2 = betas; nn = np.arange(1, 3000); n3 = np.arange(3, 3000); c3 = (n3 + 2.0)**4
    def Wpt(dmin):
        cntp = (2*(dmin + nn*ds/2)/ds + 2)**4
        return float(np.sum(cntp*beta[np.clip((dmin + (nn-1)*ds/2).astype(int), 0, Dm-1)]))
    def Wsh(Del): return float(np.sum(c3*beta[np.clip(((n3-1)*ds/2 - Del).astype(int), 0, Dm-1)]))
    smax = ds - 2*dn; near = 0.19*(L + 2 + 2*dn)**4
    Wl = Wpt(dn); WW = Wl*Wl
    if WW >= kpe/2: return float('inf'), None
    c1 = c2 = 0.0
    for s in np.arange(0, max(1, smax), max(10, smax//200)):           # case 1 and 2
        Wd = Wpt(max(dn, ds - dn - s)); g = math.exp(-(kpe - Wd*Wd)*s)
        c1 = max(c1, 2*Wd*Wd*max(s, 1)*g); c2 = max(c2, 2*Wd*Wsh(dn + s)*g)
    h = (ds - 2*dn - 3)//2; rate = kpe - WW - math.log(3)/h               # case 3
    if rate <= 0: return float('inf'), None
    g3 = math.exp(-rate*2*h)/(1 - math.exp(-rate))
    case3 = (near + 0.19*(L+2)**4 + 0.19*float(np.sum(NL[dn:]*beta[dn:]))*Wl)*g3*2
    supA = max(WW*max(s, 1)*math.exp(-(kpe - WW)*s) for s in range(0, 20000, 20))    # case A
    caseA = 0.19*Wl*(float(np.sum(NL[dn:]*beta2[dn:])) + float(np.sum(NL[dn:]*beta[dn:]))*supA)
    parts = (near*c1/L**4, near*c2/L**4, case3/L**4, caseA/L**4)
    return sum(parts), parts
def route_full(c, L, rho, theta_frac=1/9, bn=1e-8):
    th = c.kp*theta_frac; kpe = c.kp - th
    lb = c.lref; rc = 1e4; ds = c.dG
    for _ in range(60):
        B, betas, NL = consts_B(c, L, rho, rc, th, max(ds, 20000))
        ANG = 0.19*(L+2)**4/L**4 + 0.19*float(np.sum(NL*np.minimum(2.0, B)))/L**4
        dn = int(np.argmax(B <= bn))
        def tot(dsv):
            try:
                B2, bt, _ = consts_B(c, L, rho, rc, th, dsv); return nu_ng2(B2, bt, L, dn, dsv, kpe, NL)
            except AssertionError: return float('inf'), None
        lo = max(c.dG, 2*dn + 200); hi = lo
        while tot(hi)[0] > 1e-7:
            hi = int(hi*1.3) + 100
            if hi > 150000: raise RuntimeError('no d*')
        while hi - lo > 20:
            mid = (lo + hi)//2
            if tot(mid)[0] <= 1e-7: hi = mid
            else: lo = mid
        ds = hi; v, parts = tot(ds)
        Ebd = 94.5**2*45*rc**2*c.K*c.T1[min(ds, Dm-1)]*c.Kp
        A = S.nb + S.alpha + S.AG + ANG + v + Ebd
        rt = S.alpha/(2*(2*ds + 1)**4)
        ent = math.log(math.e*(2*(L + ds) + 1)**4); need = math.log(2*L**4/rt)
        rc2 = math.sqrt(S.C_bad*(S.haar(lb) + L**4*A + ent + need + 1))
        lb2 = c.lref + 2*math.log10(rc2/S.rref); done = abs(lb2 - lb) < 1e-7
        lb, rc = lb2, rc2
        if done: break
    return dict(logb=lb, ANG=ANG, dn=dn, dstar=ds, nu=v, parts=parts, rc=rc)
def check_route():
    lam = 2/121 - 74*(math.cosh(0.02) - 1); Krw = 1/lam
    m123 = 0.0177; K123 = 1/(2/121 - 94.5*(math.cosh(m123) - 1)); DF = SS.DF
    bp = SS.lref_123(m123, K123, DF); bc = SS.lref_123(S.GS, 1/S.LS, DF)
    out = {}
    for name, args, base, dlc in (("P", (0.02, Krw, 1, 0.009, m123, K123), bp, 0.0),
                                  ("C", (S.GS, 1/S.LS, 8, S.GS/2, S.GS, 1/S.LS), bc, bc - bp)):
        best = old = None
        for r in (0.03, 0.05, 0.1):
            m1, K1 = (m123, K123) if name == "P" else (S.GS, 1/S.LS)
            c = S.Consts(name, *args, 34.15 + dlc + SS.lref_123(m1, K1, DF - r) - base, cs=True); L = 2*c.d0 + 1
            res = route_full(c, L, r)
            if best is None or res['logb'] < best[0]['logb']: best = (res, r)
            o = SS.route_rho(c, L, L, r)
            if old is None or o['logb'] < old['logb']: old = o
        out[name] = (best, old)
    (p, r_p), op_ = out["P"][0], out["P"][1]; (cc, r_c), oc = out["C"][0], out["C"][1]
    report(p['nu'] <= 1e-7 and cc['nu'] <= 1e-7 and p['logb'] < op_['logb'] and cc['logb'] < oc['logb'],
           f"one step, rigorous bookkeeping: proved constants 10^{p['logb']:.2f} at rho {r_p} (A_NG {p['ANG']:.1f}, near {p['dn']}, d* {p['dstar']}, nu_NG {p['nu']:.1e}); "
           f"checked symbol constants 10^{cc['logb']:.2f} at rho {r_c} (A_NG {cc['ANG']:.1f}, near {cc['dn']}, d* {cc['dstar']}); "
           f"#149's truncated-series route gave 10^{op_['logb']:.2f} / 10^{oc['logb']:.2f} with A_NG {op_['ANG']:.0f} / {oc['ANG']:.0f}")
    print("     largest NG2 piece (proved route): " + ", ".join(f"{k} {v:.1e}" for k, v in zip(("case1", "case2", "case3", "caseA"), p['parts'])))

if __name__ == "__main__":
    check_divergence(); check_sc(); check_tv(); check_T(); check_route()
    print("\nALL PASS" if not FAIL else f"\n{len(FAIL)} FAIL")
    sys.exit(1 if FAIL else 0)
