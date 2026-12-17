# Local frame mixing survives one uniformly gapped Gaussian determinant

Dec 17, 2026. A sufficient criterion for a local alternative to [#188](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/188), in an additive Gaussian fiber model. It is not a verification that the one-loop Wilson comb of [#187](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/187) has such a representation.

## Statement

Let one finite frame variable s_i be attached independently to each site i of a periodic d-dimensional lattice, with arbitrary strictly positive site priors. Write the conditional Gaussian Hessian as

    H(s) = H_0 + sum_i B_i(s_i),  supp B_i ⊂ S_i × S_i,

where S_i is contained in the radius-r ball about i; the number of matrix coordinates (including internal colors) in S_i is at most q. All H have interaction range at most R >= 1. Assume m I <= H(s) <= M I uniformly in all configurations and volumes, and ||B_i(a) - B_i(b)|| <= epsilon. Integrating the Gaussian gives the frame law proportional to the product prior times det(H(s))^(-1/2). No small bound on the full sum of perturbations is assumed, other than the displayed positive spectral window.

For 0 < m < M, put rho = 1-m/M and L_ij = ceil(dist(S_i,S_j)/R). An upper bound for the single-site total-variation influence of j on i (i != j) is

    D_ij = (q epsilon² / (2 m²)) rho^(2 L_ij).

In particular, if sup_i sum_{j!=i} exp(alpha dist(i,j)) D_ij = theta_alpha < 1 for some alpha > 0, frame observables with fixed local supports have exponentially decaying connected covariance, uniformly in volume. Since dist(S_i,S_j) >= (dist(i,j)-2r)_+ and the lattice has polynomial ball growth, any alpha smaller than -2 log(rho)/R admits a volume-independent sufficiently small epsilon. The case m=M has identically constant H and no determinant interaction.

## Proof of the influence bound

Fix the other frames and four combinations at i,j. Interpolate the two updates independently: H(u,v)=H(0,0)+u Delta_i+v Delta_j. Additivity makes this the bilinear convex combination of the four corner matrices, so all interpolants have the same window and range. For any such matrix, the geometric series for H^(-1) about M I has terms of range nR. Therefore

    ||P_i H^(-1) P_j|| <= M^(-1) sum_{n>=L_ij} rho^n = rho^L_ij/m.

This is a direct special case of the general sparse matrix decay mechanism in [Benzi–Razouk](https://etna.ricam.oeaw.ac.at/volumes/2001-2010/vol28/abstract.php?pages=16-39).

For the negative log determinant weight W = (1/2) log det H, its mixed derivative is -(1/2) tr(H^(-1) Delta_i H^(-1) Delta_j). The trace can be taken on S_i. It is bounded by (q/2) epsilon² ||P_i H^(-1) P_j||², including when the supports overlap. Double integration gives D_ij for the absolute change in conditional log odds between any two values at i. Equivalently the change in the unnormalized log weights as a function of s_i has oscillation <= D_ij. Exponentially interpolate the two conditional laws; for each event E, the derivative of P(E) is its indicator's covariance with that log-weight change, of magnitude <= D_ij (in fact <= D_ij/4). Integrating gives the stated conservative TV constant. Priors cancel from the mixed log odds.

For the covariance conclusion, apply the single-site comparison theorem of [Rebeschini–van Handel](https://arxiv.org/abs/1308.4117) on the complement of the conditioning support T. Boundary disagreements at j in T propagate along paths with total influence bounded by the corresponding entries of sum_{n>=1} D^n. The weighted row norm of that series is <= theta_alpha/(1-theta_alpha) by the triangle inequality for distance. For f supported in S disjoint from T, variation in E[f | s_T] is consequently bounded by sum_{i in S} osc_i(f) times theta_alpha/(1-theta_alpha) times exp(-alpha dist(S,T)). Here osc_i is the largest change of f from one site update. Multiplying by the range of a second observable g supported in T gives the same bound for |Cov(f,g)| times osc(g). All constants are independent of the lattice size.

## Reading this into the quartic test

If one adds frame-dependent, strictly local quadratic response vertices at two disjoint coarse profiles, their contribution to the frame covariance term of #188 has the bound above. For instance the Gaussian fiber determinant at the origin can be followed by adding x² f(s)/2 + y² g(s)/2 to the action. Its mixed fourth derivative is exactly -Cov(f,g); this proof controls it without assuming that the frames remain independent after Gaussian integration. This does not bound the other two terms of the general #188 formula for an interacting Wilson pushforward. Nor does a fixed coarse-lattice rate by itself give a uniform physical gap after repeated blocking.

The next Wilson-specific test is whether changing one local comb frame can actually be represented on a common fiber space by a small, localized perturbation, with any measure Jacobian obeying a comparable conditional log-odds bound, plus localized quadratic insertions. The #187 numerical plane splits do not imply any of these hypotheses. The target remains unrestricted normalized shear [#64, Eq. (6)](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/64).

The checker verifies the claimed bound in an exactly enumerated nearest-neighbor Gaussian ring with one diagonal perturbation per spin and unequal priors. It computes odds and derivative-based influence using rational determinants; it also checks an explicit rational decay bound for the frame covariance. It is not a 4D Wilson simulation.
