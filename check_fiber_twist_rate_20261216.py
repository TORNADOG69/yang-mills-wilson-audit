#!/usr/bin/env python3
"""Checker for Fiber-Twist-Rate-2026-12-16.md: twist free energy decay rate of one RG step with #153's constants.

1. Theorem A0 on an exactly solvable ring gas: |log Z(phi) - log Z(0)| <= 2 n sup_x sum_{W wraps, W ni x} b0(W) e^{a(W)},
   and the KP margin e^{tau |W|} turns it into 2 n e^{-tau n}.
2. Reserving a rate tau in #150/#153's route: good-cluster KP rate gamma_s/2 - tau, inter-unit (hyperedge) sums at
   decay gamma_s - tau, tau per absorbed block and tau (2 (L + d*) + 1) per bad block for unit gaps, plus a
   per-block slack eps = 0.001 (cluster rate and absorbed blocks) for the |Y| factor of Lemma I.
   Threshold vs tau, flat and twisted (polydisc R/sqrt2).
3. Image term (checked): the twist-dependent part of the covariance on a non-wrapping set decays at the strip rate.
4. Lemma I (proved): constants of the image bound from the time-cover representation, with the rate split
   gamma_s = 2 tau (winding) + (gamma_s - 2 tau) (sequence sums), and Lemma TV at ||Delta|| <= 1/3.
Run: python3 check_fiber_twist_rate_20261216.py   (about 1 minute)
"""
import sys, os, math
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check_fiber_symbol_decay_20261216 as S, check_fiber_strip_split_20261216 as SS
import check_fiber_ng_bookkeeping_20261216 as NB, check_fiber_twisted_floor_20261216 as TW

FAIL = []
def report(ok, msg):
    print(("PASS " if ok else "FAIL ") + msg); sys.stdout.flush()
    if not ok: FAIL.append(msg)

# ---- 1. Theorem A0 on a ring gas ----
def check_ring():
    """Sites of Z_n; polymers = proper arcs (non-wrapping, phi-independent activity z^len) and the whole ring
    (wrapping, activity z^n c(phi), |c| <= 1); compatible = disjoint and not adjacent. Then
    Z(phi) = (1 + z)^n - z^n + z^n c(phi) exactly. KP with a(Y) = (1 + tau)|Y|: an arc of length l through x or
    next to it: at most (l + 2) placements."""
    worst = 0.0; rows = []
    for tau in (0.05, 0.2):
        # largest z with KP: sum_l (l+2) z^l e^{(1+tau) l} <= (1+tau)... use the simple sufficient form <= 1
        f = lambda z: sum((l + 2)*(z*math.exp(1 + tau))**l for l in range(1, 4000))
        lo, hi = 0.0, math.exp(-1 - tau)
        for _ in range(100):
            mid = (lo + hi)/2
            if f(mid) <= 1: lo = mid
            else: hi = mid
        z = lo
        for n in (8, 16, 32, 64):
            for c in (math.cos(1.0), -1.0, 0.3):
                exact = abs(math.log1p((c - 1)*(z/(1 + z))**n))          # log Z(phi) - log Z(0), exact
                bound = 2*n*z**n*math.exp((1 + tau)*n)
                worst = max(worst, exact/bound); rows.append((tau, n, exact, bound, 2*n*math.exp(-tau*n)))
    ok = worst <= 1 and all(b <= e2*(1 + 1e-12) for _, _, _, b, e2 in rows)
    report(ok, f"Theorem A0 on the ring gas: exact |log Z(phi) - log Z(0)| / bound <= {worst:.1e}; bound <= 2 n e^(-tau n) at the KP edge "
           f"(e.g. tau 0.2, n 64: exact {rows[-1][2]:.1e}, bound {rows[-1][3]:.1e}, 2 n e^(-tau n) {rows[-1][4]:.1e})")

