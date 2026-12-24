"""Lane B check on #317 Theorem R: raw vs horizontal vs gauge-averaged score in the SU(2) one-link toy.
Run from a directory holding #317's mix_20261221/check_theorem_r_20261221.py copied as chk.py:
    python3 -I check_gauge_averaged_score.py chk.py
Reuses #317's toy, quadrature and score_cov; adds Ibar(x) = Var_x E[s_par | class of y]."""
import sys, numpy as np
src = open(sys.argv[1]).read(); exec(src[:src.index("for beta, alpha in")])
def stats(T, ix, h):
    beta = T['beta']; M = T['M']; psi = T['psi']; cx, sx = c[ix], s[ix]
    K = np.exp(beta*(cx*c[:, None] + sx*s[:, None]*uu[None, :]))
    w = K*(M*psi*HAAR)[:, None]*(wu/2)[None, :]; w /= w.sum()
    sp = -beta*(c[:, None]*sx - s[:, None]*cx*uu[None, :]); E = (w*sp).sum()
    Vraw = max((w*(sp-E)**2).sum(), (w*beta**2*s[:, None]**2*(1-uu[None, :]**2)).sum()/2)
    Vhor = (w*(sp-E)**2).sum()
    wt = w.sum(1); sb = (w*sp).sum(1)/wt; Vbar = (wt*(sb-E)**2).sum()
    Eh = (wt*h).sum(); Vh = (wt*(h-Eh)**2).sum(); Cb = (wt*(sb-E)*(h-Eh)).sum()
    return Vraw, Vhor, Vbar, Vh, Cb
ok = True
for beta, alpha in [(0.5, .25), (1., .5), (1., 2.), (2.3, 1.15), (4., 2.), (6., 3.)]:
    T = toy(beta, alpha); lam = T['lam']; pi = T['pi']; h1 = T['h1']
    hm = h1-(pi*h1).sum(); var = (pi*hm**2).sum(); R = var/(pi*np.gradient(h1, TH)**2).sum()
    S = np.array([stats(T, i, h1) for i in range(NT)])
    dPh = np.gradient(T['P'] @ h1, TH); mid = slice(NT//8, 7*NT//8)
    err = np.max(np.abs(dPh[mid]-S[mid, 4]))/np.max(np.abs(dPh[mid]))   # grad Ph = Cov(sbar, h)
    row = [f"beta={beta} alpha={alpha} true aDelta={-0.5*np.log(lam**2):.3f}"]
    for j, nm in [(0, 'raw'), (1, 'hor'), (2, 'avg')]:
        Iw = (pi*S[:, j]*S[:, 3]).sum()/(pi*S[:, 3]).sum(); k = R*Iw
        good = lam**2 <= k/(1+k)+1e-9; ok &= good
        row.append(f"{nm}: I_pi/beta={Iw/beta:.3f} bound={0.5*np.log(1+1/k):.3f}")
    ok &= err < 2e-3; row.append(f"Lemma S-bar rel err {err:.1e}")
    print(" | ".join(row))
print("ALL PASS" if ok else "SOME FAIL")
