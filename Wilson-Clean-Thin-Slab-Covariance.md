# Actual Wilson latent-score covariance for a clean thin slab

Dec 15, 2026. This gives a dimension-uniform interacting Wilson estimate **with finite depth, fixed ends (including any residual temporal holonomies), and a product cap restriction on interior links**. It does not claim that the normalized signed correlator is carried by these restricted laws or that an iteration preserves this estimate.

## Hypotheses and statement

Use temporal gauge on a slab of H≥2 bonds. Fix the spatial links at layers 0 and H; if there was a nontrivial temporal holonomy at the end, take it as fixed, absorbing it into the fixed end link values in this gauge. Restrict the interior spatial links to a product of positive-volume geodesic balls of radius less than π/2 in SU(2). Assume on this **whole product** all spatial/temporal plaquettes have distances at most d_s,d_t≤1/4, with

    H²(d_s+d_t²) ≤ κ

for a sufficiently small absolute κ. The layer-0 cut may be varied over a fixed product chart, provided the above caps are fixed independently of this variation and the clean assumptions hold throughout the chart. For selected links e in layer 0, expressed in charts q_e=(s_e,z_e/√β), assume |z_e|≤R and β≥4R²+1. Their natural half-law score (derivative of the temporal coupling, not of purely cut spatial terms) is

    L_e(V)=√β V_(e,perp) − V_(e,0) z_e/s_e,

where V_e is the corresponding layer-1 link, written in the same quaternion frame as q_e. Then the actual restricted interior law obeys

    ||Cov(L)||_op ≤ 1/[(3/4) min_e s_e²] ≤ 16/9 < 2,

independently of spatial volume, number of marked links, coupling or slab depth satisfying the hypotheses.

## Proof

In the thin-slab Hessian calculation in the preceding note, the coefficient of the temporal difference term can be made 7/8 or larger. Indeed for a temporal relative quaternion W close to I, use the exact expression Re W |x−y|² plus the mixed triple-product term. Young's inequality costs a prescribed small amount of the difference term and a fixed constant times d_t²||x||²; Re W→1 uniformly as d_t→0. Since the left side of the thinness condition bounds d_t² itself, κ can be made small enough. The spatial deficit remains C d_s times the sum of squared link variations. The Dirichlet chain inequality then absorbs the total deficit at cost at most a further 1/8, proving precisely

    Hess S ≥ (3/4) β D,
    x^T D x = Σ_(j,e) |x_e(j+1)−x_e(j)|².

This is a comparison of Riemannian quadratic forms via the per-link right-invariant orthonormal frames. Since x_0=0, D≥P_1, the projector to the first layer, as forms. D is strictly positive on interior variations. For an arbitrary cotangent vector g supported on layer 1, the same supremum proof as for the Gaussian covariance gives g^T D^(-1) g ≤||g||². The product SU(2) metric has nonnegative Ricci curvature.

The weighted manifold Brascamp–Lieb variance estimate on a convex domain gives

    Var(F) ≤ ∫ (grad F)^T (Hess S+Ric)^(-1) grad F dμ.

For completeness, solve −(Δ−grad S·grad)u=F−E F with Neumann boundary conditions. The weighted integrated Bochner identity bounds ∫(Lu)² below by ∫ Hess S+Ric on grad u, plus the nonnegative squared second derivative and convex boundary term. Weighted integration by parts gives Var F=∫ grad F·grad u. Matrix Cauchy–Schwarz yields the displayed variance estimate. This argument applies on smooth convex domains; the product of caps follows by exhaustion, for example with smooth convex log-sum-exp approximations to the maximum of the normalized squared component distances, in a slightly smaller product of convex hemispheres. In this finite-dimensional smooth case restrictions converge in integrals by dominated convergence. No boundary offset depends on the signed observable.

Apply the estimate to F=Σ b_e·L_e. Its gradient is supported in the first layer. As a function of ambient quaternion V_e, the differential has operator norm ≤√β/s_e; restriction to the sphere cannot increase it. Summing over e, ||grad F||²≤β||b||²/min_e s_e². Use the inverse comparison and layer-1 support to cancel β. This proves the claim. If the selected cut links share no plaquette, the clean-cut Hessian criterion in the companion note now gives a positive dimension-uniform curvature bound for **this restricted cut law**, whenever the cut tangential alignment and the fixed support conditions there also hold.

## What remains when chaining or conditioning

These product cap restrictions are sufficient, not equivalent to requiring that all plaquettes are clean. That latter region need not be geodesically convex. Without fixing interfaces (or residual holonomies), the exact law of total covariance adds a covariance of conditional means, potentially collective, with no bound deduced here. Without fixing caps the signed terms from configurations not in the product caps likewise need separate control relative to the two-cut baseline. The explicit clean negative-curvature example rules out simply applying the same pointwise Hessian argument on a long half-slab. The thin-slab result is local in lattice time: H=O(β^(1/4)) from only a natural cap d_s=O(β^(-1/2)), far shorter than a fixed physical time once the lattice spacing tends to zero.
