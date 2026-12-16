#!/usr/bin/env python3
"""Checker for Wilson-One-Loop-Comb-Kernel-2026-12-16.md (draft, Dec 16 2026).

One-loop (order g^0 relative to beta) correction Sigma(k) to the flat blocked Wilson Hessian, for the exact
factor-2 comb block spin in the centered comb chart:
    Sigma = d^2/dy^2 [ 1/2 log det S_uu(y, l(y)) - log mu(y, l(y)) ]
          = 1/2 int tr G R  - 1/2 int tr G(p) K(p-t) G(p-t) Kbar(p) + Haar'' + Jacobian''
which is the second external derivative of E0[P2] - 1/2 Cov0(P1,P1) with the tree lift.

Requires python3 with numpy, scipy, jax (CPU, float64).  pip install numpy scipy jax
Modes:
  quick                 chart checks, flat kernel, classical Ward identity, pivot Jacobian (~3 min)
  point AX N1 N POL     one momentum point t = 2 pi N / N1 along axis AX, polarization POL
                        (POL: a Python list for a complex 4-vector, e.g. "[0,0,1,0]"); ~15-25 min, ~4 GB
  add --uncentered to any mode for the second chart (B = 1); Sigma totals must agree, pieces differ
  dense                 brute-force 1/2 log det on a 3^4 torus vs the kernel assembly (~20 min, ~3 GB)
Floating-point verification only (double precision, no interval arithmetic).
"""
import ast, itertools, sys, time
from math import factorial
import numpy as np
import jax, jax.numpy as jnp
jax.config.update("jax_enable_x64", True)
# --uncentered: B = 1 on every fiber link (second chart). Gamma is chart independent, so totals must agree.
CENTERED = "--uncentered" not in sys.argv
if not CENTERED:
    sys.argv.remove("--uncentered")


def classes():
    tree, piv, fib = [], [], []
    for r in itertools.product((0, 1), repeat=4):
        for mu in range(4):
            if r[mu] == 0 and all(r[n] == 0 for n in range(mu + 1, 4)):
                tree.append((r, mu))
            elif sum(r) == 1 and r[mu] == 1:
                piv.append((r, mu))
            else:
                fib.append((r, mu))
    return tree, piv, fib

TREE, PIV, FIB = classes()
assert len(TREE) == 15 and len(PIV) == 4 and len(FIB) == 45

def qmul(p, q):
    p0, p1, p2, p3 = p[..., 0], p[..., 1], p[..., 2], p[..., 3]
    q0, q1, q2, q3 = q[..., 0], q[..., 1], q[..., 2], q[..., 3]
    return jnp.stack([p0*q0 - p1*q1 - p2*q2 - p3*q3,
                      p0*q1 + p1*q0 + p2*q3 - p3*q2,
                      p0*q2 - p1*q3 + p2*q0 + p3*q1,
                      p0*q3 + p1*q2 - p2*q1 + p3*q0], axis=-1)

def qconj(q):
    return q * jnp.array([1., -1., -1., -1.])

# polynomial series (exact derivatives at 0 to high order)
def _series(s, coeffs):
    out = jnp.zeros_like(s)
    for c in reversed(coeffs):
        out = out * s + c
    return out
from math import factorial
COS = [(-1)**n / factorial(2*n) for n in range(12)]
SINC = [(-1)**n / factorial(2*n + 1) for n in range(12)]

def qexp(a):
    s = jnp.sum(a*a, axis=-1)
    return jnp.concatenate([_series(s, COS)[..., None], _series(s, SINC)[..., None] * a], axis=-1)

def log_sinc(a):
    s = jnp.sum(a*a, axis=-1)
    return jnp.log(_series(s, SINC))

