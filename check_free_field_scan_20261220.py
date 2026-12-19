"""Large-volume scans: omega_delta at midpoint (x=0) and latest watchpoint (x=b, u=H-b), shear ratio, Theorem SQ.
Usage: python3 scan.py <section>   sections: L1 P1 L23 P3 therm
Conventions: x = H - t; watchpoint u = t in [b, H-b]; r(x) = F(t+b)/F(t) at t = H - x.
latest watchpoint u = H-b  <=>  x = b ; earliest u = b <=> x = H-b.  b = 1, delta = m (= single-particle mass).
AN = analytic bound (cosh b delta - 1)/(cosh 2bm - 1) (Prop FF1).  SQc = Chebyshev rule, SQk = kernel-poly rule.
"""
import sys
import numpy as np
from ff_core_20261220 import Model

b = 1


def row(d, L, m0, n, P, rcap=8):
    M = Model(d, L, m0, n, P, b)
    H = M.H
    delta = M.m
    xs = np.arange(b, H - b + 1)
    rs = np.array([M.ratio(x) for x in xs]) if len(xs) else np.array([np.nan])
    r = min(rcap, (H - b) // 2)
    sqc = M.sq_cheb(r, delta) if r >= 1 else np.nan
    sqk = M.sq_christoffel(r, delta)[0] if r >= 1 else np.nan
    an = (np.cosh(b * delta) - 1) / (np.cosh(2 * b * M.m) - 1)
    thF_mid = np.exp(M.logF(0, kind=1) - M.logF(0))
    thF_late = np.exp(M.logF(H - b, kind=1) - M.logF(H - b))  # at t = b
    return dict(d=d, L=L, m0=m0, n=n, P=P, w0=M.omega(0, delta), wb=M.omega(b, delta), r_late=M.ratio(b),
                r_early=M.ratio(H - b), r_sup=np.nanmax(rs), sqc=sqc, sqk=sqk, rdeg=r, an=an,
                thF_mid=thF_mid, thF_tb=thF_late, sech2m=1 / np.cosh(2 * b * M.m))


HDR = ('%2s %5s %4s %5s %5s | %-9s %-9s | %-7s %-7s %-7s | %-9s %-9s r | %-6s | %-9s %-9s' %
       ('d', 'L', 'm0', 'n', 'P', 'om(0)', 'om(b)', 'r_late', 'r_sup', 'sech2m', 'SQcheb', 'SQkern', 'AN',
        'thF(mid)', 'thF(t=b)'))


def fmt(R):
    return ('%2d %5d %4.2f %5d %5d | %.3e %.3e | %.5f %.5f %.5f | %.3e %.3e %2d | %.4f | %.3e %.3e' %
            (R['d'], R['L'], R['m0'], R['n'], R['P'], R['w0'], R['wb'], R['r_late'], R['r_sup'], R['sech2m'],
             R['sqc'], R['sqk'], R['rdeg'], R['an'], R['thF_mid'], R['thF_tb']))


def run(rows):
    print(HDR, flush=True)
    for args in rows:
        R = row(*args)
        assert R['w0'] <= R['an'] + 1e-12 and R['wb'] <= R['w0'] + 1e-12
        assert R['sqc'] >= R['w0'] * (1 - 1e-9) and R['sqk'] >= R['w0'] * (1 - 1e-9)
        print(fmt(R), flush=True)


if __name__ == '__main__':
    sec = sys.argv[1]
    rows = []
    if sec == 'L1':  # L -> infinity first, d = 1
        for m0 in [0.5, 0.1]:
            for qmode in ['n=1', 'q~pi/2']:
                for P in [16, 64, 256, 1024]:
                    for L in [16, 32, 64, 128, 256, 512, 1024, 2048]:
                        n = 1 if qmode == 'n=1' else L // 4
                        rows.append((1, L, m0, n, P))
    elif sec == 'P1':  # P scan at fixed L, d = 1
        for m0 in [0.5, 0.1]:
            for L, n in [(16, 1), (16, 4), (256, 1), (256, 64)]:
                for P in [8, 16, 32, 64, 128, 256, 512, 1024, 2048, 4096]:
                    rows.append((1, L, m0, n, P))
    elif sec == 'L23':
        for d, Ls in [(2, [8, 16, 32, 64, 128]), (3, [8, 16, 24, 32, 40])]:
            for m0 in [0.5, 0.1]:
                for P in [16, 64, 256]:
                    for L in Ls:
                        for n in [1, L // 4]:
                            rows.append((d, L, m0, n, P))
    elif sec == 'P3':
        for m0 in [0.5, 0.1]:
            for P in [8, 16, 32, 64, 128, 256, 512, 1024]:
                rows.append((3, 24, m0, 6, P))
                rows.append((3, 24, m0, 1, P))
    run(rows)
