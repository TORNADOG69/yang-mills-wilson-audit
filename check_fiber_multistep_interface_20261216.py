#!/usr/bin/env python3
"""Checker for Fiber-Multistep-Interface-2026-12-16.md (stacked on #154).

1. Lemma P (Cauchy + weighted Schur): the fiber Hessian of a local polymer correction E = sum_X E(X), analytic on
   the polydisc |Im b| <= R_E, obeys ||e^{gamma w} Hess E e^{-gamma w}|| <= 2 m eps_w / R_E^2 with
   eps_w = sup_i sum_{X ni i} |X| sup|E(X)| e^{gamma ext(X)} (m coordinates per block). Random test family.
2. Proposition R (rate across a step): a level-k polymer gas with KP rate kappa has a finite level-(k+1) weighted
   norm at rate gamma_s when kappa > gamma_s/2 (block factor 2), with the bound 16 e^{gamma_s}/(e (kappa - gamma_s/2));
   the thin worst case diverges for kappa < gamma_s/2.
3. Thresholds: #154's route with #91's slack delta as a parameter. The output KP rate is
   kappa = gamma_s - delta - tau - eps. #154's choice (delta = gamma_s/2) never iterates; retuned pairs do.
Run: python3 check_fiber_multistep_interface_20261216.py   (about 1 minute)
"""
import sys, os, math
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check_fiber_twist_rate_20261216 as TR
S, SS, TW = TR.S, TR.SS, TR.TW
GS, LSC, EPS = TR.GS, TR.LSC, TR.EPS

FAIL = []
def report(ok, msg):
    print(("PASS " if ok else "FAIL ") + msg); sys.stdout.flush()
    if not ok: FAIL.append(msg)

