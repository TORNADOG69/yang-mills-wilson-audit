# Exact local summation of the two Wilson comb-fiber roots (2026-12-14 IST)

This note follows [#92](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/92) and uses its comb constraint from [#78](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/78). For fixed nonpivot links on the even fine torus (side L >= 4), the pivot-root sum is a product of independent 16-term sums, one per coarse vertex. There is no connected branch-label cluster spanning coarse vertices. Near a flat background the logarithm of each extra factor is uniformly exponentially small in beta. This is **not** an estimate for the full, unconditioned fiber or a mass-gap proof.

## 1. Exact incidence and factorization

Write a positive fine link as (x, mu). It is a pivot iff the coordinate parity of x is e_mu. Define its head h=x+e_mu, an even site. A positive oriented mu-nu plaquette based at x uses (x,mu), (x+e_mu,nu), (x+e_nu,mu), (x,nu), with the last two reversed. Checking these four parities gives: exactly two pivots iff x has parity e_mu+e_nu, in which case they are (x+e_nu,mu) and (x+e_mu,nu) with common head x+e_mu+e_nu. Exactly one pivot occurs when x has parity e_mu or e_nu. All other parities give zero. At each head the four pivots have one shared plaquette for every pair, plus three single-pivot plaquettes per pivot; the two-pivot incidence graph is a disjoint union of K4s. These statements use periodic parity and distinct edges on L>=4.

By the path identity in #92, each pivot enters only its own coarse-edge constraint and its two root values and coarea weights depend only on nonpivot links and that edge's fixed target. Consequently the entire constrained sum over the pivot roots at fixed nonpivot links and targets factors over heads. This form holds wherever the coarea roots are finite and regular, summing only admissible roots. When both roots occur everywhere, divide by the all-plus integrand: the result is the product over h of

    Z_h = sum_{A subset of {1,2,3,4}} exp(-beta Delta_h(A)) prod_{i in A} (x_i^-/x_i^+)^3.

Here Delta_h(A) is the change in the sum of Wilson terms 1 - tr(U_p)/2 on the plaquettes incident to pivots at h, obtained by selecting the minus root on A; the empty term equals 1. The ratio uses the absolute coarea determinants in #92, whose sqrt(D) factors cancel. Nonpivot Haar factors cancel as well. Both roots refer to the same fixed target and nonpivot configuration. Finite support follows directly from the incident plaquettes and their pivot paths; its size and diameter are independent of L. The factors need not be independent **after** integrating the nonpivot links.

At a flat background a minus root is the center flip of its plus root. If k=|A|, precisely 3k single-pivot plaquettes and k(4-k) pair plaquettes are odd. Thus Delta_h(A)=6k+2k(4-k), and exactly

    Z_h(flat) = sum_{k=0}^4 binom(4,k) (27/64)^k exp(-beta (6k+2k(4-k))).

A single flipped pivot costs 12, all four at the same head cost 24. In particular a bound obtained by multiplying independent isolated-flip weights would not be valid.

## 2. Uniform analytic estimate on the same local flat sheet

Take any flat SU(2) background as in #92, keep the tree links and targets at their flat values, and allow the nonpivot SL(2,C) matrices to differ in operator norm from the background by at most delta=1/10000. Both real roots are regular and admissible on the real slice of this neighborhood. The complex formulas use the continuation of the square root equal to 2 at flat. Each nonpivot comb path has at most ten factors, and inversion of an SL(2,C) matrix is its linear adjugate, an isometry in operator norm. The deviation d=||a'-14 I|| of the fourteen-path sum is at most 14((1+delta)^10-1)<3/200 by telescoping. The scalar and traceless projections of this deviation each have norm <=d: use (M+adj M)/2 and (M-adj M)/2. For the traceless part B, its quadratic quaternion form has modulus |det B|<=d^2, so |D-4|<=d^2. As Re sqrt(D)>0, |sqrt(D)-2|<=d^2/2. The two pivot values therefore lie within d/2+d^2/4<1/100 of their respective signed flat values, and |x^plus-16|, |x^minus-12| <= d+d^2/2 < 1. The ratio has modulus <13/15.

For every changed plaquette, its trace divided by 2 differs from its signed flat value by less than (1+1/100)^4-1 <1/24, for either configuration being compared. At most 6k plaquettes change. Hence Re Delta_h(A) >= 6k+2k(4-k)-k/2 >= 23/2 for A nonempty. In particular |Z_h-1| <=15 exp(-23 beta/2) for real beta>=1 throughout this complex neighborhood. Since this is less than 1/2, the power series at 1 gives an analytic logarithm with |log Z_h| <=30 exp(-23 beta/2). Thus on this fixed flat sheet both roots can be integrated as a small, finite-range analytic contribution to the nonpivot effective action, with a bound per coarse head independent of L. This is a pointwise estimate; it does not state that the whole-volume multiplicative correction is close to 1.

## 3. Remaining estimate

The branch labels require no separate inter-head polymer expansion at fixed nonpivot links. Controlling defects in the nonpivot variables is still necessary: away from flat the two roots may approach a coarea caustic or cease to be admissible. The next estimate is a cutoff- and volume-uniform bound on the integrated weights of nonpivot bad blocks, including those caustics, with decay for twisted comparisons. Neither that estimate nor a continuum spectral bound follows from this note. See also [#88](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/88) on why one should not discard all fine defects globally.

## 4. Reproducer (exact, Python 3.10+)

The proof above is analytic. This enumerates the actual unoriented link incidences on three small tori, all 16 flat configurations per head, and tests the rational envelope constants. It is not a simulation of the interacting measure.

```python
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations, product

def check(L):
    def step(x, mu, n=1):
        return tuple((z+(n if i==mu else 0))%L for i,z in enumerate(x))
    singles, pairs, seen = Counter(), defaultdict(set), Counter()
    def pivot(x, mu):
        if all((z%2)==(i==mu) for i,z in enumerate(x)):
            return step(x,mu), mu
        return None
    for x in product(range(L),repeat=4):
        for u,v in combinations(range(4),2):
            hits = [p for a,b in ((x,u),(step(x,u),v),(step(x,v),u),(x,v))
                    if (p:=pivot(a,b)) is not None]
            assert len(hits)<=2
            seen.update(hits)
            if len(hits)==1:
                singles[hits[0]]+=1
            if len(hits)==2:
                (h,i),(j,k)=hits
                assert h==j and i!=k
                pair=tuple(sorted((i,k)))
                assert pair not in pairs[h]
                pairs[h].add(pair)
    for h in product(range(0,L,2),repeat=4):
        assert pairs[h]==set(combinations(range(4),2))
        assert all(singles[h,i]==3 and seen[h,i]==6 for i in range(4))
        for S in range(16):
            k=S.bit_count()
            cut=sum(((S>>i)^(S>>j))&1 for i,j in pairs[h])
            assert 2*(3*k+cut)==6*k+2*k*(4-k)
    print("PASS geometry and all 16 flat weights:",L)

for side in (4,6,8):
    check(side)
d=14*((1+Q(1,10000))**10-1)
assert d<Q(3,200)
assert d/2+d*d/4<Q(1,100)
assert d+d*d/2<1
assert (1+Q(1,100))**4-1<Q(1,24)
assert min(6*k+2*k*(4-k)-Q(k,2) for k in range(1,5))==Q(23,2)
print("PASS exact envelope constants")
```
