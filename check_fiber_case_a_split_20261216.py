#!/usr/bin/env python3
"""Checker for Fiber-Case-A-Split-2026-12-16.md (stacked on #167).

#160's Case A negative Bregman share ("kept" part, #159 section 4) is what binds #167's background step: at 10^33.47 it
is 0.950 of the Case A cost. It was bounded with every outside coordinate at the block's own deviation delta_c, and
against delta^2/C_A only. But Case A's cost is max(eps1^2, delta_ch^2/144.0024)/10, and the 466 outside coordinates are
small-field (<= eta). So the outside part is charged against eps1^2/10 and the block part against delta^2/C_A.

Also a slip: the linear branch charged sum |U_p - W_p| <= 312 delta_ch against #93's chord cost delta_ch^2/576. In Case A
the chord cost is delta_ch^2/1440.024 (#160 section 6). Fixed here; it does not move #167's threshold (the Taylor branch
binds there).

Section 3 (the main point): #159's linear branch bounded the kept terms of one bad block with every outside coordinate
<= eta. A neighbouring bad block breaks that. The repair uses the exact cancellation of large coordinates in the linear
term (u* is critical), Young's inequality for bad coordinates below d0, and a 1% slice of the positive terms for
|U_p - W_p|. #167's 10^33.47 survives the repair (share 0.916); with the split and free theta the step is 10^33.41.

Lines:
  1. The split at #167's threshold (isolated block, #159's assumption): 0.950 -> 0.274.
  1b. The repaired share at the same point (any neighbours): 0.916.
  2. #167's route with the repaired share and #160's theta chosen per threshold (theta in 1e-4 ... 0.1; #160 fixed 1e-4):
     background step thresholds, flat and twisted, Case B caps 1% / 10% / 50%.
  3. What binds at the new threshold.
Run: python3 check_fiber_case_a_split_20261216.py   (about 4 minutes, under 2 GB)
"""
import sys, os, math, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check_fiber_lemma_g_cs_20261216 as G
import check_fiber_covariant_reference_20261216 as CR
import check_fiber_case_a_radius_20261216 as CA
LC, BR = CA.LC, CA.BR; LC.patch(); MI, S = LC.MI, LC.S
M = BR.M
FAIL = []
def report(ok, msg):
    print(("PASS " if ok else "FAIL ") + msg); sys.stdout.flush()
    if not ok: FAIL.append(msg)

P1 = 3e-9                                        # largest coarse size p the route may use (#167: 3e-10)
CHORD_A = 1440.024                               # Case A chord cost delta_ch^2/(144.0024*10) (#160 section 6)
D0S = (0.003, 0.005, 0.0075, 0.009, 0.01, 0.011, 0.0125, 0.015, 0.0175, 0.02)
S_POS = 0.01                                     # fraction of the K_L positive terms spent on |U_p - W_p| (section 3)

def constants(p):
    """#159/#160 majorant constants at |x| = 18 p, plus the Taylor row sums c_q2(d0) on a longer d0 grid.
    The pivot majorant (#92 closed form) stops converging near d0 = 0.02, so the grid stops at 0.015."""
    q = CR.pieces(p, *G.LIN); K = BR.check_constants(q['xi'], q['ust'])
    st = M.Struct(8); blk, bpp, bnp = M.block_tables(st)
    def c(r, k):
        return max(sum(M.rowvals(M.plaq_maj(P, l, r, r, q['xi'], st.fib))[k] for P in bpp[l])
                   + sum(M.rowvals(M.np_maj(P, l, r, r))[k] for P in bnp[l]) for l in blk)
    K['tab2'] = {d0: c(d0 + q['ust'], 1) for d0 in D0S}
    K['tabB'] = {r: c(r + q['ust'], 1) for r in RB}
    return K

def kept_old(K, om, chord=576.0, tab=None):
    """#160's kept share (LC.delta_neg), with the chord constant as a parameter."""
    best = None
    for d0, c2 in (tab or K['tab']).items():
        tay = CA.CA*0.5*om*c2*(2*K['nB'] + K['nout'])*(1/(1 - d0**2/24))**2
        lin = (chord*om*K['nlk']*math.pi/2 + CA.CA*om*K['c1']*(K['nB'] + K['nout']*1e-11/d0))/d0
        kept = max(tay, lin)
        if best is None or kept < best[0]: best = (kept, d0, tay, lin)
    return best

