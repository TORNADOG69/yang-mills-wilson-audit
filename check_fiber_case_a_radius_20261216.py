#!/usr/bin/env python3
"""Checker for Fiber-Case-A-Radius-2026-12-16.md (stacked on #161).

#160 charged its Case A negative Bregman terms against delta^2/C_A (C_A = 3553), the cost a Case A block pays through its
own deviation. But the corridor part of those terms is absolute: every corridor coordinate is small-field (deviation
<= eta), so it is at most 1/2 omega c_q2(0) N_C eta^2 per bad block, whatever the block does (#159 section 4). A Case A
block also pays eps1^2/10 with eps1 ~ 25-105 eta. Against that the corridor term is below 2e-5. Only the kept
(Taylor/linear) part scales with the block's own deviation and has to be charged against delta^2/C_A.
That was 0.127 of #160's 0.813 at |x| <= 1.8e-12. The corridor part (0.686) capped the coarse radius. It is now gone,
so the radius can grow to #157's minimizer radius r_M = 9.7e-12, and the background step drops from 10^39.10 to 10^37.65.

Lines:
  1. #158's majorant quantities extended to |x| <= 9.7e-12: omega (curvature of the minimizer), |u*|, r_conv.
  2. #160's Case A share split at |x| <= 1.8e-12: corridor + kept = #160's 0.813; corridor against eps1^2/10.
  3. Self-consistent route at each radius up to r_M with the corrected Case A, #160's Case B and Lemma G share.
  4. Next limit (estimate): the kept Case A share is linear in omega and reaches 1 near |x| ~ 1.4e-11.
Run: python3 check_fiber_case_a_radius_20261216.py   (about 8 minutes, about 9 GB of memory for line 1)
"""
import sys, os, math, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check_fiber_background_large_field_20261216 as LF
import check_fiber_background_bregman_20261216 as BR
import check_fiber_l1_contraction_20261216 as LC

FAIL = []
def report(ok, msg):
    print(("PASS " if ok else "FAIL ") + msg); sys.stdout.flush()
    if not ok: FAIL.append(msg)

XIS = (1.8e-12, 4.0e-12, 6.0e-12, 8.0e-12, 9.7e-12)
R_M = 9.7e-12                                    # #157: minimizer exists, analytic, floor >= half, for ||x||_inf <= r_M
CW, THETA, GAMMA = LC.CW, LC.THETA, LC.GAMMA
CA = 1440*1.0002*math.pi**2/4                     # #160 Case A: delta^2/C_A part of max(eps1^2, delta_ch^2/144)/10 (Lie)

# ---------------- 1. #158's quantities at larger radius ----------------
def omega_at(xi, Tb, Ub, aA, st, blk, bpp, bnp, PP):
    """#158 check_majorant_side, one radius (code copied; only the radius list changes)."""
    M = LF.M; cg, cH = 603.0, 3.756e4
    def J(P, r, x): return M.plaq_maj(P, None, r, r, x, st.fib)
    Sx = LF.S_CERT/(1 - LF.S_CERT*cH*xi); ust = 2*Sx*cg*xi
    def dH(r):
        return max(sum(M.rowvals(M.plaq_maj(P, l, r, r, xi, st.fib))[1] - M.rowvals(M.plaq_maj(P, l, 0, 0, 0.0, st.fib))[1] for P in bpp[l])
                   + sum(M.rowvals(M.np_maj(P, l, r, r))[1] - M.rowvals(M.np_maj(P, l, 0, 0))[1] for P in bnp[l]) for l in blk)
    lo, hi = 0.0, 1e-4
    for _ in range(40):
        m = (lo + hi)/2
        if dH(m) <= LF.LAM1/2: lo = m
        else: hi = m
    rconv = lo - ust
    r1 = Ub*xi*1.001
    def ord2(f, r, x, Lam=1e8, h=1e4):
        f0 = f(0, 0); D = f(Lam*r, Lam*x) - f0; d = (f(h*r, h*x) - f0)/h
        return max(D - Lam*d, 0.0)/((1 - h/Lam)*Lam*Lam)
    Nn = max(sum(ord2(lambda r, x: M.rowvals(M.plaq_maj(P, l, r, r, x, st.fib))[0], r1, xi) for P in bpp[l])
             + sum(ord2(lambda r, x: M.rowvals(M.np_maj(P, l, r, r))[0], r1, 0) for P in bnp[l]) for l in blk)
    e = 2*Sx*Nn
    R2 = max(ord2(lambda r, x: J(P, r, x)[0, 0], r1 + e, xi) for P in PP)
    om = math.sqrt(3)*(Tb*xi + aA*e) + R2
    return om, ust, rconv

