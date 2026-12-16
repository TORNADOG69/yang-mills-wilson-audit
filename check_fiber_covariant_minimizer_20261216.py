#!/usr/bin/env python3
"""Checker for Fiber-Covariant-Minimizer-2026-12-16.md (stacked on #163).

#163 showed no gauge makes a small-field coarse field globally small, so #157's minimizer lemma (||x||_inf <= r_M in one
gauge) can't be applied as is. Lemma CC runs #157's Newton step around a gauge-covariant reference (every crossing link of a
coarse face set to that face's block spin) with a covariantized approximate inverse. Every estimate #157 uses is a row
estimate, and a row only sees links within distance 6 of its block, so each row can be computed in the complete axial gauge
of that ball. There the coarse links are within 3 l p (Lemma S), so #157's lemma holds with ||x||_inf replaced by 18 p,
p the largest coarse plaquette angle, uniformly in the volume.

Lines:
  1. Lemma S (axial Stokes count): in the complete axial gauge of a ball, a link at l_inf distance l from the root is within
     3 l p (exact quaternions, random SU(2) fields with a large pure-gauge part).
  2. The count is sharp in order: constant-curvature field, worst axial link / (l p) over the ball.
  3. Row supports: G~ range 4 and H range 1 (#157), so a row of R_x = I - G~_x H_x sees links within 5 + 1 = 6 blocks.
  4. Accounting: radius condition 18 p <= r_M/3 (Euclidean per-link norm); p against the next step's small-field cutoff eta via #158's plaquette map
     (l_inf row sum ||A|| = 29, so p <= 29 sqrt3 eta from coordinates alone): thresholds both ways.
Run: python3 check_fiber_covariant_minimizer_20261216.py   (about 1 minute)
"""
import sys, os, math
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check_fiber_coarse_gauge_locality_20261216 as GL

FAIL = []
def report(ok, msg):
    print(("PASS " if ok else "FAIL ") + msg); sys.stdout.flush()
    if not ok: FAIL.append(msg)

def field(L, rng, eps0, pure=True):
    h = {tuple(s): (GL.qexp(rng.normal(size=3)) if pure else np.array([1.0, 0, 0, 0])) for s in np.ndindex(*(L + 1,)*4)}
    U = {}
    for s in np.ndindex(*(L + 1,)*4):
        for mu in range(4):
            t = list(s); t[mu] += 1
            if t[mu] > L: continue
            U[tuple(s), mu] = GL.qm(GL.qm(h[tuple(s)], GL.qexp(rng.normal(size=3)*eps0/math.sqrt(3))), GL.cj(h[tuple(t)]))
    return U

def maxplaq(U):
    p = 0.0
    for (s, mu) in U:
        for nu in range(mu + 1, 4):
            t1 = list(s); t1[mu] += 1; t2 = list(s); t2[nu] += 1
            if (tuple(t1), nu) in U and (tuple(t2), mu) in U:
                q = GL.qm(GL.qm(U[s, mu], U[tuple(t1), nu]), GL.qm(GL.cj(U[tuple(t2), mu]), GL.cj(U[s, nu])))
                p = max(p, GL.ang(q))
    return p

def ratios(U, L, root):
    p = maxplaq(U); V = GL.axial(U, L, root); worst = 0.0; worst_l = 0.0
    for (s, mu), q in V.items():
        t = list(s); t[mu] += 1
        l = max(max(abs(s[k] - root[k]) for k in range(4)), max(abs(t[k] - root[k]) for k in range(4)))
        a = GL.ang(q)
        if a > 1e-15: worst = max(worst, a/(3*l*p)); worst_l = max(worst_l, a/(l*p))
    return worst, worst_l, len(V)