# ---- 2. the route with a reserved rate ----
D, Dm = S.D, S.Dm
def route_tau(c, L, rho, tau, eps=0.001, theta_frac=1/9, bn=1e-8):
    """Copy of #150's route_full with the reserved twist rate charged: tau per absorbed block (A), and
    tau (2 (L + d*) + 1) per bad block for the time extent of the gaps of its unit. c.gam and c.kp are passed in
    already reduced by tau."""
    th = c.kp*theta_frac; kpe = c.kp - th
    lb = c.lref; rc = 1e4; ds = c.dG
    for _ in range(60):
        B, betas, NL = NB.consts_B(c, L, rho, rc, th, max(ds, 20000))
        ANG = 0.19*(L+2)**4/L**4 + 0.19*float(np.sum(NL*np.minimum(2.0, B)))/L**4
        dn = int(np.argmax(B <= bn))
        def tot(dsv):
            try:
                B2, bt, _ = NB.consts_B(c, L, rho, rc, th, dsv); return NB.nu_ng2(B2, bt, L, dn, dsv, kpe, NL)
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
        A = S.nb + S.alpha + S.AG + ANG + v + Ebd + tau + eps
        rt = S.alpha/(2*(2*ds + 1)**4)
        ent = math.log(math.e*(2*(L + ds) + 1)**4); need = math.log(2*L**4/rt)
        rc2 = math.sqrt(S.C_bad*(S.haar(lb) + L**4*A + ent + need + 1 + tau*(2*(L + ds) + 1)))
        lb2 = c.lref + 2*math.log10(rc2/S.rref); done = abs(lb2 - lb) < 1e-7
        lb, rc = lb2, rc2
        if done: break
    return dict(logb=lb, ANG=ANG, dn=dn, dstar=ds, nu=v, rc=rc)

GS, LSC = 0.1, 0.069
EPS = 0.001                   # per-block slack that pays the |Y| factor of Lemma I
m123 = 0.0177; K123 = 1/(2/121 - 94.5*(math.cosh(m123) - 1)); DF = SS.DF
BP = SS.lref_123(m123, K123, DF)
FI = 0.1                      # share of the imaginary mean-shift budget rho kept for Lemma I's twist parameter t
def best_route(tau, R, fi=FI):
    best = None
    for r in (0.03, 0.05):
        # #91/#123 good gas: clusters decay at m1 - delta = gamma_s/2 = 0.05 >= tau, so lref is unchanged
        c = S.Consts("C", GS, 1/LSC, 8, GS/2 - tau - EPS, GS, 1/LSC, 34.15 + TW.lref_R(GS, 1/LSC, DF - r, R) - BP, cs=True)
        c.gam = GS - tau          # hyperedge sums with e^(+tau d) inside: decay gamma_s - tau
        try: res = route_tau(c, 2*c.d0 + 1, r*(1 - fi), tau, EPS); res['c'] = c
        except RuntimeError: continue
        if best is None or res['logb'] < best[0]['logb']: best = (res, r)
    return best

def check_route():
    taus = (0.0, 0.01, 0.02, 0.03, 0.04)
    fl = {t: best_route(t, 0.0345) for t in taus}
    tw = {t: best_route(t, 0.0345/math.sqrt(2)) for t in (0.0, 0.03)}
    for t in taus:
        r, rho = fl[t]
        print(f"     tau {t:.2f}: flat 10^{r['logb']:.2f} (rho {rho}, A_NG {r['ANG']:.1f}, d* {r['dstar']}, nu {r['nu']:.1e})")
    ok = all(fl[t][0]['nu'] <= 1e-7 for t in taus) and abs(fl[0.0][0]['logb'] - 40.69) < 0.02 \
        and all(fl[a][0]['logb'] <= fl[b][0]['logb'] + 1e-9 for a, b in zip(taus, taus[1:]))
    report(ok, f"reserved twist rate: tau 0.03 costs {fl[0.03][0]['logb'] - fl[0.0][0]['logb']:.2f} decades "
           f"(flat 10^{fl[0.03][0]['logb']:.2f}, twisted 10^{tw[0.03][0]['logb']:.2f}); tau 0.04 at 10^{fl[0.04][0]['logb']:.2f}; "
           f"tau = 0 (eps only) at 10^{fl[0.0][0]['logb']:.2f} / 10^{tw[0.0][0]['logb']:.2f}")

