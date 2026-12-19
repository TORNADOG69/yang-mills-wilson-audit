#!/usr/bin/env python3
"""Certificate for the comb sums c_1, c_2, c_3 of Fiber-Qn-Uniform-Decay-2026-12-16.md (Section 5j, Lemma CC).

c_d = sup_{k real, |s| <= nu} 64^-d sum_m ||B_m(k + i s e_1)||^2  (nu = 0.05) is bounded by the Frobenius version
p_d(k, s) = 64^-d sum_m ||B_m||_F^2, and
  (1) for fixed real k_2..k_4, z_1 -> p_d is subharmonic and 2 pi periodic, so its sup over the strip |Im z_1| <= nu
      sits on s = +nu or s = -nu (maximum principle on the annulus);
  (2) for fixed s, p_d is a trigonometric polynomial in real k of degree <= 2 per coordinate (degree <= 1 for d = 1),
      because comb displacements lie in [0, 3]^4 and the alias sum keeps frequencies (x - x')/2^d, |.| < 3;
  (3) its Fourier coefficients a_x are therefore exact from S^4 samples (S >= 5), and
      sup p_d <= max over an M^4 grid + (pi/M) sum_mu sum_x |x_mu| |a_x|.
Also: c0 >= 0.4304 for the Dirichlet odd-site Laplacian at Bloch momentum 0 (exact rational Cholesky of D(0) - 0.4304 I),
used by Lemma PH and the Corollary R0 denominator.
Double precision, no interval arithmetic; roundoff is below 1e-12 against margins of 0.8 and more.
Part 2 bounds the k-sup of Corollary R0 jointly by a box search (see the comments there).
numpy only. About 4 minutes. Prints the certified bounds and PASS/FAIL.
"""
import itertools, time
import numpy as np
from fractions import Fraction


# ---------- comb block spin symbol beta(q) (4x4), analytic in q ----------
PL = list(itertools.combinations(range(4), 2)); E4 = np.eye(4, dtype=int)
def comb(Y, r):
    out = []; x = np.array(Y)
    for i in range(4):
        if r[i]: out.append((tuple(x), i)); x = x + E4[i]
    return out
BS = {m: {} for m in range(4)}
for m in range(4):
    Y = np.zeros(4, int)
    for r in itertools.product(range(2), repeat=4):
        x = Y + np.array(r); Y2 = Y + 2*E4[m]
        path = [(l, 1) for l in comb(Y, r)] + [((tuple(x), m), 1), ((tuple(x + E4[m]), m), 1)] + [(l, -1) for l in reversed(comb(Y2, r))]
        for (d, i), sg in path: BS[m][(d, i)] = BS[m].get((d, i), 0) + sg/16
TERMS = [(m, i, np.array(d), c) for m in range(4) for (d, i), c in BS[m].items()]
TD = np.array([t[2] for t in TERMS]); TC = np.array([t[3] for t in TERMS])
TM = np.array([t[0] for t in TERMS]); TI = np.array([t[1] for t in TERMS])
def beta(q):
    ph = np.exp(1j*q@TD.T)*TC; B = np.zeros(q.shape[:-1] + (4, 4), complex)
    for t in range(len(TERMS)): B[..., TM[t], TI[t]] += ph[..., t]
    return B
def Cop(q):   # curl symbol, 6x4
    g = np.exp(1j*q) - 1; C = np.zeros(q.shape[:-1] + (6, 4), complex)
    for r, (m, n) in enumerate(PL): C[..., r, m] = -g[..., n]; C[..., r, n] = g[..., m]
    return C
def Wc(z):    # Wilson symbol continued: conj(C(conj z))^T C(z)
    return np.einsum('...ri,...rj->...ij', np.conj(Cop(np.conj(z))), Cop(z))


t0 = time.time(); nu = 0.05; M = 48
def pF(K, s, d):
    Lg = np.array(list(itertools.product(range(2**d), repeat=4))); out = np.zeros(len(K))
    for a in range(len(K)):
        q = (K[a][None, :] + 1j*s*np.array([1, 0, 0, 0.]) + 2*np.pi*Lg)/2**d
        B = np.broadcast_to(np.eye(4, dtype=complex), (len(q), 4, 4)).copy()
        for i in range(d): B = beta((2**i)*q)@B
        out[a] = (np.abs(B)**2).sum()/64**d
    return out