class Lattice:
    def __init__(self, N):
        self.N = tuple(N)
        self.L = tuple(2*n for n in N)
        L = self.L
        # masks / gather indices on the fine link array (L0,L1,L2,L3,4)
        cls = np.full(L + (4,), -1, dtype=np.int64)   # fiber class index or -1
        kind = np.zeros(L + (4,), dtype=np.int64)     # 0 tree, 1 pivot, 2 fiber
        for x in itertools.product(*[range(l) for l in L]):
            r = tuple(c % 2 for c in x)
            for mu in range(4):
                if (r, mu) in TREE: kind[x + (mu,)] = 0
                elif (r, mu) in PIV: kind[x + (mu,)] = 1
                else:
                    kind[x + (mu,)] = 2
                    cls[x + (mu,)] = FIB.index((r, mu))
        self.kind, self.cls = kind, cls
        # map fiber (b, class) -> fine link
        self.fib_sites = np.array([[2*np.array(b) + np.array(r) for (r, mu) in FIB]
                                   for b in itertools.product(*[range(n) for n in N])])
        rmask = np.zeros(L + (4,))
        for x in itertools.product(*[range(l) for l in L]):
            for mu in range(4):
                rmask[x + (mu,)] = x[mu] % 2
        self.rmask = jnp.array(rmask)

    def links(self, y, u):
        """y: (N...,4,3) coarse logs; u: (N...,45,3) fiber logs.  Returns full link array and
        pivot data (x, D) per coarse edge."""
        N, L = self.N, self.L
        V = qexp(y)                                    # (N...,4,4)
        # B lift: V on links with r_mu = 1
        Vf = V
        for ax in range(4):
            Vf = jnp.repeat(Vf, 2, axis=ax)            # (L...,4,4)
        one = jnp.array([1., 0., 0., 0.])
        B = jnp.where(self.rmask[..., None] > 0, Vf, one) if CENTERED else jnp.broadcast_to(one, Vf.shape)
        # fiber exponentials scattered onto fine links
        ufine = jnp.zeros(L + (4, 3))
        ub = u.reshape((-1, 45, 3))
        fs = self.fib_sites.reshape(-1, 45, 4)
        mus = np.array([mu for (r, mu) in FIB])
        idx = (fs[..., 0], fs[..., 1], fs[..., 2], fs[..., 3], np.broadcast_to(mus, fs.shape[:2]))
        ufine = ufine.at[idx].set(ub)
        E = qexp(ufine)
        U = qmul(E, B)
        U = jnp.where((self.kind == 0)[..., None], one, U)
        # pivots: for each coarse edge (b,m): a = sum_{r != 0, e_m} U(2b+r,m) U(2b+r+e_m,m)
        piv_list, xs, Ds = [], [], []
        for m in range(4):
            Um = U[..., m, :]                          # (L...,4)
            Um_next = jnp.roll(Um, -1, axis=m)          # U(x+e_m, m)
            prod = qmul(Um, Um_next)                    # path middle at x
            a = 0.
            for r in itertools.product((0, 1), repeat=4):
                if sum(r) == 0 or (sum(r) == 1 and r[m] == 1):
                    continue
                sl = tuple(slice(r[i], None, 2) for i in range(4))
                a = a + prod[sl]                        # (N...,4)
            Vm = V[..., m, :]
            ap = qmul(qconj(Vm), a)
            av2 = jnp.sum(ap[..., 1:]**2, axis=-1)
            D = 4. - av2
            x = ap[..., 0] + jnp.sqrt(D)
            xm = jnp.concatenate([x[..., None], jnp.zeros(x.shape + (3,))], axis=-1)
            P = 0.5 * qmul(Vm, xm - ap)
            piv_list.append(P); xs.append(x); Ds.append(D)
        for m in range(4):
            e = [0, 0, 0, 0]; e[m] = 1
            sl = tuple(slice(e[i], None, 2) for i in range(4)) + (m,)
            U = U.at[sl].set(piv_list[m])
        return U, jnp.stack(xs, -1), jnp.stack(Ds, -1)

    def wilson(self, y, u):
        U, _, _ = self.links(y, u)
        S = 0.
        for mu in range(4):
            for nu in range(mu + 1, 4):
                a = U[..., mu, :]
                b = jnp.roll(U[..., nu, :], -1, axis=mu)
                c = jnp.roll(U[..., mu, :], -1, axis=nu)
                d = U[..., nu, :]
                Up = qmul(qmul(a, b), qmul(qconj(c), qconj(d)))
                S = S + jnp.sum(1. - Up[..., 0])
        return S

    def measure_density(self, y, u):
        """Per-block measure action: -log Haar on the 45 fiber links + sum_m (-3 log x + 1/2 log D)."""
        _, x, D = self.links(y, u)
        haar = -2. * jnp.sum(log_sinc(jnp.moveaxis(u, -1, -1)), axis=-1)   # (N...)
        jac = jnp.sum(-3. * jnp.log(x / 16.) + 0.5 * jnp.log(D / 4.), axis=-1)
        return haar, jac



