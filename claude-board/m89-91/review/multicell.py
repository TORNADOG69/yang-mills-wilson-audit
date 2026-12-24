# Faithfulness check of M89 (d1): fully frustrated center-valued coarse V (every coarse plaquette = -1),
# b = 2 pivot map V(X,mu) = U(2X,mu) U(2X+mu,mu). Minimize the fine Wilson energy sum_p (1 - 1/2 tr U_p)
# over the fiber and compare with (#coarse plaquettes) * 4(1 - cos(pi/4)) = one-cell bound.
# U(1) (analytic gradient) in d = 2, 3, 4; SU(2) (quaternions, numerical gradient) in d = 2, 3.
import numpy as np, itertools, sys, time
from scipy.optimize import minimize
rng = np.random.default_rng(1)

def setup(d, M):
    L = 2*M
    sites = list(itertools.product(range(L), repeat=d))
    idx = {s: i for i, s in enumerate(sites)}
    def lk(s, mu): return idx[tuple(c % L for c in s)]*d + mu
    nl = len(sites)*d
    plaq = []  # (l1,l2,l3,l4, base site, mu, nu): theta = a1 + a2 - a3 - a4
    for s in sites:
        for mu in range(d):
            for nu in range(mu+1, d):
                sm = list(s); sm[mu] += 1
                sn = list(s); sn[nu] += 1
                plaq.append((lk(s, mu), lk(sm, nu), lk(sn, mu), lk(s, nu), s, mu, nu))
    pivot = {}  # pivot link -> (first link, V angle)
    for X in itertools.product(range(M), repeat=d):
        for mu in range(d):
            s = [2*c for c in X]; f = lk(s, mu)
            s2 = list(s); s2[mu] += 1; p = lk(s2, mu)
            vang = np.pi*(sum(X[:mu]) % 2)   # fully frustrated Z2 field
            pivot[p] = (f, vang)
    free = [l for l in range(nl) if l not in pivot]
    ncp = M**d * d*(d-1)//2
    # which fine plaquettes lie inside coarse cells
    incell = np.array([all(s[r] % 2 == 0 for r in range(d) if r not in (mu, nu)) and s[mu] % 2 == 0 and s[nu] % 2 == 0
                       or (all(s[r] % 2 == 0 for r in range(d) if r not in (mu, nu))) for (_, _, _, _, s, mu, nu) in plaq])
    return nl, np.array([p[:4] for p in plaq]), pivot, free, ncp, incell

def u1(d, M, restarts=6):
    nl, P, pivot, free, ncp, incell = setup(d, M)
    free = np.array(free); piv = np.array(list(pivot.keys())); fst = np.array([pivot[p][0] for p in piv]); vang = np.array([pivot[p][1] for p in piv])
    def full(x):
        a = np.zeros(nl); a[free] = x; a[piv] = vang - a[fst]; return a
    def eg(x):
        a = full(x); th = a[P[:, 0]] + a[P[:, 1]] - a[P[:, 2]] - a[P[:, 3]]
        E = np.sum(1 - np.cos(th)); s = np.sin(th); g = np.zeros(nl)
        np.add.at(g, P[:, 0], s); np.add.at(g, P[:, 1], s); np.add.at(g, P[:, 2], -s); np.add.at(g, P[:, 3], -s)
        np.add.at(g, fst, -g[piv])
        return E, g[free]
    best = None
    for r in range(restarts):
        o = minimize(eg, rng.uniform(-np.pi, np.pi, len(free)), jac=True, method='L-BFGS-B', options={'maxiter': 20000, 'gtol': 1e-10})
        if best is None or o.fun < best[0]: best = (o.fun, o.x)
    a = full(best[1]); th = np.mod(a[P[:, 0]] + a[P[:, 1]] - a[P[:, 2]] - a[P[:, 3]] + np.pi, 2*np.pi) - np.pi
    Ein = np.sum((1 - np.cos(th))[incell]); Eout = np.sum((1 - np.cos(th))[~incell])
    print(f"U(1) d={d} M={M}: min E = {best[0]:.5f}; per coarse plaquette {best[0]/ncp:.5f} (one-cell bound 1.17157); "
          f"in-cell part {Ein:.4f}, out-of-cell part {Eout:.4f}")
    return best

# SU(2) quaternion helpers
def qmul(a, b):
    a0, a1, a2, a3 = a[..., 0], a[..., 1], a[..., 2], a[..., 3]
    b0, b1, b2, b3 = b[..., 0], b[..., 1], b[..., 2], b[..., 3]
    return np.stack([a0*b0-a1*b1-a2*b2-a3*b3, a0*b1+a1*b0+a2*b3-a3*b2, a0*b2-a1*b3+a2*b0+a3*b1, a0*b3+a1*b2-a2*b1+a3*b0], -1)
def qconj(a): return a*np.array([1, -1, -1, -1])
def expmap(v):
    a = np.linalg.norm(v, axis=-1, keepdims=True); n = np.where(a > 1e-14, v/np.maximum(a, 1e-300), 0)
    return np.concatenate([np.cos(a), np.sin(a)*n], -1)

def su2(d, M, restarts=3, maxiter=3000):
    nl, P, pivot, free, ncp, incell = setup(d, M)
    free = np.array(free); piv = np.array(list(pivot.keys())); fst = np.array([pivot[p][0] for p in piv])
    vq = np.array([[np.cos(pivot[p][1]), 0, 0, 0] for p in piv])  # center element +-1
    def full(x):
        U = np.zeros((nl, 4)); U[free] = expmap(x.reshape(-1, 3)); U[piv] = qmul(qconj(U[fst]), vq); return U
    def plaqs(U):
        return qmul(qmul(U[P[:, 0]], U[P[:, 1]]), qmul(qconj(U[P[:, 2]]), qconj(U[P[:, 3]])))
    def E(x): return np.sum(1 - plaqs(full(x))[:, 0])
    best = None
    for r in range(restarts):
        t = time.time()
        o = minimize(E, rng.normal(size=3*len(free))*1.0, method='L-BFGS-B', options={'maxiter': maxiter, 'gtol': 1e-9})
        if best is None or o.fun < best[0]: best = (o.fun, o.x)
        print(f"  SU(2) d={d} M={M} restart {r}: E = {o.fun:.5f} ({time.time()-t:.1f}s, nit {o.nit})", flush=True)
    W = plaqs(full(best[1])); Ein = np.sum(1 - W[incell, 0]); Eout = np.sum(1 - W[~incell, 0])
    print(f"SU(2) d={d} M={M}: min E = {best[0]:.5f}; per coarse plaquette {best[0]/ncp:.5f} (one-cell bound 1.17157); "
          f"in-cell part {Ein:.4f}, out-of-cell part {Eout:.4f}")
    return best

if __name__ == "__main__":
    which = sys.argv[1]
    if which == "u1":
        for d in (2, 3, 4):
            u1(d, 2)
    else:
        d = int(sys.argv[2]); su2(d, 2, restarts=int(sys.argv[3]) if len(sys.argv) > 3 else 2)
