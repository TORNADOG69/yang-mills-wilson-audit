"""Finite checks for the Wilson winding and signed-zero notes.

Run with Python 3, NumPy and SciPy. No simulated 4D spectrum or
continuum mass estimate. The SU(2) truncation uses two disjoint squares.
"""
from itertools import product
import numpy as np
from scipy.special import ive


def close(x, y, tol=2.e-11):
    np.testing.assert_allclose(x, y, rtol=tol, atol=tol)


def geometry(length):
    """Enumerate unoriented four-cycles and check the shift character."""
    moves = np.vstack([np.eye(3, dtype=int), -np.eye(3, dtype=int)])
    cycles = set()
    for path in product(range(6), repeat=4):
        p = np.cumsum(moves[list(path)], axis=0) % length
        if np.any(p[-1]) or len(set(map(tuple, p))) != 4:
            continue
        for offset in product(range(length), repeat=3):
            cycles.add(frozenset(map(tuple, (p+offset) % length)))
    assert len(cycles) == 3 * length**3
    for dx in range(1, length):
        for face in cycles:
            shifted = frozenset(((x+dx) % length, y, z) for x, y, z in face)
            assert shifted in cycles and shifted != face


def two_squares(beta, spin_label, length):
    """Gauge-invariant character basis m=0,...,spin_label on each square.

    Traces of two identical independent factors give ordinary closure.
    Exchanging them in the time closure joins the traces. C is the spatial
    Wilson multiplication compressed to these characters, scaled by exp(-B).
    Each nonzero character has four equal link spins by the bivalent rule.
    """
    j = np.arange(spin_label+1)
    c = ive(abs(j[:, None]-j), beta) - ive(j[:, None]+j+2, beta)
    electric = (ive(j+1, beta)/ive(1, beta))**4
    base = np.zeros_like(c)
    base[0] = c[0]
    step = electric[:, None] * c
    step[0] = 0.
    # Matrix polynomial in u=y^4. Trace powers via cyclicity of the sandwich.
    power = np.eye(len(j))[None, :, :]
    for _ in range(length):
        new = np.zeros((len(power)+1, len(j), len(j)))
        new[:-1] += power @ base
        new[1:] += power @ step
        power = new
    tr = power.trace(axis1=1, axis2=2)
    ordinary = np.convolve(tr, tr)
    swapped = np.zeros(2*length+1)
    for i, a in enumerate(power):
        for k, b in enumerate(power):
            swapped[i+k] += np.trace(a @ b)
    difference = ordinary-swapped
    close(difference[:length]/ordinary[0], 0.)
    # The coefficient of u^L is twice the Lth trace power of the leading
    # exterior-square block on the pairs (0,m). Compute it independently.
    schur = c[0, 0]*c[1:, 1:] - np.outer(c[1:, 0], c[0, 1:])
    lead = 2*np.trace(np.linalg.matrix_power(electric[1:, None]*schur, length))
    assert lead > 0.
    close(difference[length]/lead, 1., 1.e-8)
    # Direct quadrature of Wilson multiplication and the complete trace.
    t = np.pi*np.arange(1, 257)/257
    samples = np.sin((j[:, None]+1)*t) * np.exp(.5*beta*(np.cos(t)-1))
    close(c, 2/257*samples @ samples.T)
    for y in (.6, .9, 1.):
        diag = np.sqrt(electric)
        diag[1:] *= y**2
        eig = np.linalg.eigvalsh(diag[:, None]*c*diag)
        close(np.polyval(ordinary[::-1], y**4)/(eig**length).sum()**2, 1.)
        close(np.polyval(swapped[::-1], y**4)/(eig**(2*length)).sum(), 1.)
    return difference.sum()/ordinary.sum(), lead/ordinary[0]


def signed_potential(roots, signs, order, a):
    """Use exactly the inverse-map branch and open disk of the note."""
    q = np.exp(-a)
    r = 1-q
    zeta = -np.expm1(-a*roots)
    keep = (abs(a*roots.imag) < np.pi/2) & (abs(zeta) < 1-q/4)
    ratio = r/zeta[keep]
    poly = np.zeros_like(ratio)
    for j in range(order-1, 0, -1):
        poly = ratio*(poly+1/j)
    psi = np.log(abs(1-ratio)) + poly.real
    return np.sum(signs[keep]*psi), int(keep.sum())


def winding_pair(length, period, rate):
    """Use the two explicit positive tensor factors in the obstruction."""
    m, k = 3*length**3, 4*length
    j = 3*length**4-k
    delta = np.exp(-rate*period)
    x = delta/(period-(period-1)*delta)
    roots, signs = [], []
    for degree, size, weight in [(k, m, .5**length), (j, period, x)]:
        for sign, scale, offset in [(1, weight, 0), (-1, (size-1)*weight, 1)]:
            angles = np.pi*(2*np.arange(degree)+offset)/degree
            roots.append(np.exp(-np.log(scale)/degree + 1j*angles))
            signs.append(np.full(degree, sign))
    roots, signs = np.concatenate(roots), np.concatenate(signs)
    # The two closures agree through degree k-1 at zero.
    for order in (1, k//2, k-1):
        close(np.sum(signs * roots**(-order))/len(roots), 0.)
    value = (np.log1p(-.5**length) - np.log1p((m-1)*.5**length)
             + np.log1p(-delta))
    close(np.sum(signs*np.log(abs(1-1/roots))), value, 1.e-8)
    approx, count = signed_potential(roots, signs, k, 2.)
    error = abs(approx-value)
    print(f"L={length:2}, rate={rate:.5f}, local count={count}, "
          f"log ratio={value:.9f}, localized error={error:.3g}")
    return error


if __name__ == "__main__":
    for side in (5, 6, 8):
        geometry(side)
    print("four-cycle dimensions and shift characters passed")
    results = []
    for cutoff in (2, 4, 8, 16):
        results.append(two_squares(9., cutoff, 5))
        print(f"two squares m <= {cutoff}: deficit {results[-1][0]:.11g}, "
              f"leading ratio {results[-1][1]:.11g}")
    close(np.array(results[-1])/results[-2], 1., 5.e-8)
    for exponent in (1., 1/np.sqrt(3.)):
        errors = [winding_pair(side, 3, exponent) for side in (6, 9, 12, 15)]
        # Empirical regression thresholds for just these four finite sizes.
        assert max(errors) < .007 and errors[-1] < .00005
