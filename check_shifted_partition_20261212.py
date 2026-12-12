"""Finite checks for the shifted partition notes, 12 Dec 2026.

Run with Python 3 and NumPy. No Wilson thermodynamic estimate is computed.
"""
import numpy as np


def close(x, y):
    np.testing.assert_allclose(x, y, rtol=3e-11, atol=3e-11)


def bounded(x, y):
    if x > y + 2e-12 * max(1., abs(y)):
        raise AssertionError((x, y))


def trace_estimates():
    rng = np.random.default_rng(9179)
    for period in (13, 16, 31):
        for width in (1, 2):
            energy = np.array([0., .01, .01, .09, .21, .24, .71, 1.5, 2.])
            lam = np.exp(-energy)
            theta = 2*np.pi*np.array([0, 2, -2, 0, -3, 3, 0, 0, 0])/period
            z = np.exp(1j*theta)
            u = np.diag(z)
            norm = sum(lam**period)
            pi = lam**period/norm
            deficit = (1-np.trace(np.diag(pi) @ u)).real
            close(2*deficit, pi @ abs(1-z)**2)
            half = np.diag(lam**(period/2))
            close(deficit, np.linalg.norm(half-half@u)**2/(2*norm))
            for trial in range(9):
                w = rng.normal(size=(9, 9)) + 1j*rng.normal(size=(9, 9))
                if trial == 0:  # all input columns feed one output
                    w[1:, :] = 0.
                if trial == 1:
                    w = np.diag(w.diagonal())
                b = w.conj().T @ w
                fourth = np.trace(np.diag(lam**(period-4*width)) @ b @ b).real/norm
                v2 = abs(w)**2/lam[None, :]**(2*width)
                bounded(pi @ v2.sum(axis=0)**2, fourth)
                bounded(sum((v2 @ np.sqrt(pi))**2), fourth)
                diag = w.diagonal()/lam**width
                for t in (1, 3):
                    long_trace = np.trace(np.diag(lam**(period-2*width-t))
                                          @ w.conj().T @ np.diag(lam**t) @ w)
                    bounded(pi @ abs(diag)**2, long_trace.real/norm)
                diff = u @ w @ u.conj().T - w
                weights = v2*pi[None, :]*abs(z[:, None]-z[None, :])**2
                delta = energy[:, None]-energy[None, :]

                def c(n):
                    mat = np.diag(lam**(period-2*width-n)) @ diff.conj().T
                    val = np.trace(mat @ np.diag(lam**n) @ diff)/norm
                    close(val, np.sum(weights*np.exp(-n*delta)))
                    return val.real

                for m in (.03, .22, .5):
                    r = weights[delta < m].sum()
                    bounded(r, 2*(1+np.exp(period*m/2))*np.sqrt(8*deficit*fourth))
                    for n in (1, 2, 3):
                        bounded(c(n), np.exp(-n*m)*c(0)+np.sqrt(r*c(2*n)))
    print("thermal diagonal, incoming/outgoing fourth moments and shifted trace passed")


def log_determinant(period, refinement, shift):
    # Construct the full real four-dimensional nearest-neighbor quadratic form.
    length = period*refinement
    sites = np.arange(length**4).reshape((length,)*4)
    lap = np.eye(sites.size)*(1/np.log(period))**2
    for axis in range(4):
        neighbors = np.roll(sites, -1, axis=axis)
        if axis == 0:
            neighbors[-1] = np.roll(sites[0], -shift*refinement, axis=0)
        a, b = sites.ravel(), neighbors.ravel()
        lap[a, a] += 2*refinement**2
        lap[a, b] -= refinement**2
        lap[b, a] -= refinement**2
    sign, val = np.linalg.slogdet(lap)
    assert sign == 1.
    return val


def finite_product(period, refinement):
    k = 2*np.pi*refinement*np.fft.fftfreq(period*refinement)
    e = (2*refinement*np.sin(k/(2*refinement)))**2
    omega2 = (1/np.log(period))**2 + e[:, None, None]+e[None, :, None]+e[None, None, :]
    u = np.exp(-period*2*refinement*np.arcsinh(np.sqrt(omega2)/(2*refinement)))
    return .5*np.log1p(2*u*(1-np.cos(k[:, None, None]))/(1-u)**2).sum()


def scalar():
    for period, refinement in ((3, 1), (4, 1), (3, 2)):
        b = (log_determinant(period, refinement, 1)
             - log_determinant(period, refinement, 0))/2
        close(b, finite_product(period, refinement))
        print(f"P={period}, N={refinement}, finite shifted deficit={-np.expm1(-b):.10g}")


if __name__ == "__main__":
    trace_estimates()
    scalar()
