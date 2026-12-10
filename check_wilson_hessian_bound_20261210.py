#!/usr/bin/env python3
"""Checks for Balaban-Wilson-Hessian-Small-Field-2026-12-10.md.

S(U) = sum_p (1 - (1/2) Re tr U_p), SU(2), periodic Z^d_n.  Perturb U_l -> exp(i a_l.sigma/2) U_l.
Claim: second-order part S_2(a) = (1/8) sum_p |(d_U a)_p|^2 + R(a),  |R(a)| <= (d-1) eps ||a||^2,
with (d_U a)_p = a_1 + Ad(U_1) a_2 - Ad(U_4) a_3 - a_4 for p=(x;mu,nu), links 1=(x,mu), 2=(x+mu,nu),
3=(x+nu,mu), 4=(x,nu), and eps = max_p ||U_p - 1||_op.
Also: at a flat background (U=1) R = 0 exactly; under a gauge transformation everything is covariant.
"""
import itertools, numpy as np
rng = np.random.default_rng(11)
SIG = [np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.array([[1, 0], [0, -1]], complex)]
def ex(w):
    th = np.linalg.norm(w)
    if th < 1e-300: return np.eye(2, dtype=complex)
    n = w/th; return np.cos(th/2)*np.eye(2) + 1j*np.sin(th/2)*sum(n[i]*SIG[i] for i in range(3))
def Ad(U): return np.array([[0.5*np.real(np.trace(SIG[a]@U@SIG[b]@U.conj().T)) for b in range(3)] for a in range(3)])
class Lat:
    def __init__(s, d, n):
        s.d, s.n = d, n; s.sites = list(itertools.product(range(n), repeat=d))
        s.links = [(x, mu) for x in s.sites for mu in range(d)]; s.lid = {l: i for i, l in enumerate(s.links)}
        s.plaqs = [(x, mu, nu) for x in s.sites for mu in range(d) for nu in range(mu+1, d)]
    def sh(s, x, mu): y = list(x); y[mu] = (y[mu]+1) % s.n; return tuple(y)
    def pl(s, p): x, mu, nu = p; return [(x, mu), (s.sh(x, mu), nu), (s.sh(x, nu), mu), (x, nu)]
def Up(lat, U, p):
    l1, l2, l3, l4 = lat.pl(p); return U[l1]@U[l2]@U[l3].conj().T@U[l4].conj().T
def S(lat, U): return sum(1 - 0.5*np.real(np.trace(Up(lat, U, p))) for p in lat.plaqs)
def pert(lat, U, a): return {l: ex(a[lat.lid[l]])@U[l] for l in lat.links}
def S2_fd(lat, U, a, t=1e-3):
    f = lambda s_: S(lat, pert(lat, U, s_*a))
    # Richardson on the symmetric second difference: coefficient of t^2 in S(ta)
    c = lambda h: (f(h) + f(-h) - 2*f(0))/(2*h*h)
    return (4*c(t/2) - c(t))/3
def S2_cov(lat, U, a):
    tot = 0
    for p in lat.plaqs:
        l1, l2, l3, l4 = lat.pl(p); i = [lat.lid[l] for l in (l1, l2, l3, l4)]
        z = a[i[0]] + Ad(U[l1])@a[i[1]] - Ad(U[l4])@a[i[2]] - a[i[3]]
        tot += z@z/8
    return tot
def eps(lat, U): return max(np.linalg.norm(Up(lat, U, p) - np.eye(2), 2) for p in lat.plaqs)
def background(lat, sc, gsc):
    U = {l: ex(rng.normal(size=3)*sc) for l in lat.links}; h = {x: ex(rng.normal(size=3)*gsc) for x in lat.sites}
    return {(x, mu): h[x]@U[(x, mu)]@h[lat.sh(x, mu)].conj().T for (x, mu) in U}

print("1. flat background: R = 0")
lat = Lat(2, 3); U1 = {l: np.eye(2, dtype=complex) for l in lat.links}
for _ in range(3):
    a = rng.normal(size=(len(lat.links), 3)); assert abs(S2_fd(lat, U1, a) - S2_cov(lat, U1, a)) < 1e-6*np.sum(a*a)
print("   pass")
print("2. small backgrounds: |R| <= (d-1) eps ||a||^2; measured constant")
for d, n in ((2, 3), (3, 2), (4, 2)):
    lat = Lat(d, n); worst = 0
    for sc in (0.01, 0.05, 0.2, 0.6):
        U = background(lat, sc, 2.0); e = eps(lat, U)
        for _ in range(6):
            a = rng.normal(size=(len(lat.links), 3)); R = S2_fd(lat, U, a) - S2_cov(lat, U, a)
            ratio = abs(R)/(e*np.sum(a*a)); worst = max(worst, ratio)
            assert ratio <= (d-1) + 1e-4, (d, sc, ratio)
    print(f"   d={d}: max |R|/(eps ||a||^2) = {worst:.3f}  (proved bound {d-1})")
print("2b. linear term: |S_1(a)| <= (eps/2) sum_p |(d_U a)_p|")
for d, n in ((2, 3), (3, 2)):
    lat = Lat(d, n); worst = 0
    for sc in (0.02, 0.2, 0.6):
        U = background(lat, sc, 2.0); e = eps(lat, U)
        for _ in range(4):
            a = rng.normal(size=(len(lat.links), 3)); h = 1e-5
            S1 = (S(lat, pert(lat, U, h*a)) - S(lat, pert(lat, U, -h*a)))/(2*h)
            tot = 0
            for p in lat.plaqs:
                l1, l2, l3, l4 = lat.pl(p); i = [lat.lid[l] for l in (l1, l2, l3, l4)]
                tot += np.linalg.norm(a[i[0]] + Ad(U[l1])@a[i[1]] - Ad(U[l4])@a[i[2]] - a[i[3]])
            worst = max(worst, abs(S1)/(e*tot/2)); assert abs(S1) <= e*tot/2 + 1e-8
    print(f"   d={d}: max |S_1|/((eps/2) sum|d_U a|) = {worst:.3f}")
print("3. gauge covariance of the covariant curl form")
lat = Lat(2, 3); U = background(lat, 0.3, 0.0); h = {x: ex(rng.normal(size=3)*2) for x in lat.sites}
Ug = {(x, mu): h[x]@U[(x, mu)]@h[lat.sh(x, mu)].conj().T for (x, mu) in U}
a = rng.normal(size=(len(lat.links), 3)); ag = np.array([Ad(h[x])@a[lat.lid[(x, mu)]] for (x, mu) in lat.links])
assert abs(S2_cov(lat, U, a) - S2_cov(lat, Ug, ag)) < 1e-10 and abs(S2_fd(lat, U, a) - S2_fd(lat, Ug, ag)) < 1e-6
print("   pass")
print("all checks pass")
