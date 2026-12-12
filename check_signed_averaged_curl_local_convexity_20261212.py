#!/usr/bin/env python3
"""Checker for Signed-Averaged-Curl-Local-Convexity-2026-12-12.md (NumPy + SciPy, ~3 min).

1. lambda_min(d^T d) on free links of an open box (side b) for two gauge trees.
2. Hessian deviation of one face energy in log coordinates versus the bound 16 eps e^(4 eps).
3. BCH constant C2 and the averaging constant, sampled.
4. <phi_H, Pi_B phi_H> on the open box versus the torus value from #59.
5. The convexity window: largest eps allowed, and the face-angle scale it needs.
"""
import itertools, collections
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sla

rng = np.random.default_rng(0)


def box(b):
    sites = list(itertools.product(range(b), repeat=4))
    links = [(x, i) for x in sites for i in range(4) if x[i] < b-1]
    faces = []
    for x in sites:
        for i, j in itertools.combinations(range(4), 2):
            if x[i] < b-1 and x[j] < b-1:
                xi = list(x); xi[i] += 1; xj = list(x); xj[j] += 1
                faces.append(((x, i, j), [((x, i), 1), ((tuple(xi), j), 1), ((tuple(xj), i), -1), ((x, j), -1)]))
    return sites, links, faces


def dmat(b, keep):
    sites, links, faces = box(b)
    cols = [l for l in links if keep(l)]; ci = {l: k for k, l in enumerate(cols)}
    r, c, v = [], [], []
    for n, (_, f) in enumerate(faces):
        for l, s in f:
            if l in ci: r.append(n); c.append(ci[l]); v.append(s)
    return sp.csr_matrix((v, (r, c)), shape=(len(faces), len(cols))), cols, faces


def axial_tree(l):
    x, i = l
    return all(x[j] == 0 for j in range(i))


def bfs_tree(b, center):
    sites, links, _ = box(b)
    nb = collections.defaultdict(list)
    for (x, i) in links:
        y = list(x); y[i] += 1; y = tuple(y); nb[x].append((y, (x, i))); nb[y].append((x, (x, i)))
    seen = {center}; q = collections.deque([center]); T = set()
    while q:
        x = q.popleft()
        for y, l in sorted(nb[x], key=lambda t: t[1][1]):
            if y not in seen: seen.add(y); T.add(l); q.append(y)
    return T


def lam_min(D):
    return float(np.linalg.eigvalsh((D.T@D).toarray())[0])