def check_omega():
    s4, s8, aA, aP = LF.check_realspace()
    Tb, Ub = LF.check_z4(s8, aA)
    M = LF.M; st = M.Struct(8); blk, bpp, bnp = M.block_tables(st)
    PP = [P for P in st.pp if P['sup'] & set(blk)]
    out = {xi: omega_at(xi, Tb, Ub, aA, st, blk, bpp, bnp, PP) for xi in XIS}
    o0 = out[1.8e-12]
    ok = abs(o0[0] - BR.OMEGA[1.8e-12]) < 0.01*BR.OMEGA[1.8e-12] and all(out[x][0]/x < 57.5 and out[x][2] > 5e-7 for x in XIS)
    report(ok, "#158's majorants out to #157's radius r_M = 9.7e-12: " + "; ".join(
        f"|x| {x:.1e}: omega {out[x][0]:.3e} ({out[x][0]/x:.1f} |x|), |u*| <= {out[x][1]:.2e}, r_conv {out[x][2]:.2e}" for x in XIS)
        + " (omega and |u*| linear in |x|; r_conv far above eta + |u*|)")
    return out

# ---------------- 2./3. costs ----------------
def costs(xi, om, ust, K, eta, shareG):
    nl = 7.4e-4*ust/5.426e-8                      # #160's Lemma N remainder (7.4e-4 at |u*| 5.43e-8), linear in |u*|
    mu = (5*om + math.sqrt(3)*xi)/(1 - nl)
    a = 12.0001**2*GAMMA; b = 12.0001*GAMMA*mu
    e1 = (-b + math.sqrt(b*b + 4*a*THETA*eta))/(2*a); T = mu + 12.0001*e1
    CB0 = CW*(1 + 1e-6)/(math.cos(T) - THETA)**2
    cB, kB = LC.delta_neg(CB0, K, om, {12.0001*e1: K['c20']*1.0001}, BR.NC_96); dBB = cB + kB[0]; CB = CB0/(1 - dBB)
    cA, kA = LC.delta_neg(CA, K, om, K['tab'], BR.NC_96); keptA = kA[0]
    corr_abs = 0.5*om*K['c20']*BR.NC_96          # absolute corridor term, per eta^2 (#159 section 4)
    netA = (1 - keptA)*e1**2/10 - corr_abs*eta**2
    return dict(nl=nl, mu=mu, e1=e1, CB=CB, dBB=dBB, keptA=keptA, cA_old=cA, corrA=corr_abs*eta**2/(e1**2/10),
                netA=netA, Ceff=CB/(1 - shareG))

def lemma_G(K, ust):
    lam = 0.1047 - 0.0063; half = 0.5*K['c3']/lam; gradH = 4.2e-6*ust/1.2e-7   # #160 Lemma H' (linear in |u*|)
    nsum = 1.0 + sum(((2*d + 1)**4 - (2*d - 1)**4)*math.exp(-0.07*d) for d in range(1, 40000))
    kapD = 135*nsum*155.9
    return gradH + 176*kapD*(gradH + half) + half

def solve(xi, om, ust, K, R):
    S, MI = LC.S, LC.MI; ga = lemma_G(K, ust); eta = xi/10; shareG = 0.0
    for it in range(60):
        c = costs(xi, om, ust, K, eta, shareG)
        base = S.C_bad; S.C_bad = c['Ceff']; r = MI.route_dt(0.04, 0.0, R)[0]; S.C_bad = base
        lx = 2*math.log10(10*r['rc']/xi); lb = max(r['logb'], lx)
        eta_new = r['rc']/math.sqrt(10**lb); shareG = c['CB']*BR.NC_96*math.sqrt(3)*ga/math.sqrt(10**lb)/r['rc']
        if it > 2 and abs(eta_new - eta) < 1e-10*eta: break
        eta = eta_new
    c = costs(xi, om, ust, K, eta, shareG)
    c.update(lb=lb, lr=r['logb'], lx=lx, eta=eta, shareG=shareG,
             ok=c['netA'] >= eta**2/c['CB'] and c['dBB'] < 0.01 and shareG < 0.05 and c['nl'] < 0.01 and 10*eta <= xi*(1 + 1e-9))
    return c