# ---- 3. image term: twist dependence of the covariance on a non-wrapping set (checked) ----
def check_images():
    """Flat fiber Hessian H = D*D reduced to a ring of n blocks along direction 0 at fixed transverse momentum, one
    seam with Bloch phase phi (the e_+ sector of #152 Lemma S). The twist-dependent part of the inverse on a
    non-wrapping set Y (two adjacent blocks) is (H_phi^-1 - H_0^-1)_YY; Lemma I bounds it by K e^(-gamma_s (n - d))
    with gamma_s = 0.1. True decay is the strip rate 1.76 per block (#78, #117)."""
    import check_fiber_floor_left_inverse_20261216 as FL
    OFF = FL.OFF.astype(int); Hd = {}
    for a, s_ in enumerate(OFF):
        for b, t in enumerate(OFF):
            d = tuple(s_ - t); Hd[d] = Hd.get(d, 0) + FL.DC[a].T@FL.DC[b]
    def ring(Hm, n, phi):
        N = 45; M = np.zeros((n*N, n*N), complex)
        for x in range(n):
            for m in (-1, 0, 1):
                y = (x + m) % n; ph = np.exp(1j*phi) if x + m >= n else (np.exp(-1j*phi) if x + m < 0 else 1)
                M[x*N:(x+1)*N, y*N:(y+1)*N] += Hm[m]*ph
        return M
    rng = np.random.default_rng(0); rates = []; worst_ratio = 0.0
    for kp in (np.zeros(3), np.array([0.3, 0.0, 0.0]), rng.random(3)*2*np.pi):
        Hm = {m: sum(v*np.exp(1j*np.dot(kp, d[1:])) for d, v in Hd.items() if d[0] == m) for m in (-1, 0, 1)}
        vals = []
        for n in (6, 8, 10, 12, 14):
            dG = np.linalg.inv(ring(Hm, n, 1.0)) - np.linalg.inv(ring(Hm, n, 0.0))
            v = float(np.linalg.norm(dG[:90, :90], 2)); vals.append(v)
            worst_ratio = max(worst_ratio, v/((1/0.069)*math.exp(-0.1*(n - 1))))
        rates += [-math.log(vals[i+1]/vals[i])/2 for i in range(len(vals) - 1)]
    report(min(rates) > 1.7 and worst_ratio < 1,
           f"image term (checked): twist-dependent covariance on a 2-block set decays at {min(rates):.3f}-{max(rates):.3f} per block in n "
           f"(three transverse momenta, n = 6..14); largest ratio to Lemma I's K e^(-0.1 (n - 1)) is {worst_ratio:.1e}")

def tv_third(trials=4000, seed=1):
    rng = np.random.default_rng(seed); worst = 0.0
    for t in range(trials):
        n = int(rng.integers(1, 7))
        A = rng.normal(size=(n, n)) + 1j*rng.normal(size=(n, n)); A = A + A.T
        if t % 3 == 0: A = 1j*np.diag(rng.normal(size=n))
        A *= (1/3)/np.linalg.norm(A, 2)
        worst = max(worst, NB.log_int_abs(A)/np.abs(np.linalg.svd(A, compute_uv=False)).sum())
    return worst

def scaled_tail(NL, g):
    """NtS(d) = e^{g d} sum_{d' >= d} NL(d') e^{-g d'}, by backward recursion (no underflow)."""
    out = np.empty_like(NL); acc = 0.0; q = math.exp(-g)
    for i in range(len(NL) - 1, -1, -1):
        acc = NL[i] + q*acc; out[i] = acc
    return out

def log_kinds(K, gam, L, rc, rho, th, ds, epsp):
    """log of #150's three per-block bounds at decay rate gam (consts_B), computed in logs:
    returns (log mean_abs, log op, log tr, log B) with B = max(mean_abs/rho, 4 op, tr 1.75/th) as in consts_B."""
    kap = 176*K; gp = (1 - epsp)*gam
    nn = np.arange(3, 4000); cnt = (nn + 2.0)**4
    Se = float(np.sum(cnt*np.exp(-gam*epsp*(nn-1)*ds/2))); r1 = 2*kap*Se
    assert r1 < 0.5
    eta = sum((n+1)*r1**n for n in range(1, 60))
    src = 2*rc*math.sqrt(45*((L+2)**4 - L**4))
    NL = np.where(D == 0, 0.0, (L + 2*D)**4 - (L + 2*D - 2)**4)
    NtS, NtpS = scaled_tail(NL, gam), scaled_tail(NL, gp)
    la = lambda x, y: np.logaddexp(x, y)
    le, lep = -gam*D, -gp*D; leta = math.log(eta)
    m = math.log(K*176*src) + la(le, leta + lep)
    o = math.log(176*K*K*176) + la(2*le + np.log(np.maximum(NtS, 1e-300)), leta + 2*lep + np.log(np.maximum(NtpS, 1e-300)))
    t = math.log(176*45*K*K*176) + la(2*le, leta + 2*lep)
    B = np.maximum.reduce([m - math.log(rho), o + math.log(4), t + math.log(1.75/th)])
    return m, o, t, B

