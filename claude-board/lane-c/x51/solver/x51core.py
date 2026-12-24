"""X51 solver core: finite transfer-matrix model, exact tilts, SRC-K' constants on a grid.
Tilt families for a slab of duration tau:
  'exp'   : K(lam) = e^{lam X0/2} e^{-tau H} e^{lam X0/2}   (path-integral style tilt; K'(0)= (X0 e + e X0)/2)
  'thin'  : tau=0, K(lam) = e^{lam X0}
  'lin'   : K(lam) = e^{-tau H} + lam * Xs  (linear family, same K'(0))
  'wick'  : K(lam) = e^{-tau H/2} e^{lam X0} e^{-tau H/2} (tilt in the middle of the slab)
All: K(0) = e^{-tau H}.  Xs := K'(0) is the slab operator; D = P_b Xs - Xs P_b.
"""
import numpy as np, itertools
from scipy.linalg import expm

class Model:
    def __init__(s, E, U, X0, tau, fam='exp'):
        s.E = np.asarray(E, float); s.U = U; s.X0 = X0; s.tau = tau; s.fam = fam
        s.n = len(E)
        s.x, s.V = np.linalg.eigh(X0)
        s.Om = U[:, 0]
        s.Xs = s.Kp0()
    def Pt(s, t):
        return (s.U * np.exp(-t * s.E)) @ s.U.conj().T
    def eX(s, lam):
        return (s.V * np.exp(lam * s.x)) @ s.V.conj().T
    def K(s, lam):
        f = s.fam
        if f == 'exp':
            h = s.eX(lam / 2); return h @ s.Pt(s.tau) @ h
        if f == 'thin':
            return s.eX(lam)
        if f == 'wick':
            h = s.Pt(s.tau / 2); return h @ s.eX(lam) @ h
        if f == 'lin':
            return s.Pt(s.tau) + lam * s.Xs
        raise ValueError
    def Kp0(s):
        e = s.Pt(s.tau); X0 = s.X0
        if s.fam in ('exp',): return (X0 @ e + e @ X0) / 2
        if s.fam == 'thin': return X0.copy()
        if s.fam == 'wick':
            h = s.Pt(s.tau / 2); return h @ X0 @ h
        if s.fam == 'lin':  # use exp-family slab operator
            return (X0 @ e + e @ X0) / 2

def chain(M, b, s, P, r_arm):
    """X50 exact quantities.  d = b + tau.  Returns dict."""
    d = b + M.tau
    Pb = M.Pt(b); Xs = M.Xs
    D = Pb @ Xs - Xs @ Pb; Ds = D.conj().T
    sp = s + b; l = P - s - 2 * d; lp = l - b; delta = P / 2 - sp - 2 * d
    assert delta >= r_arm > 0, (delta, r_arm)
    U_ = lambda ll, ss: np.trace(M.Pt(ll) @ D @ M.Pt(ss) @ Ds).real
    Vv = lambda ss: np.linalg.norm(M.Pt(ss / 2) @ Ds @ M.Om) ** 2
    F = U_(l, s); Up = U_(lp, sp)
    nu = np.exp(-P * M.E[1:]).sum(); ZP = 1 + nu
    A = D @ M.Pt(sp) @ Ds
    Ccl = np.trace(M.Pt(2 * delta - r_arm) @ A @ M.Pt(r_arm) @ A).real
    return dict(F=F, Up=Up, Vs=Vv(s), Vsp=Vv(sp), nu=nu, ZP=ZP, Ccl=Ccl, delta=delta, sp=sp,
                err_actual=(Up - Vv(sp)) / F, err_x50=np.sqrt(Ccl * nu) / F, ratio=Up / F)

def configs(M, b, s, P, r_arm):
    """16 configurations: list of (sign, [gap0, slot1, gap1, slot2, ...]) as callables of lam vector.
    Ccl = Tr(P_{2d-r} D P_s' D* P_r D P_s' D*); D = Pb Xs - Xs Pb, D* = Xs Pb - Pb Xs."""
    d = b + M.tau; sp = s + b; delta = P / 2 - sp - 2 * d
    gaps = [2 * delta - r_arm, sp, r_arm, sp]
    out = []
    for c in itertools.product([0, 1], repeat=4):  # 0: Pb X (late), 1: X Pb (early)
        sgn = 1
        for k, ci in enumerate(c):
            if k % 2 == 0: sgn *= (1 if ci == 0 else -1)
            else: sgn *= (1 if ci == 1 else -1)
        out.append((sgn, gaps, c))
    return out

def slot_mats(M, b, gap, ci, lams):
    """Stack over lam values of P_gap @ (Pb K(lam) or K(lam) Pb)."""
    Pg = M.Pt(gap); Pb = M.Pt(b)
    return np.array([Pg @ (Pb @ M.K(l) if ci == 0 else M.K(l) @ Pb) for l in lams])

def zeta_vals(M, P, lams):
    d = M.tau
    Pr = M.Pt(P - d); ZP = np.exp(-P * M.E).sum()
    return np.array([np.trace(Pr @ M.K(l)) for l in lams]) / ZP

def zeta_vac(M, lams):
    return np.array([M.Om.conj() @ M.K(l) @ M.Om for l in lams])  # ground energy 0

def Wgrid(M, b, s, P, r_arm, r, Ng=24, which='torus'):
    """For each of 16 configs: W on the distinguished torus |lam_k| = r (Ng^4 grid).
    Returns list of (sgn, Wgrid, coeff) with coeff = d1d2d3d4 W(0) from the grid (exact up to aliasing)."""
    th = 2 * np.pi * np.arange(Ng) / Ng
    lams = r * np.exp(1j * th)
    z = zeta_vals(M, P, lams) if which == 'torus' else zeta_vac(M, lams)
    ZP = np.exp(-P * M.E).sum()
    res = []
    for sgn, gaps, c in configs(M, b, s, P, r_arm):
        Ms = [slot_mats(M, b, gaps[k], c[k], lams) for k in range(4)]
        Z = np.einsum('aij,bjk,ckl,dli->abcd', Ms[0], Ms[1], Ms[2], Ms[3], optimize=True)
        W = Z / ZP / (z[:, None, None, None] * z[None, :, None, None] * z[None, None, :, None] * z[None, None, None, :])
        ph = np.exp(-1j * th)
        coeff = np.einsum('abcd,a,b,c,d->', W, ph, ph, ph, ph) / Ng ** 4 / r ** 4
        res.append((sgn, W, coeff))
    return res

def zeta_zero_radius(M, P, which='torus', R=60.0, Ngrid=500):
    """Smallest |lam| with zeta(lam)=0 (search |lam|<=R): argument principle on circles + Newton refine."""
    f = (lambda l: zeta_vals(M, P, [l])[0]) if which == 'torus' else (lambda l: zeta_vac(M, [l])[0])
    # winding number on circles
    def wind(rad, Nt=720):
        th = 2 * np.pi * np.arange(Nt + 1) / Nt
        v = np.array([f(rad * np.exp(1j * t)) for t in th])
        ang = np.unwrap(np.angle(v)); return (ang[-1] - ang[0]) / (2 * np.pi)
    lo, hi = 0.0, None
    rad = 0.05
    while rad <= R:
        if abs(wind(rad)) > 0.5: hi = rad; break
        lo = rad; rad *= 1.25
    if hi is None: return np.inf
    for _ in range(30):
        mid = (lo + hi) / 2
        if abs(wind(mid)) > 0.5: hi = mid
        else: lo = mid
    return hi