assert TD.min() >= 0 and TD.max() <= 3   # comb displacements, used in (2)
cert = {}; ok = True
for d, S in ((1, 7), (2, 7), (3, 5)):
    g = 2*np.pi*np.arange(S)/S; K = np.array(list(itertools.product(g, repeat=4)))
    fr = np.fft.fftfreq(S, 1/S).astype(int); X = np.array(np.meshgrid(fr, fr, fr, fr, indexing='ij'))
    best = 0
    for s in (nu, -nu):
        A = np.fft.fftn(pF(K, s, d).reshape((S,)*4))/S**4
        hi = np.abs(A[np.abs(X).max(0) > 2]).max() if S > 5 else 0.0   # sampled degree check where S allows it
        A = np.where(np.abs(X).max(0) <= 2, A, 0)
        D = sum((np.abs(X[mu])*np.abs(A)).sum() for mu in range(4))
        P = np.zeros((M,)*4, complex); P[np.ix_(*[fr % M]*4)] = A; V = np.fft.ifftn(P)*M**4
        bnd = V.real.max() + D*np.pi/M; best = max(best, bnd); ok &= hi < 1e-12 and np.abs(V.imag).max() < 1e-12
        print(f'd = {d}, s = {s:+.2f}: grid max {V.real.max():.5f}, derivative sum {D:.4f}, sup <= {bnd:.5f}, degree-3 modes {hi:.1e}')
    cert[d] = best
# exact certificate c0 >= 0.4304: D(0) is the 15 x 15 odd-site block of the 2-periodic unit-step Laplacian (integer entries)
LS2 = np.array(list(itertools.product(range(2), repeat=4))); full = [[Fraction(0)]*16 for _ in range(16)]
for a_, ra in enumerate(LS2):
    full[a_][a_] += 8
    for mu in range(4):
        for sg in (1, -1):
            rb = ra.copy(); rb[mu] = (rb[mu] + sg) % 2; full[a_][int(np.ravel_multi_index(rb, (2,)*4))] -= 1
cc = Fraction(4304, 10000); Am = [[full[i][j] - (cc if i == j else 0) for j in range(1, 16)] for i in range(1, 16)]; pd = True
for i in range(15):
    if Am[i][i] <= 0: pd = False; break
    for j in range(i + 1, 15):
        f = Am[j][i]/Am[i][i]
        for l in range(i, 15): Am[j][l] -= f*Am[i][l]
print(f'c0 >= 0.4304 (exact Cholesky of D(0) - 0.4304 I succeeds): {pd}'); ok &= pd
tot = (1 + cert[1] + cert[2])/(1 - cert[3]); ok &= cert[3] < 1
print(f'certified: c_1 <= {cert[1]:.4f}, c_2 <= {cert[2]:.4f}, c_3 <= {cert[3]:.4f}; sum_d c_d <= {tot:.4f}')

# ---------- Part 2: the k-sup of Corollary R0, bounded jointly (numerator and denominator) ----------
# R0^(m)(k, s) <= (a/16) |1 - e^(-+s/2)|^2 s^-2 N(k, s) / lambda_min(D(k))^2 (times the Prop C factor), where
# N(k, s) <= N~(k, s) = sum_t sum_j |h_j(P_t^z)|^2, h_j = entries of beta and of beta sin(P_mu/2)/kappa (analytic in z_1).
# (a) N~(., +-nu) are trig polynomials of degree <= 2 per coordinate: exact coefficients from 7^4 samples.
# (b) For |s| <= nu: N~(k, s) <= max(N~(k, nu), N~(k, -nu)) + (nu^2/2) sup|d_s^2 N~|, and
#     |d_s^2 N~| <= 2 sum|h_j'|^2 + 2 sqrt(sum|h_j|^2 sum|h_j''|^2), each sum certified on s = +-nu as in Part 1
#     (sums of |analytic|^2 are subharmonic in z_1, so their strip sup sits on s = +-nu).
# (c) Box search over k in [-pi, pi]^4: on a box of half-width r around c, lambda_min D(k) >= lambda_min D(c) - 4r
#     (D(k) - D(c) = sum_mu E_mu, E_mu one phase entry per row and column, |entry| <= |k_mu - c_mu|) and
#     N~(k, s) <= N~(c, s) + sum_x |a_x| min(2, |x|_1 r). A box passes if R (lambda_min D(c) - 4r)^2 >= that bound + E2.
kap = 0.8; od = np.arange(1, 16)
def lap2(p):
    Mx = np.zeros((len(p), 16, 16), complex); Mx[:] = 8*np.eye(16)
    for a_, ra in enumerate(LS2):
        for mu in range(4):
            for sg in (1, -1):
                rb = ra.copy(); rb[mu] += sg; e_ = (1 if (ra[mu] == 1 and sg == 1) else (-1 if (ra[mu] == 0 and sg == -1) else 0)); rb[mu] %= 2
                Mx[:, a_, int(np.ravel_multi_index(rb, (2,)*4))] -= np.exp(1j*p[:, mu]*e_)
    return Mx
