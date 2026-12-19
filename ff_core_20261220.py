"""Free massive lattice scalar, quadratic composite source: exact B(t), F(t), omega_delta, shear ratio, Theorem SQ.

Model: Gaussian lattice action S = 1/2 sum [ (phi_{t+1}-phi_t)^2 + sum_i (phi_{x+i}-phi_x)^2 + m0^2 phi^2 ],
spatial torus L^d, time period P (even).  Transfer-matrix dispersion (exact for this action):
    cosh(w_p) = 1 + (m0^2 + sum_i 2(1-cos p_i))/2.
Periodic lattice propagator of one mode (0 <= t <= P):  G_p(t) = cosh(w_p (H-t)) / (2 sinh w_p sinh(w_p H)).
Source S = sum_x cos(q x_1) phi(x)^2 (or sin(q x_1 + s); same |f~|^2 when q != 0, pi), q = 2 pi n / L.
Wick (exact): B(t) - <S>^2 = 2 sum_{x,y} f f D^2 = sum_p G_p(t) G_{p+q}(t)   (overall constant dropped; <S> = 0).
Product of cosh's: B(H-x) = sum_p c_p [cosh(Sig_p x) + cosh(Dl_p x)],
    c_p = 1/(8 sinh w sinh w' sinh(wH) sinh(w'H)),  Sig = w+w' (vacuum<->pair),  Dl = |w-w'| (thermal p -> p+q).
"""
import numpy as np
from numpy.polynomial import chebyshev as Ch

LOG2 = np.log(2.0)


def logcosh(y):
    y = np.abs(y)
    return y + np.log1p(np.exp(-2 * y)) - LOG2


def logsinh(y):  # y > 0
    return y + np.log1p(-np.exp(-2 * y)) - LOG2


def log_coshm1(y):  # log(cosh y - 1) = log(2 sinh^2(y/2)); -inf at y = 0
    y = np.abs(y)
    out = np.full_like(y, -np.inf, dtype=float)
    nz = y > 0
    out[nz] = LOG2 + 2 * logsinh(y[nz] / 2)
    return out


def lse(a):
    a = np.asarray(a)
    M = np.max(a)
    if not np.isfinite(M):
        return -np.inf
    return M + np.log(np.sum(np.exp(a - M)))


def dispersion(phat2, m0):
    return np.arccosh(1 + (m0 ** 2 + phat2) / 2)


def mode_data(d, L, m0, n):
    """w_p and w_{p+q} for all p on the L^d torus, q = (2 pi n / L) e_1."""
    k = 2 * np.pi * np.arange(L) / L
    s = 2 * (1 - np.cos(k))
    grids = np.meshgrid(*([np.arange(L)] * d), indexing='ij')
    ph2 = sum(s[g] for g in grids).ravel()
    g1 = grids[0]
    ph2q = (ph2.reshape([L] * d) - s[g1] + s[(g1 + n) % L]).ravel()
    return dispersion(ph2, m0), dispersion(ph2q, m0)


def zd_y(y, zd):
    return y(zd)