def lemma_I(res, tau, gam=0.1, J=176.0, rho=0.03, fi=0.1, eps=0.001):
    c = res['c']; L = 2*c.d0 + 1; ds, dn, rc = res['dstar'], res['dn'], res['rc']
    th = c.kp/9
    B, betas, NL = NB.consts_B(c, L, rho*(1 - fi), rc, th, ds)
    beta = betas[0]
    _, _, _, lB = log_kinds(c.K, c.gam, L, rc, rho*(1 - fi), th, ds, 0.2)
    fin = B > 1e-250; assert np.allclose(np.log(B[fin]), lB[fin], rtol=0, atol=1e-6); nn = np.arange(1, 3000)
    dmin = (dn + (nn - 1)*ds/2).astype(int); cntp = (2*(dn + nn*ds/2)/ds + 2)**4
    Wl = float(np.sum(cntp*beta[np.clip(dmin, 0, Dm-1)]))
    a = 2*tau; b = gam - a; gr = c.gam                    # c.gam = gamma_s - tau (route rate)
    E2 = 0.25; delta = b*E2 - (gr/2)*0.2; assert delta > 0 and b*(1 - E2) > (gr/2)*0.8
    kap = 176*c.K; m3 = np.arange(3, 4000)
    rI = 2*math.sqrt(kap)*float(np.sum((m3 + 2.0)**4*np.exp(-delta*(m3 - 1)*ds/2))); assert rI < 0.5
    etaI = sum((k+1)*rI**k for k in range(1, 60))
    lm, lo_, lt, _ = log_kinds(c.K, b, L, rc, rho, th, ds, E2)
    keep = dmin < Dm; idx = dmin[keep]
    lw = np.log(cntp[keep]) - lB[idx]/2 + math.log((1 + etaI)/Wl)
    Ss = []
    for k in (lm, lo_, lt):
        terms = lw + k[idx]
        assert terms[-1] < terms.max() - 200 and np.all(np.diff(terms[-5:]) < -1)   # geometric tail beyond Dm is negligible
        Ss.append(float(np.sum(np.exp(terms))))
    Sm, So, St = Ss
    rhoI = fi*rho; tail = c.tail                           # rate gamma_s, per coordinate
    worst = -1e9
    for u in range(1, 60000):
        n = u + 1
        base_op = 176*4*c.K*math.exp(-gam*u)/(1 - math.exp(-gam*n))
        opv = 12*(base_op + 2*math.exp(-a*u)*So)
        mnv = (2*J*rc*float(tail[min(u//2, Dm-1)]) + 2*math.exp(-a*u/2)*Sm)/rhoI   # window centered on Y: images travel >= u/2
        trv = 1.75*(45*base_op + 2*math.exp(-a*u)*St)
        cu = max(opv, mnv, trv)
        lcu = math.log(cu) if cu > 0 else math.log(2*Sm/rhoI) - a*u/2     # then the mean image term dominates
        lv = min(math.log(2.0), math.log(2*math.exp(1.75)) + lcu) + tau*u
        if lv > worst: worst, wu = lv, u
    cunit = 2*176*45*4*c.K/(1 - math.exp(-gam))
    return dict(CI=worst, u=wu, Sm=Sm, So=So, St=St, etaI=etaI, rI=rI, Wl=Wl, delta=delta, cunit=cunit)

def check_lemma_I():
    tv = tv_third()
    outs = []
    for R, J in ((0.0345, 176.0), (0.0345/math.sqrt(2), 176*math.sqrt(2))):
        res, r = best_route(0.03, R)
        outs.append((res, lemma_I(res, 0.03, J=J, rho=r)))
    (rf, of), (rt, ot) = outs
    ok = tv <= 1.75 and all(o['rI'] < 0.5 and o['delta'] > 0 and o['u'] > 1000 for _, o in outs) \
        and abs(rf['logb'] - 40.78) < 0.01 and abs(rt['logb'] - 41.08) < 0.01
    report(ok, f"Lemma I (proved): image part of every activity <= C_I |Y| e^(-0.03 (n - ext)) b0, log10 C_I = {of['CI']/math.log(10):.1f} flat / "
           f"{ot['CI']/math.log(10):.1f} twisted (mean-shift images dominate: sum r_P |img| = {of['Sm']:.1e}, op {of['So']:.1e}); "
           f"leftover rate {of['delta']:.3f} per link, r_I {of['rI']:.3f}; Lemma TV at ||Delta|| <= 1/3: worst ratio {tv:.3f} <= 1.75; "
           f"route with 10% of rho kept for t: flat 10^{rf['logb']:.2f}, twisted 10^{rt['logb']:.2f} (d* {rf['dstar']}, near {rf['dn']})")

if __name__ == "__main__":
    check_ring(); check_images(); check_route(); check_lemma_I()
    print("\nALL PASS" if not FAIL else f"\n{len(FAIL)} FAIL")
    sys.exit(1 if FAIL else 0)