def kept_split(K, om, eta, e1):
    """Case A negative kept terms over the Case A cost max(eps1^2/10, delta^2/C_A) (Lie delta).
    Taylor (block deviation delta <= d0): sum |R_p| <= 1/2 c_q2(d0) L(d0) (2 nB delta^2 + nout eta^2). The block part is
    charged to delta^2/C_A, the outside part (eta <= eps1/5) to eps1^2/10.
    Linear (delta >= d0): sum |R_p| <= nlk delta_ch + c_q1 (nB delta + nout eta), all charged to delta^2/C_A
    (chord part to delta_ch^2/1440.024 with delta_ch >= 2 delta/pi)."""
    best = None
    for d0, c2 in K['tab2'].items():
        Ld = (1/(1 - d0**2/24))**2
        tay_b = CA.CA*0.5*om*c2*2*K['nB']*Ld
        tay_o = 10*0.5*om*c2*K['nout']*Ld*eta**2/e1**2
        lin = (CHORD_A*om*K['nlk']*math.pi/2 + CA.CA*om*K['c1']*K['nB'])/d0 + CA.CA*om*K['c1']*K['nout']*eta/d0**2
        kept = max(tay_b + tay_o, lin)
        if best is None or kept < best[0]: best = (kept, d0, tay_b, tay_o, lin)
    return best

THETAS = (1e-4, 1e-3, 3e-3, 1e-2, 3e-2, 0.1)
CGRID = (6.42, 6.5, 6.6, 6.8, 7.2, 8.0, 10.0)        # C_bad values fed to the KP route (Ceff must not exceed it)
RB = (1e-6, 1e-5, 1e-4, 1e-3)                    # Case B Taylor radii (deviations <= 12.0001 eps1)

def kept_fix(K, om, eta, e1):
    """Section 3: the Case A kept share with neighbouring bad blocks of any size (repairs #159's linear branch).
    L = coordinates with |Delta_l| > d0, K_L = plaquettes depending on L, K_S = the other kept plaquettes.
    K_S: Taylor, every coordinate charged to its own block (block part vs delta^2/C_A, good part vs eps1^2/10).
    K_L: R_p = (U_p - W_p) - dU_p(u*) Delta.
      <w, U_p - W_p> >= -(s/2)|U_p - W_p|^2 - omega^2/(2s): costs scale by 1/(1 - s); omega^2 part per large block 179 x.
      sum_{K_L} <w, dU Delta> has zero coefficient on every L-coordinate (u* critical, all their plaquettes in K_L);
      the rest: good coordinates (<= eta) and bad coordinates <= d0, by Young with a = d0 sqrt(nB/n_all):
      omega c1 |Delta_l| <= omega c1 (Delta_l^2/(2a) + a/2), first part to l's own block, second to the large block.
    Returns (share, d0, a, parts)."""
    s = S_POS; CAp = CA.CA/(1 - s); nB, nall, nk = K['nB'], K['nB'] + K['nout'], K['nk']
    k = CAp*om*K['c1']; best = None
    for d0, c2 in K['tab2'].items():
        Ld = (1/(1 - d0**2/24))**2
        tay_b = CAp*0.5*om*c2*2*nB*Ld
        tay_o = 10/(1 - s)*0.5*om*c2*K['nout']*Ld*eta**2/e1**2
        a = d0*math.sqrt(nB/nall)
        young = k*(nB/(2*a) + nall*a/(2*d0**2))
        good = k*nall*eta/d0**2 + CAp*nk*om**2/(2*s*d0**2)
        tot = tay_b + tay_o + young + good
        if best is None or tot < best[0]: best = (tot, d0, a, dict(tay_b=tay_b, tay_o=tay_o, young=young, good=good))
    return best

