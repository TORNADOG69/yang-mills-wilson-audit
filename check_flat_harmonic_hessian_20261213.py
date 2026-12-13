"""Flat harmonic response of the one-step, factor-two Wilson determinant.

Exact sign by Chinese remaindering plus independent floating-point checks.
Requires NumPy. Run without -O for assertions.
"""
from itertools import combinations, product
from math import isqrt
from fractions import Fraction
import numpy as np

sites = list(product(range(2), repeat=4))
axes = range(4)
pairs = list(combinations(axes, 2))
edges = [(r, i) for r in sites for i in axes]


def tree(r, i):
    return r[i] == 0 and sum(r[i+1:]) == 0


def pivot(r, i):
    return r[i] == 1 and sum(r) == 1


def flip(r, i):
    return tuple(t if j != i else 1-t for j, t in enumerate(r))


def curl(z, sign, prime=0):
    # Taylor jets through t^2 for twice the curl symbol, using
    # z_0 -> z_0 exp(sign*t) with a *formal real* exponent.
    dtype = np.int64 if prime else np.complex128
    half = (prime+1)//2 if prime else .5
    a = {e: np.zeros((3, 45), dtype=dtype) for e in edges}
    free = [e for e in edges if not tree(*e) and not pivot(*e)]
    assert len(free) == 45
    for j, e in enumerate(free):
        a[e][0, j] = 2

    def shifted(x, i):
        y = x.copy()
        if i == 0:
            y[1] += sign*x[0]
            y[2] += sign*x[1] + half*x[0]
        if prime:
            return (y % prime)*z[i] % prime
        return y*z[i]

    for i in axes:
        u = sum(a[r, i] for r in sites if not r[i])
        v = sum(a[r, i] for r in sites if r[i])
        p, = [r for r in sites if pivot(r, i)]
        y = u + shifted(u, i)
        a[p, i] = (-v-half*y) % prime if prime else -v-half*y

    def over(r, i, j):
        x = a[flip(r, i), j]
        return shifted(x, i) if r[i] else x

    rows = [a[r, i] + over(r, i, j) - a[r, j] - over(r, j, i)
            for r in sites for i, j in pairs]
    out = np.stack(rows, axis=1)
    return out % prime if prime else out


def inverse(mat, p):
    h = len(mat)
    det = 1
    aug = np.concatenate([mat, np.eye(h, dtype=np.int64)], axis=1)
    for i in range(h):
        nz = np.flatnonzero(aug[i:, i])
        if not nz.size:
            raise ZeroDivisionError("singular reduction")
        k = i + int(nz[0])
        aug[[i, k]] = aug[[k, i]]
        det = (det * int(aug[i, i]) * (-1 if i != k else 1)) % p
        aug[i] = aug[i]*pow(int(aug[i, i]), -1, p) % p
        column = aug[:, i].copy()
        column[i] = 0
        aug = (aug - column[:, None]*aug[i]) % p
    inv = aug[:, h:]
    assert np.array_equal((mat @ inv) % p, np.eye(h, dtype=np.int64))
    return inv, det


def trace_jet(z, zi, p=0):
    x, y = curl(zi, -1, p), curl(z, 1, p)
    h = [sum(x[k].T @ y[n-k] for k in range(n+1)) for n in range(3)]
    if p:
        # Each matrix product has inner dimension at most 96.
        # Reduce each power before multiplying by another matrix.
        h0, h1, h2 = [a % p for a in h]
        g, det = inverse(h0, p)
        v = g @ h1 % p
        return int(np.trace(2*(g @ h2 % p) - v @ v % p)) % p, det
    v = np.linalg.solve(h[0], h[1])
    return np.trace(2*np.linalg.solve(h[0], h[2])-v @ v)


def exact(p):
    assert 3 < p < 1000000 and p % 3 == 1
    assert all(p % j for j in range(2, isqrt(p)+1))
    w = next(i for i in range(2, p) if (i*i+i+1) % p == 0)
    total = 0
    for k in product(range(3), repeat=4):
        z = [pow(w, j, p) for j in k]
        zi = [pow(w, -j, p) for j in k]
        total += trace_jet(z, zi, p)[0]
    # The two charged colors cancel the determinant factor 1/2.
    # The phase shift is 2i*theta, so the second derivative costs -4.
    value = (-4*total) % p
    print("prime, primitive cube root, second derivative residue", p, w, value)
    assert value != 0
    return value


def certify():
    # On |t|=1 the two curl matrices have entries bounded by 48.
    # Cauchy-Binet and Hadamard give |D| <= B for their product
    # determinant. Thus |D*D''-(D')**2| <= 3 B**2.
    B = (96*48**2)**45
    modes = list(product(range(3), repeat=4))
    values = {k: (0, 0) for k in modes if k <= tuple(-j % 3 for j in k)}
    modulus = 1
    count = 0
    for p in range(999997, 500000, -3):
        if any(p % j == 0 for j in range(2, isqrt(p)+1)):
            continue
        w = next(pow(j, (p-1)//3, p) for j in range(2, p)
                 if pow(j, (p-1)//3, p) != 1)
        assert (w*w+w+1) % p == 0
        def extend(x, y):
            return x + modulus*((y-x)*pow(modulus, -1, p) % p)
        updated = {}
        try:
            for k, (d, a) in values.items():
                z = [pow(w, j, p) for j in k]
                zi = [pow(w, -j, p) for j in k]
                q, det = trace_jet(z, zi, p)
                updated[k] = extend(d, det), extend(a, det*det*q)
        except ZeroDivisionError:
            continue
        modulus *= p
        count += 1
        values = updated
        if modulus > 6*B**2:
            break
    assert modulus > 6*B**2
    total = Fraction()
    for k, (d, a) in values.items():
        if 2*a > modulus:
            a -= modulus
        assert 0 < d <= B and abs(a) <= 3*B**2
        total += (2 if any(k) else 1)*Fraction(a, d*d)
    value = -4*total
    assert Fraction(-12704, 1000) < value < Fraction(-12703, 1000)
    for p in (1009, 10009):
        assert value.numerator*pow(value.denominator, -1, p) % p == exact(p)
    print("Certified using", count, "primes. Exact result", value)


def floating():
    zlist = [np.exp(2j*np.pi*np.array(k)/3) for k in product(range(3), repeat=4)]
    value = -4*sum(trace_jet(z, z.conj()) for z in zlist)
    assert abs(value.imag) < 1.e-8

    def logdet(theta):
        total = 0.
        for z in zlist:
            rotated = z.copy()
            rotated[0] *= np.exp(2j*theta)
            m = curl(rotated, 1)[0]
            total += np.linalg.slogdet(m.conj().T @ m)[1]
        return total

    def second(h):
        return (logdet(h)+logdet(-h)-2*logdet(0.))/h**2
    fd = (4*second(.0075)-second(.015))/3
    print("Numerical derivative and finite difference", value.real, fd)
    assert abs(value.real-fd) < 2.e-5


def flux():
    for n in (3, 4, 11):
        b = 2*np.pi/n**2
        i, j = np.indices((n, n))
        x = np.where(i == n-1, -n*b*j, 0.) + .27
        y = b*i + .45
        plaquette = x + np.roll(y, -1, axis=0) - np.roll(x, -1, axis=1) - y
        assert np.max(abs(np.exp(1j*plaquette)-np.exp(1j*b))) < 3.e-14


if __name__ == "__main__":
    flux()
    certify()
    floating()
