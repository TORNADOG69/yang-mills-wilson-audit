"""Numerical diagnostics for the stress transfer and free scalar obstruction.

Run with Python 3, NumPy and SciPy. No Wilson spectral input is estimated.
"""
import numpy as np
from scipy.integrate import quad
from scipy.special import iv, kv


def slit_check():
    # Check the finite boundary, the large-circle bound, and a near extremizer.
    for a in (0.4, 3., 25., 500.):
        for radius in (0.1, 1., 12.):
            z = np.r_[np.linspace(-radius, radius, 501) + 1j*a,
                      radius + 1j*a*np.geomspace(1., 1.e3, 400)]
            u = np.sqrt(a*a + z*z).real
            assert u.max() <= np.sqrt(radius**2 + a*radius) + 1.e-10
            length = 70*(a + radius)
            z = length*np.exp(1j*np.linspace(0, 2*np.pi, 1001))
            err = np.abs(np.sqrt(a*a+z*z).real - np.abs(z.real))
            assert err.max() <= a*a/length + 1.e-10
            # exp(-M sqrt((a+1)^2+z^2)) has no cuts in D and decays
            # with real exponent M(a+1) at zero. A larger universal
            # leading exponent than Ma is impossible as a grows.
            x = np.linspace(-5*a, 5*a, 157)
            z = x + 1j*np.linspace(-a, a, 103)[:, None]
            assert np.min(np.sqrt((a+1)**2+z*z).real - np.abs(x)) >= -1.e-10
    print("Slit boundary and large circle checks passed")


def radial_check():
    # At fixed radius, sample the first two coordinates of a uniform
    # direction on S^3. These are uniform on the unit disk.
    nodes, weights = np.polynomial.legendre.leggauss(60)
    r = (1+nodes[:, None])/2
    theta = 2*np.pi*np.arange(128)/128
    errors = []
    for E, p in [(0., 0.), (1., 1.), (4., 0.), (9., 7.), (12., 11.99)]:
        for rho in (0.05, 0.13, 0.25):
            integrand = np.exp(rho*r*(-E*np.cos(theta) + 1j*p*np.sin(theta)))
            avg = np.sum(weights[:, None]*r*integrand)/len(theta)
            z = rho*np.sqrt(E**2-p**2)
            target = 2*iv(1, z)/z if z else 1.
            errors.append(abs(avg-target))
            assert avg.real >= 1.-1.e-12
    assert max(errors) < 1.e-11
    print("Max radial multiplier error", max(errors))


def radial_kernel(m, r):
    if m == 0:
        g = 1/(4*np.pi**2*r**2)
        d = -2*g/r
    else:
        g = m*kv(1, m*r)/(4*np.pi**2*r)
        d = -m*m*kv(2, m*r)/(4*np.pi**2*r)
    return g, d, m*m*g - 3*d/r


def check_flux(m, distance, radius):
    # Stress insertion on a sphere enclosing the upper point only.
    # Work in its time-radial plane. Compute the full 4D Laplacian
    # separately to include both suppressed angular directions.
    e = np.array([1., 0.])

    def data(y):
        r = np.linalg.norm(y)
        n = y/r
        g, d, dd = radial_kernel(m, r)
        hess = (dd-d/r)*np.outer(n, n) + np.eye(2)*d/r
        return g, d*n, hess

    def integrand(angle):
        n = np.array([np.cos(angle), np.sin(angle)])
        g, d, h = data(radius*n)
        G, D, H = data(radius*n + distance*e)
        mixed = np.outer(d, D) + np.outer(D, d)
        lap = 2*(d @ D + m*m*g*G)
        canonical = mixed - np.eye(2)*lap/2
        improvement = (np.eye(2)*lap - h*G - H*g - mixed)/3
        flux = -n @ (canonical + improvement) @ e
        return 4*np.pi*radius**3*np.sin(angle)**2*flux

    target = radial_kernel(m, distance)[1]
    result, _ = quad(integrand, 0, np.pi, epsabs=abs(target)*1.e-12,
                     epsrel=1.e-12)
    return abs(result/target - 1.)


def main():
    slit_check()
    radial_check()
    errors = [check_flux(m, L, f*L)
              for m in (0., .3, 1.5)
              for L in (0.7, 3., 6.)
              for f in (.12, .4, .82)]
    assert max(errors) < 1.e-9
    print("Max relative Ward flux error", max(errors))
    # Check the gapless heat formula by integrating its positive measure.
    for s in (0., 3., 100.):
        val, _ = quad(lambda p: p*np.exp(-(2+s)*p), 0, np.inf, epsabs=1.e-14)
        assert abs(val*(2+s)**2 - 1.) < 1.e-10
    print("Massless heat integral passed")


if __name__ == "__main__":
    main()
