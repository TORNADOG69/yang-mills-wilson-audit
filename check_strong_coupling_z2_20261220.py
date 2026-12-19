#!/usr/bin/env python3
"""Exact transfer-matrix checker (toy): 2+1D Z2 lattice gauge theory on an
L1 x L2 spatial torus, periodic time of period P.

K = Tm^{1/2} Te Tm^{1/2}, Te = prod_l (e^b + e^-b sigma^x_l) (temporal gauge),
Tm = exp(beta sum_p U_p).  Gauge-invariant space = electric-flux Z2 cycles,
split into 4 winding sectors.  Source S = sum_p f(p) U_p with
f(p) = sin(2 pi (x1+1/2)/L1): odd under x1-reflection, diagonal in U basis
(even under time reflection), <0|S|0> = 0.

Checks, for each (beta, L1, L2, b, P):
  w_sup  = sup_{b<=x<=H} omega_delta(x), delta = m_s/2 (m_s = signal gap)
  lemA   = 2(cosh(b delta)-1) B(H)/F(H)          [Lemma A: w_sup <= lemA]
  eps    = max(|E_P(H)|,|E_P(H-b)|)/C_inf(H), E_P(t)=B_P(t)-C(t)-C(P-t)
  thm    = (cosh(b d)-1)(1+eps/2)/(cosh(m_s b)-1-eps)   [Theorem bound]
Usage: python3 z2_check.py L1 L2 beta[,beta..] b[,b..] Pmax
"""
import sys, itertools
import numpy as np
from scipy.special import logsumexp

def build(L1, L2):
    nl = 2 * L1 * L2
    def lk(x1, x2, d):  # link index
        return ((x1 % L1) * L2 + (x2 % L2)) * 2 + d
    plaqs = []
    for x1 in range(L1):
        for x2 in range(L2):
            ls = [lk(x1, x2, 0), lk(x1 + 1, x2, 1), lk(x1, x2 + 1, 0), lk(x1, x2, 1)]
            m = 0
            for l in ls:
                m ^= (1 << l)
            plaqs.append((x1, x2, m))
    w1 = 0
    for x1 in range(L1): w1 ^= 1 << lk(x1, 0, 0)
    w2 = 0
    for x2 in range(L2): w2 ^= 1 << lk(0, x2, 1)
    gens = [p[2] for p in plaqs[:-1]] + [w1, w2]
    # enumerate cycle space
    confs = [0]
    for g in gens:
        confs = confs + [c ^ g for c in confs]
    confs = np.array(sorted(set(confs)), dtype=np.int64)
    assert len(confs) == 2 ** (L1 * L2 + 1)
    # sector: parity of dir-0 flux crossing x1=0 column, dir-1 flux crossing x2=0 row
    c0 = 0
    for x2 in range(L2): c0 |= 1 << lk(0, x2, 0)
    c1 = 0
    for x1 in range(L1): c1 |= 1 << lk(x1, 0, 1)
    pc = lambda v: bin(int(v)).count("1")
    sect = np.array([(pc(c & c0) % 2) * 2 + (pc(c & c1) % 2) for c in confs])
    nflux = np.array([pc(c) for c in confs])
    return confs, sect, nflux, plaqs

def sector_data(L1, L2, beta):
    confs, sect, nflux, plaqs = build(L1, L2)
    u = np.tanh(beta)
    f = np.array([np.sin(2 * np.pi * (x1 + 0.5) / L1) for (x1, x2, m) in plaqs])
    out = []
    for s in range(4):
        cs = confs[sect == s]
        idx = {int(c): i for i, c in enumerate(cs)}
        n = len(cs)
        perms = [np.array([idx[int(c ^ m)] for c in cs]) for (_, _, m) in plaqs]
        Th = np.eye(n)
        ch, sh = np.cosh(beta / 2), np.sinh(beta / 2)
        for pm in perms:
            Th = ch * Th + sh * Th[:, pm]
        Te = u ** nflux[sect == s].astype(float)
        K = Th @ (Te[:, None] * Th)
        K = 0.5 * (K + K.T)
        S = np.zeros((n, n))
        for fp, pm in zip(f, perms):
            S[np.arange(n), pm] += fp
        lam, V = np.linalg.eigh(K)
        Ssp = V.T @ S @ V
        Ssp[np.abs(Ssp) < 1e-10 * np.abs(Ssp).max()] = 0.0   # kill roundoff (e.g. S_00)
        out.append((lam, Ssp))
    lmax = max(o[0].max() for o in out)
    res = []
    for lam, Ssp in out:
        keep = lam > lmax * 1e-300
        E = -np.log(lam[keep] / lmax)
        res.append((E, Ssp[np.ix_(keep, keep)]))
    return res

