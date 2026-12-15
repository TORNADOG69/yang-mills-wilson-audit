#!/usr/bin/env python3
"""Checker for Fiber-Symbol-Decay-2026-12-16.md: sharper decay and row-sum constants for the flat one-step fiber.

1. Lemma LW (linear weights transfer from the full-lattice symbol to every Dirichlet set) on finite domains:
   transverse 2-torus x open chain of 6 blocks along mu = 0, random Dirichlet subsets.
2. The shifted symbol floor lambda_s at gamma_s = 0.1 (grid + local minimisation; CHECKED, not certified).
3. Lemma CS (Cauchy-Schwarz row sums) vs the crude volume sums, and on the finite domains.
4. Thresholds: #123 d0, #145 d*, #147 near distance, A_NG and the one-step beta threshold,
   (P) with #117's proved RW1 constants + Lemma CS, (C) with the checked symbol constants.
Run: python3 check_fiber_symbol_decay_20261216.py   (numpy + scipy, under a minute)
"""
import itertools, math, sys
import numpy as np
from scipy.optimize import minimize
import check_wilson_integer_flat_kernel_20261213 as K80

FAIL = []
def report(ok, msg):
    print(("PASS " if ok else "FAIL ") + msg); sys.stdout.flush()
    if not ok: FAIL.append(msg)

KER = {d: np.array(A, float)/4 for d, A in K80.kernel4().items()}
DS = np.array(list(KER.keys())); AS = np.array([KER[tuple(d)] for d in DS]); A2 = AS.reshape(len(DS), -1).astype(complex)
GS, LS = 0.1, 0.09            # checked symbol constants: rate gamma_s, floor lambda_s

def herm_symbol_min(k, g, mu):
    k = np.atleast_2d(k); ph = np.exp(1j*k@DS.T)*np.cosh(g*DS[:, mu])[None, :]
    return np.linalg.eigvalsh((ph@A2).reshape(len(k), 45, 45))[:, 0]

# ---------------- 1. Lemma LW on finite Dirichlet sets ----------------
def box_operator(n, mu=0):
    """Fiber Hessian on (transverse Z_2^3) x {0..n-1} along mu, open in mu: principal submatrix of the
    transverse-periodic lattice operator. M[y, x] = sum of K_d over d with y = x + d (transverse mod 2)."""
    sites = [s for s in itertools.product(range(2), repeat=3)]
    blocks = []
    for xm in range(n):
        for s in sites:
            b = list(s); b.insert(mu, xm); blocks.append(tuple(b))
    idx = {b: i for i, b in enumerate(blocks)}; N = 45*len(blocks)
    M = np.zeros((N, N))
    for b in blocks:
        for d, Kd in KER.items():
            y = [b[i] + d[i] if i == mu else (b[i] + d[i]) % 2 for i in range(4)]
            if 0 <= y[mu] < n:
                j = idx[tuple(y)]; i0 = idx[b]
                M[45*j:45*j+45, 45*i0:45*i0+45] += Kd
    return M, blocks

def check_lw():
    n, mu = 6, 0
    M, blocks = box_operator(n, mu)
    sym_ok = np.allclose(M, M.T)
    xm = np.array([b[mu] for b in blocks], float)
    rng = np.random.default_rng(1216)
    worst_herm = 1e9; worst_dec = 0.0; worst_row = 0.0; plain = 1e9
    for trial in range(8):
        keep = np.ones(len(blocks), bool) if trial == 0 else rng.random(len(blocks)) < 0.7
        bi = np.where(keep)[0]; ci = np.concatenate([np.arange(45*b, 45*b+45) for b in bi])
        Mo = M[np.ix_(ci, ci)]; w = np.repeat(np.exp(GS*xm[bi]), 45)
        for sgn in (1, -1):
            Wm = (w[:, None]**sgn)*Mo/(w[None, :]**sgn)
            worst_herm = min(worst_herm, np.linalg.eigvalsh((Wm + Wm.T)/2)[0])
        plain = min(plain, np.linalg.eigvalsh(Mo)[0])
        C = np.linalg.inv(Mo); nb = len(bi)
        for a in range(nb):
            for b in range(nb):
                blk = np.linalg.norm(C[45*a:45*a+45, 45*b:45*b+45], 2)
                dist = abs(xm[bi[a]] - xm[bi[b]])
                worst_dec = max(worst_dec, blk*LS*math.exp(GS*dist))
        worst_row = max(worst_row, np.abs(C).sum(1).max())
    report(sym_ok and worst_herm >= LS and worst_dec <= 1.0,
           f"Lemma LW: on the 2^3 x 6 open box and 7 random Dirichlet subsets (direction 0, gamma {GS}): "
           f"min Re numerical range of e^(+-gamma x_0) M e^(-+gamma x_0) = {worst_herm:.5f} >= lambda_s = {LS}; "
           f"max ||C(x,y)|| lambda_s e^(gamma |x_0 - y_0|) = {worst_dec:.3f} <= 1; plain floor {plain:.4f}; max l_inf row sum of C {worst_row:.2f}")
    return worst_row

