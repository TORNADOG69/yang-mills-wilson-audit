"""Checker: tree-level output form Q_n, uniform-in-n behaviour (checked, not proved).

Iterates the exact one-step alias recursion of PR #172 (QV) on a shifted momentum
grid (N = 16 coarse, 2N fine, shift 1/2), passing between scales through the
position-space kernel (|t|_inf <= 8).  Reports, for n = 1..6:
  * max over the grid of the top generalized eigenvalue of Q_n / W (transverse),
  * relative change of Q_n between steps,
  * max |kernel| of Q_n at each l_inf distance 0..8.
Line 1 validates the grid against the exact recursion at grid points.
Small-k values are NOT reported: absolute interpolation error divided by
W ~ k^2 grows ~8x per step there (the proved bound Q_n >= W covers that region).
Runtime ~2 min.  numpy only.
"""
import sys, os, time
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check_fiber_tree_level_form_20261216 as T

N, SH, TMAX, NMAX = 16, 0.5, 8, 6

def grid(M, sh):
    g = 2*np.pi*(np.arange(M)+sh)/M
    return np.stack(np.meshgrid(g, g, g, g, indexing='ij'), -1)

def _phase(M, sh, sign):
    ts = (np.arange(M)+M//2) % M - M//2
    return np.exp(sign*1j*2*np.pi*sh*ts/M), ts

def kernel_from(Qg, M, sh):
    X = np.fft.ifftn(Qg, axes=(0, 1, 2, 3))
    ph, ts = _phase(M, sh, +1)
    X = X*ph[:, None, None, None, None, None]*ph[None, :, None, None, None, None] \
         *ph[None, None, :, None, None, None]*ph[None, None, None, :, None, None]
    return X, ts

def eval_on(Kt, ts, M2, sh2):
    Z = np.zeros((M2,)*4+Kt.shape[4:], complex)
    idx = ts % M2
    Z[np.ix_(idx, idx, idx, idx)] = Kt
    ph, _ = _phase(M2, sh2, -1)
    Z = Z*ph[:, None, None, None, None, None]*ph[None, :, None, None, None, None] \
         *ph[None, None, :, None, None, None]*ph[None, None, None, :, None, None]
    return np.fft.fftn(Z, axes=(0, 1, 2, 3))

def step(Qfine):
    k = grid(N, SH).reshape(-1, 4)
    j = np.arange(N)
    J = np.stack(np.meshgrid(j, j, j, j, indexing='ij'), -1).reshape(-1, 4)
    out = np.zeros((len(k), 4, 4), complex)
    for c in np.array_split(np.arange(len(k)), 64):
        kk = k[c]
        q = (kk[:, None, :]+2*np.pi*T.EPSL)/2
        fi = (J[c][:, None, :]+N*T.EPSL) % (2*N)
        Qf = Qfine[fi[..., 0], fi[..., 1], fi[..., 2], fi[..., 3]]
        _, Gf = T.gproj(np.exp(1j*q)-1)
        Qp = np.linalg.inv(Qf+Gf)-Gf
        B = T.betaV(q)
        S = (B@Qp@T.herm(B)).sum(-3)
        P, G = T.gproj(np.exp(1j*kk)-1)
        out[c] = 16*(np.linalg.inv(P@S@P+G)-G)
    return out.reshape((N,)*4+(4, 4))

def main():
    t0 = time.time()
    kc = grid(N, SH)
    Wc = T.WV(kc.reshape(-1, 4))
    Qf = T.WV(grid(2*N, SH))
    corners = [(7, 7, 7, 7), (0, 7, 7, 0), (7, 0, 0, 0)]
    a = np.abs((np.arange(N)+N//2) % N - N//2)
    dist = np.maximum(np.maximum(a[:, None, None, None], a[None, :, None, None]),
                      np.maximum(a[None, None, :, None], a[None, None, None, :]))
    ok = True; prev = None; tops = []; changes = []; worst_val = 0.0; decay_rates = []
    for n in range(1, NMAX+1):
        Qc = step(Qf)
        if n <= 4:
            for p in corners:
                k = kc[p]
                ex = T.ratio_eigs(T.QV(k, n)[None], T.WV(k[None])).max()
                gr = T.ratio_eigs(Qc[p][None], T.WV(k[None])).max()
                worst_val = max(worst_val, abs(gr-ex)/ex)
        r = T.ratio_eigs(Qc.reshape(-1, 4, 4), Wc)
        tops.append(r.max())
        ch = np.abs(Qc-prev).max()/np.abs(Qc).max() if prev is not None else np.nan
        changes.append(ch)
        K, ts = kernel_from(Qc, N, SH)
        mx = np.array([np.abs(K[dist == d]).max() for d in range(TMAX+1)])
        rate = -np.polyfit(np.arange(1, 8), np.log(mx[1:8]), 1)[0]
        decay_rates.append(rate)
        print(f"  n={n}: max Q_n/W = {r.max():.4f}, change {ch:.2e}, kernel decay rate (d=1..7) {rate:.3f}, "
              f"|K| by distance: " + " ".join(f"{x:.1e}" for x in mx), flush=True)
        prev = Qc
        Qf = eval_on(K, ts, 2*N, SH)
    l1 = worst_val < 1e-3
    print(f"line 1 grid vs exact recursion at corners, n<=4: worst rel err {worst_val:.1e}  {'PASS' if l1 else 'FAIL'}")
    q = [changes[i+1]/changes[i] for i in range(2, NMAX-1)]
    l2 = all(x < 0.5 for x in q) and changes[-1] < 1e-2
    print(f"line 2 contraction of steps n>=3: change ratios {', '.join(f'{x:.2f}' for x in q)}  {'PASS' if l2 else 'FAIL'}")
    l3 = tops[-1] < 12.5 and abs(tops[-1]-tops[-2]) < 0.1
    print(f"line 3 top of Q_n/W settles: {', '.join(f'{x:.3f}' for x in tops)}  {'PASS' if l3 else 'FAIL'}")
    l4 = min(decay_rates) > 1.2
    print(f"line 4 kernel decay rate per site >= 1.2 for every n: min {min(decay_rates):.3f}  {'PASS' if l4 else 'FAIL'}")
    ok = l1 and l2 and l3 and l4
    print(("ALL PASS" if ok else "SOME FAIL") + f"  ({time.time()-t0:.0f} s)")
    return 0 if ok else 1

if __name__ == "__main__":
    sys.exit(main())