def costs_t(K, xi, om, ust, eta, shareG, theta):
    """#162's costs (CA.costs) with #160's theta free and the split Case A share.
    theta enters #160 only through Lemma N's remainder: d T Gamma <= theta eta <= theta delta (Case B), which fixes eps1 by
    12.0001 eps1 (mu + 12.0001 eps1) Gamma = theta eta and costs (cos T - theta)^2 in Case B. #160 took theta = 1e-4."""
    nl = 7.4e-4*ust/5.426e-8
    mu = (5*om + math.sqrt(3)*xi)/(1 - nl)
    a = 12.0001**2*CA.GAMMA; b = 12.0001*CA.GAMMA*mu
    e1 = (-b + math.sqrt(b*b + 4*a*theta*eta))/(2*a); T = mu + 12.0001*e1
    rB = next((r for r in RB if r >= 12.0001*e1), None)
    if rB is None or 12.0001*e1 > 1/6: return None
    kA = kept_fix(K, om, eta, e1)
    CB0 = CA.CW*(1 + 1e-6)/(math.cos(T) - theta)**2/(1 - S_POS)
    cB, kB = LC.delta_neg(CB0, K, om, {12.0001*e1: K['tabB'][rB]}, BR.NC_96)
    adjB = CB0*om*K['c1']*K['nB']/(2*kA[2])            # Case B block next to a large block: its Young part (section 3)
    dBB = cB + kB[0] + adjB; CB = CB0/(1 - dBB)
    corr_abs = 0.5*om*K['c20']*BR.NC_96
    netA = (1 - kA[0])*e1**2/10 - corr_abs*eta**2
    return dict(nl=nl, mu=mu, e1=e1, CB=CB, dBB=dBB, adjB=adjB, keptA=kA[0], kA=kA, netA=netA, Ceff=CB/(1 - shareG), theta=theta)

# ---------------- 1. the split at #167's threshold ----------------
def check_split(K):
    S.C_bad = 6.47; r = MI.route_dt(0.04, 0.0, 0.0345/math.sqrt(2))[0]; S.C_bad = 6.566
    eta = r['rc']/math.sqrt(10**33.47); q = CR.pieces(eta, *G.LIN)
    c = CA.costs(q['xi'], q['om'], q['ust'], K, eta, 0.0)
    o = kept_old(K, q['om']); o2 = kept_old(K, q['om'], CHORD_A); n = kept_split(K, q['om'], eta, c['e1'])
    report(abs(o[0] - c['keptA']) < 1e-9 and abs(o2[0] - o[0]) < 1e-9 and n[0] < 0.3 and n[3] < 1e-3,
           f"Case A kept share at #167's 10^33.47 (omega {q['om']:.2e}, eta {eta:.2e}, eps1 {c['e1']/eta:.2f} eta): #167 "
           f"{o[0]:.3f} (Taylor binds at d0 {o[1]}); with the chord fix 576 -> 1440 still {o2[0]:.3f} (linear branch "
           f"{o2[3]:.3f} at that d0, was {o[3]:.3f}); split: block {n[2]:.3f} + outside {n[3]:.1e} (Taylor) vs linear "
           f"{n[4]:.3f}, best {n[0]:.3f} at d0 {n[1]} (isolated bad block, as #159 assumed)")
    f = kept_fix(K, q['om'], eta, c['e1']); P = f[3]
    report(f[0] < 1,
           f"repaired share at the same point, neighbouring bad blocks of any size (section 3): Taylor block {P['tay_b']:.3f} + "
           f"good {P['tay_o']:.1e} + Young {P['young']:.3f} + eta/omega^2 terms {P['good']:.1e} = {f[0]:.3f} at d0 {f[1]} "
           f"(a = {f[2]:.1e}); below 1, so #167's 10^33.47 survives the repair (not by much)")
    return n

# ---------------- 2. route ----------------
def route(K, KD, caps=(0.01, 0.1, 0.5)):
    lam = 0.1047 - 0.0063; half = 0.5*K['c3']/lam
    q1 = CR.pieces(P1, *G.LIN)
    gradH = 4.2e-6*q1['ust']/1.2e-7
    ga = gradH + 176*KD*(gradH + half) + half
    def at(lb, r, pf, capB):
        eta = r['rc']/math.sqrt(10**lb)
        if pf*eta > P1: return False, None
        q = CR.pieces(pf*eta, *G.LIN); best = None
        for th in THETAS:
            shareG = 0.0
            for _ in range(4):
                c = costs_t(K, q['xi'], q['om'], q['ust'], eta, shareG, th)
                if c is None: break
                shareG = c['CB']*BR.NC_96*math.sqrt(3)*ga/math.sqrt(10**lb)/r['rc']
            if c is None: continue
            ok = (c['netA'] >= eta**2/c['CB'] and c['dBB'] < capB and shareG < 0.05 and c['nl'] < 0.01 and r['logb'] <= lb
                  and q['kap'] < 0.5 and c['Ceff'] <= r['C'])
            info = dict(lb=lb, lr=r['logb'], om=q['om'], eta=eta, dBB=c['dBB'], C=c['Ceff'], sG=shareG, kA=c['keptA'],
                        netA=c['netA']*c['CB']/eta**2, kap=q['kap'], nl=c['nl'], d0=c['kA'][1], th=th, e1=c['e1']/eta)
            if ok and (best is None or c['Ceff'] < best['C']): best = info
        return (best is not None), best
    out = {}; RC = {}
    for pf in (1.0, 29*math.sqrt(3)):
        for capB in caps:
            for R, nm in ((0.0345, 'flat'), (0.0345/math.sqrt(2), 'twisted')):
                ok, info = False, None
                for C in CGRID:
                    if (C, R) not in RC:
                        base = S.C_bad; S.C_bad = C; RC[(C, R)] = dict(MI.route_dt(0.04, 0.0, R)[0]); S.C_bad = base
                    r = dict(RC[(C, R)]); r['C'] = C
                    lo, hi = 25.0, 45.0
                    for _ in range(40):
                        m = (lo + hi)/2
                        if at(m, r, pf, capB)[0]: hi = m
                        else: lo = m
                    o, i = at(hi, r, pf, capB)
                    if o and (info is None or i['lb'] < info['lb']): ok, info = o, i
                out[(pf, capB, nm)] = (ok, info)
    return ga, out