# ---------------- 2. shifted symbol floor (checked) ----------------
def check_symbol():
    m = 10; pts = (np.arange(m) + 0.5)*2*np.pi/m
    G = np.array(list(itertools.product(pts, repeat=4))); out = []
    for mu in range(4):
        l = herm_symbol_min(G, GS, mu); best = np.argsort(l)[:6]
        loc = min(minimize(lambda k: herm_symbol_min(k, GS, mu)[0], G[i], method='Nelder-Mead',
                           options=dict(xatol=1e-6, fatol=1e-9, maxiter=4000)).fun for i in best)
        out.append(min(loc, l.min()))
    l0 = min(herm_symbol_min(G, 0.0, 0).min(), 1.0)
    report(min(out) >= LS*1.005, f"symbol (checked): min_k lambda_min Herm(K^(k - i gamma e_mu)) at gamma {GS} = "
           + ", ".join(f"{o:.5f}" for o in out) + f" for mu = 0..3 (grid 10^4 + Nelder-Mead from the 6 lowest points); "
           f"lambda_s = {LS} kept with margin; unshifted floor {l0:.4f} vs the certified 2/121 = {2/121:.4f} (#98)")

# ---------------- 3./4. constants and thresholds ----------------
Dm = 200001
D = np.arange(0, Dm, dtype=np.float64)
SH = np.where(D == 0, 1.0, (2*D+1)**4 - (2*D-1)**4)
def rtail(a): w = SH*np.exp(-a*D); return np.cumsum(w[::-1])[::-1]

class Consts:
    def __init__(s, name, gam, K, w_cone, kp_rate, m123, K123, lref, cs=True):
        s.name, s.gam, s.K, s.w = name, gam, K, w_cone
        s.T1, s.T2 = rtail(gam), rtail(2*gam)
        s.Kp = 176*math.exp(gam) + 94.5**2*K*math.exp(2*gam)
        if cs:
            s.rowS = math.sqrt(w_cone*45*s.T2[0])*K*176*math.exp(gam)
            s.tail = np.sqrt(w_cone*45*s.T2)*K             # sum over y at distance >= d of |C(x,y)|, per coordinate
        else:
            s.rowS = s.Kp*s.T1[0]; s.tail = 45*K*s.T1
        s.c = np.minimum(60.5, K*np.sqrt(w_cone*s.T2))
        s.kp = kp_rate; s.sig = 0.19/(kp_rate*math.e)
        # #123 Prop L: crude Poisson p and d0 = log(4p)/m
        if cs:
            p = 176*K123*math.sqrt(w_cone*135*float(rtail(2*m123)[0]))
        else:
            p = 176*math.sqrt(135)*K123*float(rtail(m123)[0])
        s.p123 = p; s.d0 = int(math.ceil(math.log(4*p)/m123)); s.lref = lref
        # #145 Lemma W separation
        th = 0.8; Q = float(rtail(gam*(1-th))[0]); KK = K*s.Kp*Q; tl = rtail(gam*th)
        s.dG = int(np.argmax(KK*tl <= 1e-6))

def lref_123(m1, K1, rhoT=238.6):
    """#123's KP threshold formula for #91 (constants() there), rhoT = sup |T b| from #123."""
    R = 0.0345; M = 4.42; NPL = 45*18; NPIV = 4; NLINK = 45; Bsz, Ncomp = 81, 135; delta = m1/2
    r = np.arange(0, 400000); cnt = (2*r + 1.0)**4 - np.maximum(2*r - 1.0, 0)**4
    s1 = float((cnt*(1 + r)*np.exp(-delta*r)).sum())
    W = (Bsz*Ncomp)**2*K1*math.exp(2*m1); coef = 8*math.e**2*W*s1/(6.0/math.sqrt(3))**2
    def epsf(beta):
        t = math.sqrt(3)*rhoT/(R*math.sqrt(beta))
        return math.expm1(NPL*M*t**3/(1 - t) + (NPIV*0.439 + NLINK*4.1e-4)*t**2), t
    lo, hi = 5.0, 80.0
    for _ in range(200):
        mid = (lo + hi)/2; e_, t_ = epsf(10**mid)
        if t_ < 0.5 and math.e*coef*e_ <= 0.5 and e_*math.e/(1 - math.e*coef*e_) <= 0.5: hi = mid
        else: lo = mid
    return hi

nb = 3*math.log(4.7e15) + 1; alpha = 1.0; AG = 22.5*(math.log(2*math.pi) + math.log(176))
C_bad = 576*math.pi**2/4; rref = math.sqrt(14220.0)
def haar(lb): return 67.5*(lb*math.log(10) - math.log(2*math.pi))
bell = [1, 1, 2, 5, 15, 52, 203, 877, 4140, 21147, 115975, 678570]

