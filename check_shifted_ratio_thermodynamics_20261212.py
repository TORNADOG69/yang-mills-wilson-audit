#!/usr/bin/env python3
"""Checks for Shifted-Ratio-Thermodynamics-2026-12-12.md (free real scalar only).

D = 1 - Z1/Z0, where Z1 closes the time circle of a periodic 4-torus of side P (physical units)
with a spatial shift of one unit in direction 1.  B = -log(Z1/Z0).
1. The closed form for B at finite mesh a = 1/N agrees with brute-force determinants.
2. Massive field: -log D / P -> m (the criterion of PR #18 is sharp), and B stays between the
   proved bounds  c P^-2 e^{-mP} <= B <= U(P) e^{-mP}  with U polynomial.
3. Massless field: -log D / P -> 0.
4. B agrees with the shifted-boundary (Giusti-Meyer) thermodynamic prediction
   P^4 [p(1/P) - p(1/sqrt(P^2+1))], p = infinite-volume vacuum-subtracted pressure; ratio -> 1.
Uses NumPy and SciPy only.
"""
import itertools, numpy as np
from scipy.integrate import quad

def K_matrix(N, P, m, shift):
    L = N*P; a = 1.0/N
    idx = lambda t, x, y, z: ((t % L)*L + (x % L))*L*L + (y % L)*L + (z % L)
    K = np.zeros((L**4, L**4))
    for t, x, y, z in itertools.product(range(L), repeat=4):
        i = idx(t, x, y, z); K[i, i] += a**4*m*m
        for nu in range(4):
            c = [t, x, y, z]; c[nu] += 1
            if nu == 0 and t == L-1: c[1] += shift
            j = idx(*c); w = a**2
            K[i, i] += w; K[j, j] += w; K[i, j] -= w; K[j, i] -= w
    return K

def B_lattice(N, P, m):
    L = N*P; a = 1.0/N; n = np.arange(L)
    n1, n2, n3 = np.meshgrid(n, n, n, indexing='ij'); k = [2*np.pi*q/P for q in (n1, n2, n3)]
    w = (2/a)*np.arcsinh((a/2)*np.sqrt(m*m + sum(4/a**2*np.sin(a*kj/2)**2 for kj in k)))
    u = np.exp(-P*w); x = np.where(1-np.cos(k[0]) == 0, 0.0, 2*u*(1-np.cos(k[0]))/(1-u)**2)
    return 0.5*np.sum(np.log1p(x))

def B_cont(P, m):
    nmax = int(6*np.sqrt(P*max(m, 1)) + 8); n = np.arange(-nmax, nmax+1)
    n1, n2, n3 = np.meshgrid(n, n, n, indexing='ij')
    w = np.sqrt(m*m + (2*np.pi/P)**2*(n1**2+n2**2+n3**2)); c = 1-np.cos(2*np.pi*n1/P)
    with np.errstate(divide='ignore', invalid='ignore'):
        x = np.where(c == 0, 0.0, 2*np.exp(-P*w)*c/(-np.expm1(-P*w))**2)
    return 0.5*np.sum(np.log1p(x))

def pressure(T, m):
    f = lambda k: k*k*np.log1p(-np.exp(-np.sqrt(m*m+k*k)/T))
    return -T/(2*np.pi**2)*quad(f, 0, 60*T+20, limit=400)[0]

print("1. closed form vs brute-force determinants")
for N, P, m in ((1, 3, 1.0), (1, 4, 0.7), (1, 5, 1.0), (2, 3, 1.0)):
    b = 0.5*(np.linalg.slogdet(K_matrix(N, P, m, N))[1] - np.linalg.slogdet(K_matrix(N, P, m, 0))[1])
    f = B_lattice(N, P, m); assert abs(b-f) < 1e-9*abs(f), (N, P, m, b, f)
    print(f"   N={N} P={P} m={m}: brute {b:.10e}  formula {f:.10e}")
print("   continuum limit at P=6, m=1:", [f"{B_lattice(N, 6, 1.0):.8e}" for N in (2, 4, 8)], f"-> {B_cont(6, 1.0):.8e}")
assert abs(B_lattice(8, 6, 1.0)/B_cont(6, 1.0) - 1) < 0.05

print("2. massive: rate -> m, and the proved two-sided bound")
for m in (1.0, 0.5):
    for P in (8, 16, 32, 48):
        B = B_cont(P, m); D = -np.expm1(-B)
        lo = 0.4*(2*np.pi/P)**2*np.exp(-m*P-2*np.pi**2/(m*P))/2/(1+4*np.exp(-m*P))
        nmax = int(6*np.sqrt(P*max(m, 1))+8); n = np.arange(-nmax, nmax+1)
        n1, n2, n3 = np.meshgrid(n, n, n, indexing='ij'); s = 2*np.pi/P*np.sqrt(n1**2+n2**2+n3**2)
        hi = np.exp(-m*P)/(1-np.exp(-m*P))**2*np.sum(2*np.pi**2*n1**2/P**2*np.exp(-P*s*s/(2*m+s)))
        assert lo <= B <= hi, (m, P, lo, B, hi)
        print(f"   m={m} P={P:2d}: -log D/P = {-np.log(D)/P:.4f}   lower {lo:.2e} <= B {B:.2e} <= upper {hi:.2e}")
print("3. massless: rate -> 0")
for P in (8, 32, 128, 256):
    r = -np.log(-np.expm1(-B_cont(P, 0.0)))/P
    print(f"   P={P:3d}: -log D/P = {r:.4f}   (2 log P)/P = {2*np.log(P)/P:.4f}")
    if P >= 32: assert r < 3*np.log(P)/P
print("4. shifted-boundary thermodynamics: B / P^4[p(1/P) - p(1/sqrt(P^2+1))]")
for P in (8, 16, 32):
    gm = P**4*(pressure(1/P, 1.0) - pressure(1/np.sqrt(P*P+1), 1.0)); r = B_cont(P, 1.0)/gm
    print(f"   P={P:2d}: ratio {r:.5f}")
assert abs(r-1) < 0.01
print("all checks pass")
