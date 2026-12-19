# Vacuum-weighted shear can discard the very flat endpoint boxes

19 December 2026. Follow-up to the pointwise flat-holonomy examples [#211](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/211) and [#212](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/212). This is an analytic estimate for the actual isotropic four-dimensional SU(2) Wilson law, not a shear decay bound.

## Uniform small-ball estimate on a time slice

Use normalized Haar and plaquette weight exp[-beta (1 - Re Tr(U_p)/2)] on the periodic spatial L^3 lattice, L >= 4, with temporal period at least 3 steps. Let B_rho be the slice event that every spatial plaquette has principal SU(2) angle at most rho from I, with 0 <= rho <= pi. This is gauge- and center-invariant. Write m = L floor(L/2)^2. Uniformly in temporal period,

    P(B_rho) <= min{1, 5 (1+6 beta)^(3/2) rho^3}^m.

Choose the direction-1 spatial links (x,2i,2j) on the designated time slice, for every x and 0 <= i,j < floor(L/2). The chosen y and z coordinate sets have no cyclic nearest neighbors, including when L is odd. No plaquette contains two chosen links: the opposite direction-1 edge is shifted in direction 2, 3, or time. For each chosen link mark its positively based 1-2 plaquette, which contains just that chosen link. The marked plaquettes are distinct.

Condition on the complement of the chosen links in the full four-dimensional lattice. Their conditional laws factor exactly, since the Wilson exponent is a sum of plaquette contributions. Each conditional has Haar density proportional to exp[-k(1 - q dot q*)] in quaternion coordinates, with k = beta times the staple-sum norm <= 6 beta; take any q* for zero staple. With r = (1+k)^(-1/2), on the ball of angular radius r around q* the shifted exponent has magnitude at most k r^2/2 <= 1/2. A normalized Haar angular ball of radius r <= 1 has measure at least r^3/12 (the elementary bound in #211), so the density is everywhere at most 12 exp(1/2)(1+k)^(3/2). Any ball of radius rho has Haar measure at most 2 rho^3/(3 pi), from sin(theta) <= theta in the Haar formula. Thus the probability of a ball at any center is at most min{1,5 (1+6 beta)^(3/2) rho^3}, since 8 exp(1/2)/pi < 5.

The event for a single marked plaquette is exactly such a ball constraint on its one chosen link, by bi-invariance, with its center determined by the conditioned links. Tensorize the bound and remove conditioning. The proof does not assume typical staples or compare to a Gaussian action. At fixed L,beta the same bound passes to the stationary vacuum marginal by sending the temporal period to infinity: the normalized transfer powers converge to the ground-state projection (strictly positive compact kernel), and the estimate is uniform in the period.

## Effect on the signed two-time comparison

For bounded insertions F and G, at any two slice times s,t and in either the periodic law or its fixed-lattice vacuum limit,

    |E[FG] - E[FG 1_{B_rho^c(s)} 1_{B_rho^c(t)}]|
        <= 2 ||F||_infty ||G||_infty P(B_rho).

This is the union bound and holds for signed products. For a connected covariance of individually truncated F,G, the two changes to their means cost at most a further 2 ||F||_infty ||G||_infty P(B_rho). It therefore applies before summing any fixed linear contrast such as the centered second difference, with the corresponding sum of absolute coefficients. If the endpoint labels differ from any exactly flat background by at most delta in angular distance on every link, their plaquettes differ from I by at most 4 delta. This holds also in the union of the boxes over all site gauges and center twists, or all exactly flat backgrounds, without a union penalty. Thus the exclusion of B_rho discards the endpoint boxes at rho=4 delta whenever that radius is small enough.

For rho <= 1/[4 sqrt(1+6 beta)], the probability is at most (5/64)^m. At fixed spatial physical side P and L=P/a this is exp[-c (P/a)^3] for some c>0. Along logarithmic beta(a), the witness box radii in #211 and #212 lie inside this radius for all k >= 1 at sufficiently small a. For any polynomially bounded insertion sup norms and any reference denominator bounded below by a finite power of a at that fixed P, the replacement error divided by that denominator is smaller than every power of a. This last relative statement is expressly conditional on the denominator estimate; it is not a lower bound for it. The finite-lattice probability and absolute signed error estimates are unconditional.

## Remaining estimate

The literal near-flat boxes underlying #211 and #212 have negligible stationary contribution at the stated scales, even after taking their gauge and center saturations. This does not estimate holonomy restrictions on typical configurations: a winding angle can be unusual while local plaquettes fluctuate normally. Nor does the estimate provide an L2 operator norm on the complement or a physical exponential time bound. The next missing input is a signed or state-weighted physical-block estimate on the much larger complement, or a bound on a gauge-invariant winding restriction there.