def route(c, L, reach0, R_cost):
    rho = 3.0
    NL = np.where(D == 0, 0.0, (L + 2*D)**4 - (L + 2*D - 2)**4)
    lb = c.lref; rc = 1e4
    for _ in range(100):
        mu = 2*rc*c.tail*c.rowS
        q = 45*176*c.c**2/rho**2 + 2*mu/rho
        mn = np.minimum(2.0, q)
        ANG = 0.19 + c.sig*float(np.sum(NL*mn))/L**4; vf = 1 + float(np.sum(NL*mn))/L**4
        dn = int(np.argmax(q <= 2))
        def nu(ds):
            nn = np.arange(1, 400); qf = float(np.sum((nn + 2)**4*q[np.minimum((nn*ds/2).astype(int), Dm-1)]))
            far = vf*sum(bell[m+1]*math.factorial(2*m+2)*0.19*((2*m+2)/(c.kp*math.e))**(2*m+2)*qf**m for m in range(1, 10))
            return far + vf*4*0.19*math.exp(-c.kp*max(0, ds - 2*dn))
        ds = c.dG
        while nu(ds) > 1e-7: ds += 20
        Ebd = 94.5**2*45*rc**2*c.K*c.T1[ds]*c.Kp
        A = nb + alpha + AG + ANG + nu(ds) + Ebd
        rt = alpha/(2*(2*ds + 1)**4)
        ent = math.log(math.e*(2*(reach0 + ds) + 1)**4); need = math.log(2*L**4/rt)
        rc = math.sqrt(C_bad*(haar(lb) + L**4*A + ent + need + 1))
        lb = c.lref + 2*math.log10(rc/rref) + R_cost
    return dict(logb=lb, ANG=ANG, dstar=ds, dn=dn, nu=nu(ds), Ebd=Ebd, rc=rc)

def main():
    row_box = check_lw()
    check_symbol()
    # RW1 constants (#117, proved) and #123's CT constants (proved)
    lam_rw = 2/121 - 74*(math.cosh(0.02) - 1); K_rw = 1/lam_rw
    m123 = 0.0177; K123 = 1/(2/121 - 94.5*(math.cosh(m123) - 1))
    old = Consts("old", 0.02, K_rw, 1, 0.009, m123, K123, 34.15, cs=False)
    P = Consts("P", 0.02, K_rw, 1, 0.009, m123, K123, 34.15, cs=True)
    dl = lref_123(GS, 1/LS) - lref_123(m123, K123)
    Cc = Consts("C", GS, 1/LS, 8, GS/2, GS, 1/LS, 34.15 + dl, cs=True)
    ok3 = P.rowS < old.rowS*1e-5 and Cc.rowS < P.rowS and row_box <= math.sqrt(8*45*float(Cc.T2[0]))/LS
    report(ok3, f"Lemma CS row sums: Poisson row sum {old.rowS:.2e} (#147 crude) -> {P.rowS:.2e} (CS, proved RW1) -> {Cc.rowS:.2e} (CS, checked symbol); "
           f"#123 Poisson p {old.p123:.2e} -> {P.p123:.2e} -> {Cc.p123:.2e}, d0 = {old.d0} -> {P.d0} -> {Cc.d0}; "
           f"#145 Gaussian separation {old.dG} -> {Cc.dG} (checked); #123 KP threshold 10^34.15 -> 10^{Cc.lref:.2f} (checked, shift {dl:+.2f})")
    res = {}
    for c in (old, P, Cc):
        Lp = 2*c.d0 + 1
        res[c.name] = (route(c, Lp, Lp, math.log10(4)), route(c, Lp, Lp, 0.0), Lp)
    o, p_, cc = res["old"], res["P"], res["C"]
    ok4 = abs(o[0]['logb'] - 51.67) < 0.05 and p_[0]['logb'] < o[0]['logb'] and cc[0]['logb'] < p_[0]['logb']
    report(ok4, f"one-step threshold: #147 as is 10^{o[0]['logb']:.2f} (near {o[0]['dn']}, A_NG {o[0]['ANG']:.0f}, d* {o[0]['dstar']}); "
           f"with Lemma CS (proved constants) 10^{p_[0]['logb']:.2f} (10^{p_[1]['logb']:.2f} without the (R) cost; L = {p_[2]}, near {p_[0]['dn']}, A_NG {p_[0]['ANG']:.0f}, d* {p_[0]['dstar']}); "
           f"with the checked symbol constants 10^{cc[0]['logb']:.2f} (10^{cc[1]['logb']:.2f}; L = {cc[2]}, near {cc[0]['dn']}, A_NG {cc[0]['ANG']:.0f}, d* {cc[0]['dstar']}, nu_NG {cc[0]['nu']:.1e})")
    print("\nALL PASS" if not FAIL else f"\n{len(FAIL)} FAIL")
    sys.exit(1 if FAIL else 0)

if __name__ == "__main__":
    main()
