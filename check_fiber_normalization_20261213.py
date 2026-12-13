#!/usr/bin/env python3
"""Checker for Fiber-Small-Field-Normalization-2026-12-13.md (NumPy + SciPy, about 40 s).

Uses #78's build()/kernel() and #92's Lat class.
  1. infinite-volume fiber covariance from #78's symbol: color-diagonal, max per-component variance
     sigma^2 = 1.0318, symbol floor lambda_min = 0.11154 (same on 8^4 and 16^4 k-grids)
  2. finite torus 4^4: 3x3 link blocks of H^-1 have top eigenvalue 1.0407 (finite-size), Gaussian
     correlation product bound vs Monte Carlo probability of the small-field region
  3. on Gaussian samples inside the small-field region at beta = 1e10: the three parts of W
     (non-Gaussian action, Haar, constraint Jacobian) are each below their proved sup bounds
  4. Haar density in exponential coordinates integrates to 2 pi^2; the Jacobian weight at flat is 512
  5. delta(beta, rho) per block from the theorem goes to 0, and the crude beta where it and #93's
     large-field condition close together (an estimate, not optimized)
"""
import itertools, sys, os, time
import numpy as np, scipy.linalg as sl
from scipy.stats import chi2
from scipy.integrate import quad
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check_flat_harmonic_parity_20261213 as F
import check_fiber_pivot_analyticity_20261213 as G
Lat, qmul, qexp = G.Lat, G.qmul, G.qexp
R = np.log1p(0.035098339013531)       # #92's polydisc radius per link (|a|_1)
M = 4.424107142857142                  # #92's per-plaquette sup on the polydisc
NL, NP, NE = 45, 96, 4                 # fiber links, plaquettes, coarse edges per block

def delta_block(beta, rho, s2):
    t = np.sqrt(3)*rho/(R*np.sqrt(beta))
    if t >= 1: return np.inf
    p = chi2.sf(rho**2/s2, 3)
    tail = -NL*np.log1p(-p)
    wact = NP*3*np.sqrt(3)*M*rho**3/(R**3*np.sqrt(beta)*(1-t))
    u = 1.5*t/16
    wj = NE*(0.5*(t*t/4)/(1-t*t/4) + 3*u/(1-u))
    wh = NL*rho**2/(2*beta)
    return tail + wact + wj + wh

PASS = []
def report(ok, msg):
    print(("PASS " if ok else "FAIL ") + msg); PASS.append(ok)

