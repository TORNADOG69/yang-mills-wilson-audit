#!/usr/bin/env python3
"""Checks for Balaban-SU2-Background-Step-2026-12-10.md.

Adjoint SU(2) fields f(x) in R^3 on a periodic lattice Z^d_n, background links U_{x,mu} in SU(2).
-Delta_U: quadratic form sum_{x,nu} |Ad(U_{x,nu}) f(x+nu) - f(x)|^2.
Q_U: covariant block average, (Q_U f)(y) = L^{-d/2} sum_{x in B(y)} Ad(T_y(x)) f(x), with T_y(x) the parallel
transporter from x to the block corner along the complete-axial-tree path (direction 1 first, then 2, ...).
Claims:
 1  axial-gauge lemma: in complete axial gauge inside a block, ||U_l - 1|| <= (sum_{nu>mu} x_nu) * eps_B.
 2  gauge covariance: M_U for a pure gauge background is orthogonally equivalent to the free operator.
 3  lower bound M_U >= min((1-t) c_L, a) - (1/t - 1) d delta^2 for all t, delta = 2 (d-1)(L-1) eps.
 4  coercivity on ker Q_U >= (1-t) c_L - (1/t - 1) d delta^2.
 5  Combes-Thomas decay survives (second-order bound) for small backgrounds.
"""
import itertools, numpy as np

rng = np.random.default_rng(7)
s1 = np.array([[0, 1], [1, 0]], complex); s2 = np.array([[0, -1j], [1j, 0]]); s3 = np.array([[1, 0], [0, -1]], complex)
SIG = [s1, s2, s3]
def expsu2(w):  # exp(i w.sigma/2)
    th = np.linalg.norm(w)
    if th < 1e-15: return np.eye(2, dtype=complex)
    n = w/th; return np.cos(th/2)*np.eye(2) + 1j*np.sin(th/2)*sum(n[i]*SIG[i] for i in range(3))
def rand_su2(scale): return expsu2(rng.normal(size=3)*scale)
def Ad(U):
    return np.array([[0.5*np.real(np.trace(SIG[a]@U@SIG[b]@U.conj().T)) for b in range(3)] for a in range(3)])
def opnorm(A): return np.linalg.norm(A, 2)

class Lat:
    def __init__(s, d, n): s.d, s.n = d, n; s.sites = list(itertools.product(range(n), repeat=d)); s.idx = {x: i for i, x in enumerate(s.sites)}
    def sh(s, x, mu, k=1): y = list(x); y[mu] = (y[mu]+k) % s.n; return tuple(y)

def background(lat, eps_scale, gauge_scale):
    # small random links, then a random (large) gauge transformation
    U = {(x, mu): rand_su2(eps_scale) for x in lat.sites for mu in range(lat.d)}
    h = {x: rand_su2(gauge_scale) for x in lat.sites}
    return {(x, mu): h[x]@U[(x, mu)]@h[lat.sh(x, mu)].conj().T for (x, mu) in U}

def plaq(lat, U, x, mu, nu):
    return U[(x, mu)]@U[(lat.sh(x, mu), nu)]@U[(lat.sh(x, nu), mu)].conj().T@U[(x, nu)].conj().T

def lap_U(lat, U):
    V = len(lat.sites); M = np.zeros((3*V, 3*V))
    for x in lat.sites:
        i = lat.idx[x]
        for nu in range(lat.d):
            j = lat.idx[lat.sh(x, nu)]; A = Ad(U[(x, nu)])
            # |A f_j - f_i|^2 = f_j^T f_j + f_i^T f_i - 2 f_i^T A f_j
            M[3*i:3*i+3, 3*i:3*i+3] += np.eye(3); M[3*j:3*j+3, 3*j:3*j+3] += np.eye(3)
            M[3*i:3*i+3, 3*j:3*j+3] -= A; M[3*j:3*j+3, 3*i:3*i+3] -= A.T
    return M

def tree_transport(lat, U, corner, r):
    # transporter from corner+r back to corner along: direction 1 for r_1 steps, then 2, ... (from the corner)
    T = np.eye(2, dtype=complex); x = corner
    for mu in range(lat.d):
        for _ in range(r[mu]): T = T@U[(x, mu)]; x = lat.sh(x, mu)
    return T   # maps fibre at corner+r to corner: f_corner = Ad(T) f_x

def Q_U(lat, U, L):
    nc = lat.n//L; cs = list(itertools.product(range(nc), repeat=lat.d)); V = len(lat.sites)
    Q = np.zeros((3*len(cs), 3*V))
    for ci, y in enumerate(cs):
        corner = tuple(L*yy for yy in y)
        for r in itertools.product(range(L), repeat=lat.d):
            x = tuple((corner[m]+r[m]) % lat.n for m in range(lat.d))
            Q[3*ci:3*ci+3, 3*lat.idx[x]:3*lat.idx[x]+3] = L**(-lat.d/2)*Ad(tree_transport(lat, U, corner, r))
    return Q

