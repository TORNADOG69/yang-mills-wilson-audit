# What finitely many Wilson shear ratios can resolve about low energy

17 December 2026. Follow-up to #64 and #196. This applies a classical Chebyshev extrapolation argument to the positive transition-weight measure of the actual finite Wilson insertion. The extremal probability measures are diagnostics, not claims of realization by Wilson lattices. No mass gap is proved. For the classical extrema construction compare [Hoel–Levine](https://doi.org/10.1214/aoms/1177700379).

## Uniformly remove the backward image from the moments

Use the notation of #196: D=L-4, x=exp(-2d), d=|E_r-E_s|, and nu the probability measure of x under the normalized separated baseline. Put m_j=integral x^j d nu. For integer physical j with D>=2j and D>j, the exact #196 kernel differs from x^j by

    [exp(-2(D-j)d) - exp(-2(D+j)d)]/(1+exp(-2Dd)).

It is nonnegative and at most 4 j d exp[-2(D-j)d], by integrating the derivative with respect to the exponent. Its maximum over d>=0 is at most 2 j/[e(D-j)]. Consequently

    0 <= R_(a,L)(2j)-m_j <= 2 j/[e(D-j)].

This holds uniformly in every compatible mesh. It is zero at j=0. Thus each limiting even #64 ratio is an actual moment of the compactified energy-difference distribution, not just within a factor two. To avoid exchanging limits, for any finite collection of moments choose an extracted period large enough, then a sufficiently fine mesh for the given period. Compactness gives a probability measure with exactly those limiting moments for all j by a diagonal sequence. Polynomials are uniformly dense on [0,1], so this measure is unique; the ordered limit superior of the absolute discrepancy for every continuous test is zero. This does not assert convergence at a discontinuity or a uniform estimate when j grows with D.

## Exact minimax ambiguity, even with error-free ratios

Let 0<r<s<=1. Suppose two probability measures g,h on [0,1] have the same moments through degree N>=1, and g is supported on [0,r] (a candidate spectral exclusion). Then the largest possible h([s,1]) is exactly

    2 / [1 + T_N(2s/r - 1)],

where T_N is the Chebyshev polynomial. In particular no finite number of exact ratios alone excludes an atom at x=1 (zero energy difference). The formula measures how much low-energy weight can remain hidden, not just whether ambiguity exists.

For the upper bound take Q(x)=T_N(2x/r-1). It is bounded by 1 on [0,r], at least -1 on [0,1], and at least T_N(2s/r-1) on [s,1]. Since the integrals against g and h agree, the claimed bound follows. For equality take the N+1 increasingly ordered extrema x_i of Q in [0,r], and let lambda_i be the Lagrange evaluation weights for evaluating at s. Their signs are (-1)^(N-i), exactly Q(x_i), since s is to the right of all the nodes. Thus sum lambda_i=1 and sum |lambda_i|=Q(s). The signed measure delta_s minus sum lambda_i delta_xi has zero moments through degree N by interpolation. Its positive and negative parts both have mass (1+Q(s))/2. Normalize the negative part as g and the positive part as h. All mass of h in [s,1] sits precisely at s. The endpoint x=0 is the compactification d=infinity; if all d must be finite, replacing the left end by a small positive number gives arbitrarily close examples by repeating the construction on the shortened interval.

## A finite-data upper bound to use in the next estimate

Write Q(x)=sum c_j x^j. For measured ratios with certified absolute errors eps_j at finite period, put eta=sum_{j=0}^N |c_j|(eps_j+2j/[e(D-j)]), with zeroth error taken zero if its normalization is exact. The same pointwise lower bound for Q gives the rigorous certificate

    nu([s,1]) <= [1 + sum c_j measured_R(2j) + eta] / [1 + Q(s)],

clamped to 1 if the computed upper bound exceeds 1. The numerator may be poorly conditioned; one must certify errors and fix N before taking the period limit. This certificate uses positive Wilson two-cut moments only. It does not infer a gap from apparently straight finite-time slopes, nor establish asymptotic bounds on the right-hand side for the actual Wilson law. For the main route, proving it tends to zero at some s<1 after the ordered limits is still the substantive missing estimate. The companion checker verifies exact Chebyshev extremizers at several degrees and tests the finite-period image bound with rational transfer values.
