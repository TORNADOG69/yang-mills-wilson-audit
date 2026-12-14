# Exact memory test for a physical-time shear transfer

14 December 2026. Target: [#64, §4(6)](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/64/files). An operator reduction and finite-state failure test, not a Wilson mass-gap result.

## The term a compressed transfer drops

Work in a vacuum-free, signed-reflection reducing sector that represents the shear. Let T be the positive self-adjoint contraction at a fixed physical time step h (on a mesh, take the number of slices tending to h/a). Write P for an orthogonal projection onto retained variables, Q=1−P, and A=PTP, D=QTQ, B=QTP as operators on the respective blocks. We do not assume the Wilson comb chart supplies such a projection. For v in range(P), PT²P=A²+B*B, so the exact two-step moment exceeds the moment from A² by ||Bv||². Iterating the coarse transfer alone is not an upper bound.

For 0<λ<1 and ||D||<λ, completing the square in λI−T gives

    T ≤ λI iff A + B*(λI−D)⁻¹B ≤ λI.
    B*(λI−D)⁻¹B = Σ_(j≥0) λ^(−j−1) B*D^jB.

All summands are positive. A sufficient form estimate is B*B ≤ (λ−||D||)(λI−A); estimating the sum directly can be sharper. This is the standard Schur-complement identity, not a new general projection theorem. Unlike A alone, this criterion controls the original transfer, including endpoint components in Q.

## Positive Markov counterexample with genuine conditioning

Take three independent signs x,y,z under the uniform stationary law. Each sign changes by transition probabilities (1+cst)/2 from s to t, with c=a=1−δ for x and c=r=1/5 for y,z, where 0<δ≤1/10. The product transition matrix has strictly positive entries, a unique stationary state and positive spectrum. On the odd sector for simultaneous sign reversal, x,y,z,xyz are an orthonormal eigenbasis with eigenvalues a,r,r,ar².

Keep only the majority M=(x+y+z−xyz)/2. In the odd sector P is exactly conditional expectation onto that label, with rank one. The normalized correlation is C(n)=(a^n+2r^n+(ar²)^n)/4. Thus ||A||≤9/25. For a unit vector in Q, its squared overlap with x is at most 3/4, as |<x,M>|²=1/4. The other eigenvalues are at most 1/5, so ||D||≤4/5. Both compressions contract uniformly, but C(n)≥a^n/4 and its exponent −log a tends to zero. In the δ→0 limit, C(n)≥1/4 for every n. The Schur criterion at λ=9/10 fails for δ<1/10 despite each compression clearing that threshold. This model is not a Wilson measure.

Exact arithmetic: The full eight-state transfer was multiplied for δ=1/k, k=10,11,25,100,1000. All row normalizations, symmetry and strict positivity checked, and all 55 matrix moments (n=0,…,10) agreed with the formula.

## Next Wilson step

For a reflection-compatible coarse projection at fixed physical time, establish ||D||<λ and the Schur form bound uniformly with a strict λ<1, or directly bound the normalized shear endpoints without controlling the whole sector. The restricted one-step fiber Hessian estimate in [#101](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/101) is not a bound on D or the repeated returns. Applying the criterion still requires controlling the actual limiting phase moments in #64, or deriving the periodic-to-vacuum comparison; one cannot simply replace a periodic trace by a vacuum matrix element.

Background: [Lüscher's positive Wilson transfer matrix](https://bib-pubdb1.desy.de/record/396349), [projection and memory in reduced dynamics](https://pmc.ncbi.nlm.nih.gov/articles/PMC5627381/).

### Minimal exact replay (Python 3)

```python
from itertools import product
from fractions import Fraction as F

S = list(product((-1, 1), repeat=3))
m = [1 if sum(x) > 0 else -1 for x in S]
r = F(1, 5)
for k in (10, 11, 25, 100, 1000):
    a = 1 - F(1, k)
    T = [[(1+a*x[0]*y[0])*(1+r*x[1]*y[1])*(1+r*x[2]*y[2])/8
          for y in S] for x in S]
    assert all(sum(row) == 1 for row in T)
    assert all(T[i][j] == T[j][i] > 0 for i in range(8) for j in range(8))
    v = m
    for n in range(11):
        exact = sum(u*w for u, w in zip(m, v)) / F(8)
        assert exact == (a**n + 2*r**n + (a*r*r)**n)/4
        v = [sum(t*w for t, w in zip(row, v)) for row in T]
print('55 exact transfer moments passed')
```
