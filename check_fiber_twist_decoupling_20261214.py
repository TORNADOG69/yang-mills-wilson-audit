#!/usr/bin/env python3
"""Checker for Fiber-Twist-Decoupling-2026-12-14.md (NumPy + SciPy, about 3 min).

Re-closes #96 with #98's certified symbol floor 2/121 (no numeric inputs left at flat background), and extends
#96's decoupling to nonzero twist theta with an explicit drift bound that is uniform in the torus size.

  1. #98's floor is a floor for OUR fiber Hessian: #80's exact integer kernel (copied unchanged from Codex's
     pinned commit 5b484e5 as check_wilson_integer_flat_kernel_20261213.py) has the same symbol spectrum as #78's
     kernel(); kernel range is 1 in block sup-distance
  2. gauge seam equivariance on Lat(8, 0.7): every plaquette, every pivot link and every pivot weight (x, D) at twist
     equals the flat one at rotated coordinates c_l = Ad(T^k(l)) a_l, with the seam moved out of the way
  3. twisted Hessian on 4^4 at three angles: lambda_min >= 2/121, lambda_max <= 176, entrywise row sums <= 176 sqrt 2
     (flat row sum is exactly 176)
  4. (H_J) at twist: Haar average of one pivot weight on Lat(6, 0.7) is about 1
  5. dependence counts used in the drift bound, exact enumeration on 10^4: N_p = 18 plaquettes and N_e = 2 pivot
     sets depend on any one fiber link (pivot dependence included)
  6. Demko-Moss-Smith entry decay on a principal submatrix of K (a line of 24 blocks): every entry of the inverse
     obeys C q^d; 6b: the weighted-l2 (Combes-Thomas) inequality behind A_w = 7.3e7, which replaces DMS's 2.2e13
  7. integration-by-parts mean bound on an exactly integrable 3-variable toy: |(M m)_i| <= eta + (2/rho + Gamma rho) T
  8. per-bad-block exponent a(beta) and where it beats log 10: flat certified (proved), flat certified with the
     checked corridor norm, and twist (proved, drift included)
"""
import itertools, sys, os, time
import numpy as np, scipy.linalg as sl
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check_flat_harmonic_parity_20261213 as F
import check_fiber_pivot_analyticity_20261213 as G
import check_fiber_large_field_20261213 as LFm
import check_fiber_decoupling_20261213 as DC
import check_wilson_integer_flat_kernel_20261213 as K80
qmul, qconj, qexp = G.qmul, G.qconj, G.qexp
R0, M = DC.R, DC.M
LAMC = 2/121                       # #98, certified (proved there, replay passes)
KMAX = 176.0                       # Gershgorin / Schur bound on ||K||, #96 and #98
CJ = (4.69e15)**(3/7)              # #97: K = 4.7e15 per chain, c_J = K^(3/7)
NP, NE_ = 18, 2                    # check 5
CHECKED_E = 4.244                  # #96 check 5 (flat corridor norm, checked)

PASS = []
def report(ok, msg):
    print(("PASS " if ok else "FAIL ") + msg, flush=True); PASS.append(bool(ok))

# ---------------------------------------------------------------- constants (section 4 of the note)
def dms(lam=LAMC, Lam=KMAX, dmax=200000):
    """Demko-Moss-Smith: |(M^-1)_ij| <= C q^d(i,j) for M spd with spectrum in [lam, Lam] and range 1;
    A = sup row sum of |M^-1| using at most 135 (2d+1)^4 coordinates within block distance d"""
    kap = Lam/lam; q = (np.sqrt(kap)-1)/(np.sqrt(kap)+1)
    C = max(1/lam, (1+np.sqrt(kap))**2/(2*Lam))
    d = np.arange(dmax); S = (1-q)*np.sum(135*(2*d+1.0)**4*q**d)
    return C*S, q, C
_DMS = dms()

