#!/usr/bin/env python3
"""Checker for Fiber-Lemma-G-CS-2026-12-16.md (stacked on #166).

#160's Lemma G (gradient of the rest integral at the background) bounds the rest-region Dirichlet inverse row sum
kappa_D by summing RW1's entry bound e^{-gamma d}/lambda over the lattice. #148's Lemma CS (Cauchy-Schwarz with the
weighted l2 bound) does the same sum with the square root of the volume factor. With #151's linear-weight floor
(transferred to Dirichlet sets by #148's Lemma LW, w = 8 cones) kappa_D drops from 3.4e11 to 1.2e6.

Lines:
  1. kappa_D by Lemma CS over gamma (linear weights, w = 8), with the background Hessian change subtracted from the
     weighted floor; crude #160 value for comparison.
  2. #166's route with the new Lemma G: background step thresholds, flat and twisted, with #162's Case B cap (1%) and
     larger caps (Case B is a proved bound folded into C_bad; the cap is only a margin).
  3. Bookkeeping: #151 and #152 used w = 1 in Lemma CS with linear-weight constants (should be 8). Rerun with w = 8:
     thresholds unchanged (the row-sum terms don't bind there).
Run: python3 check_fiber_lemma_g_cs_20261216.py   (about 3 minutes, under 2 GB)
"""
import sys, os, math, time
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check_fiber_floor_left_inverse_20261216 as FL
import check_fiber_covariant_reference_20261216 as CR
FAIL = []
def report(ok, msg):
    print(("PASS " if ok else "FAIL ") + msg); sys.stdout.flush()
    if not ok: FAIL.append(msg)

FL.NMU = max(float(np.linalg.norm(np.abs(FL.DC[FL.OFF[:, mu] == 1]).sum(0), 2)) for mu in range(4))
LAM0 = 0.1047                                   # #151 certified flat floor (0.104723 with rigorous rounding)
LIN = (6.0, 3.4772, 5.4177, 29.05)              # #166 line 3 (||D*E||, a_u, a_omega, ||D||), rounded up
P0 = 3e-10
Dd = np.arange(0, 200001, dtype=np.float64)
SH = np.where(Dd == 0, 1.0, (2*Dd + 1)**4 - (2*Dd - 1)**4)
def T(a): return float((SH*np.exp(-a*Dd)).sum())           # sum over blocks y of e^{-a d(x,y)}, d = block l_inf distance

def dH_bg(p):
    q = CR.pieces(p, *LIN)
    return math.sqrt(3)*(CR.CH + CR.L3)*q['xi'] + math.sqrt(3)*CR.L3*q['us']   # Hessian change at u* (local frame), l2 <= l_inf row sum

def kap_cs(g, dH):
    l = FL.lam_rw(LAM0, g) - math.exp(g)*dH           # range-1 (block) perturbation costs e^gamma in the weighted norm
    return math.sqrt(8*135*T(2*g))/l if l > 0 else math.inf

def kap_crude(g=0.07, K=155.9):
    return 135*(1.0 + sum(((2*d + 1)**4 - (2*d - 1)**4)*math.exp(-g*d) for d in range(1, 40000)))*K

def check_kappa():
    dH = dH_bg(P0)
    gs = np.round(np.arange(0.02, 0.0701, 0.005), 4)
    vals = [(kap_cs(g, dH), g) for g in gs]
    kb, gb = min(vals)
    kc = kap_crude()
    report(kb < 1.25e6 and kc > 3e11 and dH < 2e-3,
           f"Lemma CS for #160's kappa_D (linear weights e^(+-gamma x_mu), #151 floor via #148 Lemma LW, w = 8, 135 coordinates "
           f"per block, background Hessian change {dH:.1e} at p {P0:.0e} subtracted with e^gamma): "
           + ", ".join(f"gamma {g:.3f}: {k:.2e}" for k, g in vals[::2])
           + f"; best {kb:.3e} at gamma {gb:.3f} vs #160's crude {kc:.3e} (factor {kc/kb:.1e})")
    return kb

