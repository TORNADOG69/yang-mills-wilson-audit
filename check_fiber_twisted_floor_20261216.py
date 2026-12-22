"""Checker for Fiber-Twisted-Floor-2026-12-16.md: the #151 floor and the flat decay rates hold at any seam twist.
1. Color blocks: at twist every 3x3 color block of the fiber Hessian has operator norm |k_ij| (k = flat scalar kernel),
   so every block-norm Schur sum (176, the crossing part 74, the off-diagonal part 94.5) is the flat one. The entrywise
   sums used by #117/#118/#120 grow up to 205.8, which is where their sqrt 2 came from.
2. Color sectors and Bloch phases: in the basis e_1, (e_2 +- i e_3)/sqrt2 the twisted Hessian splits into three sectors;
   e_1 is the flat kernel exactly, e_+- have exactly the spectrum of the flat symbol H(k) at momenta shifted by the
   holonomy angle (L theta around a torus of L sites, i.e. L theta/(L/2) per block step). So the #151 floor 0.1047,
   which bounds H(k) at every real k, holds at twist.
3. One RG step at twist through #150's route: the only twist loss left is #92's polydisc radius R/sqrt2 (#115).
Run: python3 check_fiber_twisted_floor_20261216.py   (numpy + scipy, about a minute). Imports #78, #151 and the
#148-#150 checkers. The floor 0.1047 is #151's certified value (its checker reproduces it in about 3 minutes)."""
import sys, os, math, itertools
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check_flat_harmonic_parity_20261213 as F
import check_fiber_floor_left_inverse_20261216 as FL
FAIL = []
def report(ok, msg):
    print(("PASS " if ok else "FAIL ") + msg); sys.stdout.flush()
    if not ok: FAIL.append(msg)
LAM0 = 0.1047                                   # #151, certified
THETAS = (0.3, 0.7, 1.9)
W = np.array([[1, 0, 0], [0, 1/math.sqrt(2), 1/math.sqrt(2)], [0, 1j/math.sqrt(2), -1j/math.sqrt(2)]])

def flat_k(L=4):
    H0, _ = F.build(L, 0.0); n = H0.shape[0]//3; B0 = H0.reshape(n, 3, n, 3)
    k = B0[:, 0, :, 0]
    assert np.allclose(B0, k[:, None, :, None]*np.eye(3)[None, :, None, :], atol=1e-12)
    return n, k

def check_blocks(n, k):
    msg, ok = [], True
    for th in THETAS:
        H, _ = F.build(4, th); B = H.reshape(n, 3, n, 3).transpose(0, 2, 1, 3)
        nb = np.linalg.norm(B, ord=2, axis=(2, 3)); d = np.abs(nb - np.abs(k)).max()
        ok &= d < 1e-12 and abs(nb.sum(1).max() - 176) < 1e-9
        msg.append(f"theta {th}: max | ||block|| - |k_ij| | = {d:.0e}, block row sum {nb.sum(1).max():.1f}, entrywise {np.abs(H).sum(1).max():.1f}")
    report(ok, "1 twisted color blocks on 4^4: " + "; ".join(msg) + " (flat 176; so 74 and 94.5 carry over, no sqrt 2)")