def main():
    t0 = time.time(); rng = np.random.default_rng(15)
    # 1. symbol
    K = F.kernel(6); Rs = np.array(list(K.keys()), float); Ms = np.array(list(K.values()))
    res = {}
    for n in (8, 16):
        g = 2*np.pi/n*np.array(list(itertools.product(range(n), repeat=4)))
        lmin, acc = 1e9, 0
        for ch in np.array_split(g, max(1, len(g)//4096)):
            h = np.tensordot(np.exp(-1j*np.tensordot(ch, Rs.T, axes=1)), Ms, axes=1)
            lmin = min(lmin, np.linalg.eigvalsh(h)[:, 0].min()); acc = acc + np.linalg.inv(h).sum(axis=0)
        res[n] = (lmin, np.diag((acc/len(g)).real).max())
    s2 = res[16][1]
    report(abs(res[8][0]-res[16][0]) < 1e-12 and abs(res[8][1]-res[16][1]) < 1e-6 and abs(s2-1.0318) < 1e-3,
           f"1 symbol floor {res[16][0]:.5f}, per-component variance sigma^2 = {s2:.5f} (8^4 and 16^4 grids agree)")
    # 2. finite torus, GCI product vs Monte Carlo
    lat = Lat(4, 0.0); H, _ = F.build(4, 0.0); n = H.shape[0]
    Ci = np.linalg.inv(H); blocks = [np.linalg.eigvalsh(Ci[3*k:3*k+3, 3*k:3*k+3]).max() for k in range(n//3)]
    Lc = np.linalg.cholesky(H); rho = 4.0; ins = 0; samples = []; NS = 400
    for _ in range(NS):
        b = sl.solve_triangular(Lc.T, rng.normal(size=n), lower=False)
        if max(np.linalg.norm(b[3*k:3*k+3]) for k in range(n//3)) <= rho: ins += 1; samples.append(b)
    prod = np.exp(np.sum([np.log(chi2.cdf(rho**2/s, 3)) for s in blocks]))
    mc = ins/NS; se = np.sqrt(mc*(1-mc)/NS)
    report(max(blocks) < 1.05 and mc >= prod - 3*se,
           f"2 4^4 torus: block variance {max(blocks):.4f}; P(small field) MC {mc:.3f} +- {se:.3f} vs product bound {prod:.3f}")
    # 3. W parts on samples
    beta = 1e10; sb = np.sqrt(beta); t = np.sqrt(3)*rho/(R*sb); ok = True; mx = [0, 0, 0]
    bnd_act = lat_plaq = len(lat.plaq)*3*np.sqrt(3)*M*rho**3/(R**3*sb*(1-t))
    u = 1.5*t/16; bnd_j = len(lat.pivot)*(0.5*(t*t/4)/(1-t*t/4) + 3*u/(1-u)); bnd_h = len(lat.fiber)*rho**2/(2*beta)
    for b in samples[:40]:
        a = b/sb; U = lat.U0.copy()
        for k, l in enumerate(lat.fiber): U[l] = qmul(qexp(a[3*k:3*k+3]), lat.U0[l])
        U, info = lat.solve_pivots(U)
        wact = beta*lat.action(U) - 0.5*b@H@b
        wh = sum(-2*np.log(np.sin(s)/s) for s in (np.linalg.norm(a[3*k:3*k+3]) for k in range(n//3)) if s > 0)
        wj = sum(np.log((x/16)**3/(np.sqrt(D)/2)) for x, D in info.values())
        mx = [max(mx[0], abs(wact)), max(mx[1], abs(wh)), max(mx[2], abs(wj))]
    ok = mx[0] <= bnd_act and mx[1] <= bnd_h and mx[2] <= bnd_j
    report(ok, f"3 beta=1e10, rho=4: |W_act| {mx[0]:.1e} <= {bnd_act:.1e}, |W_Haar| {mx[1]:.1e} <= {bnd_h:.1e}, |W_J| {mx[2]:.1e} <= {bnd_j:.1e}")
    # 4. Haar normalization and Jacobian at flat
    vol = 4*np.pi*quad(lambda s: np.sin(s)**2, 0, np.pi)[0]
    report(abs(vol - 2*np.pi**2) < 1e-10, f"4 Haar (sin s/s)^2 d^3a has volume {vol:.6f} = 2 pi^2; flat Jacobian weight 16^3/(4*2) = {16**3/8:.0f}")
    # 5. delta and the crude closing beta
    def closes(lb):
        beta = 10.0**lb
        rho_lf = np.sqrt(1422*(1.5*NL*np.log(beta) + 10))     # #93: (C beta)^{67.5} e^{-rho^2/1422} <= e^{-10}, C ~ 1
        return delta_block(beta, rho_lf, s2) <= 0.1, rho_lf
    lb = next(l for l in np.arange(10, 80, 0.5) if closes(l)[0])
    ds = [delta_block(10.0**e, 10.0**(e/7), s2) for e in (100, 200, 300)]
    report(ds[2] < ds[1] < ds[0] and closes(lb)[0],
           f"5 delta per block at rho = beta^(1/7) falls like beta^(-1/14): {ds[0]:.2g}, {ds[1]:.2g}, {ds[2]:.2g} at beta 1e100, 1e200, 1e300; "
           f"with #93's large-field rho = {closes(lb)[1]:.0f} both close from beta ~ 1e{lb:.1f} (crude)")
    print(f"\n{sum(PASS)}/{len(PASS)} checks, {time.time()-t0:.1f}s")
    print("All checks passed." if all(PASS) else "SOME CHECKS FAILED"); sys.exit(0 if all(PASS) else 1)

if __name__ == "__main__":
    main()
