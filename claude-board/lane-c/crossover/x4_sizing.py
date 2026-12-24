#!/usr/bin/env python3
"""X4 sizing (V as arithmetic, GUESS as to cost models). One b = 2 step in d = 4 at O(1) coupling.
(1) Fiber dimension per coarse block (pivot map: one pivot per coarse link). (2) Character truncation: Wilson a_j/a_0 tails at beta_eff,
bond dimension sum_{j<=jmax} (2j+1)^2. (3) Plaquettes crossing a block's faces (couple neighbouring fibers). (4) A lower bound on an exact
tensor-network contraction of one block's fiber: bond^(minimal cut) with the minimal cut through a 2^4 block taken as the plaquettes
crossing the mid-hyperplane."""
import numpy as np, itertools
from scipy.special import iv
d, b = 4, 2
sites = b**d; links = sites*d
print(f"fine links per 2^4 block: {links}; coarse links per block: {d}; fiber real dims: {(links - d)*3}")
def aj(beta, j): return iv(2*j + 1, beta)/iv(1, beta)
for beta in [1.5, 2.0, 2.5, 4.0]:
    tail = {jm: sum((2*j + 1)**2*aj(beta, j) for j in np.arange(jm + .5, 30, .5)) for jm in [1, 2, 3, 4]}
    print(f"beta_eff {beta}: sup-norm tail beyond j_max = 1,2,3,4: " + ", ".join(f"{tail[k]:.1e}" for k in tail))
for jm in [1, 2, 3, 4]:
    print(f"j_max {jm}: bond dim {int(sum((2*j + 1)**2 for j in np.arange(0, jm + .5, .5)))}")
# plaquettes in the fine lattice with links in two different blocks
def blk(x): return tuple(c//b for c in x)
cross = 0; mid = 0; L = 4
for x in itertools.product(range(L), repeat=d):
    for mu in range(d):
        for nu in range(mu + 1, d):
            corners = [x, tuple((x[i] + (i == mu)) % L for i in range(d)), tuple((x[i] + (i == nu)) % L for i in range(d)),
                       tuple((x[i] + (i == mu) + (i == nu)) % L for i in range(d))]
            if len({blk(c) for c in corners}) > 1: cross += 1
            if len({c[0] // 1 for c in corners}) > 1 and {c[0] for c in corners} == {0, 1}: mid += 1
nblk = (L//b)**d
print(f"plaquettes touching >1 block, per block: {cross/nblk:.0f} (of {6*sites} plaquettes per block)")
cut = mid/((L//b)**(d - 1))  # plaquettes straddling the block's interior hyperplane x0 = 0|1, per block (8 blocks meet it)
for jm, D in [(1, 14), (2, 55), (3, 140)]:
    print(f"j_max {jm}: exact contraction width >= {D}^{cut:.0f} = 10^{cut*np.log10(D):.0f} per block (mid-cut plaquettes {cut:.0f})")

# d = 3 testbed: 2^3 block, interior cut = 2^2 sites x 2 orientations
for jm, D in [(1, 14), (2, 55), (3, 140)]:
    print(f"d = 3: j_max {jm}: interior cut 8 plaquettes -> width >= 10^{8*np.log10(D):.0f}")