def zeros(lat):
    N = lat.N
    return jnp.zeros(N + (4, 3)), jnp.zeros(N + (45, 3))

def hess_rows(lat, which="uu"):
    """Rows at the origin block of second derivatives at y=u=0.
    uu: [135; N...,45,3]; uy: d2S/du(b) dy(0): [12; N...,45,3]; yy: [12; N...,4,3]"""
    y0, u0 = zeros(lat)
    gu = jax.grad(lambda y, u: lat.wilson(y, u), argnums=1)
    gy = jax.grad(lambda y, u: lat.wilson(y, u), argnums=0)
    out = []
    if which == "uu":
        f = jax.jit(lambda v: jax.jvp(lambda u: gu(y0, u), (u0,), (v,))[1])
        for k in range(45):
            for c in range(3):
                v = u0.at[(0,) * 4 + (k, c)].set(1.)
                out.append(np.array(f(v)))
    elif which == "uy":
        f = jax.jit(lambda v: jax.jvp(lambda y: gu(y, u0), (y0,), (v,))[1])
        for m in range(4):
            for c in range(3):
                v = y0.at[(0,) * 4 + (m, c)].set(1.)
                out.append(np.array(f(v)))
    elif which == "yy":
        f = jax.jit(lambda v: jax.jvp(lambda y: gy(y, u0), (y0,), (v,))[1])
        for m in range(4):
            for c in range(3):
                v = y0.at[(0,) * 4 + (m, c)].set(1.)
                out.append(np.array(f(v)))
    return np.array(out)