def check_route(K, KD):
    ga, out = route(K, KD)
    f = lambda k: out[k][1]
    good = all(o for o, _ in out.values())
    t = f((1.0, 0.1, 'twisted')); t1 = f((1.0, 0.01, 'twisted'))
    report(good and t['lb'] < 33.47 and t1['lb'] < 33.51 + 0.1 and t['dBB'] < 0.05,
           f"#167's route with the repaired Case A share and free theta (Lemma G constant {ga:.2e}, p up to {P1:.0e}): " + "; ".join(
           f"p <= {pf:.1f} eta, Case B cap {cb}: 10^{f((pf, cb, 'flat'))['lb']:.2f} flat / 10^{f((pf, cb, 'twisted'))['lb']:.2f} twisted "
           f"(KP 10^{f((pf, cb, 'twisted'))['lr']:.2f}, Case A kept {f((pf, cb, 'twisted'))['kA']:.3f}, Case B {f((pf, cb, 'twisted'))['dBB']:.3f}, "
           f"Lemma G {f((pf, cb, 'twisted'))['sG']:.1e}, theta {f((pf, cb, 'twisted'))['th']:.0e}, eps1 {f((pf, cb, 'twisted'))['e1']:.0f} eta, eta {f((pf, cb, 'twisted'))['eta']:.1e})"
           for pf in (1.0, 29*math.sqrt(3)) for cb in (0.01, 0.1, 0.5))
           + ". #167: 10^33.51 (cap 1%) / 10^33.47 at p <= eta, 10^36.92 / 10^36.85 at p <= 50.2 eta")
    return out

# ---------------- 3. what binds ----------------
def check_next(out):
    t = out[(1.0, 0.5, 'twisted')][1]; t1 = out[(1.0, 0.01, 'twisted')][1]
    lines = []
    for nm, info in (("cap 50%", t), ("cap 1%", t1)):
        lines.append(f"{nm}: Case A kept {info['kA']:.3f} (d0 {info['d0']}), net Case A cost / (eta^2/C_bad) {info['netA']:.3f}, "
                     f"theta {info['th']:.0e}, eps1 {info['e1']:.0f} eta, C_bad {info['C']:.2f}, Case B {info['dBB']:.3f}, Lemma G {info['sG']:.1e}, Newton contraction {info['kap']:.1e}, Lemma N {info['nl']:.1e}")
    report(True, "at the new threshold (twisted, p <= eta): " + "; ".join(lines))

def main():
    t0 = time.time()
    K = constants(P1)
    n = check_split(K)
    KD = kappa_at(P1)
    out = check_route(K, KD)
    check_next(out)
    print(f"{'ALL PASS' if not FAIL else str(len(FAIL)) + ' FAIL'} ({time.time() - t0:.0f} s)")
    sys.exit(1 if FAIL else 0)

def kappa_at(p):
    """#167 line 1 at coarse size p: Lemma CS row sum with the background Hessian change at p."""
    import numpy as np
    dH = G.dH_bg(p)
    vals = [(G.kap_cs(g, dH), g) for g in np.round(__import__('numpy').arange(0.02, 0.0701, 0.005), 4)]
    kb, gb = min(vals)
    report(kb < 2e6 and dH < 0.02, f"#167's kappa_D at p {p:.0e} (Hessian change {dH:.1e}): {kb:.3e} at gamma {gb:.3f}")
    return kb

if __name__ == "__main__":
    main()
