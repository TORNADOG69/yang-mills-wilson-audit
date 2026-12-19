#!/usr/bin/env python3
"""Vortex / 't Hooft free energies vs the shear small-Delta weight, exact 2+1D Z2 toy.
Transfer and source: check_strong_coupling_z2_20261220.py (copied here unchanged).
Definitions (time t, spatial x = code dir 0 (length L1), y = code dir 1 (length L2)):
  Z_e   = Tr_{e} K^P, e = (e_x, e_y) electric winding parities (code sector s = 2 e_x + e_y).
  Z(k)  = sum_e (-1)^{e.k} Z_e : partition function with a center twist in the (t,x) plane (k=(1,0)),
          (t,y) plane (k=(0,1)), both (k=(1,1)).  F_k = -log(Z(k)/Z(0)).   [temporal twists]
  Z_xy  = Tr K_tw^P, K_tw = Th_tw Te Th_tw with the sign of ONE spatial plaquette flipped on every slice
          (twist in the (x,y) plane = one vison / magnetic flux).  F_xy = -log(Z_xy/Z).   [spatial twist]
Shear: b, delta = m_s/2 exactly as in the checker; phi_a = 4 sinh^2(b D/2) rho_a; F~(x) = sum phi cosh(D x), 0<=x<=H-b.
  om0 = omega_delta(0) (= sup_x omega by Lemma MP); r1 = F~(0)/F~(b) (latest watchpoint), rmax = max_{b<=x<=H-b} F~(x-b)/F~(x).
  MP = 2(cosh b delta - 1) B(H)/F(H); SQ from check_midpoint_square_certificate_20261220.run (selected P only).
  Hol = 2(cosh b delta-1) ||S||^2 (1 - Z_0/Z) / F(H): PROVED bound on the flux-sector (e != 0) part of om0
        (Tr_e(K^H S K^H S) <= ||S||^2 Tr_e K^P by Hoelder), and 1 - Z_0/Z = (1/4) sum_{k!=0} (1 - e^{-F_k}).
Usage: python3 vt.py L1 L2 beta[,..] P[,..] SQ_P[,..] [b]
"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import numpy as np, scipy.special as sp
from check_strong_coupling_z2_20261220 import build, sector_data
from check_midpoint_square_certificate_20261220 import run as sq_run

def logspec(L1, L2, beta, res=None):
    """log eigenvalues of K per electric sector, untwisted and with the (x,y) twist; same normalisation."""
    confs, sect, nflux, plaqs = build(L1, L2)
    u = np.tanh(beta); ch, sh = np.cosh(beta / 2), np.sinh(beta / 2)
    out = {}
    for tw in ((1, 0) if res is not None else (0, 1)):
        ls = []
        for s in (range(4) if (tw or res is None) else [0]):
            cs = confs[sect == s]; idx = {int(c): i for i, c in enumerate(cs)}; n = len(cs)
            Th = np.eye(n)
            for ip, (_, _, m) in enumerate(plaqs):
                pm = np.array([idx[int(c ^ m)] for c in cs])
                sg = -1.0 if (tw and ip == 0) else 1.0
                Th = ch * Th + sg * sh * Th[:, pm]
            K = Th @ (u ** nflux[sect == s].astype(float))[:, None] * 0 + Th @ ((u ** nflux[sect == s].astype(float))[:, None] * Th)
            lam = np.linalg.eigvalsh(0.5 * (K + K.T))
            assert lam.min() > -1e-12 * lam.max()
            ls.append(np.log(lam[lam > lam.max() * 1e-280]))
        out[tw] = ls
    if res is not None:   # untwisted spectra from sector_data (same K), absolute normalisation via sector-0 lmax
        lmax0 = out[0][0].max()
        out[0] = [lmax0 - E for E, _ in res]
    return out

def lse(a): return sp.logsumexp(a)

def vortex(spec, P):
    lZe = np.array([lse(P * l) for l in spec[0]])          # log Z_e, e = s
    lZ = lse(lZe)
    ex = np.array([s >> 1 for s in range(4)]); ey = np.array([s & 1 for s in range(4)])
    Fk = {}
    for name, k in (('tx', (1, 0)), ('ty', (0, 1)), ('txy', (1, 1))):
        odd = (ex * k[0] + ey * k[1]) % 2 == 1
        x = np.exp(lse(lZe[odd]) - lZ)                     # Z_odd / Z ; Z(k)/Z = 1 - 2x exactly
        Fk[name] = -np.log1p(-2 * x) if x < 0.5 else np.inf
    lZtw = lse(np.concatenate([P * l for l in spec[1]]))
    Fk['xy'] = lZ - lZtw
    Fe = {s: lZe[0] - lZe[s] for s in range(1, 4)}
    oneminusZ0 = np.exp(lse(lZe[1:]) - lZ)                 # sum_{e!=0} Z_e / Z
    return Fk, Fe, oneminusZ0

def atom_rates(res, d):
    """min over small atoms (0 < |Delta| < delta, S_ij != 0) of E_i + E_j, in sector 0 and in flux sectors."""
    out = []
    for s, (E, S) in enumerate(res):
        D = np.abs(E[:, None] - E[None, :]); A = (E[:, None] + E[None, :])
        ok = (S ** 2 > 0) & (D > 1e-13) & (D < d)
        out.append(A[ok].min() if ok.any() else np.inf)
    return out[0], min(out[1:])

def lcosh(x):
    x = np.abs(x); return x + np.log1p(np.exp(-2 * x)) - np.log(2)

def shear(res, P, b):
    H = P // 2
    logZ = lse(np.concatenate([-P * E for E, _ in res]))
    E0, S0 = res[0]; iv = np.argmin(E0); w0 = S0[iv] ** 2
    sig = (w0 > 1e-24 * w0.max()) & (E0 > 1e-10); m_s = E0[sig].min(); d = m_s / 2
    D, LR, SEC, EI, EJ = [], [], [], [], []
    for s, (E, S) in enumerate(res):
        A2 = S ** 2; ok = A2 > 0
        Dm = (E[:, None] - E[None, :])[ok]
        D.append(np.abs(Dm)); LR.append((-H * (E[:, None] + E[None, :]))[ok] + np.log(A2[ok]) - logZ)
        SEC.append(np.full(ok.sum(), s)); EI.append(np.broadcast_to(E[:, None], A2.shape)[ok]); EJ.append(np.broadcast_to(E[None, :], A2.shape)[ok])
    D, LR, SEC, EI, EJ = map(np.concatenate, (D, LR, SEC, EI, EJ))
    lBH = lse(LR)
    pos = D > 1e-13
    D, LR, SEC, EI, EJ = D[pos], LR[pos], SEC[pos], EI[pos], EJ[pos]
    lphi = LR + np.log(4.0) + 2 * np.log(np.sinh(b * D / 2))
    lF = lse(lphi)
    small = D < d
    om0 = np.exp(lse(lphi[small]) - lF) if small.any() else 0.0
    share = [np.exp(lse(lphi[small & (SEC == s)]) - lse(lphi[small])) if (small & (SEC == s)).any() else 0.0 for s in range(4)]
    if small.any():
        ia = np.argmax(np.where(small, lphi, -np.inf)); dom = (int(SEC[ia]), EI[ia], EJ[ia], D[ia])
    else: dom = None
    lFx = lambda x: lse(lphi + lcosh(D * x))
    xs = list(range(b, H - b + 1))
    rs = [np.exp(lFx(x - b) - lFx(x)) for x in xs]
    MP = 2 * (np.cosh(b * d) - 1) * np.exp(lBH - lF)
    return dict(m_s=m_s, d=d, om0=om0, r1=rs[0] if rs else np.nan, rmax=max(rs) if rs else np.nan, MP=MP,
                lF=lF, share=share, dom=dom)

if __name__ == '__main__':
    L1, L2 = int(sys.argv[1]), int(sys.argv[2])
    betas = [float(v) for v in sys.argv[3].split(',')]
    Ps = [int(v) for v in sys.argv[4].split(',')]
    sqP = set(int(v) for v in sys.argv[5].split(',')) if len(sys.argv) > 5 and sys.argv[5] else set()
    b = int(sys.argv[6]) if len(sys.argv) > 6 else 1
    for beta in betas:
        res = sector_data(L1, L2, beta)
        spec = logspec(L1, L2, beta, res)
        lmax = max(l.max() for l in spec[0])
        Emin = [lmax - l.max() for l in spec[0]]; Etw = lmax - max(l.max() for l in spec[1])
        # ||S|| exactly (S is block diagonal over sectors)
        nS = max(np.abs(np.linalg.eigvalsh(S)).max() for _, S in res)
        E0, S0 = res[0]; w0 = S0[np.argmin(E0)] ** 2; sg = (w0 > 1e-24 * w0.max()) & (E0 > 1e-10); m_s = E0[sg].min()
        A0, Af = atom_rates(res, m_s / 2); Etor = min(Emin[1:])
        fate = 'om0->1' if min(A0, Af) < m_s - 1e-12 else 'om0->0'
        print(f"# L={L1}x{L2} beta={beta} sectorEmin={[f'{e:.4g}' for e in Emin]} visonE={Etw:.4g} ||S||={nS:.4f} "
              f"m_s={m_s:.4f} 2Etor={2*Etor:.4f} Amin_sec0={A0:.4f} Amin_flux={Af:.4f} P->inf:{fate}", flush=True)
        prevF = None
        for P in Ps:
            Fk, Fe, om1 = vortex(spec, P)
            r = shear(res, P, b)
            Hol = 2 * (np.cosh(b * r['d']) - 1) * nS ** 2 * om1 / np.exp(r['lF'])
            sq = f"{sq_run(res, P, b)['SQ']:.3e}" if P in sqP else '-'
            dom = r['dom']; ds = f"s{dom[0]}:{dom[1]:.3f}->{dom[2]:.3f}" if dom else '-'
            rate = '-' if prevF is None or not (0 < Fk['ty'] < np.inf and 0 < prevF[1] < np.inf) else f"{-np.log(Fk['ty']/prevF[1])/(P-prevF[0]):.4f}"
            prevF = (P, Fk['ty'])
            print(f"L={L1}x{L2} beta={beta} P={P:3d} rateFty={rate} m_s={r['m_s']:.4f} Ftx={Fk['tx']:.3e} Fty={Fk['ty']:.3e} "
                  f"Ftxy={Fk['txy']:.3e} Fxy={Fk['xy']:.3e} Fe={Fe[1]:.3e},{Fe[2]:.3e},{Fe[3]:.3e} "
                  f"om0={r['om0']:.3e} r1={r['r1']:.4f} rmax={r['rmax']:.4f} MP={r['MP']:.3e} SQ={sq} "
                  f"Hol={Hol:.3e} share={'/'.join(f'{x:.2f}' for x in r['share'])} dom={ds}", flush=True)