def check_sectors(n, k, L=4):
    U = np.kron(np.eye(n), W); K = [np.array(j)*np.pi for j in itertools.product((0, 1), repeat=4)]
    msg, ok = [], True
    for th in THETAS:
        H, _ = F.build(L, th); G = (U.conj().T @ H @ U).reshape(n, 3, n, 3)
        off = max(np.abs(G[:, a, :, b]).max() for a in range(3) for b in range(3) if a != b)
        s1 = np.abs(G[:, 0, :, 0] - k).max(); err = 0.0; mn = np.inf
        for sgn, sec in ((1, 1), (-1, 2)):
            ev = np.sort(np.linalg.eigvalsh(G[:, sec, :, sec])); mn = min(mn, ev[0])
            sh = np.array([sgn*L*th/(L//2), 0, 0, 0])
            pred = np.sort(np.linalg.eigvalsh(FL.Hk(np.array([x + sh for x in K]))).ravel())
            err = max(err, min(np.abs(pred - ev).max(), np.abs(np.sort(np.linalg.eigvalsh(FL.Hk(np.array([x - sh for x in K]))).ravel()) - ev).max()))
        ok &= off < 1e-12 and s1 < 1e-12 and err < 1e-9 and mn >= LAM0
        msg.append(f"theta {th}: cross-sector {off:.0e}, e_1 = flat ({s1:.0e}), e_+- vs shifted symbol {err:.0e}, min eig {mn:.4f}")
    report(ok, "2 color sectors on 4^4: " + "; ".join(msg) + f" (all >= the #151 floor {LAM0})")

def lref_R(m1, K1, dfl, R, rhoT=238.6):
    """#123's KP threshold (as in #149's lref_123) with #92's polydisc radius R as a parameter."""
    M = 4.42; NPL = 45*18; NPIV = 4; NLINK = 45; Bsz, Ncomp = 81, 135; delta = m1/2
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

def check_route():
    import check_fiber_symbol_decay_20261216 as S, check_fiber_strip_split_20261216 as SS
    import check_fiber_ng_bookkeeping_20261216 as NB
    FL.NMU = max(float(np.linalg.norm(np.abs(FL.DC[FL.OFF[:, mu] == 1]).sum(0), 2)) for mu in range(4))
    m_old = 0.0177; bp = SS.lref_123(m_old, 1/(2/121 - 94.5*(math.cosh(m_old) - 1)), SS.DF)
    assert abs(lref_R(m_old, 1/(2/121 - 94.5*(math.cosh(m_old) - 1)), SS.DF, 0.0345) - bp) < 1e-9
    def run(R, grid, lam1, lam2):
        best = None
        for g, m in grid:
            l1, l2 = lam1(g), lam2(m)
            if l1 <= 0 or l2 <= 0: continue
            c = S.Consts('F', g, 1/l1, 1, m/2, m, 1/l2, 34.15 + lref_R(m, 1/l2, SS.DF - 0.03, R) - bp, cs=True)
            res = NB.route_full(c, 2*c.d0 + 1, 0.03)
            if best is None or res['logb'] < best[0]['logb']: best = (res, g, m)
        return best
    new = [(g, m) for g in (0.06, 0.07) for m in (0.04, 0.042, 0.044)]
    fl = run(0.0345, new, lambda g: FL.lam_rw(LAM0, g), lambda m: LAM0 - 94.5*(math.cosh(m) - 1))
    tw = run(0.0345/math.sqrt(2), new, lambda g: FL.lam_rw(LAM0, g), lambda m: LAM0 - 94.5*(math.cosh(m) - 1))
    old = [(g, m) for g in np.linspace(0.010, 0.022, 7) for m in np.linspace(0.008, 0.017, 7)]
    s2 = math.sqrt(2); f = 2/121
    ot = run(0.0345/s2, old, lambda g: f - 74*s2*(math.cosh(g) - 1), lambda m: f - 94.5*s2*(math.cosh(m) - 1))
    ok = tw[0]['nu'] <= 1e-7 and tw[0]['logb'] < ot[0]['logb'] and abs(fl[0]['logb'] - 44.64) < 0.01
    report(ok, f"3 one RG step at twist: beta >= 10^{tw[0]['logb']:.2f} (RW1 rate {tw[1]}, #120 rate {tw[2]}, d* {tw[0]['dstar']}); "
           f"flat 10^{fl[0]['logb']:.2f}; the same route with the old twisted constants (2/121, 74 sqrt2, 94.5 sqrt2) gives 10^{ot[0]['logb']:.2f}")

if __name__ == "__main__":
    n, k = flat_k(); check_blocks(n, k); check_sectors(n, k); check_route()
    print("\nALL PASS" if not FAIL else f"\n{len(FAIL)} FAIL")
    sys.exit(1 if FAIL else 0)
