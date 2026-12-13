"""Numerical diagnostics for the constrained Wilson one-loop note.

Uses NumPy and SciPy. Tests the full 45-coordinate flat symbol for one
color and a nonlinear one-coordinate conditional slice of the pivot chart.
The quadrature is a slice check only, not a full interacting integral.
"""
from itertools import product
import numpy as np
from scipy.integrate import quad

axes = range(4)
sites = list(product(range(2), repeat=4))
edges = [(r, i) for r in sites for i in axes]
pairs = [(i, j) for i in axes for j in axes if i < j]


def tree(r, i):
    return not r[i] and not any(r[i+1:])


def pivot(r, i):
    return r[i] and sum(r) == 1


def flip(r, i):
    return tuple(1-x if j == i else x for j, x in enumerate(r))


def flat_symbol(k):
    phase = np.exp(1j*k)
    basis = np.eye(49, dtype=complex)
    independent = [e for e in edges if not tree(*e) and not pivot(*e)]
    assert len(independent) == 45
    a = {e: np.zeros(49, dtype=complex) for e in edges}
    for idx, (r, i) in enumerate(independent):
        a[r, i] = basis[idx] + r[i]*basis[45+i]
    for i in axes:
        p, = [r for r in sites if pivot(r, i)]
        inside = sum(a[r, i] for r in sites if not r[i])
        crossing = sum(a[r, i] for r in sites if r[i])
        # The two offsets with the same transverse coordinates traverse
        # the crossing twice in total and each internal neighbor once.
        a[p, i] = 8*basis[45+i]-crossing-(1+phase[i])*inside/2
        avg = sum(a[r, i]+phase[i]**r[i]*a[flip(r, i), i]
                  for r in sites)/16
        assert np.max(abs(avg-basis[45+i])) < 1.e-14
    curl = np.stack([a[r, i]+phase[i]**r[i]*a[flip(r, i), j]
                     - a[r, j]-phase[j]**r[j]*a[flip(r, j), i]
                     for r in sites for i, j in pairs])
    h = curl.conj().T @ curl
    fiber = h[:45, :45]
    mixed = h[:45, 45:]
    effective = h[45:, 45:] - mixed.conj().T @ np.linalg.solve(fiber, mixed)
    q = phase - 1
    coarse = np.stack([q[i]*basis[45+j, 45:]-q[j]*basis[45+i, 45:]
                       for i, j in pairs])
    gram = coarse.conj().T @ coarse
    # The free Schur estimates of #62 with unnormalized link sums.
    assert np.linalg.eigvalsh(effective-gram).min() > -2.e-10
    assert np.linalg.eigvalsh((np.pi/2)**12*gram-effective).min() > -2.e-10
    assert np.linalg.norm(effective @ q) < 1.e-9
    return fiber


def symbols():
    rng = np.random.default_rng(9179)
    points = [np.pi*np.array(r) for r in sites]
    points.extend(rng.uniform(-np.pi, np.pi, (60, 4)))
    smallest = min(np.linalg.eigvalsh(flat_symbol(k))[0] for k in points)
    print("Sampled flat fiber floor", smallest)
    assert smallest > 1/(45*24**2*9)
    k = np.array([.5, -.7, 1.2, .25])

    def derivatives(h):
        A, B, C = [flat_symbol(k+t*np.eye(4)[0]) for t in (-h, 0, h)]
        g = np.linalg.inv(B)
        d = (C-A)/(2*h)
        dd = (C-2*B+A)/(h*h)
        analytic = .5*np.trace(g @ dd - g @ d @ g @ d).real
        la, lb, lc = [np.linalg.slogdet(x)[1] for x in (A, B, C)]
        numeric = .5*(lc-2*lb+la)/(h*h)
        return np.array([analytic, numeric])
    richardson = (4*derivatives(.005)-derivatives(.01))/3
    print("Trace identity and log determinant", richardson)
    assert abs(np.diff(richardson)[0]) < 2.e-6


def slice_action(v, z):
    # One coarse link exp(i v) from the origin along axis 0.
    # Only its crossing with all transverse offsets 1 has a free z.
    # The pivot has offset -z by the positive sheet formula.
    a = np.zeros((6,)*4+(4,))
    a[1, :2, :2, :2, 0] = v
    a[1, 1, 1, 1, 0] += z
    a[1, 0, 0, 0, 0] -= z
    m = np.exp(1j*a[1, :2, :2, :2, 0]).sum()
    assert abs(m-(6+2*np.cos(z))*np.exp(1j*v)) < 1.e-13
    energy = 0.
    for i, j in pairs:
        x, y = a[..., i], a[..., j]
        curl = x + np.roll(y, -1, axis=i) - y - np.roll(x, -1, axis=j)
        energy += (1-np.cos(curl)).sum()
    # 24 corner faces, six internal transverse differences changed.
    assert abs(energy-24*(1-np.cos(v))-6*(1+np.cos(v))*(1-np.cos(z))) < 1.e-12


def slice_error(v, beta):
    # Condition all other chart coordinates to zero in their Lebesgue
    # density. Retain the three-dimensional Haar and pivot Jacobians.
    h = 6*(1+np.cos(v))
    def moment(j):
        def integrand(z):
            e = 2*np.sin(z/2)**2
            jac = np.sinc(z/np.pi)**2 * (6+2*np.cos(z))**3/np.cos(z)
            return jac*np.exp(-beta*h*e)*(beta*e)**j
        return quad(integrand, -.18, .18, epsabs=1.e-12, epsrel=1.e-12)[0]
    z0, z1, z2 = [moment(i) for i in range(3)]
    first = -6*np.sin(v)
    second = -6*np.cos(v)
    measured = np.array([first*z1/z0, second*z1/z0-first**2*(z2/z0-(z1/z0)**2)])
    predicted = .5*np.array([first/h, second/h-(first/h)**2])
    return np.max(abs(measured-predicted))


if __name__ == "__main__":
    symbols()
    for v in (.02, .3):
        for z in (-.14, 0., .12):
            slice_action(v, z)
        scaled = np.array([beta*slice_error(v, beta)
                           for beta in (200, 400, 800, 1600)])
        print("beta times slice derivative error", v, scaled)
        assert scaled.max() < .1 and scaled.max()/scaled.min() < 1.03