def offsets(rows, N):
    """rows: [nrow; N..., ...] -> list of (offset d (wrapped), index tuple)"""
    mag = np.abs(rows).reshape(rows.shape[0], *N, -1).max(axis=(0, len(N) + 1))
    out = []
    for idx in np.argwhere(mag > 0):
        d = np.array([(i + n // 2) % n - n // 2 for i, n in zip(idx, N)])
        out.append((d, tuple(idx)))
    return out

def symbol(rows, N, q, sign=+1):
    """sum_b rows[i; b, j] e^{sign i q.b}  -> [i, j] (j flattened)"""
    acc = 0.
    for d, idx in offsets(rows, N):
        acc = acc + rows[(slice(None),) + idx].reshape(rows.shape[0], -1) * np.exp(sign * 1j * (q @ d))
    return acc

def h45(q):
    H = K7["H"].reshape(45, 3, *(NF,) * 4, 45, 3)[:, 0, ..., :, 0]
    return symbol(H, (NF,) * 4, q)

def m45(q):
    # mhat[i, mu] = sum_d M[mu c=0; d, i c=0] e^{-i q d}
    M = K7["M"].reshape(4, 3, *(NF,) * 4, 45, 3)[:, 0, ..., :, 0]
    return symbol(M, (NF,) * 4, q, sign=-1).T

def y44(q):
    Y = K7["Y"].reshape(4, 3, *(NF,) * 4, 4, 3)[:, 0, ..., :, 0]
    return symbol(Y, (NF,) * 4, q)

def lift(q, pol):
    return -np.linalg.solve(h45(q), m45(q)[:, pol])

def Q1(q):
    h, m = h45(q), m45(q)
    return y44(q) - m.conj().T @ np.linalg.solve(h, m)

def extract(ax, N1, n, pol, Nt=5, rows=True):
    """pol: complex 4-vector"""
    pol = np.asarray(pol, dtype=complex)
    N = [Nt] * 4; N[ax] = N1; N = tuple(N)
    lat = Lattice(N)
    t = 2 * np.pi * n / N1
    q = np.zeros(4); q[ax] = t
    L = -np.linalg.solve(h45(q), m45(q) @ pol)
    b = np.indices(N)[ax]
    ph = np.exp(1j * t * b)
    waves = []
    for part in (np.real, np.imag):
        wy = np.zeros(N + (4, 3)); wy[..., :, 0] = part(ph[..., None] * pol)
        wu = np.zeros(N + (45, 3)); wu[..., :, 0] = part(ph[..., None] * L[None, None, None, None, :])
        waves.append((jnp.array(wy), jnp.array(wu)))
    vol = np.prod(N)
    gu = jax.grad(lambda y, u: lat.wilson(y, u), argnums=1)
    res = {"t": t, "N": N, "L": L, "ax": ax}
    # classical and measure along each wave
    cl, haar, jac = 0., 0., 0.
    for wy, wu in waves:
        f = lambda s: lat.wilson(s * wy, s * wu)
        cl += float(jax.jacfwd(jax.jacfwd(f))(0.))
        hz = lambda s: jnp.sum(lat.measure_density(s * wy, s * wu)[0])
        jz = lambda s: jnp.sum(lat.measure_density(s * wy, s * wu)[1])
        haar += float(jax.jacfwd(jax.jacfwd(hz))(0.)); jac += float(jax.jacfwd(jax.jacfwd(jz))(0.))
    res.update(cl=cl / vol, haar=haar / vol, jac=jac / vol)
    if rows:
        first, second = [], []
        for wy, wu in waves:
            def phi(s, v):
                return jax.jvp(lambda u: gu(s * wy, u), (s * wu,), (v,))[1]
            d1 = jax.jit(lambda v: jax.jacfwd(lambda s: phi(s, v))(0.))
            d2 = jax.jit(lambda v: jax.jacfwd(jax.jacfwd(lambda s: phi(s, v)))(0.))
            r1, r2 = [], []
            u0 = jnp.zeros(N + (45, 3))
            for k in range(45):
                for c in range(3):
                    v = u0.at[(0,) * 4 + (k, c)].set(1.)
                    r1.append(np.array(d1(v))); r2.append(np.array(d2(v)))
            first.append(np.array(r1)); second.append(np.array(r2))
        res["a"] = first[0] + 1j * first[1]
        res["R"] = second[0] + second[1]
    return res




def kern_off(rows, N):
    offs = offsets(rows, N)
    D = np.array([d for d, _ in offs])
    A = np.array([rows[(slice(None),) + idx].reshape(rows.shape[0], -1) for _, idx in offs])
    return D, A

K7 = {}
NF = 5
def init_flat(nf=5):
    """Flat (y = u = 0) second-derivative rows at the origin block on an nf^4 torus (range is 1 block)."""
    global NF, DH, AH
    NF = nf
    lat = Lattice((nf,) * 4)
    K7["H"] = hess_rows(lat, "uu"); K7["M"] = hess_rows(lat, "uy"); K7["Y"] = hess_rows(lat, "yy")
    DH, AH = kern_off(K7["H"].reshape(135, *(nf,) * 4, 135), (nf,) * 4)

def sym(D, A, P):
    return np.einsum("pk,kij->pij", np.exp(1j * P @ D.T), A, optimize=True)

def loop(res, M, chunk=256):
    N = tuple(res["N"]); t = float(res["t"])
    ax = int(res["ax"]) if "ax" in res else [i for i in range(4) if list(N).count(N[i]) == 1][0]
    a = res["a"]; R = res["R"]
    nr = a.shape[0]
    Da, Aa = kern_off(a.reshape(nr, *N, -1), N)
    _, Aac = Da, np.conj(Aa)
    DR, AR = kern_off(R.reshape(nr, *N, -1), N)
    grid = np.array(list(itertools.product(range(M), repeat=4))) * (2 * np.pi / M)
    tv = np.zeros(4); tv[ax] = t
    sR = 0.; sB = 0.
    for s in range(0, len(grid), chunk):
        P = grid[s:s + chunk]
        G = np.linalg.inv(sym(DH, AH, P))
        Gm = np.linalg.inv(sym(DH, AH, P - tv))
        Rh = sym(DR, AR, P)
        K = sym(Da, Aa, P - tv)
        Kb = sym(Da, Aac, P)
        sR += np.einsum("pij,pji->", G, Rh).real
        sB += np.einsum("pij,pjk,pkl,pli->", G, K, Gm, Kb, optimize=True).real
    n = len(grid)
    return 0.5 * sR / n, -0.5 * sB / n


# ---------------------------------------------------------------- checks
def qlog_vec(q):
    v = q[..., 1:]; s = jnp.linalg.norm(v, axis=-1, keepdims=True); th = jnp.arctan2(s, q[..., :1])
    return v * th / s

def check_chart():
    rng = np.random.default_rng(1)
    N = (3, 2, 2, 2); lat = Lattice(N)
    y = jnp.array(rng.normal(size=N + (4, 3)) * 0.03); u = jnp.array(rng.normal(size=N + (45, 3)) * 0.03)
    U, x, D = lat.links(y, u)
    V = qexp(y); err = 0.
    for m in range(4):
        Um = U[..., m, :]; prod = qmul(Um, jnp.roll(Um, -1, axis=m)); a = 0.
        for r in itertools.product((0, 1), repeat=4):
            a = a + prod[tuple(slice(r[i], None, 2) for i in range(4))]
        err = max(err, float(jnp.max(abs(a / jnp.linalg.norm(a, axis=-1, keepdims=True) - V[..., m, :]))))
    print(f"block-spin constraint |normalized 16-path average - V| = {err:.1e}")
    g = qexp(jnp.array(rng.normal(size=N + (3,))))
    Vg = jnp.stack([qmul(qmul(g, V[..., m, :]), qconj(jnp.roll(g, -1, axis=m))) for m in range(4)], -2)
    aq = jnp.concatenate([jnp.zeros(u.shape[:-1] + (1,)), u], -1)
    ug = qmul(qmul(g[..., None, :], aq), qconj(g[..., None, :]))[..., 1:]
    yg = qlog_vec(Vg)
    s1, s2 = float(lat.wilson(y, u)), float(lat.wilson(yg, ug))
    h1, j1 = lat.measure_density(y, u); h2, j2 = lat.measure_density(yg, ug)
    print(f"coarse gauge covariance: action {abs(s1 - s2):.1e}, Haar {float(jnp.max(abs(h1 - h2))):.1e}, Jacobian {float(jnp.max(abs(j1 - j2))):.1e}")
    if CENTERED:
        ok = err < 1e-12 and abs(s1 - s2) < 1e-10 and float(jnp.max(abs(j1 - j2))) < 1e-10
    else:
        print("  (uncentered chart: the coarse gauge does not act by Ad on u, so this test applies to the centered chart only)")
        ok = err < 1e-12
    # pivot Jacobian
    worst = 0.
    for _ in range(5):
        Vq = qexp(jnp.array(rng.normal(size=3)) * 0.5)
        a = qmul(Vq, jnp.array(rng.normal(size=4)) * 0.8 + jnp.array([13., 0, 0, 0]))
        ap = qmul(qconj(Vq), a); Dd = 4 - jnp.sum(ap[1:] ** 2); xx = ap[0] + jnp.sqrt(Dd)
        P = 0.5 * qmul(Vq, jnp.concatenate([jnp.array([xx]), jnp.zeros(3)]) - ap)
        F = lambda d: qmul(qconj(Vq), (lambda m: m / jnp.linalg.norm(m))(a + 2 * qmul(qexp(d), P)))[1:]
        J = jnp.linalg.det(jax.jacfwd(F)(jnp.zeros(3)))
        worst = max(worst, abs(float(J / (4 * jnp.sqrt(Dd) / xx ** 3)) - 1))
    print(f"pivot Jacobian det = 4 sqrt(D)/x^3: worst relative error {worst:.1e}")
    return ok and worst < 1e-12

def check_flat():
    t0 = time.time(); init_flat(5)
    H = K7["H"]; v = H.ravel(); v = v[abs(v) > 1e-12]
    offs = offsets(H.reshape(135, *(NF,) * 4, 135), (NF,) * 4)
    Hr = H.reshape(45, 3, *(NF,) * 4, 45, 3)
    coloff = max(abs(Hr[:, a, ..., :, b]).max() for a in range(3) for b in range(3) if a != b)
    rng = np.random.default_rng(0)
    mins = [np.linalg.eigvalsh(h45(rng.uniform(-np.pi, np.pi, 4))).min() for _ in range(200)]
    print(f"flat fiber Hessian: {len(offs)} block offsets, 4*entries integral err {np.max(abs(4*v - np.round(4*v))):.1e}, "
          f"color off-diagonal {coloff:.1e}, min symbol eigenvalue on 200 random momenta {min(mins):.4f} ({time.time()-t0:.0f}s)")
    ok = len(offs) == 33 and np.max(abs(4 * v - np.round(4 * v))) < 1e-12 and coloff == 0 and min(mins) > 0.1
    for t in (0.2, 0.05):
        q = np.array([0, t, 0, 0.]); Q = Q1(q); tau = 4 * np.sin(t / 2) ** 2
        w = abs(Q @ (np.exp(1j * q) - 1)).max()
        print(f"classical Q1(t e1), t={t}: diag/tau = {np.round(np.diag(Q).real / tau, 6)}, Ward |Q1 d| = {w:.1e}")
        ok = ok and w < 1e-12
    return ok

def run_point(ax, N1, n, pol, M=8):
    t0 = time.time()
    res = extract(ax, N1, n, pol)
    lR, lB = loop(res, M)
    tau = 4 * np.sin(res["t"] / 2) ** 2
    tot = lR + lB + res["haar"] + res["jac"]
    print(f"axis {ax} t={res['t']:.6f} pol={list(np.round(np.asarray(pol),3))} M={M}: quartic {lR:.8f}, bubble {lB:.8f}, "
          f"Haar {res['haar']:.8f}, Jacobian {res['jac']:.8f}; total {tot:.8f}, total/tau {tot/tau:.6f}, "
          f"classical/tau {res['cl']/tau:.6f} ({time.time()-t0:.0f}s)")
    return tot

def dense():
    import scipy.linalg as sl
    N = (3, 3, 3, 3); ax, pol, n = 1, 2, 1
    lat = Lattice(N); t = 2 * np.pi * n / 3
    q = np.zeros(4); q[ax] = t; L = lift(q, pol)
    ph = np.exp(1j * t * np.indices(N)[ax])
    gu = jax.grad(lambda y, u: lat.wilson(y, u), argnums=1)
    dim = int(np.prod(N)) * 135
    def dense_H(wy, wu, s):
        f = jax.jit(jax.vmap(lambda v: jax.jvp(lambda u: gu(s * wy, u), (s * wu,), (v,))[1]))
        I = np.eye(dim)
        return np.concatenate([np.array(f(jnp.array(I[c:c + 405].reshape(-1, *N, 45, 3)))).reshape(-1, dim) for c in range(0, dim, 405)])
    hld = lambda H: np.sum(np.log(np.diag(sl.cholesky(0.5 * (H + H.T), lower=True))))
    tot = 0.
    for part in (np.real, np.imag):
        wy = np.zeros(N + (4, 3)); wy[..., pol, 0] = part(ph)
        wu = np.zeros(N + (45, 3)); wu[..., :, 0] = part(ph[..., None] * L)
        wy, wu = jnp.array(wy), jnp.array(wu)
        F = {s: hld(dense_H(wy, wu, s)) for s in (-0.04, -0.02, 0., 0.02, 0.04)}
        d2h = (F[0.02] - 2 * F[0.] + F[-0.02]) / 0.02 ** 2; d22h = (F[0.04] - 2 * F[0.] + F[-0.04]) / 0.04 ** 2
        tot += (4 * d2h - d22h) / 3
    brute = tot / np.prod(N)
    res = extract(ax, 3, n, [0, 0, 1, 0], Nt=3)
    lR, lB = loop(res, 3)
    print(f"dense 1/2 log det (3^4 torus, t=2pi/3): brute force {brute:.9f}, kernel assembly {lR + lB:.9f}, diff {brute - lR - lB:.1e}")
    return abs(brute - lR - lB) < 1e-5

if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "quick"
    if mode == "quick":
        ok = check_chart() and check_flat()
        print("PASS" if ok else "FAIL")
    elif mode == "point":
        init_flat(5)
        ax, N1, n = map(int, sys.argv[2:5]); pol = np.array(ast.literal_eval(sys.argv[5]), dtype=complex)
        run_point(ax, N1, n, pol)
    elif mode == "dense":
        init_flat(5)
        print("PASS" if dense() else "FAIL")