def eps_blocks(lat, U, L):
    nc = lat.n//L; e = 0
    for y in itertools.product(range(nc), repeat=lat.d):
        for r in itertools.product(range(L), repeat=lat.d):
            x = tuple(L*y[m]+r[m] for m in range(lat.d))
            for mu in range(lat.d):
                for nu in range(mu+1, lat.d):
                    if r[mu] < L-1 and r[nu] < L-1:
                        e = max(e, opnorm(plaq(lat, U, x, mu, nu) - np.eye(2)))
    return e

cL = lambda L: 4*np.sin(np.pi/(2*L))**2
def floor(L, d, a, delta):
    ts = np.linspace(1e-4, 1-1e-4, 20000)
    return np.max(np.minimum((1-ts)*cL(L), a) - (1/ts-1)*d*delta**2)
def coer_floor(L, d, delta):
    ts = np.linspace(1e-4, 1-1e-4, 20000); return np.max((1-ts)*cL(L) - (1/ts-1)*d*delta**2)

print("1. axial-gauge lemma")
for d in (2, 3):
    L = 4; lat = Lat(d, L)
    for trial in range(20):
        U = background(lat, 0.05, 2.0); corner = (0,)*d
        # axial gauge: g(x) = tree transporter from x to corner, U'_{x,mu} = g(x)^-1... define h(x) = T(x)^dagger
        h = {}
        for r in itertools.product(range(L), repeat=d): h[r] = tree_transport(lat, U, corner, r)
        e = eps_blocks(lat, U, L)
        for r in itertools.product(range(L), repeat=d):
            for mu in range(d):
                if r[mu] == L-1: continue
                x2 = lat.sh(r, mu); Up = h[r]@U[(r, mu)]@h[x2].conj().T
                bound = sum(r[nu] for nu in range(mu+1, d))*e
                assert opnorm(Up - np.eye(2)) <= bound + 1e-12, (d, r, mu, opnorm(Up - np.eye(2)), bound)
print("   pass d=2,3")

print("2. pure gauge background is orthogonally equivalent to free")
for d, n, L in ((2, 6, 2), (2, 6, 3), (3, 4, 2)):
    lat = Lat(d, n); h = {x: rand_su2(3.0) for x in lat.sites}
    U = {(x, mu): h[x]@h[lat.sh(x, mu)].conj().T for x in lat.sites for mu in range(d)}
    U0 = {k: np.eye(2, dtype=complex) for k in U}
    for a in (0.5, 2.0):
        M = lap_U(lat, U) + a*(lambda Q: Q.T@Q)(Q_U(lat, U, L)); M0 = lap_U(lat, U0) + a*(lambda Q: Q.T@Q)(Q_U(lat, U0, L))
        assert np.max(np.abs(np.linalg.eigvalsh(M) - np.linalg.eigvalsh(M0))) < 1e-9
print("   pass")

print("3-4. lower bounds for small backgrounds")
rows = []
for d, n, L in ((2, 8, 2), (2, 9, 3), (3, 4, 2)):
    lat = Lat(d, n)
    for sc in (0.002, 0.01, 0.03, 0.1, 0.3):
        U = background(lat, sc, 2.0); e = eps_blocks(lat, U, L); delta = 2*(d-1)*(L-1)*e
        Q = Q_U(lat, U, L); Lp = lap_U(lat, U)
        for a in (1.0,):
            lm = np.linalg.eigvalsh(Lp + a*Q.T@Q)[0]; fl = floor(L, d, a, delta)
            assert lm >= fl - 1e-9, (d, L, sc, lm, fl)
        # coercivity on ker Q_U
        _, S, Vh = np.linalg.svd(Q); K = Vh[np.sum(S > 1e-10):].T
        co = np.linalg.eigvalsh(K.T@Lp@K)[0]; cf = coer_floor(L, d, delta)
        assert co >= cf - 1e-9
        rows.append((d, L, e, lm, fl, co, cf))
for r in rows: print("   d=%d L=%d eps=%.4f: lambda_min=%.4f >= %.4f; coercivity=%.4f >= %.4f (c_L=%.4f)" % (r + (cL(r[1]),)))

print("5. Combes-Thomas for a small background, d=2")
d, n, L, a = 2, 16, 2, 1.0; lat = Lat(d, n)
U = background(lat, 0.004, 2.0); e = eps_blocks(lat, U, L); delta = 2*(d-1)*(L-1)*e
lam = floor(L, d, a, delta); Q = Q_U(lat, U, L); M = lap_U(lat, U) + a*Q.T@Q
R = L-1   # support of a block row along each axis, measured from the corner
eta = lambda th: 2*(np.cosh(th)-1) + a*(2*(np.cosh(th*R)-1) + (np.exp(th*R)-1)**2)
ths = np.linspace(1e-4, 1, 100000); gam = ths[np.argmax(eta(ths) > lam/2)-1]
Gm = np.linalg.inv(M); worst = 0
for x in lat.sites:
    dist = max(min(x[0], n-x[0]), min(x[1], n-x[1]))
    if dist <= n//4:
        blk = Gm[0:3, 3*lat.idx[x]:3*lat.idx[x]+3]
        worst = max(worst, opnorm(blk)*np.exp(gam*dist)*lam/2)
assert worst <= 1, worst
print(f"   eps={e:.4f}, floor={lam:.4f}, gamma={gam:.4f}, max ||G(0,x)|| e^(gamma r) lam/2 = {worst:.3f} <= 1")
print("all checks pass")