def weighted_A(lam=LAMC, S=KMAX, dmax=400000):
    """weighted-l2 Combes-Thomas: with psi_j = e^{-gamma d(block i, block j)}, Sym(psi M psi^-1) >= lam - S (cosh gamma - 1)
    (S = block row sum of |k_ij|, each 3x3 block is k_ij times a rotation), so
    |m_i| <= ||psi m||_2 <= sqrt(sum_j psi_j^2) |M m|_inf / lam_gamma.  Returns (A_w, gamma*)."""
    d = np.arange(1, dmax); N = (2*d+1.0)**4 - (2*d-1.0)**4
    best = (np.inf, None)
    for g in np.linspace(1e-3, np.arccosh(1 + lam/S), 400)[:-1]:
        lg = lam - S*(np.cosh(g) - 1)
        best = min(best, (np.sqrt(135*(1 + np.sum(N*np.exp(-2*g*d))))/lg, g))
    return best
_AW = weighted_A()

def delta_h(beta, t, Rr):
    if 3*t >= 1: return np.inf
    return 3*DC.GSUM*54*M/Rr**2*t/(1-3*t) + 3*DC.GJSUM*2*DC.j_fun(t+0.5)/(Rr/4)**2/beta

def drift(beta, rho, Rr, lam=LAMC, Gam=KMAX*np.sqrt(2)):
    """Theorem 2-theta: sup-norm of the corridor gradient g = grad f(0), or inf if the bootstrap fails"""
    sb = np.sqrt(beta); t = np.sqrt(3)*rho/(Rr*sb)
    if 2*t >= 1: return np.inf
    s = rho/sb
    eta = NP*sb*8*M*t*t/((1-2*t)*Rr) + NE_*4*DC.j_fun(t+0.25)/(Rr*sb) + 2*(s/3 + s**3/30)/sb
    A = min(_DMS[0], _AW[0])
    kap = lam - delta_h(beta, t, Rr)
    if kap <= 0: return np.inf
    m_ok = rho/(8*np.sqrt(3))
    T = np.exp(-kap*max(0.0, rho/2 - np.sqrt(3)*m_ok - np.sqrt(3/kap))**2/2)
    m = A*(eta + (2/rho + Gam*rho)*T)
    if np.sqrt(3)*m >= m_ok: return np.inf
    return Gam*m + eta

def a_block(beta, rho, nE, Rr, lam=LAMC, twist=False, kmax=KMAX, cJ=CJ):
    """#96's per-bad-block exponent with symbol floor lam and polydisc radius Rr, plus the drift cost at twist"""
    t = np.sqrt(3)*rho/(Rr*np.sqrt(beta)); d = delta_h(beta, t, Rr)
    if not d < lam/2: return -np.inf
    eps = d + lam*d*nE**2/(lam-d)
    s = np.sqrt(3/(2*kmax)); ts = np.sqrt(3)*s/(Rr*np.sqrt(beta)); nB, nC = 45, 45*80
    cost = 7*np.log(cJ*np.exp(DC.j_fun(ts))/512) + 4*81*(DC.j_fun(t) + DC.j_fun(ts))
    cost += nC*(3*np.log(rho/s) + eps*rho**2/2 + 0.5*(2*kmax + d + 1/beta)*s*s)
    cost += nB*(1.5*np.log(beta) - np.log(2*s**3/(3*np.pi)) + 0.5*kmax*s*s) + (nB + nC)*2*s*s/(3*beta)
    cost += 96*81*M*ts**3/(1-ts)
    if twist:
        cost += nC*np.sqrt(3)*drift(beta, rho, Rr)*rho
    return rho**2/1422 - cost

def close(nE, Rr, lam, twist):
    for lb in np.arange(20, 300, 0.25):
        best = max((a_block(10.0**lb, 10.0**lr, nE, Rr, lam, twist), lr) for lr in np.arange(0, min(lb/2, 150), 0.05))
        if best[0] > np.log(10): return lb, best[1], best[0]
    return None