def check_S(seed=7):
    rng = np.random.default_rng(seed); w = 0.0; n = 0
    for L, root in ((4, (2, 2, 2, 2)), (4, (0, 0, 0, 0)), (5, (1, 3, 2, 4))):
        for eps0 in (1e-6, 1e-4, 1e-2):
            r, _, nl = ratios(field(L, rng, eps0), L, root); w = max(w, r); n += nl
    report(w <= 1.0, f"Lemma S (axial Stokes count): in the complete axial gauge of a box, every link at l_inf distance l from the root "
           f"is within 3 l p, p the largest plaquette angle; worst ratio {w:.3f} over {n} links (boxes 4^4, 5^4, roots at centre, corner, "
           f"off-centre; plaquettes 1e-6 to 1e-2; large pure-gauge part)")

def check_sharp():
    """constant curvature in every plane (abelian, generator e3): links grow linearly with distance, so 3 l p can't be
    replaced by a constant."""
    L = 5; eps = 1e-4; U = {}
    for s in np.ndindex(*(L + 1,)*4):
        for mu in range(4):
            t = list(s); t[mu] += 1
            if t[mu] > L: continue
            th = -eps*sum(s[nu] for nu in range(mu + 1, 4))       # A_mu = -eps sum_{nu > mu} x_nu: F_{mu nu} = eps
            U[tuple(s), mu] = GL.qexp(th*GL.E3)
    _, wl, _ = ratios(U, L, (0, 0, 0, 0))
    report(wl > 1.0, f"growth is real: constant-curvature field on 5^4, largest axial link / (l p) = {wl:.2f} > 1, so a fixed c_b "
           f"in place of 3 l is impossible (#163 Lemma O, now in the axial gauge itself)")

def check_supports():
    # #157 section 3a: G~ is a finite-range operator of range 4 (45 x 45 block kernels), H range 1, R = I - G~H range 5
    rG, rH = 4, 1; rR = rG + rH; ell = rR + 1
    report(ell == 6, f"row supports (#157 3a): G~ range {rG}, H range {rH}, so a row of R_x = I - G~_x H_x reaches {rR} blocks and its "
           f"links reach l <= {ell}; Lemma S gives local coarse links <= 3 x {ell} p = {3*ell} p")
    return 3*ell

def check_accounting(cS):
    """Rows rotate by Ad(g_y) with g_y varying from block to block, so #157's per-component l_inf norm isn't invariant; the
    per-link Euclidean norm is. H0 = h (x) I_3 is color-scalar, so S is unchanged; each majorant constant (c_g, L) loses at
    most sqrt3 converting component bounds to vector bounds, and #157's binding condition S^2 L c_g xi <= 1/4 gives
    r_M_cov >= r_M/3 (crude, not recomputed)."""
    rM = 9.7e-12; rMc = rM/3; rc = 6.4725e6; aA = 29.0
    lb_p = 2*math.log10(cS*rc/rMc)                  # next step bounds coarse plaquettes by p <= eta directly
    cp = aA*math.sqrt(3); lb_c = 2*math.log10(cS*cp*rc/rMc)
    lb_157 = 2*math.log10(10*rc/rM)
    om = math.sqrt(3)*57.1*rMc; kA = 0.687*om/5.542e-10           # #162: kept Case A share linear in omega, 0.687 at 5.542e-10
    report(abs(lb_157 - 37.65) < 0.02 and kA < 1 and lb_c > lb_p > lb_157,
           f"radius condition {cS} p <= r_M/3 = {rMc:.2e} (Euclidean per-link norm; rho_c {rc:.3g} from #162): with p <= eta (small "
           f"field on plaquettes) the background step needs 10^{lb_p:.2f}; with p only from coordinates (#158's ||A|| = {aA:.0f}, "
           f"p <= {cp:.1f} eta) 10^{lb_c:.2f}. #157's c_b = 10 guess gave 10^{lb_157:.2f}. Case A still holds: omega <= {om:.2e}, kept "
           f"share {kA:.2f} < 1")

if __name__ == "__main__":
    check_S(); check_sharp(); cS = check_supports(); check_accounting(cS)
    print(f"\n{'ALL PASS' if not FAIL else str(len(FAIL)) + ' FAIL'}")
    sys.exit(1 if FAIL else 0)