def analyse(res, b, P):
    H = P // 2
    logZ = logsumexp(np.concatenate([-P * E for E, _ in res]))
    # vacuum: sector 0 with E=0
    E0, S0 = res[0]
    iv = np.argmin(E0)
    w0 = S0[iv] ** 2
    sig = (w0 > 1e-24 * w0.max()) & (E0 > 1e-10)
    m_s = E0[sig].min()
    delta = m_s / 2
    logs_phi, Ds = [], []
    for E, Ssp in res:
        D = E[:, None] - E[None, :]
        A2 = Ssp ** 2
        c = np.cosh(b * D) - 1
        ok = (A2 > 0) & (c > 0)
        lp = np.full(D.shape, -np.inf)
        lp[ok] = np.log(2 * c[ok]) - H * (E[:, None] + E[None, :])[ok] + np.log(A2[ok]) - logZ
        logs_phi.append(lp.ravel()); Ds.append(D.ravel())
    lp = np.concatenate(logs_phi); D = np.concatenate(Ds)
    fin = np.isfinite(lp); lp = lp[fin]; D = D[fin]
    small = np.abs(D) < delta
    wsup = 0.0
    for x in range(b, H + 1):
        lw = lp + np.logaddexp(D * x, -D * x) - np.log(2)
        tot = logsumexp(lw)
        om = np.exp(logsumexp(lw[small]) - tot) if small.any() else 0.0
        wsup = max(wsup, om)
    # correlators B_P(t) and C_inf(t)
    def B(t):
        terms = []
        for E, Ssp in res:
            A2 = Ssp ** 2
            L = -(P - t) * E[:, None] - t * E[None, :]
            ok = A2 > 0
            terms.append(L[ok] + np.log(A2[ok]))
        return np.exp(logsumexp(np.concatenate(terms)) - logZ)
    def C(t):
        return float(np.sum(w0[sig] * np.exp(-E0[sig] * t)))
    BH, BHb = B(H), B(H - b)
    F_H = 2 * (BHb - BH)
    if F_H <= 0: return dict(m_s=m_s, wsup=wsup, lemA=np.nan, eps=np.nan, thm=np.nan)
    lemA = 2 * (np.cosh(b * delta) - 1) * BH / F_H
    EP = lambda t: B(t) - C(t) - C(P - t)
    eps = max(abs(EP(H)), abs(EP(H - b))) / C(H)
    den = np.cosh(m_s * b) - 1 - eps
    thm = (np.cosh(b * delta) - 1) * (1 + eps / 2) / den if den > 0 else np.inf
    return dict(m_s=m_s, wsup=wsup, lemA=lemA, eps=eps, thm=thm)

if __name__ == "__main__":
    L1, L2 = int(sys.argv[1]), int(sys.argv[2])
    betas = [float(v) for v in sys.argv[3].split(",")]
    bs = [int(v) for v in sys.argv[4].split(",")]
    Pmax = int(sys.argv[5])
    Pstep = int(sys.argv[6]) if len(sys.argv) > 6 else 2
    for beta in betas:
        res = sector_data(L1, L2, beta)
        Emin = [E.min() for E, _ in res]
        u = np.tanh(beta)
        print(f"# L={L1}x{L2} beta={beta} |log u|={-np.log(u):.4f} "
              f"sector min E={[round(e,4) for e in Emin]}")
        for b in bs:
            for P in range(max(2 * b + 2, 4), Pmax + 1, Pstep):
                r = analyse(res, b, P)
                ok = (r["wsup"] <= r["lemA"] * (1 + 1e-9)) and (r["lemA"] <= r["thm"] * (1 + 1e-9))
                print(f"b={b} P={P:3d} m_s={r['m_s']:.4f} w_sup={r['wsup']:.3e} "
                      f"lemA={r['lemA']:.3e} eps={r['eps']:.3e} thm={r['thm']:.3e} "
                      f"{'OK' if ok else 'VIOLATION'}")
