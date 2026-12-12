"""Finite consistency tests for the spatial frequency formula, 12 Dec 2026.

Run with Python 3 and NumPy. The toy transfer and the grid quadrature
check identities. Neither estimates a Wilson mass or verifies a limit.
"""
from itertools import product
import numpy as np


def check_close(a, b):
    np.testing.assert_allclose(a, b, rtol=2e-12, atol=2e-12)


def thermal_trace():
    period = 11
    q = np.exp(-1.)
    energy = np.array([0., .31, .31, 1., 1.42, 1.9])
    lam = np.exp(-energy)
    # Row j is the output state and column i the input state.
    x = lam[:, None] / lam[None, :]
    momenta = 2*np.pi/period * np.array([
        [0, 0, 0], [1, 0, 2], [1, 1, 1], [-3, 1, 1], [4, 2, 3], [3, -2, 1]])
    theta = momenta[:, None, :] - momenta[None, :, :]
    rng = np.random.default_rng(9179)
    w = rng.normal(size=x.shape) + 1j*rng.normal(size=x.shape)
    zpart = np.sum(lam**period)
    weights = lam[None, :]**(period-2) * abs(w)**2 / zpart
    factor = (1-x)*(x-q)
    assert np.all(factor[x > 1] < 0)
    assert np.all(factor[(x > q) & (x < 1)] > 0)
    assert np.all(factor[x < q] < 0)
    check_close(factor[x == 1], 0.)
    check_close(factor[3, 0], 0.)

    def translated(z):
        u = np.diag(np.exp(1j*(momenta @ z)))
        return u @ w @ u.conj().T

    def pairing(s, left, right):
        return np.trace(np.diag(lam**(period-2-s)) @ left.conj().T
                        @ np.diag(lam**s) @ right) / zpart

    for z in ([0, 0, 0], [1, -2, 3], [-1, 1, 0]):
        for s in range(6):
            check_close(pairing(s, w, translated(z)),
                        np.sum(weights * x**s * np.exp(1j*(theta @ z))))
    for r in (1, 2, 4):
        shifts = list(product(range(r), repeat=3))
        slabs = np.array([translated(z) for z in shifts])
        samples = []
        # A grid larger than the degree integrates the unclipped form exactly.
        for k in product(2*np.pi*np.arange(5)/5, repeat=3):
            phase = np.exp(-1j*(np.asarray(shifts) @ k))
            wk = np.einsum('z,zji->ji', phase, slabs)/r**1.5
            c0, c1, c2 = [pairing(s, wk, wk) for s in range(3)]
            signed = (1+q)*c1-c2-q*c0
            one_d = abs(np.exp(1j*(theta-k)[..., None]*np.arange(r)).sum(-1))**2/r
            check_close(signed, np.sum(weights * factor * one_d.prod(-1)))
            samples.append(signed)
        check_close(np.mean(samples), np.sum(weights * factor))
    print("thermal moments, signs, modulation and spatial average passed")


def annulus(n, threshold=2., mass=1., inner=.4):
    radius = np.sqrt(threshold**2 - mass**2)
    # Exclude a thin outer layer and the zero-momentum region.
    outer = radius - .05
    k = 2*np.pi*np.fft.fftfreq(n)
    p2 = k[:, None, None]**2 + k[None, :, None]**2 + k[None, None, :]**2
    energy = np.sqrt(p2 + mass**2)
    f = (1-np.exp(-energy)) * (np.exp(-energy)-np.exp(-threshold))
    mask = (inner**2 <= p2) & (p2 <= outer**2)
    assert np.all(f[mask] > 0)
    v = np.zeros_like(f)
    v[mask] = f[mask]**(-.5)
    density = f*v**2
    check_close(density, mask.astype(float))
    fraction = mask.mean()
    # The union of the grid cells lies between these concentric shells.
    d = np.sqrt(3.)*np.pi/n
    assert d < inner < outer - 2*d and outer + d < np.pi

    def volume(a, b):
        return (b**3 - a**3)/(6*np.pi**2)

    assert volume(inner+d, outer-d) <= fraction <= volume(inner-d, outer+d)
    spectrum = np.fft.rfftn(density)
    for r in (1, 3, 16, n//2):
        kernel = abs(np.exp(1j*k[:, None]*np.arange(r)).sum(-1))**2/r
        check_close(kernel.mean(), 1.)
        ft = np.fft.fft(kernel)/n
        conv = np.fft.irfftn(spectrum * ft[:, None, None] * ft[None, :, None]
                             * ft[None, None, :n//2+1], s=density.shape,
                             axes=(0, 1, 2))
        assert conv.min() >= -2e-12 and conv.max() <= 1. + 2e-12
        check_close(np.clip(conv, 0., 1.).mean(), fraction)
    print(f"n={n}, clipped mean {fraction:.8f}, shell {volume(inner, outer):.8f}, "
          f"full ball {volume(0., radius):.8f}")


if __name__ == "__main__":
    thermal_trace()
    for size in (48, 80, 112):
        annulus(size)
