import numpy as np, sys
sys.path.insert(0, '/home/claude/lc/x51/solver')
from x51core import *

rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 1)

def rand_model(n, m, fam, tau, diagX=False, scaleX=1.0):
    E = np.concatenate([[0.0], np.sort(m + rng.exponential(1.0, n - 1))])
    U = np.linalg.qr(rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n)))[0]
    if diagX:
        X0 = U @ np.diag(rng.normal(size=n)) @ U.conj().T  # commutes with H
        X0 = np.diag(rng.normal(size=n)).astype(complex)  # diagonal in site basis (generic vs H)
    else:
        Xb = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n)); X0 = (Xb + Xb.conj().T) / 2
    return Model(E, U, scaleX * X0, tau, fam)

def analyse(M, b, s, P, r_arm, Ng=20, nr=10, verbose=True):
    ch = chain(M, b, s, P, r_arm)
    r0 = zeta_zero_radius(M, P, 'torus')
    r0v = zeta_zero_radius(M, P, 'vac')
    # identity check at small r
    rr = min(0.3 * r0, 0.5 / max(1e-9, np.abs(M.x).max()))
    res = Wgrid(M, b, s, P, r_arm, rr, Ng=Ng)
    ssum = sum(sg * c for sg, W, c in res)
    idres = abs(ssum - ch['Ccl'] / ch['ZP']) / abs(ch['Ccl'] / ch['ZP'])
    # direct centred moments check for config 0
    ZP = ch['ZP']; c = np.trace(M.Pt(P - M.tau) @ M.Xs) / ZP
    Xc = M.Xs - c * M.Pt(M.tau); Pb = M.Pt(b)
    sg0, gaps, cf = configs(M, b, s, P, r_arm)[5]
    mats = [M.Pt(gaps[k]) @ (Pb @ Xc if cf[k] == 0 else Xc @ Pb) for k in range(4)]
    mom = np.trace(mats[0] @ mats[1] @ mats[2] @ mats[3]) / ZP
    momres = abs(mom - res[5][2]) / abs(mom)
    # scan r
    best = None
    rows = []
    rmax = r0 if np.isfinite(r0) else 20.0
    for fr in np.linspace(0.08, 0.97, nr):
        r = fr * rmax
        res = Wgrid(M, b, s, P, r_arm, r, Ng=Ng)
        Wmax = max(np.abs(W).max() for _, W, _ in res)
        K = np.log(Wmax) / 4
        b4 = np.exp(4 * K) / r ** 4
        c4 = max(abs(cc) for _, _, cc in res)
        bcl = 16 * b4
        eb = 8 * np.exp(2 * K) * np.sqrt(ch['nu']) / (r ** 2 * ch['Vs'])
        rows.append((r, K, c4, b4, bcl, eb, r * r * ch['Vs']))
        if best is None or eb < best[5]: best = rows[-1]
    if verbose:
        print(f"fam={M.fam} n={M.n} tau={M.tau} P={P}: r0(torus)={r0:.4g} r0(vac)={r0v:.4g}  identity resid={idres:.2e} centred-moment resid={momres:.2e}")
        print(f"   Ccl/ZP={ch['Ccl']/ch['ZP']:.4e}  Vs={ch['Vs']:.4e} nu={ch['nu']:.3e}  err_actual={ch['err_actual']:.3e} err_X50={ch['err_x50']:.3e}")
        for r, K, c4, b4, bcl, eb, k in rows:
            print(f"   r={r:.4g} K={K:.4g} max|4pt|={c4:.3e} e^4K/r^4={b4:.3e} 16bound={bcl:.3e} errbound={eb:.3e} r^2Vs={k:.3e}")
        r, K, c4, b4, bcl, eb, k = best
        print(f"   BEST r={r:.4g}: slack 4pt {b4/c4:.3g}, cluster {bcl/abs(ch['Ccl']/ch['ZP']):.3g}, err vs X50 {eb/ch['err_x50']:.3g}, err vs actual {eb/max(ch['err_actual'],1e-300):.3g}")
    return ch, r0, idres, momres, best

if __name__ == '__main__':
    for fam, tau in [('thin', 0.0), ('exp', 0.5), ('wick', 0.5), ('lin', 0.5)]:
        for n in [4, 7]:
            M = rand_model(n, 1.0, fam, tau)
            analyse(M, b=1.0, s=0.5, P=14.0 + 4 * tau, r_arm=1.0)
