"""(4) thermal contamination scaling + (3b) Chebyshev SQ at larger degree.
therm: share of the thermal family (p -> p+q, Delta = |w_p - w_{p+q}|) in F and in B (mu) at t = b (x = H-b)
and at the midpoint.  Fit log(share) = -s*P + a*log(P) + c over P in the window; expected s = m (dilute gas,
one thermal particle costs e^{-m P} = e^{-2 m H}), a = -d/2 at L = infinity (Gaussian momentum integral).
"""
import sys
import numpy as np
from ff_core_20261220 import Model

b = 1


def therm():
    for d, L, n in [(1, 4096, 1024), (1, 4096, 1), (3, 48, 12), (3, 48, 1)]:
        m0 = 0.5
        Ps = [16, 24, 32, 48, 64, 96, 128, 192, 256]
        print('d=%d L=%d n=%d m0=%.2f' % (d, L, n, m0))
        rows = []
        for P in Ps:
            M = Model(d, L, m0, n, P, b)
            H = M.H
            thF = M.logF(H - b, kind=1) - M.logF(H - b)
            thB = M.logB(H - b, kind=1) - M.logB(H - b)
            thBmid = np.exp(M.logB(0, kind=1) - M.logB(0))
            thFmid = np.exp(M.logF(0, kind=1) - M.logF(0))
            rows.append((P, thF, thB))
            print('  P=%4d  thF(t=b)=%.4e  thB(t=b)=%.4e  thF(mid)=%.4e  thB(mid)=%.15f  log(thF)+mP=%.4f'
                  % (P, np.exp(thF), np.exp(thB), thFmid, thBmid, thF + M.m * P))
        R = np.array(rows)
        for col, name in [(1, 'F'), (2, 'B')]:
            A = np.vstack([-R[:, 0], np.log(R[:, 0]), np.ones(len(R))]).T
            sol = np.linalg.lstsq(A, R[:, col], rcond=None)[0]
            print('  fit %s: s=%.5f (m=%.5f)  a=%.3f' % (name, sol[0], M.m, sol[1]))


def highr():
    print('Chebyshev rule at larger degree (d=1, L=2048, delta=m, interval [cosh 2m, cosh 2w_max])')
    for m0, n in [(0.1, 1), (0.1, 512), (0.5, 512)]:
        for P in [256, 1024]:
            M = Model(1, 2048, m0, n, P, b)
            out = ['%.3e' % M.sq_cheb(r, M.m) for r in [4, 8, 16, 32, 64, 128] if 2 * r <= M.H - b]
            zlo, zhi, zd = np.cosh(2 * M.m), np.cosh(2 * M.wmax), np.cosh(M.m)
            g = np.arccosh((zlo + zhi - 2 * zd) / (zhi - zlo))
            print('  m0=%.1f n=%4d P=%4d om(0)=%.3e  SQcheb r=4..128: %s   [Green g=%.4f]' %
                  (m0, n, P, M.omega(0, M.m), ' '.join(out), g))


if __name__ == '__main__':
    {'therm': therm, 'highr': highr}[sys.argv[1]]()
