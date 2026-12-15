# Actual SU(2) Wilson action has negative horizontal curvature on arbitrarily clean slabs

Dec 15, 2026. This is an exact obstruction to direct uniform convexity of the clean interior action as a way of proving the latent covariance estimate. It does not give negative curvature for the integrated cut law or a statement about a continuum mass gap.

## Setup and identity

Take a finite slab with spatial periodic torus of side M≥3, layers j=0,…,H, and Dirichlet spatial links on the two ends. In temporal gauge all time links are I. Use E_p=1−Tr(U_p)/2. Identify SU(2) with unit quaternions, and take orthogonal unit imaginary generators X,Y. For real u,v one has exactly

    1−Re(e^{uX} e^{vY} e^{−uX} e^{−vY}) = 2 sin²u sin²v.

Indeed conjugation by e^{uX} rotates Y by angle 2u; taking the scalar part of the product of the two unit quaternions in Y directions gives cos²v+sin²v cos(2u).

At every site in layer j define

    U_1(j;ε) = e^{(θ+ε f_j)X},    U_2(j;ε) = e^{(θ−ε f_j)Y},    U_3(j;ε) = I,
    f_0=f_H=0.

All other links are fixed as above. This is a product of one-link geodesics, not a coordinate-only second derivative. The temporal plaquette angles are ±ε(f_(j+1)−f_j) for directions 1,2, and zero otherwise. The spatial 12 plaquette energy at layer j is

    2 sin²(θ+ε f_j) sin²(θ−ε f_j)
      = 2(sin²θ−sin²(ε f_j))².

The 13 and 23 plaquettes are trivial. Half weight instead of full weight on end layers makes no difference, because f vanishes there. The second derivative of the total Wilson action along the path is therefore exactly

    β M³ [ 2 Σ_(j=0)^(H−1) (f_(j+1)−f_j)² − 8 sin²θ Σ_(j=1)^(H−1) f_j² ].

With f_j=sin(π j/H), it is strictly negative if H>π/(2θ) for 0<θ<π/2. This uses the first exact Dirichlet eigenvalue 4 sin²(π/(2H)).

## Why this isn't a gauge direction or a large-field example

At each layer the variation on direction 1, in right-invariant coordinates, is f_j X (direction 2 is −f_j Y), spatially constant and commuting with its own background link. Pair with any infinitesimal gauge direction. Adjoint transport through that background link fixes X (or Y), so in the pairing the contributions are a signed difference of the site generators at the ends of each link. The spatial sum telescopes by periodicity, at each layer separately. No temporal-link variation was added. Hence the direction is orthogonal to the gauge orbit in the product metric, even allowing layer-dependent site generators, and in particular to residual temporal-gauge transformations. This is a curvature statement in a physical, not pure-gauge, direction. The computation makes no choice of ghost or gauge-fixing term.

At ε=0, time plaquettes and the other spatial orientations are trivial. The nontrivial plaquette distances ρ=2√E equal 2√2 sin²θ. Set θ=c/√β for any c>0. The links are at distance c/√β from identity, and the nontrivial plaquette distances are O(1/β), below any fixed positive natural cap scale O(1/√β) for sufficiently large β. The same is true in an open ε neighborhood by continuity (for each finite slab). If a natural link cap is imposed as well, pick c strictly below its radius. One may satisfy H>π/(2θ) while keeping the entire background this clean; H only needs to be a suitable constant times √β. Spatial tangent staple sums align up to O(θ²) because all plaquette mismatches do, and the temporal staples equal the corresponding link at ε=0.

Thus no universal positive lower Hessian comparison with the Dirichlet quadratic Wilson reference holds on clean slabs under only pointwise small-field assumptions, even in actual Wilson theory and after discarding pure gauge directions. The negative magnetic term is proportional to the background curvature and acts on a collective spatially constant, slowly varying mode. The reference temporal cost of that mode decays as H^(-2), so small local curvature does not make the comparison uniformly perturbative.

This rules out deriving the posterior score covariance ceiling by applying a single pointwise convexity bound to the unrestricted depth of the half-slab on natural caps. It does not rule out convexity with additional structure, averaged covariance bounds, or a weighted bound on the actual shear. The constructed background need not carry appreciable probability in the 4D half ensemble; the argument should never be used as evidence for gaplessness.

## Matching positive statement for thin slabs

There is a useful converse with exactly this depth scaling. Let d_s bound the geodesic distance to I of all spatial plaquettes, and d_t similarly bound the temporal plaquettes, with d_s,d_t≤1/4. For arbitrary product geodesic variations of the spatial links, write x_e(j) in right-invariant coordinates, with x_e(0)=x_e(H)=0. Universal constants c,C>0 give

    Hess S/β ≥ c Σ_(j,e) |x_e(j+1)−x_e(j)|²
                      − C(d_s+d_t²) Σ_(j,e) |x_e(j)|².

For a temporal plaquette the unvaried relative holonomy is W=w0+w_vec. Up to inversion or cyclic permutation the varied trace is Re(e^(−εx) W e^(εy)). Its energy second derivative is w0 |x−y|² plus a triple product of absolute value at most 2 |w_vec| |x| |x−y|. This uses (x×y)=(x×(y−x)); bounding by Young's inequality gives ≥c|x−y|²−C d_t² |x|². For a general spatial plaquette rewrite the varied holonomy as a product of four increments e^(ε z_k) and the baseline W, moving each increment through the fixed factors. The z_k are the four variation vectors up to signs and norm-preserving adjoint transports. Its product second derivative, before multiplication by W, has scalar part −|Σ z_k|² and imaginary part 2Σ_(k<l) z_k×z_l. Thus its energy Hessian is ≥−C d_s Σ_k|z_k|²; the scalar contribution is nonnegative. Each varied link belongs to four such plaquettes in 3 spatial dimensions. Summing proves the inequality.

By the finite Dirichlet chain inequality, the negative term can be absorbed with a uniform margin whenever H²(d_s+d_t²)≤c' for a sufficiently small universal c'. The clean negative-curvature configuration above has d_t=0, d_s∼θ², and H∼1/θ, so the order of this depth criterion cannot be improved from the two sup-distance assumptions alone. On natural d_s=O(β^(-1/2)) caps it guarantees a one-slab estimate only up to order β^(1/4) layers. The previously verified negative background specifically has the tighter d_s=O(β^(-1)) and shows a failure already at order √β layers. Neither statement guarantees the required normalized control across a number of slabs that grows as the cutoff is removed.
