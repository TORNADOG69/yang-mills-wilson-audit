"""Core exact-trace machinery for the X50 breaker.

Everything is computed in the eigenbasis of H (P_t = diag e^{-tE}).
A model is a list of blocks (mult, E, X): H and X block diagonal, each block
repeated `mult` times (mult may be a huge float). The global vacuum Omega is
E=0 in exactly one block with mult=1. Traces are additive over blocks.

Quantities (X instantaneous, D=[P_b,X] has duration d=b, total period P=l+s+2b):
  F      = U_l(s) = Tr(P_l D P_s D*)
  Num    = U_{l-b}(s+b)
  ratio  = Num/F
  nu     = Tr P_P - 1, Z = Tr P_P
  delta  = l' - P/2  (so that 2(l'-delta) = P)
  Cbal   = Tr(P_delta A P_delta A),  A = D P_{s'} D*
  Cclu   = Tr(P_{2delta-r} A P_r A)
  Creg   = Cclu/Z, Freg = F/Z   (kappa absorbed into X)
  bound  = e^{-bm} + sqrt(Cclu*nu)/F
"""
import numpy as np


def block_terms(E, X, b, s, l, r):
    E = np.asarray(E, float)
    X = np.asarray(X, complex)
    eb = np.exp(-b * E)
    D = (eb[:, None] - eb[None, :]) * X
    D2 = np.abs(D) ** 2

    def U(ll, ss):
        return float(np.exp(-ll * E) @ D2 @ np.exp(-ss * E))

    F = U(l, s)
    sp, lp = s + b, l - b
    Num = U(lp, sp)
    P = l + s + 2 * b
    delta = lp - P / 2.0
    A = D @ np.diag(np.exp(-sp * E)) @ D.conj().T
    A2 = np.abs(A) ** 2

    def f(t):
        return float(np.exp(-(2 * delta - t) * E) @ A2 @ np.exp(-t * E))

    # excited (left-Q) part of numerator, and vacuum parts
    Z = float(np.sum(np.exp(-P * E)))
    exc = E > 1e-12
    nu = float(np.sum(np.exp(-P * E[exc])))
    excn = float(np.exp(-lp * E[exc]) @ D2[exc] @ np.exp(-sp * E))
    return dict(F=F, Num=Num, Cbal=f(delta), Cclu=f(r), Z=Z, nu=nu, excn=excn, delta=delta,
                fdelta=f(delta), fr=f(r))


def evaluate(blocks, b, s, P, r, m=None):
    l = P - s - 2 * b
    tot = dict(F=0.0, Num=0.0, Cbal=0.0, Cclu=0.0, Z=0.0, nu=0.0, excn=0.0)
    V_s = V_sp = 0.0
    gaps = []
    for mult, E, X in blocks:
        t = block_terms(E, X, b, s, l, r)
        for k in tot:
            tot[k] += mult * t[k]
        E = np.asarray(E, float)
        gaps.extend(list(E[E > 1e-12]))
        if np.any(np.abs(E) < 1e-12):  # vacuum block
            i0 = int(np.argmin(np.abs(E)))
            eb = np.exp(-b * E)
            D = (eb[:, None] - eb[None, :]) * np.asarray(X, complex)
            V_s = float(np.sum(np.exp(-s * E) * np.abs(D[i0]) ** 2))
            V_sp = float(np.sum(np.exp(-(s + b) * E) * np.abs(D[i0]) ** 2))
    if m is None:
        m = min(gaps)
    nu = tot['nu']
    F = tot['F']
    out = dict(tot)
    out.update(P=P, l=l, delta=(l-b)-P/2.0, nu=nu, m=m, V_s=V_s, V_sp=V_sp,
               ratio=tot['Num'] / F if F > 0 else np.nan,
               Freg=F / tot['Z'], Creg=tot['Cclu'] / tot['Z'],
               ebm=np.exp(-b * m),
               bound_bal=np.exp(-b * m) + np.sqrt(tot['Cbal'] * max(nu, 0)) / F,
               bound=np.exp(-b * m) + np.sqrt(tot['Cclu'] * max(nu, 0)) / F)
    out['excited_num'] = tot['excn']
    return out


def check_chain(o, tol=1e-9):
    """Return list of violated finite-P steps (should be empty)."""
    bad = []
    if o['V_sp'] > np.exp(-o['P'] * 0) * o['ebm'] * o['V_s'] * (1 + tol) + 1e-300:
        bad.append('V_sp<=e^-bm V_s')
    if o['V_s'] > o['F'] * (1 + tol) + 1e-300:
        bad.append('V_s<=F')
    if o['excited_num'] > np.sqrt(o['Cbal'] * o['nu']) * (1 + tol) + 1e-300:
        bad.append('Holder')
    if o['Cbal'] > o['Cclu'] * (1 + tol) + 1e-300:
        bad.append('convexity')
    if o['ratio'] > o['bound'] * (1 + tol):
        bad.append('final')
    return bad
