"""NumPy tests for Wilson-Net-Coarea-2026-12-20. Finite diagnostics only."""
from fractions import Fraction as F
from itertools import product
import numpy as np

unit = np.eye(4, dtype=int)
offsets = list(product(range(2), repeat=4))


def step(x):
    # Commuting background on the third color axis. A left increment in
    # colors 1,2 is represented by one complex number. Ad(exp(tT)) rotates
    # it by 2t. Derivatives are NOT restricted to commuting increments.
    L = x.shape[0]
    origins = 2*np.indices((L//2,)*4).reshape(4, -1).T
    out = np.zeros((len(origins), 4))
    tape = []
    for mu in range(4):
        paths, angles = [], []
        for bits in offsets:
            head = [j for j in range(4) if bits[j]]
            steps = ([(j, 1) for j in head] + [(mu, 1)]*2
                     + [(j, -1) for j in reversed(head)])
            loc = origins.copy()
            prefix = np.zeros(len(origins))
            terms = []
            for j, sign in steps:
                if sign < 0:
                    loc -= unit[j]
                index = (*tuple((loc % L).T), j)
                a = x[index]
                if sign < 0:
                    prefix = prefix-a
                terms.append((index, sign, np.exp(2j*prefix)))
                if sign > 0:
                    prefix = prefix+a
                    loc += unit[j]
            paths.append(terms)
            angles.append(prefix)
        means = np.exp(1j*np.array(angles)).mean(axis=0)
        assert min(abs(means)) > 0.8
        out[:, mu] = np.angle(means)
        for path, phase in zip(paths, angles):
            z = np.exp(-1j*(phase-out[:, mu]))/(16*abs(means))
            for index, sign, rotation in path:
                tape.append((mu, index, sign*z.real, sign*z*rotation))
    return out.reshape((L//2,)*4+(4,)), tape


def density(L, t):
    x = np.zeros((L,)*4+(4,))
    x[..., 0] = t*np.cos(2*np.pi*np.arange(L)/L)[None, :, None, None]/L
    raw = x.copy()
    tapes = []
    while len(x) > 1:
        x, tape = step(x)
        tapes.append(tape)
    np.testing.assert_allclose(x, 0, atol=2e-13)
    J = np.stack([np.eye(4).astype(complex)]*2).reshape(2, 1, 4, 4)
    n = 1
    for tape in reversed(tapes):
        n *= 2
        Z = np.zeros((2,)+(n,)*4+(4, 4), complex)
        for m, idx, w, z in tape:
            # Backpropagate rows of the complex-linear derivative.
            # Fixed offsets of distinct origins never collide in one update.
            Z[0][idx] += w[:, None]*J[0, :, m, :]
            Z[1][idx] += z[:, None]*J[1, :, m, :]
        J = Z.reshape(2, -1, 4, 4)
    log_coarea = log_mean = 0.
    for row, multiplicity in zip(J, (1, 2)):
        R = row.reshape(-1, 4).T
        gram = L**2 * R @ R.conj().T
        factor = np.ones_like(raw) if multiplicity == 1 else (
            np.sinc(raw/np.pi)*np.exp(1j*raw))
        mean = (row*factor.reshape(-1, 4, 1)).sum(axis=0).T / L
        log_coarea += multiplicity*np.linalg.slogdet(gram)[1]/2
        log_mean += multiplicity*np.linalg.slogdet(mean)[1]
        if t == 0:
            np.testing.assert_allclose(gram, np.eye(4), atol=1e-12)
            np.testing.assert_allclose(mean, np.eye(4), atol=1e-12)
    return np.array([log_coarea, log_mean])


def spectral(L):
    k = np.indices((L,)*4)*2*np.pi/L
    lap = 4*np.sum(np.sin(k/2)**2, axis=0)
    lap[(0,)*4] = np.inf
    G = 1/lap
    g0 = G.mean()
    g1 = (G*np.cos(k[0])).mean()
    trace1 = 4*(g0+g1)*L**2 - 8*G[0, 2, 0, 0]/L**2
    trace2 = 8/L**2*np.sum(np.sin(k[0])**2*G*np.roll(G, 1, axis=1))
    assert trace2 <= 2*L**2*g0 + 1e-10
    return trace1, trace2


def dense(L=4):
    N = L**4
    r = np.arange(N).reshape((L,)*4)
    shifts = [np.eye(N)[np.roll(r, -1, axis=i).ravel()] for i in range(4)]
    H = sum(2*np.eye(N)-T-T.T for T in shifts)
    a = 2*np.cos(2*np.pi*np.indices(r.shape)[1].ravel()/L)/L
    P = np.zeros_like(H)
    P[1:, 1:] = np.linalg.inv(H[1:, 1:])
    T = shifts[0]
    first = -1j*a[:, None]*(T-T.T)
    second = a[:, None]**2*(T+T.T)
    B = P@first
    got = np.trace(P@second), np.trace(B@B).real
    np.testing.assert_allclose(got, spectral(L), atol=1e-10)
    # Orthogonal-color FP generator for log coordinates, ad_v = i a.
    diff = T-np.eye(N)
    fp1 = diff.T @ (1j*a[:, None]*(T+np.eye(N))/2)
    fp2 = -diff.T @ (a[:, None]**2*diff)/6
    np.testing.assert_allclose(fp1, fp1.conj().T, atol=1e-12)
    C = P@fp1
    cost = 2*(np.trace(C@C)-np.trace(P@fp2)).real
    assert cost >= 0
    print("dense pinned traces and FP cost", *got, cost)


if __name__ == "__main__":
    # k=(2 pi/3,0,0,0), perpendicular component: alias squared comb
    # coefficients proportional to 3,1 and curl costs proportional to 1,3.
    r = F(3,16)
    assert 4*(1-3*r)/(1-2*r)**2 == F(112,25)
    dense()
    for L in (4, 8, 16):
        zero = density(L, 0.)
        def curvature(h):
            return (density(L,h)+density(L,-h)-2*zero)/h**2
        curv = curvature(0.02)
        np.testing.assert_allclose(curv, curvature(0.01), atol=2e-4)
        a, b = spectral(L)
        print("L, coarea, mean, orbit, net quotient", L, *curv, a-b, curv[0]-a+b)
        assert curv[0]-a+b < 0
