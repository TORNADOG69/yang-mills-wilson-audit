# Exact check of the M226 counterexample on a small 1D chain (and RP on a reflection).
# Site values: 0 = good, 1 = b+, 2 = b-. nu = (nu_+ + nu_-)/2, nu_s i.i.d. with P(b_s)=z.
import itertools
from fractions import Fraction as Fr

def single(s, z):
    return {0: 1 - z, 1: z if s == +1 else 0, 2: z if s == -1 else 0}

def nu(config, z):
    tot = Fr(0)
    for s in (+1, -1):
        p = Fr(1)
        for v in config:
            p *= single(s, z)[v]
        tot += p
    return tot / 2

z = Fr(1, 5)
N = 4
configs = list(itertools.product(range(3), repeat=N))
assert sum(nu(c, z) for c in configs) == 1

# covariance of 1[sigma_0=b+], 1[sigma_x=b+]
for x in range(1, N):
    Ef = sum(nu(c, z) for c in configs if c[0] == 1)
    Eg = sum(nu(c, z) for c in configs if c[x] == 1)
    Efg = sum(nu(c, z) for c in configs if c[0] == 1 and c[x] == 1)
    print("x", x, "cov", Efg - Ef * Eg, "z^2/4", z * z / 4)

# covariance of bad indicators (bad = b+ or b-): should be 0
Eb = sum(nu(c, z) for c in configs if c[0] != 0)
Ebb = sum(nu(c, z) for c in configs if c[0] != 0 and c[3] != 0)
print("bad-indicator cov", Ebb - Eb * Eb)

# P(all of T bad) = z^|T|
for T in [(0,), (0, 2), (0, 1, 3), (0, 1, 2, 3)]:
    p = sum(nu(c, z) for c in configs if all(c[t] != 0 for t in T))
    print("T", T, p, z ** len(T))

# conditional law at site 0 given sites 1..N-1 (finite-volume version)
def cond(rest):
    den = sum(nu((v,) + rest, z) for v in range(3))
    return tuple(nu((v,) + rest, z) / den for v in range(3)) if den else None
print("given all good:", cond((0, 0, 0)))
print("given far b+  :", cond((0, 0, 1)))
print("given far b-  :", cond((0, 0, 2)))

# RP check for the bond reflection between sites 1|2 on 4 sites: sites (0,1)<->(3,2).
# Gram matrix M[a,b] = nu(left=a, right=theta b) must be PSD.
import numpy as np
left = list(itertools.product(range(3), repeat=2))
M = np.array([[float(nu(a + (b[1], b[0]), z)) for b in left] for a in left])
print("bond RP min eig", np.linalg.eigvalsh((M + M.T) / 2).min())
# site reflection through site 1 on 3 sites (0,1,2): theta maps 0<->2 fixing 1.
# RP: for each value of the plane site, Gram matrix over the left site PSD.
mins = []
for m in range(3):
    G = np.array([[float(nu((a, m, b), z)) for b in range(3)] for a in range(3)])
    mins.append(np.linalg.eigvalsh((G + G.T) / 2).min())
print("site RP min eig per plane value", mins)