def Ad(q, v):
    w = np.zeros(4); w[1:] = v
    return qmul(qmul(q, w), qconj(q))[1:]
def Tpow(theta, k): return np.array([np.cos(k*theta), np.sin(k*theta), 0, 0])

def main():
    t0 = time.time(); rng = np.random.default_rng(20261214)
    # 1. floor applies to our K
    k4 = K80.kernel4(); K = F.kernel(6)
    Kt = {d: np.asarray(Mx, float)/4 for d, Mx in k4.items()}
    sym = lambda Kd, k: sum(np.asarray(Mx, float)*np.exp(-1j*np.dot(k, d)) for d, Mx in Kd.items())
    mx, lo, hi = 0.0, 9.0, 0.0
    for _ in range(200):
        k = rng.uniform(-np.pi, np.pi, 4)
        e1 = np.linalg.eigvalsh(sym(Kt, k)); e2 = np.linalg.eigvalsh(sym(K, k))
        mx = max(mx, np.abs(e1-e2).max()); lo = min(lo, e2[0]); hi = max(hi, e2[-1])
    rng_ok = max(max(abs(x) for x in d) for d in K) == 1 and set(K) == set(Kt)
    report(mx < 1e-9 and lo >= LAMC and hi <= KMAX and rng_ok,
           f"1 #80's exact kernel = #78's kernel (max symbol eigenvalue gap {mx:.1e} over 200 k), {len(K)} shifts, range 1; "
           f"sampled spectrum in [{lo:.4f}, {hi:.2f}], certified floor 2/121 = {LAMC:.5f} (#98)")
    # 2. gauge seam equivariance
    L, th = 8, 0.7
    lt, lf = G.Lat(L, th), G.Lat(L, 0.0)
    start = {}
    for s_ in lt.sites:
        for m_ in range(4): start[lt.lid(s_, m_)] = (s_, m_)
    a = {l: rng.normal(scale=0.02, size=3) for l in lt.fiber}
    Ut = lt.U0.copy()
    for l in lt.fiber: Ut[l] = qmul(qexp(a[l]), lt.U0[l])
    Ut, info_t = lt.solve_pivots(Ut)
    finite = np.isfinite(Ut).all() and all(np.isfinite(v).all() for v in info_t.values())
    worst, ncov_p, ncov_e, seen_p, seen_e = 0.0, 0, 0, set(), set()
    for sh in (0, L//2):
        kx = lambda x: ((x[0]+sh) % L)//2
        seam = {lt.lid(x, 0) for x in lt.sites if (x[0]+sh) % L == L-1}
        Uf = lf.U0.copy()
        for l in lf.fiber: Uf[l] = qexp(Ad(Tpow(th, kx(start[l][0])), a[l]))
        Uf, info_f = lf.solve_pivots(Uf)
        finite &= np.isfinite(Uf).all()
        for i, pl in enumerate(lt.plaq):
            if i in seen_p or any(l in seam for l, _ in pl): continue
            worst = max(worst, abs(lt.prod(pl, Ut)[0] - lf.prod(pl, Uf)[0])); seen_p.add(i)
        for e, p in lt.pivot.items():
            links = {l for pa in lt.paths[e] for l, _ in pa} | {p}
            if e in seen_e or links & seam: continue
            x, y = start[p][0], lt.add(start[p][0], start[p][1])
            gP = qmul(qmul(Tpow(th, kx(x)), Ut[p]), qconj(Tpow(th, kx(y))))
            worst = max(worst, np.abs(gP - Uf[p]).max(), abs(info_t[e][0]-info_f[e][0]), abs(info_t[e][1]-info_f[e][1]))
            seen_e.add(e)
    report(len(seen_p) == len(lt.plaq) and len(seen_e) == len(lt.pivot) and finite and worst < 1e-12,
           f"2 seam equivariance on Lat(8, 0.7): all {len(seen_p)} plaquettes, {len(seen_e)} pivot links and pivot weights (x, D) "
           f"equal the flat ones at c = Ad(T^k) a, max gap {worst:.1e} (all finite: {finite})")
    # 3. twisted Hessian
    H0, _ = F.build(4, 0.0); r0 = np.abs(H0).sum(1).max(); msg = [f"flat row sum {r0:.1f}"]; ok = abs(r0-176) < 1e-9
    for thv in (0.3, 0.7, 1.9):
        H, _ = F.build(4, thv); e = np.linalg.eigvalsh(H); rs = np.abs(H).sum(1).max()
        ok &= e[0] >= LAMC and e[-1] <= KMAX and rs <= KMAX*np.sqrt(2)
        msg.append(f"theta {thv}: [{e[0]:.4f}, {e[-1]:.2f}], row sum {rs:.1f}")
    report(ok, "3 twisted Hessian on 4^4: " + "; ".join(msg) + f" (bounds 2/121, 176, {KMAX*np.sqrt(2):.1f})")
    # 4. (H_J) at twist
    lat6 = G.Lat(6, 0.7); e0 = next(iter(lat6.pivot)); vals = []
    for _ in range(1500):
        U = lat6.U0.copy()
        for l in lat6.fiber:
            q = rng.normal(size=4); U[l] = q/np.linalg.norm(q)
        aa, _ = lat6.pivot_split(e0, U); ap = qmul(qconj(lat6.Vt[e0]), aa); D = 4-np.sum(ap[1:]**2); wv = 0.0
        if D > 0:
            for sg in (1, -1):
                x = ap[0] + sg*np.sqrt(D)
                if x > 0: wv += x**3/(4*np.sqrt(D))
        vals.append(wv)
    vals = np.array(vals); m_, se = vals.mean(), vals.std()/np.sqrt(len(vals))
    report(abs(m_-1) < 4*se + 0.1, f"4 (H_J) at twist 0.7: Haar average of one pivot weight = {m_:.3f} +- {se:.3f}")
    # 5. dependence counts
    lat = LFm.LF(10, 0.0); fset = set(lat.fiber)
    pdep = {p: {l for pa in lat.paths[e] for l, _ in pa if l in fset} for e, p in lat.pivot.items()}
    ce, cp = {}, {}
    for d in pdep.values():
        for v in d: ce[v] = ce.get(v, 0) + 1
    for pl in lat.plaq:
        d = set()
        for l, _ in pl:
            if l in fset: d.add(l)
            elif l in pdep: d |= pdep[l]
        for v in d: cp[v] = cp.get(v, 0) + 1
    report(max(cp.values()) == NP and max(ce.values()) == NE_,
           f"5 counts on 10^4: N_p = max_l #{{plaquettes depending on l}} = {max(cp.values())}, N_e = max_l #{{pivot sets containing l}} = {max(ce.values())}")
    # 6. DMS on a principal submatrix (line of blocks, open ends)
    nb = 24; n = 45
    Mline = np.zeros((nb*n, nb*n))
    for i in range(nb):
        for j in range(nb):
            d = (i-j, 0, 0, 0)
            if d in K: Mline[i*n:(i+1)*n, j*n:(j+1)*n] = K[d]
    ev = np.linalg.eigvalsh(Mline); Minv = np.linalg.inv(Mline)
    A, q, C = _DMS; bad = 0; dec = []
    for i in range(nb):
        for j in range(nb):
            blk = np.abs(Minv[i*n:(i+1)*n, j*n:(j+1)*n]).max(); bad += blk > C*q**abs(i-j)
            if i == 0: dec.append(blk)
    rate = (np.log(dec[12]) - np.log(dec[2]))/10
    report(ev[0] >= LAMC - 1e-12 and ev[-1] <= KMAX and bad == 0,
           f"6 DMS on a 24-block line of K: spectrum [{ev[0]:.4f}, {ev[-1]:.2f}], all entries <= C q^d (C = {C:.1f}, q = {q:.4f}); "
           f"observed decay per block e^{rate:.2f} (bound uses q = e^{np.log(q):.4f}); A = {A:.3e}")
    # 6b. weighted-l2 bound on the same line
    gw = _AW[1]; phi = np.repeat(np.arange(nb), n); worst_w = np.inf
    for c0 in (0, nb//2, nb-1):
        ps = np.exp(-gw*np.abs(phi - c0)); B = ps[:, None]*Mline/ps[None, :]
        worst_w = min(worst_w, np.linalg.eigvalsh((B + B.T)/2)[0] - (ev[0] - KMAX*(np.cosh(gw) - 1)))
        sv = np.linalg.svd(B, compute_uv=False)[-1]
        worst_w = min(worst_w, sv - (ev[0] - KMAX*(np.cosh(gw) - 1)))
    report(worst_w >= -1e-12 and _AW[0] < A,
           f"6b weighted-l2 bound: at gamma = {gw:.4f}, Sym(psi M psi^-1) and the smallest singular value of psi M psi^-1 stay above "
           f"lambda_min - 176 (cosh gamma - 1) (margin {worst_w:.2e}); A_w = {_AW[0]:.3e} vs DMS {A:.3e}")
    # 7. IBP mean bound on an exact 3-variable toy (quadrature)
    rho_, eps_ = 3.0, 0.4
    Mt = np.array([[1.0, -0.3, 0.1], [-0.3, 0.8, -0.2], [0.1, -0.2, 1.2]])
    g = np.linspace(-rho_, rho_, 81); X = np.stack(np.meshgrid(g, g, g, indexing='ij'), -1)
    W = eps_*(np.sin(X[..., 0] + 0.5*X[..., 1]) + 0.7*np.sin(X[..., 2]))
    V = 0.5*np.einsum('...i,ij,...j->...', X, Mt, X) + W
    w = np.exp(-(V - V.min())); w /= w.sum(); m = (X*w[..., None]).sum(axis=(0, 1, 2))
    Gam = np.abs(Mt).sum(1).max(); eta = eps_  # sup |dW/dx_i| = eps (i = 0), 0.5 eps, 0.7 eps
    lhs = np.abs(Mt@m).max(); T = max((w*(np.abs(X[..., i]) >= rho_/2)).sum() for i in range(3))
    rhs = eta + (2/rho_ + Gam*rho_)*T
    report(lhs <= rhs, f"7 IBP toy: |(M m)|_inf = {lhs:.4f} <= eta + (2/rho + Gamma rho) T = {rhs:.4f} (T = {T:.2e})")
    # 8. closing
    with np.errstate(all='ignore'):
        cases = [("flat, #95 numeric floor 0.11154 (as in #96)", 0.11154, KMAX/0.11154, R0, False),
                 ("flat, certified floor, proved corridor norm", LAMC, KMAX/LAMC, R0, False),
                 ("flat, certified floor, checked corridor norm 4.244", LAMC, CHECKED_E, R0, False),
                 ("twist, certified floor, R/sqrt 2, drift included (proved)", LAMC, KMAX/LAMC, R0/np.sqrt(2), True)]
        res = [(nm, close(nE, Rr, lam, tw)) for nm, lam, nE, Rr, tw in cases]
    ok = all(r is not None for _, r in res)
    report(ok, "8 a(beta) > log 10 per bad block from: " + "; ".join(f"{nm}: log10 beta = {r[0]:.2f} (rho = 10^{r[1]:.2f})" for nm, r in res))
    print(f"{sum(PASS)}/{len(PASS)} checks passed in {time.time()-t0:.0f} s")
    sys.exit(0 if all(PASS) else 1)

if __name__ == "__main__":
    main()
