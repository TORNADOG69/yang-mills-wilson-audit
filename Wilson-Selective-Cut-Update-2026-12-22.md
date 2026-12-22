# Draft: selective nonlinear Wilson cut update on microscopic pinned tiles

**Scope.** This is a local quadratic-form comparison for gauge-invariant functions, not a source-innovation lower bound, a power-width block theorem, or a continuum mass-gap proof. It uses the audited pinned affine-Gaussian chart estimates from the December 22 Tanaka follow-up. No repository write.

## 1. Geometry, gauge, and chart hypotheses

Let a four-dimensional lattice box have shell vertices on the boundary of [0,m+1]^4 and interior [1,m]^4. Activate all links with at least one interior endpoint; links with both endpoints on the shell are frozen. Thus every plaquette affected by an active link lies in the box, and gauge transformations equal to identity on the shell act only on active links. Several tiles may be updated together provided their active-link sets have no mutually interacting plaquettes. Condition on the common frozen complement B; the tile laws then factor.

Choose a fixed spanning tree of the connected shell, rooted at a fixed shell vertex, and an interior forest connecting every interior vertex to the shell, of depth O(m) (e.g. coordinate columns). Gauge the shell tree using the frozen shell links, and gauge the interior forest. The latter is an exact Haar change of variables: interior forest gauge variables are Haar factors independent of the remaining free-link chart, and gauge-invariant functions do not depend on them. The shell-tree root convention makes normalized links transform under any gauge transformation by common conjugation at the root. All constructions below (norms, affine Gaussian, geometric reflection, matching density) commute with that common conjugation. One may keep the forest gauge variables fixed during the update and reconstruct original links equivariantly.

On the free links write v_e=sqrt(beta) log U_e, using the near-identity chart. Assume the pinned exterior satisfies the prior good-completion criterion and the audited chart estimate holds on a convex common coordinate cap C0: relative to the affine Gaussian law
  gamma(dv) proportional to exp[-(1/2)||d v+b||²] dv,
the actual reduced Wilson density has unnormalized ratio e^{±eta} there, with eta=o(1), and every active log link has norm at most R_log. Here d is the linear curl restricted to free tree-gauge link coordinates, injective because zero relative curl gives a gradient with zero shell potential, then the forest fixes it. The earlier m=beta^.022 chart is an instance (R_log approximately beta^-.397, eta approximately beta^-.103, subject to the pinned energy/good-exterior conditions). We only need bounded eta and R_log m^(5/2)=O(1) for the form comparison.

The cap can be taken as product Euclidean log balls, optionally intersected with a linear affine curl-energy ellipsoid; use the prior pointwise Taylor/Haar bounds on that convex domain. The conditional Gaussian mean is v0, minimizing ||d v+b||², and curvature c0=d v0+b. The homogeneous curl space Im d is invariant under coordinate reflection of the symmetric box, with the signed plaquette permutation R (re-tree-gauge modulo exact gradients if necessary). Let S(v)=v0+d^{-1}R d(v-v0). S is an affine involution preserving gamma. Take C=C0 intersect S(C0), a convex S-invariant cap. The prior high Gaussian cap probability ensures nonemptiness in the intended chart regime; if a cap is empty or the exterior certificate fails, the update is identity. Normalize pi_C and gamma_C on C; their density ratio is e^{±O(eta)}. No exterior witness needs to be chosen in the update, only a gauge-invariant good-exterior certificate.

## 2. Exact selective nonlinear Gibbs kernel

Given the actual tile law pi, split into C and C^c. Auxiliary law is gamma_C with weight pi(C), plus outside tags carrying the original pi|_{C^c} unchanged. Couple pi_C to gamma_C by maximal common-coordinate matching: common density min(p,q), residuals coupled independently. Outside tags match the original configuration exactly. Let C_op:L²(pi)→L²(auxiliary) be conditional expectation given the auxiliary variable. Let R_op be S on the Gaussian cap and identity on outside tags. Then
  K=C_op^* R_op C_op
is a selfadjoint Markov kernel preserving pi exactly. It changes only active tile links, leaves outside-cap configurations fixed, and is identity on bad exteriors. It is nonlinear and rejection-free as a stationary kernel; it does not require a sitewise orthogonal action-preserving swap.

Exact identity:
  <f,(I-K)f> = ||f||²-||C_op f||²+2||P_- C_op f||²,
  P_-=(I-R_op)/2.
Since K fixes constants on the cap and is identity outside,
  <f,(I-K)f> ≤ 2 pi(C) Var_{pi_C}(f).
Also the residual densities of maximal matching are pointwise bounded by O(eta) times pi_C or gamma_C. Subtract the pi_C mean of f and estimate conditional variance of f(X) given auxiliary Z using the same-coordinate estimator f(Z) on the cap. Matched part contributes zero; unmatched part ≤2f(X)^2+2f(Z)^2, giving
  ||f||²-||C_op f||² ≤ C eta pi(C) Var_{pi_C}(f).
