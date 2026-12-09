"""Numerical cross-checks for the centered-link and periodic-trace notes.

Run from the repository root with python check_centered_link_norm_20261209.py.
Requires NumPy and SciPy. The spin samples do not bound a discarded tail.
"""

import math

import numpy as np
from scipy.integrate import quad
from scipy.special import ive


def haar_integral(beta, spin_label, deficit_power):
    """Integral with the normalized character and a stable unnormalized density."""
    order = spin_label + 1

    def integrand(theta):
        deficit = 2 * math.sin(theta / 2) ** 2
        return (math.exp(-beta * deficit) * math.sin(theta)
                * math.sin(order * theta) / order * deficit ** deficit_power)

    return quad(integrand, 0, math.pi, epsabs=1e-14, epsrel=2e-12)[0]


def cylinder_checks():
    smallest_deficit_multiplier = 0
    for beta in (1, 4, 16, 64):
        z = haar_integral(beta, 0, 0)
        r = ive(2, beta) / ive(1, beta)
        assert abs(haar_integral(beta, 0, 1) / z - (1 - r)) < 1e-12
        for m in (0, 1, 2, 5, 10, 16):
            q = ive(m + 1, beta) / ive(1, beta)
            score = m / beta + ive(m + 2, beta) / ive(m + 1, beta) - r
            deficit = haar_integral(beta, m, 1) / z
            smallest_deficit_multiplier = min(smallest_deficit_multiplier, deficit)
            assert abs(haar_integral(beta, m, 0) / z - q) < 2e-12
            assert abs((1 - r) * q - deficit - q * score) < 2e-12
            assert abs(deficit) <= (1 - r) + 2e-12
            for n_links in (1, 4):
                response = q ** n_links * score
                assert -2e-12 <= response <= 2 * (1 - r) + 2e-12
    assert smallest_deficit_multiplier < -1e-3  # a positive kernel need not be PSD
    print("Cylinder Haar/character identities passed. Minimum sampled deficit"
          f" multiplier {smallest_deficit_multiplier:.7f}.")

    # k=1, N=2, m+1 exactly sqrt(beta). Derivative is at fixed m.
    limit = math.exp(-1) / 2
    for order in (16, 32, 64, 128):
        beta = order ** 2
        q = ive(order, beta) / ive(1, beta)
        r = ive(2, beta) / ive(1, beta)
        score = (order - 1) / beta + ive(order + 1, beta) / ive(order, beta) - r
        scaled = beta * q ** 2 * score
        print(f"beta={beta:5d}  beta times cylinder response={scaled:.8f}")
    assert abs(scaled - limit) < 1e-4


def conditional_star_check():
    # Differentiate the orbit integral in one coupling, keeping its five
    # neighbors fixed. Direct Haar quadrature also covers a zero source.
    axes = np.eye(4)
    aligned = np.repeat(axes[:1], 6, axis=0)
    tilted = np.vstack((axes[:3], -axes[[3, 1, 2]]))
    cancelling = np.vstack((axes[:3], -axes[:3]))
    for vectors in (aligned, tilted, cancelling):
        source = 4 * vectors.sum(axis=0)
        length = np.linalg.norm(source)
        expected = (ive(2, length) / ive(1, length) * (vectors[0] @ source) / length
                    if length else 0.0)

        def log_integral(shift):
            size = np.linalg.norm(source + shift * vectors[0])
            return size + math.log(haar_integral(size, 0, 0))

        step = 1e-4
        numerical = (log_integral(step) - log_integral(-step)) / (2 * step)
        assert abs(numerical - expected) < 2e-9
        assert abs(expected) <= ive(2, 24) / ive(1, 24) + 1e-14
    print("Six-link orbit scores agree with finite differences of the Haar integral.")


def near_crossing_check():
    # The earlier abstract three-state obstruction at beta=2.
    beta = 2
    q = ive(2, beta) / ive(1, beta)
    qp = 1 - q * q - 3 * q / beta
    block = np.array([[1 + q, 1 - q], [1 - q, 1 + q]]) / 2
    kernel = np.eye(3)
    kernel[1:, 1:] = block
    difference = np.array([0, 1, -1])
    derivative = qp * np.outer(difference, difference) / 2
    weight = np.diag([1, 0.5])
    rho = np.linalg.eigvalsh(weight @ block @ weight)[-1]
    ratios = []
    for delta in (0.01, 0.001, 0.0001):
        eta = delta ** 2
        half = np.diag([math.sqrt(rho + delta), 1, 0.5])
        transfer = half @ ((1 - eta) * kernel + eta * np.ones((3, 3)) / 3) @ half
        dtransfer = (1 - eta) * half @ derivative @ half
        values, states = np.linalg.eigh(transfer)
        slopes = np.diag(states.T @ dtransfer @ states) / values
        contrast = slopes[-2] - slopes[-1]
        assert 0 < contrast < 1
        ratios.append(contrast / math.log(values[-1] / values[-2]))
    assert ratios[2] > 50 * ratios[0]
    print("Absolute contrast stays bounded. Contrast/energy ratios",
          ", ".join(f"{value:.3f}" for value in ratios))


def periodic_trace_check():
    t = 3
    target = -math.expm1(-t) / t
    for length in (16, 64, 256, 1024):
        levels = np.arange(1, length + 1, dtype=float) / length
        # exp(L)/ceil(exp(2L)); the rounded multiplicity is exact for small L.
        vacuum = (math.exp(length) / math.ceil(math.exp(2 * length))
                  if length < 300 else math.exp(-length))
        corr = (np.exp(-t * levels) + np.exp(-(length - t) * levels)).sum()
        corr /= vacuum + length + np.exp(-length * levels).sum()
        assert abs(corr - target) < 2 / length
    print(f"Periodic trace at L={length}, t={t}: {corr:.8f}; limit {target:.8f}.")


if __name__ == "__main__":
    cylinder_checks()
    conditional_star_check()
    near_crossing_check()
    periodic_trace_check()