class Model:
    def __init__(self, d, L, m0, n, P, b=1):
        assert P % 2 == 0
        self.d, self.L, self.m0, self.n, self.P, self.H, self.b = d, L, m0, n, P, P // 2, b
        w, wq = mode_data(d, L, m0, n)
        H = self.H
        logc = -np.log(8) - logsinh(w) - logsinh(wq) - logsinh(w * H) - logsinh(wq * H)
        Sig, Dl = w + wq, np.abs(w - wq)
        self.m = dispersion(0.0, m0)
        self.wmax = dispersion(4.0 * d, m0)
        # atoms of mu: (Delta, log rho, kind) ; kind 0 = pair, 1 = thermal
        self.Delta = np.concatenate([Sig, Dl])
        self.logrho = np.concatenate([logc, logc])
        self.kind = np.concatenate([np.zeros_like(Sig, int), np.ones_like(Dl, int)])
        self.logphi = LOG2 + log_coshm1(b * self.Delta) + self.logrho   # phi = 2(cosh b Delta - 1) rho
        keep = np.isfinite(self.logphi)
        self.D_nu, self.logphi_nu, self.kind_nu = self.Delta[keep], self.logphi[keep], self.kind[keep]

    # log F(H - x) and the small-Delta part
    def logF(self, x, delta=None, kind=None):
        a = self.logphi_nu + logcosh(self.D_nu * x)
        sel = np.ones_like(a, bool)
        if delta is not None:
            sel &= self.D_nu < delta
        if kind is not None:
            sel &= self.kind_nu == kind
        return lse(a[sel]) if sel.any() else -np.inf

    def logB(self, x, kind=None):
        a = self.logrho + logcosh(self.Delta * x)
        if kind is not None:
            a = a[self.kind == kind]
        return lse(a)

    def omega(self, x, delta):
        return float(np.exp(self.logF(x, delta) - self.logF(x)))

    def ratio(self, x):  # shear ratio r(x) = F(x-b)/F(x) in x = H - t notation, x >= b
        return float(np.exp(self.logF(x - self.b) - self.logF(x)))

    # ---- Theorem SQ ----
    def sq_cheb(self, r, delta, zlo=None, zhi=None):
        """Fixed rule: R = T_r(y(z))/T_r(y(z_delta)), y affine [zlo,zhi]->[-1,1]; ell = 1 (PROVED, z_delta < zlo)."""
        zlo = np.cosh(2 * self.m) if zlo is None else zlo
        zhi = np.cosh(2 * self.wmax) if zhi is None else zhi
        zd = np.cosh(delta)
        assert zd < zlo and 2 * r <= self.H - self.b
        y = lambda z: (2 * z - zlo - zhi) / (zhi - zlo)
        Tr = lambda yy: np.cosh(r * np.arccosh(np.abs(yy))) * np.where(np.abs(yy) >= 1, 1.0, 0.0) + \
            np.where(np.abs(yy) < 1, np.cos(r * np.arccos(np.clip(yy, -1, 1))), 0.0)
        z = np.cosh(self.D_nu)
        # log R^2 computed stably: |T_r(y)| for |y|>=1 via log cosh
        def logabsT(yy):
            out = np.empty_like(yy)
            big = np.abs(yy) >= 1
            out[big] = logcosh(r * np.arccosh(np.abs(yy[big])))
            out[~big] = np.log(np.abs(np.cos(r * np.arccos(yy[~big]))) + 1e-300)
            return out
        lR2 = 2 * (logabsT(y(z)) - logabsT(np.array([y(zd)]))[0])
        num = lse(self.logphi_nu + lR2)
        return float(np.exp(num - self.logF(0.0)))

    def sq_christoffel(self, r, delta, zlo=None, zhi=None, ngrid=4001, large_only=True):
        """Data rule: minimise int R^2 dnu_fit s.t. R(z_delta)=1, degree r; then exact ell on [1, z_delta].
        large_only: nu_fit = nu restricted to Delta >= delta (kernel polynomial; its zeros lie in the hull of that
        support, i.e. > z_delta, so ell = 1).  The bound itself always uses the FULL nu (Theorem SQ)."""
        zlo = np.cosh(2 * self.m) if zlo is None else zlo
        zhi = np.cosh(2 * self.wmax) if zhi is None else zhi
        zd = np.cosh(delta)
        assert 2 * r <= self.H - self.b
        y = lambda z: (2 * z - zlo - zhi) / (zhi - zlo)
        z = np.cosh(self.D_nu)
        lw = self.logphi_nu - np.max(self.logphi_nu)
        keep = lw > -700
        if large_only:
            keep &= self.D_nu >= delta
        # merge (numerically) coincident atoms for the fit
        zk, inv = np.unique(np.round(y(z[keep]), 12), return_inverse=True)
        wk = np.zeros_like(zk)
        np.add.at(wk, inv, np.exp(lw[keep]))
        if len(zk) <= r:   # Prop AT case: nodes at every fitted atom (all > z_delta), ell = 1
            c = Ch.chebfromroots(zk)
            c = c / Ch.chebval(y(zd), c)
            r = len(zk)
            A = None
        else:
            A = Ch.chebvander(zk, r) * np.sqrt(wk)[:, None]
        e = Ch.chebvander(np.array([y(zd)]), r)[0]
        if A is not None:
            c = self._kernel(A, e)
        return self._sq_from_c(c, y, zd, ngrid)

    def _kernel(self, A, e):
        # scale columns for conditioning
        sc = np.maximum(np.abs(e), 1.0)
        Q, Rm = np.linalg.qr(A / sc)
        # minimise |Rm u|^2 s.t. (e/sc).u = 1 :  u = Rm^{-1} v, v = Rm^{-T}(e/sc) / |Rm^{-T}(e/sc)|^2
        g = np.linalg.solve(Rm.T, e / sc)
        v = g / np.dot(g, g)
        u = np.linalg.solve(Rm, v)
        return u / sc

    def _sq_from_c(self, c, y, zd, ngrid):
        z = np.cosh(self.D_nu)
        roots = Ch.chebroots(c)
        if np.all(np.abs(np.imag(roots)) < 1e-12) and np.all(np.real(roots) > zd_y(y, zd)):
            # product form R = prod (y - y_i)/(y_delta - y_i): every factor >= 1 on [1, z_delta] => ell = 1 (Cor SQ-f)
            yi = np.real(roots)
            yy, yd = y(z), y(zd)
            lR2 = np.zeros_like(z)
            for v in yi:
                with np.errstate(divide='ignore'):
                    lR2 += 2 * (np.log(np.abs(yy - v)) - np.log(v - yd))
            num = lse(self.logphi_nu + lR2)
            return float(np.exp(num - self.logF(0.0))), c
        # general case: exact ell = min R^2 on [1, zd]: endpoints + critical points of R in y
        ya, yb = y(1.0), y(zd)
        crit = Ch.chebroots(Ch.chebder(c))
        crit = crit[np.isreal(crit)].real
        crit = crit[(crit > ya) & (crit < yb)]
        roots = Ch.chebroots(c)
        roots = roots[np.isreal(roots)].real
        if np.any((roots >= ya) & (roots <= yb)):
            return np.inf, c
        pts = np.concatenate([[ya, yb], crit, np.linspace(ya, yb, ngrid)])
        ell = np.min(Ch.chebval(pts, c) ** 2)
        Rz = Ch.chebval(y(z), c)
        with np.errstate(divide='ignore'):
            lR2 = np.log(Rz ** 2)
        num = lse(self.logphi_nu + lR2)
        return float(np.exp(num - self.logF(0.0)) / ell), c
