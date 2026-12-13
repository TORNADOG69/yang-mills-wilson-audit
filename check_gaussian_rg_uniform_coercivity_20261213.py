#!/usr/bin/env python3
"""Floating-point consistency checks for the single-alias Gaussian proof."""
from itertools import combinations, product
import numpy as np

PLANES = list(combinations(range(4), 2))


def curl(q):
    d = np.zeros((6, 4), dtype=complex)
    for i, (m, n) in enumerate(PLANES):
        d[i, n], d[i, m] = q[m], -q[n]
    return d


def alias(k, h):
    s = np.exp(1j * k[:, None] * np.arange(h)).mean(axis=1)
    t = np.prod(s) * np.array([s[m] * s[n] for m, n in PLANES])
    return s, t


rng = np.random.default_rng(61)
cases = [np.full(4, np.pi), np.array([-np.pi, 0., 0., 0.]),
         np.array([0., 0., 1e-4, 0.]), np.array([-1., 2., -3., 0.])]
cases.extend(rng.uniform(-np.pi, np.pi, (48, 4)))
count = 0
smallest = 1.
for h in (1, 2, 3, 4, 8, 16, 32, 64, 256):
    for K in cases:
        k = K / h
        q, Q = np.expm1(1j * k), np.expm1(1j * K)
        s, t = alias(k, h)
        Dq, DQ = curl(q), curl(Q)
        assert np.max(np.abs(t[:, None]*Dq - np.prod(s)/h*DQ*s[None, :])) < 1e-12
        U = np.linalg.svd(Dq)[0][:, :3]
        V = np.linalg.svd(DQ)[0][:, :3]
        A = t[:, None]*U
        assert np.linalg.norm(A - V@(V.conj().T@A)) < 1e-10
        B = V.conj().T@A
        eigmin = np.linalg.eigvalsh(B@B.conj().T)[0]
        assert eigmin >= np.min(np.abs(t))**2 - 1e-11
        assert eigmin >= (2/np.pi)**12 - 1e-11
        smallest = min(smallest, eigmin)
        count += 1

for h in (2, 3, 4):
    for K in cases[:4]:
        DQ = curl(np.expm1(1j*K))
        V = np.linalg.svd(DQ)[0][:, :3]
        M = np.zeros((3, 3), dtype=complex)
        for n in product(range(h), repeat=4):
            k = (K + 2*np.pi*np.array(n))/h
            _, t = alias(k, h)
            U = np.linalg.svd(curl(np.expm1(1j*k)))[0][:, :3]
            B = V.conj().T@(t[:, None]*U)
            M += B@B.conj().T
        ev = np.linalg.eigvalsh(M)
        assert ev[0] >= (2/np.pi)**12 - 1e-11 and ev[-1] <= 1 + 1e-11

for h in (2, 3, 4):
    for n in product(range(h), repeat=4):
        if any(n):
            k = 2*np.pi*np.array(n)/h
            _, t = alias(k, h)
            assert np.max(np.abs(t[:, None]*curl(np.expm1(1j*k)))) < 1e-12

print(f"PASS: {count} zero-alias trials, 12 full-symbol trials and zero mode")
print(f"smallest sampled single-alias eigenvalue {smallest:.8g}; bound {(2/np.pi)**12:.8g}")