Outside tags contribute zero. These are exact form comparisons with no probability-of-tail or L-infinity source penalty.

## 3. Cap Poincare estimate in physical gauge-invariant gradient

Let V_rel denote full real active-edge variations (one Lie algebra color at a time), extended by zero on shell-shell links. Quotient by relative gradients d0 lambda with lambda=0 on shell. The orthogonal Coulomb representative u_C has divergence zero at every interior vertex. The discrete relative Hodge estimate is
  ||d u_C||² ≥ c m^-2 ||u_C||².
Proof: reflect the box across its faces to the doubled periodic box. For edge component i, across a face perpendicular to j use odd extension if i≠j (tangential edges vanish on face), even extension on staggered edge midpoints if i=j. Relative divergence extends as zero: at a face normal contributions cancel and tangential links vanish, including intersections. Curl components extend with the corresponding signed form parity; original and doubled norms differ by bounded copy factors only. Every edge component has zero mean by odd reflection across some perpendicular face. On the doubled torus the exact Fourier Hodge identity curl²+div²=scalar discrete Laplacian form gives the smallest nonzero eigenvalue c/m². This proves the estimate. Apply separately in three Lie algebra colors.

The tree representative u_T of u_C differs by d0 lambda (lambda=0 shell), chosen to vanish on interior forest edges. Since each forest path has length O(m) and there are O(m⁴) interior vertices, Cauchy-Schwarz along paths gives ||lambda||≤C m^(5/2)||u_C||. The linear coordinate change preserves convexity of the cap. In Coulomb coordinates, the affine Gaussian precision is at least c/m². Neumann Brascamp-Lieb on the convex truncated Gaussian (corners by approximation), followed by the bounded RN comparison, bounds cap variance by C m² times the squared gradient in scaled Coulomb coordinates.

Convert that gradient to the original Wilson gradient. At a near-identity gauge-fixed configuration, the differential of exp/log in left tangent coordinates is J_e=I+O(R_log). A variation u_T=u_C+d0 lambda in scaled log coordinates gives physical tangent beta^-1/2 J(u_C+d0 lambda). The exact nonlinear gauge vertical vector is D_q lambda, with components lambda_x-Ad_{q_e} lambda_y (consistent sign convention for d0). Gauge invariance annihilates this exact vector because all incident interior links are active and lambda=0 on shell. Moreover
  ||J d0 lambda-D_q lambda|| ≤ C R_log ||lambda||.
Thus for any gauge-invariant f on the full lattice, with its exterior held fixed,
  |d f(u_C)| ≤ C beta^-1/2 (1+R_log m^(5/2)) ||nabla_active f|| ||u_C||.
This uses actual left-invariant gradients; forest gauge conjugations preserve their norm. Combining with the Gaussian cap Poincare estimate gives
  Var_{pi_C}(f) ≤ C (m²/beta) E_{pi_C} ||nabla_active f||².
Constants uniform in good pinned exteriors under the stated chart bounds. We make no claim for arbitrary non-gauge-invariant f or outside the convex chart.

## 4. Global selective form and tensorization

Multiply the cap estimate by pi(C), integrate over frozen exteriors, and use Section 2. For all gauge-invariant f,
  <f,(I-K)f> ≤ C (m²/beta) E_mu sum_{active e} |nabla_e f|²,
  ||f||²-||C_op f||² ≤ C eta (m²/beta) E_mu sum_{active e}|nabla_e f|².
Bad exterior and outside-cap states give zero update form, so no union-over-volume or tail-probability penalty is introduced. This is a global inequality for the selective kernel, not an approximation of a full unselective redraw.

For independent tiles conditioned on the common complement, product K_i and product coupling are well-defined. Selfadjoint Markov K_i have spectrum in [-1,1]; for scalar lambda_i in this interval, 1−product lambda_i ≤ sum(1−lambda_i) by induction. Thus the form bound tensorizes even though reflection kernels can have negative eigenvalues. The compression bound tensorizes similarly with positive C_i^*C_i. Integrating the conditional product inequalities yields the same C m²/beta bound summed over all selected active links, without a tile-count factor.

The actual registered cut forecast h is gauge invariant, so this **upper** form comparison applies also when tiles touch the cut. It does not prove <h,(I-K)h> is large, nor that h is odd in the Gaussian tile fluctuations. Global spatial oddness includes reflection of the exterior skeleton; conditioning on that skeleton can leave all surviving odd information there or in its coefficients. The previous offcut bare-shear reflection result does not address propagated h. Microscopic m remains polynomial in beta; the chart comparison is not established at required power width r=a^-0.15. No signed physical contraction, clipped delta, or continuum mass gap is claimed.

