"""Atoms, omega_delta, shear ratio, pairing ratio.  Usage: functions imported by scan scripts."""
import numpy as np
from ip_core import Chain


def collect(ch, n, op, tau=1.0):
    """Return global E0, ground info, and list of atom arrays (Ea, Eb, |M|^2) per sector,
    energies measured from the global ground energy."""
    L = ch.L
    for kap in range(L):
        ch.solve(kap)
    E0 = min(ch.sectors[k][1][0] for k in range(L))
    gs_sector = min(range(L), key=lambda k: ch.sectors[k][1][0])
    Es = sorted(np.concatenate([ch.sectors[k][1] for k in range(L)]) - E0)
    gap = Es[1] * tau
    blocks = []
    for kap in range(L):
        Eo, Ei, M = ch.source_block(kap, n, op)
        A2 = np.abs(M) ** 2
        blocks.append((tau * (Eo - E0), tau * (Ei - E0), A2))
    return dict(E0=E0, gs_sector=gs_sector, gap=gap, blocks=blocks,
                gs_deg=float(np.sum(np.array(Es) < 1e-9)))


def lowest_in_support(info, thr=1e-20):
    """Lowest Delta in the support of S|0> (ground state = index 0 of its sector)."""
    best = np.inf
    for Eo, Ei, A2 in info['blocks']:
        # ground state as 'in' state
        if Ei[0] < 1e-10:
            col = A2[:, 0]
            ok = col > thr * max(col.max(), 1e-300)
            if ok.any():
                best = min(best, Eo[ok].min())
        if Eo[0] < 1e-10:
            row = A2[0, :]
            ok = row > thr * max(row.max(), 1e-300)
            if ok.any():
                best = min(best, Ei[ok].min())
    return best


def flatten(info, b=1, thr=1e-24, Hmin=None, eps_ref=None, margin=50.0):
    """Hmin/eps_ref: optional rigorous pruning valid for all H >= Hmin and all x in [0,H]:
    an atom's log-value at x is <= lA - 2H min(Ea,Eb); the vacuum atom at eps_ref (log weight lA_ref) gives
    c_x >= lA_ref - H eps_ref, so atoms with (lA - lA_ref) - Hmin (2 min - eps_ref) < -margin and
    2 min > eps_ref are dropped (relative error < e^{-margin} per atom)."""
    lA=[]; S=[]; D=[]; V=[]
    lref = None
    if Hmin is not None:
        for Eo, Ei, A2 in info['blocks']:
            for (Ev, col, Eother) in ((Ei, A2[:, 0], Eo), (Eo, A2[0, :], Ei)):
                if Ev[0] < 1e-10:
                    j = np.argmin(np.abs(Eother - eps_ref))
                    if abs(Eother[j] - eps_ref) < 1e-8 and col[j] > 0:
                        v = np.log(col[j]) + np.log(2 * (np.cosh(b * eps_ref) - 1))
                        lref = v if lref is None else max(lref, v)
        assert lref is not None
    for Eo, Ei, A2 in info['blocks']:
        if Hmin is not None:
            mn = np.minimum(Eo[:, None], Ei[None, :])
            Dm = np.abs(Eo[:, None] - Ei[None, :])
            with np.errstate(divide='ignore'):
                la = np.log(A2) + np.log(2 * (np.cosh(b * Dm) - 1) + 1e-300)
            keep = (A2 > thr * A2.max()) & (Dm > 1e-12) & ~(((la - lref) - Hmin * (2 * mn - eps_ref) < -margin) & (2 * mn > eps_ref))
            Ea = np.broadcast_to(Eo[:, None], A2.shape); Eb = np.broadcast_to(Ei[None, :], A2.shape)
            lA.append(la[keep]); S.append((Ea + Eb)[keep]); D.append(Dm[keep])
            V.append(((Ea < 1e-10) | (Eb < 1e-10))[keep])
            continue
        Ea = np.broadcast_to(Eo[:, None], A2.shape); Eb = np.broadcast_to(Ei[None, :], A2.shape)
        Dm = np.abs(Ea - Eb)
        keep = (A2 > thr * A2.max()) & (Dm > 1e-12)
        lA.append(np.log(A2[keep]) + np.log(2 * (np.cosh(b * Dm[keep]) - 1)))
        S.append((Ea + Eb)[keep]); D.append(Dm[keep])
        V.append(((Ea < 1e-10) | (Eb < 1e-10))[keep])
    return dict(lA=np.concatenate(lA), Es=np.concatenate(S), D=np.concatenate(D), vac=np.concatenate(V))


def analyse(flat, P, delta, b=1):
    """F(x) ~ sum phi cosh(D x), x = 0..H; omega, shear ratios, pairing ratio at fixed even P."""
    H = P // 2
    lw = flat['lA'] - H * flat['Es']
    D = flat['D']; vac = flat['vac']
    small = D < delta
    xs = np.arange(0, H + 1)
    lF = np.zeros(len(xs)); Fs = np.zeros(len(xs)); Fv = np.zeros(len(xs)); Fts = np.zeros(len(xs)); Fsv = np.zeros(len(xs))
    for ix, x in enumerate(xs):
        e = lw + D * x + np.log1p(np.exp(-2 * D * x)) - np.log(2)
        c = e.max()
        v = np.exp(e - c)
        tot = v.sum()
        lF[ix] = c + np.log(tot)
        Fs[ix] = v[small].sum() / tot; Fv[ix] = v[vac].sum() / tot
        Fts[ix] = v[small & ~vac].sum() / tot; Fsv[ix] = v[small & vac].sum() / tot
    out = dict(P=P, H=H)
    out['om0'] = Fs[0]; out['omb'] = Fs[b]
    out['r_late'] = np.exp(lF[0] - lF[b])
    rs = [np.exp(lF[x - b] - lF[x]) for x in range(b, H - b + 1)]
    out['r_sup'] = max(rs) if rs else np.nan
    out['x_sup'] = int(np.argmax(rs)) + b if rs else -1
    out['pair0'] = Fts[0] / Fv[0] if Fv[0] > 0 else np.inf
    out['pairb'] = Fts[b] / Fv[b] if Fv[b] > 0 else np.inf
    out['vacsmall0'] = Fsv[0]
    out['thshare0'] = 1 - Fv[0]
    out['lF'] = lF
    return out
