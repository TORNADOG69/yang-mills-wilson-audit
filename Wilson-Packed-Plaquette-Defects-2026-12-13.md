# Packed plaquette defects at logarithmic Wilson coupling

13 December 2026 · Exact finite-lattice inequality; no continuum gap claim.

The block-local small-plaquette estimate in [#26](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/26) and the fixed-fiber minimum in [#86](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/86) are useful, but a global small-field restriction on the original unconditioned Wilson integral cannot be justified merely by taking the bare coupling large along a logarithmic trajectory. This note reuses the cap argument in [Sharp-Staple-Tails](Sharp-Staple-Tails.md) and packs an extensive family of exactly decoupled conditional defects. Its test concerns fine plaquettes, not the straight coarse products in [#50](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/50).

## Statement

Let L be even, L >= 4, on the periodic four-dimensional SU(2) Wilson lattice, with density proportional to exp(beta sum_p Re U_p) relative to product normalized Haar, one unoriented plaquette per positive coordinate pair. Here Re U = Tr(U)/2 in the fundamental representation. Write theta_p = arccos(Re U_p) and k = max(1, 6 beta). There is a deterministic family of L^4/8 distinct (0,1) plaquettes for which the number with theta_p > r stochastically dominates Binomial(L^4/8, q_k(r)), where

    q_k(r) = [integral_r^pi sin^2(t) exp(k cos t) dt]
             / [integral_0^pi sin^2(t) exp(k cos t) dt].

The domination applies to every deterministic subset of this family, using that subset's size instead. In particular,

    P(max_p theta_p <= r) <= exp(-L^4 q_k(r)/8).

For each fixed 0 < r < pi and k sufficiently large,

    q_k(r) >= [sin^2(r)/(8 pi e)] sqrt(k) exp[-k(1-cos r)].

For negative trace, the separate elementary bound q_k(pi/2) >= sqrt(k) exp(-k)/48 holds for all k >= 1.

Thus for any beta(L) <= C log L eventually, and any fixed r with 6 C (1-cos r) < 4, the probability of a globally r-small configuration tends to zero. In particular if beta(L) <= (log L)/2 eventually, negative-trace fine plaquettes occur with probability tending to one. In that regime the packed count already exceeds half its binomial lower mean with failure probability at most exp(-L/3072) for sufficiently large L. This is a probability statement on bare plaquettes, not a bound on defect clusters or a density comparison at fixed blocked outputs.

## Exact conditional packing

Keep just the links in direction 0 whose starting sites have all three spatial coordinates even; condition on all remaining fine links. Any elementary plaquette contains at most one kept link: if it has two direction-0 edges, their spatial coordinates differ by a unit step, which flips a parity also across the even periodic seam. Hence conditioned on the complement the kept links are independent. Each has a density proportional to exp(k_e m_e dot U_e) on the unit three-sphere, where 0 <= k_e <= 6 beta since the edge lies on six plaquettes each contributing one unit quaternion to its linear source. The standard heat-bath representation is also reviewed in [Majumdar, page 5](https://www.icts.res.in/sites/default/files/pushanmajumdar.pdf#page=5).

Assign to each kept link the positive (0,1) plaquette anchored at its starting site. Its holonomy is a left/right translate of that link (or its inverse under another orientation convention), and the small-angle condition is thus a spherical cap of radius r about a fixed but exterior-dependent center. These target plaquettes are all distinct. Among caps of that Haar volume, the cap about the conditional mode maximizes mass: it is a density superlevel set, so comparing the portions outside the intersection proves the claim. In the centered law the tail decreases with concentration, since increasing concentration tilts by an increasing function of cos(theta). Every conditional probability of a defect is therefore at least q_k(r). Conditional independence and coupling Bernoulli indicators by common uniforms prove stochastic domination, preserved on averaging over the exterior.

## Tail constants and consequences

With normalized radial Haar density (2/pi) sin^2(t), the centered normalizer satisfies Z_k <= 4 e^k k^(-3/2) for k >= 1. Indeed sin(t) <= t and 1-cos(t) >= 2 t^2/pi^2 for 0 <= t <= pi; extending the resulting Gaussian integral to infinity gives e^k k^(-3/2) pi^(5/2)/(4 sqrt(2)) < 4 e^k k^(-3/2). For k large enough that 1/k <= min((pi-r)/2, sin(r)/2), integrate the numerator on [r,r+1/k]. There sin(t) >= sin(r)/2 and cos(t) >= cos(r)-1/k, yielding the stated constant after division. If k remains bounded, q_k(r) is bounded below by a positive constant.

For r=pi/2 use u=cos(t) and restrict u to [-1/(2k),0] in the same normalized numerator. On this interval sqrt(1-u^2) >= 3/4 and exp(k u) >= 1/2. The numerator is at least 3/(8 pi k) > 1/(12k), using pi < 4. Divide by Z_k to obtain q_k(pi/2) >= sqrt(k) e^(-k)/48. If beta <= (log L)/2 and L >= 4 then 1 <= k <= 3 log L, so the lower binomial mean is at least L/384. The standard binomial lower-tail Chernoff bound at half the mean is exp(-mean/8). More generally, the r-tail lower bound gives diverging mean under the strict exponent condition in the statement.

## Scope and next estimate

This does **not** challenge the classical minimum on a prescribed magnetic fiber, nor does the conditional independence apply after imposing those coarse constraints. It rules out replacing the unrestricted, bare Wilson law by a single global all-small event with a small discarded probability along the specified trajectories. Even a vanishing density of defects does not imply a small probability of any defect. A useful next step is a conditional large-field polymer bound compatible with the averaged-link map and signed reflected shear insertions, uniformly in cutoff and volume; in particular, a bound on weighted connected polymers rather than a prohibition on every defect. The physical decay estimate in [#64](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/64) remains open.

Reproduce the exact geometry, noncommutative separated-action checks, and rational constant comparisons with python3 check_packed_plaquette_defects_20261213.py. The analytic Haar tail argument above is not a numerical fit.
