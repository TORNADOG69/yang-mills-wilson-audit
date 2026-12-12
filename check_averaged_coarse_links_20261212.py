#!/usr/bin/env python3
"""Checker for Averaged-Coarse-Links-Gaussian-2026-12-12.md.

Gaussian (linearized) coarse curvature of straight versus block-averaged coarse links
on the 4D lattice, plus an optional SU(2) Wilson Monte Carlo cross-check.

  python3 check_averaged_coarse_links_20261212.py          # ~1-2 min, NumPy only
  python3 check_averaged_coarse_links_20261212.py --mc     # adds SU(2) runs, a few minutes

Conventions: F = d a on plaquettes, Pi = orthogonal projection onto im d (2-forms).
For SU(2) Wilson at large beta each Lie-algebra component of the curvature has covariance
(4/beta) Pi, and <1 - (1/2) Tr W> ~ (3/8)(4/beta) <phi, Pi phi> = 1.5 <phi, Pi phi>/beta
for a loop whose linearized curl is <phi, F>.
"""
import sys
from itertools import product
import numpy as np


# ---------------------------------------------------------------- Gaussian side
def direct_pi(N, d=4):
    sites = list(product(range(N), repeat=d))
    idx = {x: i for i, x in enumerate(sites)}
    planes = [(m, n) for m in range(d) for n in range(m+1, d)]
    V = len(sites)
    D = np.zeros((len(planes)*V, d*V))
    def sh(x, m):
        y = list(x); y[m] = (y[m]+1) % N; return tuple(y)
    for pi, (m, n) in enumerate(planes):
        for x in sites:
            r = pi*V+idx[x]
            D[r, m*V+idx[x]] += 1; D[r, n*V+idx[sh(x, m)]] += 1
            D[r, m*V+idx[sh(x, n)]] -= 1; D[r, n*V+idx[x]] -= 1
    U, s, _ = np.linalg.svd(D, full_matrices=False)
    U = U[:, s > 1e-9]
    return U@U.T, idx, V


def tent(H):
    return np.array([min(x+1, 2*H-1-x) for x in range(2*H-1)], float)


def phi_straight(H):
    return np.ones((H, H)), np.ones((1, 1))


def phi_avg(H):
    t = tent(H)
    return np.outer(t, t)/H**2, np.ones((H, H))/H**2


def phi_strip_avg(H, L):
    """L parallel level-H averaged plaquettes in a row: the loop between two neighbouring
    terms of the next averaging step (spread of the average)."""
    par0, perp = phi_avg(H)
    par = np.zeros(((L-1)*H+2*H-1, 2*H-1))
    for j in range(L):
        par[j*H:j*H+2*H-1, :] += par0
    return par, perp


def var_pi(par, perp, N):
    """<phi, Pi phi> for phi = par (plane 01) x perp (coords 2,3) on the torus N^4 (Fourier)."""
    k = 2*np.pi*np.arange(N)/N
    D2 = np.abs(np.exp(1j*k)-1)**2
    def pad(a):
        P = np.zeros((N, N)); P[:a.shape[0], :a.shape[1]] = a; return P
    fpar = np.abs(np.fft.fft2(pad(par)))**2
    fperp = np.abs(np.fft.fft2(pad(perp)))**2
    a = D2[:, None]+D2[None, :]
    s = (D2[:, None]+D2[None, :]).ravel()
    fp = fperp.ravel()
    vals = np.unique(np.round(a.ravel(), 12))
    tab = np.array([0.0 if v == 0 else np.mean(fp*v/(v+s)) for v in vals])
    inner = np.interp(a.ravel(), vals, tab).reshape(a.shape)
    return float(np.mean(fpar*inner))


def l2(par, perp):
    return float((par**2).sum()*(perp**2).sum())


def check_fourier_against_matrix():
    N = 4
    P, idx, V = direct_pi(N)
    for H, f in ((1, phi_straight), (2, phi_straight), (2, phi_avg)):
        par, perp = f(H)
        phi = np.zeros(6*V)
        for (i, j), v in np.ndenumerate(par):
            for (k, l), u in np.ndenumerate(perp):
                phi[idx[(i % N, j % N, k % N, l % N)]] += v*u
        ex, fo = phi@P@phi, var_pi(par, perp, N)
        assert abs(ex-fo) < 1e-10, (H, f.__name__, ex, fo)
    print("[ok] Fourier formula for <phi,Pi phi> matches the explicit projection matrix on 4^4")