def hfun(Pz, order):
    from math import comb as C
    ph = np.exp(1j*Pz@TD.T)*TC
    def bder(o):
        B = np.zeros((len(Pz), 4, 4), complex); w = ph*(1j*TD[:, 0]/2)**o
        for t in range(len(TERMS)): B[:, TM[t], TI[t]] += w[:, t]
        return B
    Bs = [bder(o) for o in range(order + 1)]; e1 = np.array([1, 0, 0, 0])
    Sd = [np.sin(Pz/2), np.cos(Pz/2)/4*e1, -np.sin(Pz/2)/16*e1]    # z_1 derivatives of sin(P_mu/2)
    hs = sum(C(order, i)*Bs[order - i][:, :, :, None]*Sd[i][:, None, None, :] for i in range(order + 1))/kap
    return np.concatenate([Bs[order].reshape(len(Pz), 16), hs.reshape(len(Pz), 64)], 1)
def Nfun(K, s, order):
    out = np.zeros(len(K))
    for a_, k in enumerate(K):
        Pz = (k[None, :] + 1j*s*np.array([1, 0, 0, 0.]) + 2*np.pi*LS2)/2; out[a_] = (np.abs(hfun(Pz, order))**2).sum()
    return out
S = 7; g = 2*np.pi*np.arange(S)/S; K = np.array(list(itertools.product(g, repeat=4)))
fr = np.fft.fftfreq(S, 1/S).astype(int); X = np.array(np.meshgrid(fr, fr, fr, fr, indexing='ij')); co = []; sups = {}
for order in (0, 1, 2):
    best = 0
    for s in (nu, -nu):
        A = np.fft.fftn(Nfun(K, s, order).reshape((S,)*4))/S**4; ok &= np.abs(A[np.abs(X).max(0) > 2]).max() < 1e-12
        A = np.where(np.abs(X).max(0) <= 2, A, 0); D = sum((np.abs(X[mu])*np.abs(A)).sum() for mu in range(4))
        P = np.zeros((M,)*4, complex); P[np.ix_(*[fr % M]*4)] = A; V = np.fft.ifftn(P)*M**4; best = max(best, V.real.max() + D*np.pi/M)
        if order == 0:
            a = A.reshape(-1); nz = np.abs(a) > 1e-14; xx = X.reshape(4, -1).T[nz].astype(float); co.append((xx, a[nz], np.abs(xx).sum(1)))
    sups[order] = best
E2 = nu**2/2*(2*sups[1] + 2*np.sqrt(sups[0]*sups[2]))
print(f'Corollary R0 numerator: sup N~ <= {sups[0]:.2f} (alone), shift remainder E2 <= {E2:.4f}')
def Nup(C, r):
    out = np.full(len(C), -np.inf)
    for x, a, l1 in co: out = np.maximum(out, (np.exp(1j*C@x.T)@a).real + (np.abs(a)*np.minimum(2, l1*r)).sum())
    return out + E2
Rt = 200.0; n0 = 8; r = np.pi/n0; gg = -np.pi + r*(2*np.arange(n0) + 1); boxes = np.array(list(itertools.product(gg, repeat=4))); nbox = 0
while len(boxes) and r > 1e-4:
    good = np.zeros(len(boxes), bool)
    for i in range(0, len(boxes), 20000):
        C = boxes[i:i + 20000]; lam = np.linalg.eigvalsh(lap2(C)[:, 1:, 1:])[:, 0] - 4*r
        good[i:i + 20000] = (lam > 0) & (Rt*np.maximum(lam, 0)**2 >= Nup(C, r))
    nbox += len(boxes); bad = boxes[~good]; r /= 2; off = np.array(list(itertools.product((-r, r), repeat=4)))
    boxes = (bad[:, None, :] + off[None]).reshape(-1, 4)
ok &= len(boxes) == 0; pref = ((np.exp(nu/2) - 1)/nu)**2
print(f'box search: {nbox} boxes, all pass = {len(boxes) == 0}; N~/lambda_min(D)^2 <= {Rt:.0f}, so R0 <= (a/16) {pref:.5f} {Rt:.0f} = {pref*Rt:.2f} (times the Prop C factor; grid value 19.8)')
print(f'gauge coarse piece <= {tot:.3f} R0 <= {tot*pref*Rt:.1f} (theta = 1, given Prop C)')
print(f'{"PASS" if ok else "FAIL"}  ({time.time() - t0:.0f} s)')