def check_split(om0, K0):
    c = solve(1.8e-12, om0[0], om0[1], K0, 0.0345/math.sqrt(2))
    tot = c['cA_old'] + c['keptA']
    report(abs(tot - 0.813) < 0.002 and c['corrA'] < 1e-6,
           f"#160's Case A share at |x| <= 1.8e-12 splits as corridor {c['cA_old']:.3f} + kept {c['keptA']:.3f} = {tot:.3f} (#160: 0.813). "
           f"The corridor coordinates are small-field (<= eta), so that term is at most 1/2 omega c_q2(0) N_C eta^2 per block: "
           f"{c['corrA']:.1e} of the Case A cost eps1^2/10 (eps1 = {c['e1']/c['eta']:.1f} eta), not {c['cA_old']:.3f} of delta^2/C_A")

def check_sweep(om):
    rows = []
    for xi in XIS:
        K = BR.check_constants(xi, om[xi][1])
        f = solve(xi, om[xi][0], om[xi][1], K, 0.0345); t = solve(xi, om[xi][0], om[xi][1], K, 0.0345/math.sqrt(2))
        rows.append((xi, f, t))
    ok = all(f['ok'] and t['ok'] for _, f, t in rows)
    xi, f, t = rows[-1]
    ok = ok and xi <= R_M and abs(t['lb'] - 37.65) < 0.01 and t['lx'] > t['lr']
    report(ok, "corrected Case A, #160's Case B, Lemma G folded in, self-consistent eta = rho_c/sqrt(beta) <= |x|/10: " + "; ".join(
        f"|x| {x:.1e}: 10^{f_['lb']:.2f} / 10^{t_['lb']:.2f} (C_bad {t_['Ceff']:.3f}, kept Case A {t_['keptA']:.3f}, net Case A "
        f"{t_['netA']/t_['eta']**2:.0f} eta^2, eps1 {t_['e1']/t_['eta']:.1f} eta, Case B {t_['dBB']:.1e}, Lemma G {t_['shareG']:.1e}, "
        f"Lemma N remainder {t_['nl']:.1e})" for x, f_, t_ in rows)
        + f". At r_M the background step is 10^{f['lb']:.2f} flat / 10^{t['lb']:.2f} twisted (#160/#161: 10^39.10 / 10^39.11); "
        f"the KP route alone would give 10^{f['lr']:.2f} / 10^{t['lr']:.2f}, so the coarse radius still binds")
    return rows

def check_next(rows):
    """Estimate: keptA is linear in omega (all its terms carry one factor omega; c_q2, c_q1 move by < 1% over the grid)."""
    xs = [x for x, _, _ in rows]; ks = [t['keptA'] for _, _, t in rows]
    slope = (ks[-1] - ks[0])/(xs[-1] - xs[0]); x1 = xs[-1] + (1 - ks[-1])/slope
    lin = max(abs(k - (ks[0] + slope*(x - xs[0]))) for x, k in zip(xs, ks))
    rc = rows[-1][2]['rc'] if 'rc' in rows[-1][2] else None
    report(lin < 0.02 and 1.2e-11 < x1 < 1.6e-11,
           f"next limit (estimate): the kept Case A share is linear in |x| (deviation from the line {lin:.3f}) and reaches 1 at "
           f"|x| ~ {x1:.2e}, so a larger r_M alone gains at most about {2*math.log10(x1/xs[-1]):.2f} decades")

if __name__ == "__main__":
    t0 = time.time()
    LC.patch()                                   # #161 Lemma C in the KP route
    om = check_omega()
    check_split(om[1.8e-12], BR.check_constants(1.8e-12, om[1.8e-12][1]))
    rows = check_sweep(om)
    check_next(rows)
    print(f"\n{'ALL PASS' if not FAIL else str(len(FAIL)) + ' FAIL'}  ({time.time() - t0:.0f} s)")
    sys.exit(1 if FAIL else 0)