def check_averaged_weights():
    """Averaged coarse curl weights: built by brute force from the definition, compared with
    tent x tent / H^2 (plane) times 1/H^2 (transverse); and two-level composition = one level."""
    for H in (1, 2, 3, 5):
        W = np.zeros((3*H,)*4)
        for r in product(range(H), repeat=4):
            W[r[0]:r[0]+H, r[1]:r[1]+H, r[2], r[3]] += 1.0/H**4
        par, perp = phi_avg(H)
        ref = np.zeros_like(W)
        ref[:2*H-1, :2*H-1, :H, :H] = np.einsum('ij,kl->ijkl', par, perp)
        assert np.allclose(W, ref)
        n2 = (2+1/H**2)**2/9
        assert abs(l2(par, perp)-n2) < 1e-12
    L = 2
    W2 = np.zeros((4*L*L,)*4)
    par1, perp1 = phi_avg(L)
    w1 = np.einsum('ij,kl->ijkl', par1, perp1)
    for r2 in product(range(L), repeat=4):
        o = [L*c for c in r2]
        for i, j in product(range(L), repeat=2):
            s = (o[0]+i*L, o[1]+j*L, o[2], o[3])
            W2[s[0]:s[0]+2*L-1, s[1]:s[1]+2*L-1, s[2]:s[2]+L, s[3]:s[3]+L] += w1/L**4
    par, perp = phi_avg(L*L)
    ref = np.zeros_like(W2)
    ref[:2*L*L-1, :2*L*L-1, :L*L, :L*L] = np.einsum('ij,kl->ijkl', par, perp)
    assert np.allclose(W2, ref)
    print("[ok] averaged curl weights = tent(x)tent(y)/H^4 on 2H-1 x 2H-1 x H x H; "
          "||phi_H||^2 = (2+H^-2)^2/9; two-level L=2 averaging = one-level H=4")


def check_straight_lower_bound():
    """||d a||^2 = 24H+8 for a = boundary current of the H x H square (H >= 2); hence
    <1_S, Pi 1_S> >= (4H)^2/(24H+8) = 2H^2/(3H+1)."""
    for H in (2, 3, 4, 6):
        N = H+3
        # boundary current a on links of plane 01 at x2=x3=0; d a counted on all 6 planes
        a = np.zeros((4,)+(N,)*4)
        for x in range(H):
            a[0][x, 0, 0, 0] += 1; a[0][x, H, 0, 0] -= 1
            a[1][H, x, 0, 0] += 1; a[1][0, x, 0, 0] -= 1
        tot = 0.0
        for m, n in [(m, n) for m in range(4) for n in range(m+1, 4)]:
            F = a[m]+np.roll(a[n], -1, axis=m)-np.roll(a[m], -1, axis=n)-a[n]
            tot += (F**2).sum()
        assert tot == 24*H+8, (H, tot)
    print("[ok] ||d(boundary current)||^2 = 24H+8, so <1_S,Pi 1_S> >= 2H^2/(3H+1)")


def table():
    print("\n  H    straight <1_S,Pi1_S>  (/H)   lower bd   averaged <phi,Pi phi>  l2 bound")
    rows = []
    for H in (1, 2, 4, 8, 16, 32, 64):
        N = max(8*H, 64)
        vs = var_pi(*phi_straight(H), N)
        va = var_pi(*phi_avg(H), N)
        lb = 2*H*H/(3*H+1) if H > 1 else 16/36
        nb = (2+1/H**2)**2/9
        assert vs >= lb-1e-9 and va <= nb+1e-12
        rows.append((H, vs, va))
        print(f"{H:4d}   {vs:12.5f}        {vs/H:.4f}   {lb:8.3f}   {va:14.5f}          {nb:.4f}")
    assert rows[-1][1]/64 > 0.98 and abs(rows[-1][2]-rows[-2][2]) < 1e-3
    print("[ok] straight grows ~H (ratio -> 1); averaged converges (~0.1497) under the l2 bound 4/9")


def spread_table():
    print("\n  next-step spread: loop between neighbouring terms, L level-H averaged plaquettes")
    for L in (2, 4):
        out = []
        for H in (1, 2, 4, 8, 16):
            N = max(64, 4*(L+2)*H)
            out.append(var_pi(*phi_strip_avg(H, L), N))
        print(f"  L={L}: " + "  ".join(f"H={h}:{v:.4f}" for h, v in zip((1, 2, 4, 8, 16), out)))
        assert max(out[1:]) <= out[0] and abs(out[-1]-out[-2]) < 0.02
    print("[ok] per-step spread variance is bounded uniformly in the level (about 0.16 L)")


