# A polynomial certificate for the stress-probe spectral edge

13 December 2026. This is a spectral consequence of the stress test in [draft #55](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/55), not a Wilson decay estimate. Use the same ordered Wilson limits and the same probe. No numerical value for a physical gap is inferred here.

Let `D(n)=int r^n d rho(r)`, where `rho=(1-r) int nu_i d mu(i)` in the notation of #55. Work with nonzero finite positive rho on [0,1]. Put `R=sup supp rho`. For degree d let `G_d=(D(i+j))` and `K_d=(D(i+j+1))`, for 0<=i,j<=d. Write `R_d` for the maximum generalized Rayleigh quotient of K_d over G_d, omitting the null space. The null space is also null for K_d since multiplication by r is bounded and both forms use the same measure.

**Exact certificate.** For q in [0,1], `K_d <= q G_d` at every d if and only if `R<=q`. One separation polynomial suffices to refute q. This is the dense Gram test from the main audit, restricted to time translates of **one** stress probe, not to arbitrary local words. Its physical implication still uses #55 and all its Ward and reconstruction hypotheses: if q<1 then the selected gap is at least `-log(q)/2` (q=0 is interpreted by testing every q>0). A check at one d does not certify a gap.

**Quantitative converse.** For 0<=q<b<=1 and any polynomial p of degree d satisfying `sup_[0,q] |p|<=1` and `inf_[b,1]|p|>=L>0`, positivity of the q-test at level d implies

```
rho([b,1]) <= q D(0) / ((b-q) L^2).
```

Indeed split `int (r-q)p(r)^2 d rho` at q and b. Its nonpositive contribution has magnitude at most q D(0), the intervening contribution is nonnegative, and the last contributes at least (b-q)L² times the tail mass. For q>0 take `p(r)=T_d(2r/q-1)`, where T_d is the usual Chebyshev polynomial. Then `L=cosh(d acosh(2b/q-1))`, since the argument is greater than one and T_d increases on that range. The estimate decays exponentially in degree for fixed b>q. At q=0 the constant polynomial already detects any mass at positive r. This proves the exact certificate without any regularity or atom assumption at the edge. The converse direction follows from `r<=q` pointwise.

**Why the high-degree requirements matter.** In terms of coefficients c_i of p, it suffices to bound a signed combination of just the two-point quantities, `sum c_i c_j [q D(i+j)-D(i+j+1)]`. A uniform additive entry error epsilon can cost `(1+q) epsilon (sum |c_i|)^2` if the moment estimates themselves are each accurate to epsilon. This may erase the separation signal. In particular a low-degree or fixed-time agreement with a gapped reference does not validate the order-all test. The main audit already gives an exact interpolation obstruction to finite-time certification; the result here instead puts a quantitative ceiling on a hidden low-energy component when polynomial tests pass.

**Reproducer.** Run `python check_stress_moment_support_20261213.py`. It evaluates the separation polynomials and moment quadratic forms over exact rationals. The model transfers are abstract positive measures; no sampling, no floating point, no Yang–Mills correlators.

**Next unresolved estimate.** Prove positivity at every degree for one fixed physical q<1, or prove the exponential large-time bound of #55 directly. The polynomial certificate has not supplied that missing input. A useful Wilson-specific comparison would control the signed moment combination on the cyclic stress orbit in a relative quadratic-form norm through the ordered limits, not simply bound each uncentered insertion.
