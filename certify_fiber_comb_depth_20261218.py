#!/usr/bin/env python3
"""Lemma CC extended (Section 5m, Dec 18). Certified comb sums c_d for d = 1..DMAX (Lemma CC steps 1-3 of certify_fiber_comb_sums_20261216.py), computed through
the exact alias recursion  G_d(z) = sum_{l in {0,1}^4} beta(r_l) G_{d-1}(r_l) beta(r_l)^*,  r_l = (z + 2 pi l)/2,  G_0 = I,
so that sum_m ||B_m(z)||_F^2 = tr G_d(z).  For fixed Im z = s every entry of G_j(. + i s) is a trig polynomial of degree <= 2
per coordinate (comb displacements in [0,3]^4: frequencies (x - x')/2^j with |x_mu - x'_mu| <= 3(2^j - 1) < 3 2^j), so G_j at
shift s is represented exactly by its Fourier coefficients from S^4 samples (S = 7 also checks that degree-3 modes vanish).
Then p_d = tr G_d / 64^d; sup over the strip on s = +-nu (subharmonic, 2 pi periodic); sup <= grid max + (pi/M) sum |x_mu||a_x|.
Double precision, no interval arithmetic (same standard as Lemma CC)."""
import itertools, time, sys
import numpy as np
# ---- comb block-spin coefficient table (same as check_fiber_qn_uniform_decay_20261216.py) ----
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
# ----
DMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 8; S = 7; nu = 0.05; M = 48
MAP = np.zeros((len(TERMS), 16))
for t in range(len(TERMS)): MAP[t, 4*TM[t] + TI[t]] = TC[t]
def betaf(q): return (np.exp(1j*q@TD.T)@MAP).reshape(q.shape[:-1] + (4, 4))
LS2 = np.array(list(itertools.product(range(2), repeat=4)))
fr = np.fft.fftfreq(S, 1/S).astype(int); X = np.array(np.meshgrid(fr, fr, fr, fr, indexing='ij')).reshape(4, -1).T  # (S^4, 4)
g = 2*np.pi*np.arange(S)/S; K = np.array(list(itertools.product(g, repeat=4)))
def coeffs(vals):   # vals (S^4, ...) on the sample grid -> coefficients a_x (S^4, ...) with exp(i k.x)
    sh = vals.shape[1:]; A = np.fft.fftn(vals.reshape((S,)*4 + sh), axes=(0, 1, 2, 3))/S**4
    return A.reshape((S**4,) + sh)
def evalG(co, k):   # co (S^4,4,4) coefficients, k (N,4) real -> (N,4,4)
    return np.einsum('nx,xij->nij', np.exp(1j*k@X.T), co)
t0 = time.time(); e1 = np.array([1, 0, 0, 0.]); ok = True; cert = {}; chk = {}
for s in (nu, -nu):
    co = None   # G_0 = I at any shift
    for d in range(1, DMAX + 1):
        sd = s/2**(DMAX - d)      # we need G_d at shift s / 2^(DMAX-d) ... recompute per target depth below
    # for each target depth D, build G_1..G_D at shifts s/2^(D-1), ..., s
    for D in range(1, DMAX + 1):
        co = None
        for d in range(1, D + 1):
            sd = s/2**(D - d); vals = np.zeros((len(K), 4, 4), complex)
            for l in LS2:
                r = (K + 2*np.pi*l)/2; B = betaf(r + 1j*(sd/2)*e1)
                Gin = np.broadcast_to(np.eye(4), (len(K), 4, 4)) if co is None else evalG(co, r)
                vals += B@Gin@np.conj(np.swapaxes(B, -1, -2))
            co = coeffs(vals)
            hi = np.abs(co[np.abs(X).max(1) > 2]).max(); ok &= hi < 1e-13*max(1, np.abs(co).max())
            co[np.abs(X).max(1) > 2] = 0
        a = np.trace(co, axis1=1, axis2=2)/64**D
        Dsum = sum((np.abs(X[:, mu])*np.abs(a)).sum() for mu in range(4))
        P = np.zeros((M,)*4, complex); idx = tuple((X % M).T); P[idx] = a; V = np.fft.ifftn(P)*M**4
        ok &= np.abs(V.imag).max() < 1e-12*max(1, np.abs(V.real).max())
        bnd = V.real.max() + Dsum*np.pi/M; cert[D] = max(cert.get(D, 0), bnd); chk[D] = max(chk.get(D, 0), V.real.max())
        print(f's = {s:+.2f}, d = {D}: grid max {V.real.max():.6e}, deriv term {Dsum*np.pi/M:.2e}, sup <= {bnd:.6e}, deg-3 {hi:.1e} ({time.time()-t0:.0f}s)', flush=True)
print('certified c_d (Frobenius, double precision):', {d: float(f'{v:.6g}') for d, v in cert.items()})
print('grid maxima (M = 48):', {d: float(f'{v:.6g}') for d, v in chk.items()})
print('PASS' if ok else 'FAIL', f'({time.time()-t0:.0f}s)')