# ---- 1. Lemma P on a random polymer family ----
def check_lemma_P(trials=60, seed=3):
    """Ring of N blocks, m real coordinates per block. Polymers X = time intervals [x, x + s), E(X)(b) =
    a_X cos(v_X . b_X) with |a_X| = eps e^{-k s}, random v_X. sup over |Im b| <= R of |E(X)| = |a_X| cosh(R |v_X|_1).
    Hessian at a random real point; weighted Schur norm with w = time coordinate on the window centred at the
    row block (ring distance), against 2 m eps_w / R^2."""
    rng = np.random.default_rng(seed); worst = 0.0
    for _ in range(trials):
        N, m = int(rng.integers(8, 16)), int(rng.integers(1, 4)); R = float(rng.uniform(0.05, 0.5))
        k = float(rng.uniform(0.3, 2.0)); g = float(rng.uniform(0.0, 0.25)); smax = int(rng.integers(1, 5))
        b = rng.normal(size=N*m); Hs = np.zeros((N*m, N*m)); supE = {}
        for x in range(N):
            for s in range(1, smax + 1):
                idx = np.array([((x + t) % N)*m + c for t in range(s) for c in range(m)])
                v = rng.normal(size=len(idx)); a = math.exp(-k*s)*rng.choice([-1, 1])
                Hs[np.ix_(idx, idx)] += -a*np.cos(v @ b[idx])*np.outer(v, v)
                supE[(x, s)] = abs(a)*math.cosh(R*np.abs(v).sum())
        dist = lambda i, j: min(abs(i//m - j//m), N - abs(i//m - j//m))
        W = np.array([[math.exp(g*dist(i, j)) for j in range(N*m)] for i in range(N*m)])
        schur = float(np.max(np.sum(np.abs(Hs)*W, axis=1)))
        epsw = max(sum(s*m*supE[(x, s)]*math.exp(g*(s - 1)) for x in range(N) for s in range(1, smax + 1)
                       if (i - x) % N < s) for i in range(N))
        worst = max(worst, schur/(2*epsw/R**2))
    report(worst <= 1, f"Lemma P: weighted Schur norm of Hess E / (2 eps_w / R_E^2) <= {worst:.3f} over {trials} random polymer families "
           f"(m coordinates per block counted in eps_w through |X|)")

# ---- 2. Proposition R ----
def check_prop_R():
    """Worst case at level k: thin polymers along time, |X| = ext = s, with KP norm 1: |E(X)| = c_s e^{-kappa s},
    c_s = 6/(pi^2 s^3) (s placements through a block, sum_s s c_s = 1). A level-(k+1) block holds 2 of them in
    time, so 2 s placements meet it; the polymer covers ceil(s/2)+1 next blocks and has next extent ceil(s/2)+1.
    Exact level-(k+1) weighted norm at gamma_s vs the general bound 16 e^{gamma} / (e (kappa - gamma/2))."""
    rows = []; ok = True
    s = np.arange(1, 400001, dtype=float); h = np.ceil(s/2) + 1
    for kappa in (0.03, 0.049, 0.051, 0.06, 0.09):
        lt = np.log(2*s) + np.log(6/(math.pi**2*s**3)) - kappa*s + np.log(h) + GS*h
        grows = lt[-1] > lt[-100000]
        val = float(np.exp(lt).sum()) if not grows else float('inf')
        bound = 16*math.exp(GS)/(math.e*(kappa - GS/2)) if kappa > GS/2 else float('inf')
        rows.append((kappa, val, grows, bound)); ok &= (grows if kappa < GS/2 else (not grows and val <= bound))
    report(ok, "Proposition R: level-(k+1) weighted norm at gamma_s = 0.1 of a level-k gas with KP norm 1 at rate kappa "
           "(thin worst case vs general bound): " + "; ".join(f"kappa {k}: " + ("diverges" if g else f"{v:.2f} <= {b:.0f}") for k, v, g, b in rows))

# ---- 3. thresholds with delta as a parameter ----
def lref_delta(m1, K1, dfl, R, delta, rhoT=238.6):
    """#123's KP threshold as in #152's lref_R, with #91's slack delta as a parameter (lref_R fixes delta = m1/2)."""
    M = 4.42; NPL = 45*18; NPIV = 4; NLINK = 45; Bsz, Ncomp = 81, 135
    r = np.arange(0, 400000); cnt = (2*r + 1.0)**4 - np.maximum(2*r - 1.0, 0)**4
    s1 = float((cnt*(1 + r)*np.exp(-delta*r)).sum())
    Wc = (Bsz*Ncomp)**2*K1*math.exp(2*m1); coef = 8*math.e**2*Wc*s1/dfl**2
    def epsf(beta):
        t = math.sqrt(3)*rhoT/(R*math.sqrt(beta))
        return math.expm1(NPL*M*t**3/(1 - t) + (NPIV*0.439 + NLINK*4.1e-4)*t**2), t
    lo, hi = 5.0, 80.0
    for _ in range(200):
        mid = (lo + hi)/2; e_, t_ = epsf(10**mid)
        if t_ < 0.5 and math.e*coef*e_ <= 0.5 and e_*math.e/(1 - math.e*coef*e_) <= 0.5: hi = mid
        else: lo = mid
    return hi

def route_dt(delta, tau, R, fi=TR.FI):
    best = None
    for r in (0.03, 0.05):
        c = S.Consts("C", GS, 1/LSC, 8, GS - delta - tau - EPS, GS, 1/LSC,
                     34.15 + lref_delta(GS, 1/LSC, SS.DF - r, R, delta) - TR.BP, cs=True)
        c.gam = GS - tau
        try: res = TR.route_tau(c, 2*c.d0 + 1, r*(1 - fi), tau, EPS)
        except RuntimeError: continue
        if best is None or res['logb'] < best[0]['logb']: best = (res, r)
    return best

def check_thresholds():
    assert abs(lref_delta(GS, 1/LSC, SS.DF - 0.03, 0.0345, GS/2) - TW.lref_R(GS, 1/LSC, SS.DF - 0.03, 0.0345)) < 1e-12
    pairs = [(0.05, 0.03), (0.05, 0.0), (0.04, 0.0), (0.035, 0.0), (0.03, 0.01), (0.025, 0.02), (0.02, 0.02), (0.015, 0.03), (0.01, 0.03)]
    out = {}
    for d, t in pairs:
        k = GS - d - t - EPS; rf = route_dt(d, t, 0.0345)[0]; rt = route_dt(d, t, 0.0345/math.sqrt(2))[0]
        out[(d, t)] = (k, rf['logb'], rt['logb'], rf['dstar'])
        print(f"     delta {d:.3f} tau {t:.2f}: output rate {k:.3f} ({'iterates' if k > GS/2 else 'does not iterate'}, margin {k - GS/2:+.3f}); "
              f"flat 10^{rf['logb']:.2f}, twisted 10^{rt['logb']:.2f}, d* {rf['dstar']}")
    ok = abs(out[(0.05, 0.03)][2] - 41.08) < 0.01 and out[(0.05, 0.03)][0] < GS/2 and out[(0.05, 0.0)][0] < GS/2 \
        and out[(0.04, 0.0)][0] > GS/2 and out[(0.02, 0.02)][0] > GS/2
    beta = 10**out[(0.04, 0.0)][2]; allow = beta*0.0345**2*(LSC/2)/(2*45)
    report(ok, f"thresholds: #154's choice (delta 0.05, tau 0.03) has output rate {out[(0.05, 0.03)][0]:.3f} < 0.05 and does not iterate "
           f"(delta 0.05 fails at every tau); iterable: delta 0.04, tau 0 at 10^{out[(0.04, 0.0)][1]:.2f} flat / 10^{out[(0.04, 0.0)][2]:.2f} twisted; "
           f"delta 0.02, tau 0.02 at 10^{out[(0.02, 0.02)][2]:.2f} twisted; delta 0.01, tau 0.03 at 10^{out[(0.01, 0.03)][2]:.2f} twisted. "
           f"Floor kept >= 0.0345 for eps_w <= {allow:.1e} at beta 10^{out[(0.04, 0.0)][2]:.2f} (R_E = 0.0345)")

if __name__ == "__main__":
    check_lemma_P(); check_prop_R(); check_thresholds()
    print("\nALL PASS" if not FAIL else f"\n{len(FAIL)} FAIL")
    sys.exit(1 if FAIL else 0)