def route(KD, caps=(0.01, 0.1, 0.5)):
    import check_fiber_case_a_radius_20261216 as CA
    LC, BR = CA.LC, CA.BR; LC.patch(); MI, S = LC.MI, LC.S
    q0 = CR.pieces(P0, *LIN); K = BR.check_constants(q0['xi'], q0['ust'])
    lam = 0.1047 - 0.0063; half = 0.5*K['c3']/lam
    def ga_of(ust):
        gradH = 4.2e-6*ust/1.2e-7
        return gradH + 176*KD*(gradH + half) + half
    ga = ga_of(q0['ust'])
    def at(lb, r, pf, capB):
        eta = r['rc']/math.sqrt(10**lb)
        if pf*eta > P0: return False, None
        q = CR.pieces(pf*eta, *LIN); shareG = 0.0
        for _ in range(4):
            c = CA.costs(q['xi'], q['om'], q['ust'], K, eta, shareG)
            shareG = c['CB']*BR.NC_96*math.sqrt(3)*ga/math.sqrt(10**lb)/r['rc']
        ok = (c['netA'] >= eta**2/c['CB'] and c['dBB'] < capB and shareG < 0.05 and c['nl'] < 0.01 and r['logb'] <= lb
              and q['kap'] < 0.5)
        return ok, dict(lb=lb, lr=r['logb'], om=q['om'], eta=eta, dBB=c['dBB'], C=c['Ceff'], sG=shareG, netA=c['netA']*c['CB']/eta**2)
    out = {}
    for pf in (1.0, 29*math.sqrt(3)):
        for capB in caps:
            for R, nm in ((0.0345, 'flat'), (0.0345/math.sqrt(2), 'twisted')):
                C = 6.566
                for _ in range(8):
                    base = S.C_bad; S.C_bad = C; r = MI.route_dt(0.04, 0.0, R)[0]; S.C_bad = base
                    lo, hi = 25.0, 45.0
                    for _ in range(40):
                        m = (lo + hi)/2
                        if at(m, r, pf, capB)[0]: hi = m
                        else: lo = m
                    ok, info = at(hi, r, pf, capB)
                    if not ok or abs(info['C'] - C) < 1e-4*C: break
                    C = info['C']
                out[(pf, capB, nm)] = (ok, info)
    return ga, out

def check_route(KD):
    ga, out = route(KD)
    f = lambda k: out[k][1]
    good = all(o for o, _ in out.values())
    t = f((1.0, 0.01, 'twisted'))
    report(good and t['lb'] < 36.73 - 2 and t['sG'] < 1e-4,
           f"#166's route with Lemma G constant {ga:.2e} (was about 1.9e19): " + "; ".join(
           f"p <= {pf:.1f} eta, Case B cap {cb}: 10^{f((pf, cb, 'flat'))['lb']:.2f} flat / 10^{f((pf, cb, 'twisted'))['lb']:.2f} twisted "
           f"(KP 10^{f((pf, cb, 'twisted'))['lr']:.2f}, C_bad {f((pf, cb, 'twisted'))['C']:.2f}, Case B {f((pf, cb, 'twisted'))['dBB']:.3f}, "
           f"Lemma G {f((pf, cb, 'twisted'))['sG']:.1e}, eta {f((pf, cb, 'twisted'))['eta']:.1e})"
           for pf in (1.0, 29*math.sqrt(3)) for cb in (0.01, 0.1, 0.5))
           + ". #166: 10^36.73 (p <= eta, Lemma G at 5%), 10^36.93 (no interface)")
    return out

def check_w8():
    import check_fiber_twisted_floor_20261216 as TF, check_fiber_symbol_decay_20261216 as S
    import check_fiber_strip_split_20261216 as SS, check_fiber_ng_bookkeeping_20261216 as NB
    class C8(S.Consts):
        def __init__(s, *a, w_lin=8, **k):
            super().__init__(*a, **k)
            s.rowS = math.sqrt(w_lin*45*s.T2[0])*s.K*176*math.exp(s.gam); s.tail = np.sqrt(w_lin*45*s.T2)*s.K
            s.c = np.minimum(60.5, s.K*np.sqrt(w_lin*s.T2))
    m_old = 0.0177; bp = SS.lref_123(m_old, 1/(2/121 - 94.5*(math.cosh(m_old) - 1)), SS.DF)
    def run(R, w):
        best = None
        for g in (0.05, 0.06, 0.07):
            for m in (0.038, 0.04, 0.042, 0.044):
                l1, l2 = FL.lam_rw(LAM0, g), LAM0 - 94.5*(math.cosh(m) - 1)
                if l1 <= 0 or l2 <= 0: continue
                c = C8('F', g, 1/l1, 1, m/2, m, 1/l2, 34.15 + TF.lref_R(m, 1/l2, SS.DF - 0.03, R) - bp, cs=True, w_lin=w)
                res = NB.route_full(c, 2*c.d0 + 1, 0.03)
                if best is None or res['logb'] < best['logb']: best = res
        return best['logb']
    v = {(w, nm): run(R, w) for w in (1, 8) for R, nm in ((0.0345, 'flat'), (0.0345/math.sqrt(2), 'twisted'))}
    report(abs(v[(8, 'flat')] - v[(1, 'flat')]) < 0.005 and abs(v[(8, 'twisted')] - v[(1, 'twisted')]) < 0.005,
           f"#151/#152 routes with Lemma CS cone factor w = 8 (correct for linear weights) vs the w = 1 they used: "
           f"flat 10^{v[(8, 'flat')]:.2f} vs 10^{v[(1, 'flat')]:.2f}, twisted 10^{v[(8, 'twisted')]:.2f} vs 10^{v[(1, 'twisted')]:.2f} (unchanged)")

if __name__ == "__main__":
    t0 = time.time()
    KD = check_kappa()
    check_route(KD)
    check_w8()
    print(f"\n{'ALL PASS' if not FAIL else str(len(FAIL)) + ' FAIL'}  ({time.time() - t0:.0f} s)")
    sys.exit(1 if FAIL else 0)