# ---------------------------------------------------------------- SU(2) Monte Carlo
def mc(N, beta, H, seed, nth=150, nmeas=40):
    rng = np.random.default_rng(seed)
    def qmul(a, b):
        a0, a1, a2, a3 = a; b0, b1, b2, b3 = b
        return np.stack([a0*b0-a1*b1-a2*b2-a3*b3, a0*b1+a1*b0+a2*b3-a3*b2,
                         a0*b2-a1*b3+a2*b0+a3*b1, a0*b3+a1*b2-a2*b1+a3*b0])
    def qd(a): return np.stack([a[0], -a[1], -a[2], -a[3]])
    def sh(a, mu, n=1): return np.roll(a, -n, axis=1+mu)
    def staple(U, mu):
        S = 0
        for nu in range(4):
            if nu == mu: continue
            S = S + qmul(qmul(sh(U[nu], mu), qd(sh(U[mu], nu))), qd(U[nu])) \
                  + qmul(qmul(qd(sh(sh(U[nu], mu), nu, -1)), qd(sh(U[mu], nu, -1))), sh(U[nu], nu, -1))
        return S
    def kp(alpha):
        x0 = np.empty(alpha.size); todo = np.arange(alpha.size)
        while todo.size:
            r1, r2, r3, r4 = 1-rng.random((4, todo.size))
            l2_ = -(np.log(r1)+np.cos(2*np.pi*r2)**2*np.log(r3))/(2*alpha[todo])
            ok = r4**2 <= 1-l2_
            x0[todo[ok]] = 1-2*l2_[ok]; todo = todo[~ok]
        return x0
    U = np.zeros((4, 4)+(N,)*4); U[:, 0] = 1
    par = np.indices((N,)*4).sum(0) % 2
    masks = [par == 0, par == 1]
    def sweep():
        for m in masks:
            for mu in range(4):
                V = staple(U, mu); k = np.sqrt((V**2).sum(0)); W = V/k
                x0 = kp(beta*k[m]); v = rng.normal(size=(3, x0.size))
                v *= np.sqrt(np.clip(1-x0**2, 0, None))/np.sqrt((v**2).sum(0))
                U[mu][:, m] = qmul(np.concatenate([x0[None], v]), qd(W[:, m]))
        for _ in range(2):
            for m in masks:
                for mu in range(4):
                    V = staple(U, mu); W = V/np.sqrt((V**2).sum(0)); Wd = qd(W[:, m])
                    U[mu][:, m] = qmul(qmul(Wd, qd(U[mu][:, m])), Wd)
    def straight(mu, n):
        P = np.zeros_like(U[0]); P[0] = 1
        for i in range(n): P = qmul(P, sh(U[mu], mu, i))
        return P
    def plaq(L, h, mu, nu):
        return 1-qmul(qmul(L[mu], sh(L[nu], mu, h)), qmul(qd(sh(L[mu], nu, h)), qd(L[nu])))[0]
    def coarse():
        Ls = [straight(mu, H) for mu in range(4)]
        lines = [[straight(mu, n) for n in range(H)] for mu in range(4)]
        conns = {}
        for r in np.ndindex(H, H, H, H):          # comb connector x -> x+r
            P = np.zeros_like(U[0]); P[0] = 1; off = [0]*4
            for mu in range(4):
                seg = lines[mu][r[mu]]
                for nu in range(4): seg = np.roll(seg, -off[nu], axis=1+nu)
                P = qmul(P, seg); off[mu] = r[mu]
            conns[r] = P
        La, nmin = [], 1.0
        for mu in range(4):
            acc = 0
            for r, P in conns.items():
                S = Ls[mu]
                for nu in range(4): S = np.roll(S, -r[nu], axis=1+nu)
                acc = acc+qmul(qmul(P, S), qd(sh(P, mu, H)))
            nrm = np.sqrt((acc**2).sum(0)); nmin = min(nmin, (nrm/H**4).min())
            La.append(acc/nrm)
        return Ls, La, nmin
    for _ in range(nth): sweep()
    e1, es, ea, nm = [], [], [], []
    pl = [(m, n) for m in range(4) for n in range(m+1, 4)]
    for _ in range(nmeas):
        for _ in range(3): sweep()
        U /= np.sqrt((U**2).sum(1, keepdims=True))
        Ls, La, nmin = coarse()
        e1.append(np.mean([plaq(U, 1, *p).mean() for p in pl]))
        es.append(np.mean([plaq(Ls, H, *p).mean() for p in pl]))
        ea.append(np.mean([plaq(La, H, *p).mean() for p in pl]))
        nm.append(nmin)
    f = lambda a: (beta*np.mean(a), beta*np.std(a)/np.sqrt(len(a)))
    return f(e1), f(es), f(ea), min(nm)


def run_mc():
    print("\nSU(2) Wilson heatbath: beta * <1 - Tr W/2> versus Gaussian 1.5 <phi,Pi phi> (same torus)")
    for N, beta, H in ((8, 80, 2), (8, 1280, 2)):
        pf = 1.5*var_pi(np.ones((1, 1)), np.ones((1, 1)), N)
        ps = 1.5*var_pi(*phi_straight(H), N)
        pa = 1.5*var_pi(*phi_avg(H), N)
        (f, df), (s, ds), (a, da), nmin = mc(N, beta, H, seed=11+beta)
        print(f"N={N} beta={beta} H={H}: fine {f:.4f}+-{df:.4f} (pred {pf:.4f})  "
              f"straight {s:.4f}+-{ds:.4f} (pred {ps:.4f})  averaged {a:.4f}+-{da:.4f} (pred {pa:.4f})  "
              f"min |average| {nmin:.4f}")
        assert abs(f/pf-1) < 0.02 and abs(s/ps-1) < 0.04 and abs(a/pa-1) < 0.06
    print("[ok] SU(2) values agree with the Gaussian predictions within a few percent")


if __name__ == "__main__":
    check_fourier_against_matrix()
    check_averaged_weights()
    check_straight_lower_bound()
    table()
    spread_table()
    if "--mc" in sys.argv:
        run_mc()
    print("\nall checks passed")