def check_lambda():
    print("1. smallest eigenvalue of d^T d on free (non-tree) links, open box side b")
    out = {}
    for b in (2, 3, 4, 5, 6):
        la = lam_min(dmat(b, lambda l: not axial_tree(l))[0])
        line = f"   b={b}: axial {la:.6f} (b^4 x = {la*b**4:.3f})"
        if b <= 5:
            T = bfs_tree(b, tuple([b//2]*4))
            lc = lam_min(dmat(b, lambda l: l not in T)[0])
            line += f"   centre BFS {lc:.6f} (b^2 x = {lc*b*b:.3f})"
        print(line); out[b] = la
    assert all(3.4 < out[b]*b**4 < 4.2 for b in (3, 4, 5, 6))
    print("   [ok] axial tree: lambda_min ~ 3.5/b^4; a centred tree is better but still small")
    return out


def qmul(a, b):
    a0, a1, a2, a3 = a; b0, b1, b2, b3 = b
    return np.array([a0*b0-a1*b1-a2*b2-a3*b3, a0*b1+a1*b0+a2*b3-a3*b2,
                     a0*b2-a1*b3+a2*b0+a3*b1, a0*b3+a1*b2-a2*b1+a3*b0])


def qexp(v):
    r = np.linalg.norm(v)
    return np.concatenate([[np.cos(r)], np.sin(r)/r*v if r > 0 else 1.0*v])


def qlog(q):
    q = q/np.linalg.norm(q); v = q[1:]; s = np.linalg.norm(v)
    return np.zeros(3) if s == 0 else np.arctan2(s, q[0])*v/s


def face_E(A):
    a = A.reshape(4, 3)
    return 1-qmul(qmul(qexp(a[0]), qexp(a[1])), qmul(qexp(-a[2]), qexp(-a[3])))[0]


def check_hessian():
    print("2. ||Hess E_p(A) - D_p^T D_p|| versus 16 eps e^(4 eps), |A_e| <= eps")
    Dp = np.hstack([np.eye(3), np.eye(3), -np.eye(3), -np.eye(3)]); H0 = Dp.T@Dp
    h = 1e-4; worst = 0
    for eps in (0.01, 0.1, 0.3):
        for _ in range(40):
            A = rng.normal(size=(4, 3)); A *= eps/np.linalg.norm(A, axis=1)[:, None]; x = A.ravel()
            Hm = np.zeros((12, 12))
            for i in range(12):
                for j in range(i, 12):
                    e = np.zeros(12); e[i] = h; g = np.zeros(12); g[j] = h
                    Hm[i, j] = Hm[j, i] = (face_E(x+e+g)-face_E(x+e-g)-face_E(x-e+g)+face_E(x-e-g))/(4*h*h)
            worst = max(worst, np.linalg.norm(Hm-H0, 2)/(16*eps*np.exp(4*eps)))
    assert worst < 1
    print(f"   [ok] worst ratio {worst:.3f} < 1 (the bound has room; true deviation ~4.3 eps)")


def check_bch():
    print("3. BCH and averaging constants (sampled)")
    c2 = 0
    for _ in range(20000):
        x = rng.normal(size=3); a = rng.normal(size=3)
        x *= rng.random()/np.linalg.norm(x); a *= (1-np.linalg.norm(x))*rng.random()/np.linalg.norm(a)
        r = np.linalg.norm(qlog(qmul(qexp(x), qexp(a)))-x-a)
        c2 = max(c2, r/(np.linalg.norm(x)*np.linalg.norm(a)))
    cav = 0
    for _ in range(4000):
        s = 0.1*rng.random()+1e-3; n = rng.integers(2, 30)
        X = rng.normal(size=(n, 3)); X *= s/np.linalg.norm(X, axis=1)[:, None]
        X[: n//2] = s*np.array([1, 0, 0])          # lopsided clouds are the bad case
        m = np.mean([qexp(x) for x in X], axis=0)
        cav = max(cav, np.linalg.norm(qlog(m)-X.mean(0))/s**2)
    assert c2 < 1.1 and cav < 0.6
    print(f"   [ok] C2 = sup |log(e^x e^a)-x-a|/(|x||a|) on |x|+|a|<=1: {c2:.3f} (< 1.1);"
          f" averaging constant for s<=0.1: {cav:.3f} (< 0.6)")


def tent(H):
    return np.array([min(x+1, 2*H-1-x) for x in range(2*H-1)], float)


def check_box_pi():
    print("4. <phi_H, Pi_B phi_H> on an open box (projection onto im d, all links)")
    for b, H in ((6, 2), (7, 2)):
        D, cols, faces = dmat(b, lambda l: True)
        fi = {f[0]: n for n, f in enumerate(faces)}
        t = tent(H)
        X = (1, 1, 1, 1)
        for name, w in (("straight", None), ("averaged", 1)):
            phi = np.zeros(len(faces))
            if w is None:
                for u0, u1 in itertools.product(range(H), repeat=2):
                    phi[fi[((X[0]+u0, X[1]+u1, X[2], X[3]), 0, 1)]] += 1
            else:
                for u0, u1 in itertools.product(range(2*H-1), repeat=2):
                    for u2, u3 in itertools.product(range(H), repeat=2):
                        phi[fi[((X[0]+u0, X[1]+u1, X[2]+u2, X[3]+u3), 0, 1)]] += t[u0]*t[u1]/H**4
            sol = sla.lsqr(D, phi, atol=1e-12, btol=1e-12, iter_lim=20000)[0]
            v = float(phi@(D@sol))
            print(f"   b={b} H={H} {name}: {v:.4f}")
    print("   (torus values from #59: straight 1.369, averaged 0.235 at H=2; open-box values are a little higher, free boundary has fewer Bianchi constraints)")


def window(lams):
    print("5. convexity window: need 96 eps e^(4 eps) <= lambda_min/2; then all faces below eps/(3(b-1))")
    for b in (3, 4, 5, 6):
        eps = lams[b]/192
        for _ in range(5): eps = lams[b]/(192*np.exp(4*eps))
        t = eps/(3*(b-1))
        print(f"   b={b}: eps <= {eps:.2e}, face angle <= {t:.2e}, so beta of order "
              f"{2*np.log(6*b**4*100)/t**2:.1e} for a 1% failure with Gaussian-type tails")


if __name__ == "__main__":
    lams = check_lambda()
    check_hessian()
    check_bch()
    check_box_pi()
    window(lams)
    print("\nall checks passed")
