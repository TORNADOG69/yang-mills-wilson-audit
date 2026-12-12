"""Finite checks for the signed Wilson line-pressure estimate. No Monte Carlo."""
from itertools import combinations, product

import numpy as np
from scipy.linalg import cho_factor, cho_solve, eigvalsh


def check_reflections():
    # Spatial direction 0, reflected copies of the edge (1,1,1) -> (2,1,1).
    side = 16
    cells = range(side // 4)
    starts = set()
    for cell in product(cells, repeat=3):
        start = tuple(4 * k + (1 if k % 2 == 0 else 3 - (i == 0))
                      for i, k in enumerate(cell))
        starts.add(start)
    assert len(starts) == side**3 // 64
    for axis, plane in product(range(3), range(0, side, 4)):
        images = set()
        for start in starts:
            image = list(start)
            image[axis] = (2 * plane - start[axis] - (axis == 0)) % side
            images.add(tuple(image))
        assert images == starts
    for x, extent in product(range(side), (0, 1)):
        assert any(0 < (x - shift) % 8 < 8 - extent for shift in (0, 4))
    print("Reflected lines and strict-interior cell shifts checked.")


def open_curl(b):
    def shift(x, i):
        return tuple(a + (k == i) for k, a in enumerate(x))

    vertices = list(product(range(b), repeat=4))
    edges = [(x, i) for x in vertices for i in range(4)
             if x[i] < b - 1 and any(x[:i])]
    assert len(edges) == 4 * (b - 1) * b**3 - b**4 + 1
    index = {edge: j for j, edge in enumerate(edges)}
    rows, marked = [], []
    for x in vertices:
        for i, j in combinations(range(4), 2):
            if x[i] == b - 1 or x[j] == b - 1:
                continue
            row = np.zeros(len(edges))
            for edge, sign in (((x, i), 1), ((shift(x, i), j), 1),
                               ((shift(x, j), i), -1), ((x, j), -1)):
                if edge in index:
                    row[index[edge]] = sign
            rows.append(row)
            marked.append((i, j) == (0, 3) and x[:3] == (1, 1, 1))
    boundary = [k for k, (x, i) in enumerate(edges)
                if any(a in (0, b - 1) for a in x + shift(x, i))]
    return np.array(rows), np.array(marked), boundary


def check_gaussian():
    # One real component of the internal box. beta cancels from the ratios.
    b = 3
    curl, marked, boundary = open_curl(b)
    base = curl.T @ curl
    source = curl[marked].T @ curl[marked]
    n = len(base)
    assert marked.sum() == b - 1
    penalties = np.zeros(n)
    penalties[boundary] = 1
    for t in (-0.5, 0.0, 0.5):
        precision = base - t * source
        factor = cho_factor(precision)
        cov = cho_solve(factor, np.eye(n))
        modes = eigvalsh(source, precision)
        assert modes.min() > -1e-10 and modes.max() <= 2 + 1e-10
        curvature = 3 * (modes @ modes) / (2 * b**4)
        assert 0 < curvature <= 24
        log_ratio = np.linalg.slogdet(precision + np.diag(penalties))[1]
        log_ratio -= np.linalg.slogdet(precision)[1]
        marginal = cov[np.ix_(boundary, boundary)]
        assert np.isclose(log_ratio, np.linalg.slogdet(np.eye(len(boundary)) + marginal)[1])
        assert log_ratio <= np.log1p(marginal.diagonal()).sum() + 1e-9
        assert cov.diagonal().max() <= 2 * (3 * b)**2
        print(f"t={t:+.1f}  Gaussian curvature/site={curvature:.7f}  "
              f"boundary log determinant={log_ratio:.6f}")


def check_periodic_trace():
    # Independent trace and spectral routes with an exact finite-period mean.
    step = np.array([[0.9, 0.15, 0.08], [0.15, 0.7, 0.1], [0.08, 0.1, 0.6]])
    q = np.array([[0.1, 1.2, 0.9], [1.2, 0.5, 0.6], [0.9, 0.6, 1.1]])
    period = 16
    powers = [np.linalg.matrix_power(step, j) for j in range(period + 1)]
    partition = np.trace(powers[period])
    mean = np.trace((q * step) @ powers[period - 1]) / partition
    centered = (q - mean) * step
    values, vectors = np.linalg.eigh(step)
    assert values.min() > 0
    entries = vectors.T @ centered @ vectors
    correlations = []
    for j in range(1, period):
        direct = np.trace(centered @ powers[j - 1] @ centered @ powers[period - j - 1])
        spectral = (values**(period - j - 1)) @ (entries**2) @ (values**(j - 1))
        assert np.isclose(direct, spectral)
        correlations.append(direct / partition)
    assert min(correlations) >= 0
    assert np.all(np.diff(correlations[:period // 2]) <= 0)
    same = np.trace(((q - mean)**2 * step) @ powers[period - 1]) / partition
    for n in (2, 4, 8):
        variance = (n * same + 2 * sum((n - j) * correlations[j - 1]
                                       for j in range(1, n))) / n**2
        assert variance >= (1 - 1 / n) * correlations[n - 1]
        for t in (-0.25, 0.25):
            tilted = step * np.exp(t * (q - mean))
            short = np.trace(np.linalg.matrix_power(tilted, n) @ powers[period - n])
            full = np.trace(np.linalg.matrix_power(tilted, period))
            assert np.log(short / partition) / n <= np.log(full / partition) / period + 1e-12
    print(f"Toy periodic mean={mean:.8f}, midpoint covariance={correlations[7]:.8f}")


def check_pressure_obstruction():
    plus, minus = np.array([[1, 1], [1, -1]]) / np.sqrt(2)
    state = (np.kron(plus, minus) + np.kron(minus, minus)) / np.sqrt(2)
    assert abs(state @ np.kron(plus, plus)) < 1e-14
    for d in (1e-2, 1e-4, 1e-6):
        c = 1 - d / 2
        step = np.array([[c, d / 2], [d / 2, c]])
        energy = state @ (np.eye(4) - np.kron(step, step)) @ state
        slope = np.kron(c * np.sqrt(d) * np.diag([1, -1]), step)
        ratio = state @ slope @ state / energy
        assert np.isclose(ratio, 2 * c * (1 - d) * np.sqrt(d) / (3 * d - d**2))
        for t in np.linspace(-1, 1, 41):
            tilted = step.copy()
            np.fill_diagonal(tilted, c * np.exp(t * np.sqrt(d) * np.array([1, -1])))
            assert eigvalsh(tilted)[-1] <= 1 + 3 * t**2 + 1e-12
        print(f"toy d={d:g}  excited quotient={ratio:.6f}")


if __name__ == "__main__":
    check_reflections()
    check_gaussian()
    check_periodic_trace()
    check_pressure_obstruction()
