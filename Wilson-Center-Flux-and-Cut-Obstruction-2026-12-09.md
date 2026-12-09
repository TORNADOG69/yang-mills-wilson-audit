# Wilson center flux and the failure of a cut-spin comparison

2026-12-09 UTC. Exact finite-volume SU(2) statements. The spatial graph is the periodic cubic lattice with side lengths at least three. These statements do not bound the vacuum-normalized 4D gap.

Let m=2j be the nonnegative integer on a link in the physical Peter–Weyl decomposition. Gauge invariance requires a singlet at each vertex. Let A=MKM, with the same normalization as in [the local Gauss-law bound](Wilson-Gauss-Law-Response-2026-12-09.md): K has eigenvalue equal to the product of the single-link q_(m+1)=I_(m+1)/I_1, and M is the fixed spatial half-step Wilson multiplier. Write d_m=∂β log q_(m+1). The linked note proves d_m≥0 and monotonicity in m, at every β>0.

## Why the star bound cannot be applied to general cuts

For a region S, internal links are not automatically spin singlets under one common rotation of the entire region. The following lattice spin network makes the distinction exact. Put a four-link yz plaquette loop in each of the adjacent planes x=0 and x=1. Let e be the x link joining corresponding corners of those loops. Set m=s on each loop link, m=2s on e, and m=0 elsewhere, for an integer s≥1.

At either end of e, the two spins s/2 can couple to spin s, which couples with the spin s of e to form a singlet. Every other nontrivial vertex simply pairs two equal spins. Choosing these nonzero local intertwiners produces a nonzero physical spin-network state by Peter–Weyl orthogonality. Taking S to be the plane x=0, e is the only cut edge with nonzero label. Therefore neither m_e≤sum of the other cut labels nor K'_e≤C times the sum of the other cut responses can hold for general cuts, for any finite C. The same transfer-order counterexample holds after M sandwiching: on a finite lattice M and its inverse are bounded multipliers preserving physical states, so test with M^(-1) applied to the spin-network state.

## What does cross a cut: exact Z2 parity

At each vertex the center element -I acts as the product of the incident signs (-1)^m. Their product must be +1 on a singlet. Thus the odd-labelled edges form a mod-2 cycle, and any ordinary graph cut crosses an even number of them. In particular, every odd-labelled edge has an alternative all-odd path between its endpoints. The even bridge above does not contradict this statement.

Fix the periodic x seam. The operator multiplying every seam link variable by -I is diagonal on spin networks with sign (-1)^(sum of seam labels). It commutes with K and M: it acts diagonally on K, and every spatial plaquette meets the seam in zero or two edges, leaving its Wilson factor unchanged. Restrict to its sign-minus sector and let L_x be the x period.

Decompose the odd-labelled network into edge-disjoint closed walks, using even degree at every vertex. The seam crossing parity is odd, so at least one walk has odd x winding. Lift that walk to the periodic cover. Its displacement in x is a nonzero odd multiple of L_x, so it has at least L_x links. At a common temporal β, if D denotes simultaneous differentiation of all temporal factors, then on this sector

    0 ≤ L_x d_1 A ≤ D A.

Indeed, DK has eigenvalue K times sum_e d_(m_e); there are at least L_x odd edges, each with score ≥d_1. Then sandwich by M. Also the exact operator norm of K in this sector is q_2^(L_x). To see the upper bound, integrate d_m≥d_1 from β to infinity using q_(m+1)→1 at fixed m, obtaining q_(m+1)≤q_2 for m≥1; all factors are at most one. A straight winding spin-1/2 network attains the norm and equality for DK. This saturation is for the temporal convolution, not the spatially dressed transfer.

## Minimal geometry check

~~~python
from collections import defaultdict
L = 4
edge = lambda a, b: tuple(sorted((a, b)))
def loop(x):
    v = [(x,0,0), (x,1,0), (x,1,1), (x,0,1)]
    return [edge(v[i],v[(i+1)%4]) for i in range(4)]
def check(labels):
    inc = defaultdict(list)
    for (a,b), m in labels.items():
        inc[a].append(m)
        inc[b].append(m)
    assert all(sum(ms)%2==0 and 2*max(ms)<=sum(ms) for ms in inc.values())
e = edge((0,0,0),(1,0,0))
for s in (1,2,17):
    labels = {**dict.fromkeys(loop(0)+loop(1),s), e:2*s}
    check(labels)
    assert [f for f in labels if (f[0][0]==0)!=(f[1][0]==0)] == [e]
v = [(x,0,0) for x in range(L)]
w = {edge(v[x],v[(x+1)%L]):1 for x in range(L)}
check(w)
assert len(w)==L and sum(f[0][0]==0 and f[1][0]==L-1 for f in w)==1
~~~

## Remaining estimate

The winding estimate is an uncentered lower bound in a nontrivial center sector. It does not give a bound on log(λ_vac/λ_sector), since Perron normalization introduces a separate vacuum response, and the neutral sector contains local excitations not constrained by seam winding at all. A next test is to seek a Wilson-specific comparison of vacuum and excited state responses in the neutral sector that uses local spin geometry without replacing it with a false spin-flow constraint across regions.
