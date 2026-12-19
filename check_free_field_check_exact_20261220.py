"""Exactness checks (mpmath, dps 60):
(a) propagator closed form vs direct Matsubara sum over k0 = 2 pi j / P;
(b) Wick: B(t) from the position-space double sum 2 sum_{x,y} f(x) f(y) D(x-y,t)^2 (d=1) vs sum_p G_p G_{p+q};
(c) atom decomposition vs readings: F(H-x) from B readings vs sum of atoms;
(d) Theorem SQ readings-only: c^T G c from F readings (G_jk=[F(H-j-k)+F(H-|j-k|)]/2) vs atom side sum phi R^2.
"""
import mpmath as mp
import numpy as np
from ff_core_20261220 import Model
from numpy.polynomial import chebyshev as Ch

mp.mp.dps = 60


def wq(p2, m0):
    return mp.acosh(1 + (m0 ** 2 + p2) / 2)


def Gp(w, t, P):
    H = mp.mpf(P) / 2
    return mp.cosh(w * (H - t)) / (2 * mp.sinh(w) * mp.sinh(w * H))


def main():
    m0, L, n, P = mp.mpf('0.5'), 12, 2, 10
    # (a)
    w = wq(mp.mpf('0.7'), m0)
    for t in [0, 3, 5]:
        direct = sum(mp.cos(2 * mp.pi * j * t / P) / (2 * (1 - mp.cos(2 * mp.pi * j / P)) + m0 ** 2 + mp.mpf('0.7'))
                     for j in range(P)) / P
        print('(a) t=%d closed=%s direct=%s reldiff=%s' % (t, mp.nstr(Gp(w, t, P), 15), mp.nstr(direct, 15),
                                                       mp.nstr(abs(Gp(w, t, P) / direct - 1), 3)))
    # (b) d = 1
    ks = [2 * mp.pi * j / L for j in range(L)]
    ws = [wq(2 * (1 - mp.cos(k)), m0) for k in ks]
    q = 2 * mp.pi * n / L
    f = [mp.cos(q * x) for x in range(L)]
    for t in [0, 2, 5]:
        D = [sum(mp.cos(ks[j] * r) * Gp(ws[j], t, P) for j in range(L)) / L for r in range(L)]
        pos = 2 * sum(f[x] * f[y] * D[(x - y) % L] ** 2 for x in range(L) for y in range(L))
        mom = sum(Gp(ws[j], t, P) * Gp(ws[(j + n) % L], t, P) for j in range(L))
        print('(b) t=%d position=%s momentum=%s reldiff=%s' % (t, mp.nstr(pos, 15), mp.nstr(mom, 15),
                                                         mp.nstr(abs(pos / mom - 1), 3)))
    # (c),(d) d=1, L=24, P=40
    L, n, P, b = 24, 3, 40, 1
    H = P // 2
    ks = [2 * mp.pi * j / L for j in range(L)]
    ws = [wq(2 * (1 - mp.cos(k)), m0) for k in ks]
    Bt = [sum(Gp(ws[j], t, P) * Gp(ws[(j + n) % L], t, P) for j in range(L)) for t in range(P + 1)]
    Ft = {t: Bt[t - b] + Bt[t + b] - 2 * Bt[t] for t in range(b, P - b + 1)}
    M = Model(1, L, float(m0), n, P, b)
    worst = 0
    for x in range(0, H - b + 1):
        worst = max(worst, abs(float(Ft[H - x]) / np.exp(M.logF(x)) - 1))
    print('(c) max_x |F_readings/F_atoms - 1| = %.2e' % worst)
    delta = M.m
    r = 4
    val, c = M.sq_christoffel(r, delta)
    val0, _ = M.sq_christoffel(r, delta, large_only=False)
    print("    full-nu Christoffel (R(z_delta)=1) bound:", val0)
    zlo, zhi = np.cosh(2 * M.m), np.cosh(2 * M.wmax)
    # convert R(y(z)) to T_k(z) basis exactly in mpmath: R(z) = sum c_j T_j(y(z)), y = a z + beta
    a = mp.mpf(2) / (zhi - zlo); beta = -mp.mpf(zlo + zhi) / (zhi - zlo)
    # power-series coefficients in z
    poly_y = [mp.mpf(0)] * (r + 1)
    # T_j(y) power coefficients
    cy = Ch.cheb2poly(c)
    # substitute y = a z + beta
    pz = [mp.mpf(0)] * (r + 1)
    for j, cj in enumerate(cy):
        for i in range(j + 1):
            pz[i] += mp.mpf(cj) * mp.binomial(j, i) * a ** i * beta ** (j - i)
    # power -> Chebyshev T in z (mp): use recursion z^k = sum, via numpy only for structure is unsafe; do mp solve
    Tmat = mp.matrix(r + 1, r + 1)
    for k in range(r + 1):
        tk = Ch.cheb2poly([0] * k + [1])
        for i, v in enumerate(tk):
            Tmat[i, k] = mp.mpf(v)
    cz = mp.lu_solve(Tmat, mp.matrix(pz))
    G = mp.matrix(r + 1, r + 1)
    for j in range(r + 1):
        for k in range(r + 1):
            G[j, k] = (Ft[H - j - k] + Ft[H - abs(j - k)]) / 2
    cGc = sum(cz[j] * G[j, k] * cz[k] for j in range(r + 1) for k in range(r + 1))
    Rz = np.polynomial.chebyshev.chebval((2 * np.cosh(M.D_nu) - zlo - zhi) / (zhi - zlo), c)
    atom = np.sum(np.exp(M.logphi_nu) * Rz ** 2)
    print('(d) r=%d  c^T G c (readings, mp) = %s   atom side = %.12e  reldiff = %.2e' %
          (r, mp.nstr(cGc, 13), atom, abs(float(cGc) / atom - 1)))
    print('    SQ bound (Christoffel, r=4) = %.4e ; true omega_delta(0) = %.4e' % (val, M.omega(0, delta)))


if __name__ == '__main__':
    main()
