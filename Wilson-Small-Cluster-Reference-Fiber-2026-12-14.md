# Removing a whole spatial plaquette in the Wilson low-energy space

14 December 2026. The common-reference comparison below improves the two-link channel bounds in [#106](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/106) and [#107](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/107). It applies to the original interacting Wilson transfer and does not iterate one-link estimates or assume independence. It does not prove a gap.

## Fixed-cluster statement

Use the isotropic SU(2) Wilson transfer after the ground-state transform as in #103. Take a fixed finite set S of m spatial links and let Z=Y outside S, P_S=E_μ(·|Z). Let r_e be the number of spatial plaquettes meeting S in exactly the link e, and J the number of spatial plaquettes meeting at least two links of S. Suppose all r_e>0. With d=10⁻⁸ and ε=1/1000, put

    γ_S = Σ_(e in S) (2+ε)²/(2 r_e) + 2d J.

For a vector f in the [0,E] physical energy band, β≥1 and under the spatial volume and cutoff hypotheses of [quadratic pressure](Wilson-Quadratic-Pressure.md),

    ||(I−P_S)f||² ≤ C_(E,S) [a β^(3m) exp(γ_S β) + β⁻²] ||f||².

Constants depend on fixed cluster size but not its location or the eligible volume. In particular, the error vanishes on the additional trajectory β=(11/(3π²)+o(1))log(1/a) if γ_S<3π²/11.

* All four edges of one elementary spatial plaquette: each r_e=3 and J=1, so γ_S<67/25<3π²/11. This tests a genuine interacting plaquette, not four separate projections.
* Five spatial links with no common spatial plaquettes: r_e=4 and J=0, giving γ_S<67/25. The Wilson vacuum weight can still correlate these links; no factorization of it is used.

## 1. A single reference works for every incoming slice and latent slice

Call Z good if some assignment on S makes each incident spatial deficit at most d. For good Z choose a Z-measurable reference u* with all those deficits at most 2d (the first qualifying tuple in a fixed countable dense set suffices). Conditional on the previous X, next W and Z in the stationary path, the log density divided by β is, up to a constant,

    F(u) = Σ_e (s_e + X_e + W_e)·u_e + Σ_p shared half-trace_p(u).

Here s_e sums the r_e staples of plaquettes meeting S only at e, and the shared terms retain their full nonlinear dependence. This follows from the two exact transfer kernels; the middle vacuum factor cancels, while the middle spatial multiplier is squared. Each external staple is within 2√d of u*_e, so write s_e = r_e u*_e + b'_e with ||b'_e||≤4·2√d<ε. For any unit v and any b, by concavity of the square root,

    |rv+b| − (rv+b)·v ≤ |b|²/(2r),   r>0.

Apply it with v=u*_e and b=b'_e+X_e+W_e. Shared terms can improve by at most 2d each above their reference values, because no half-trace exceeds 1. Thus max F−F(u*)≤γ_S simultaneously for every X,W. No assumption on the mixing law of W is needed.

For all u in the product of chord balls of radius β⁻¹ about u*, only the incident spatial terms and two temporal terms per link can vary; quaternion multiplication and inversion preserve distances. Telescoping each plaquette product gives |F(u)−F(u*)|≤6m/β. Since the conditional normalizer is at most exp(β max F) under normalized Haar, the density on these balls is at least exp(−βγ_S−6m). Each S³ chord ball has Haar mass ≥c β⁻³ for β≥1. Hence each conditional row dominates p_β times normalized Haar on this common product, with p_β=c^m β^(−3m) exp(−βγ_S−6m). This persists on mixing over W. The cap is used only for a dominated measure; no restriction is imposed on the actual Wilson law.

## 2. Transfer comparison and weak exteriors

At good Z the forward row Dobrushin coefficient is ≤1−p_β. The reverse coefficient is ≤1. As in #103, the composed U→X→U channel is self-adjoint nonnegative in the conditional U marginal, and its bounded kernel and oscillation contraction give mean-zero norm ≤1−p_β. Total variance then gives p_β E[1_good Var(f(Y)|Z)] ≤ <f,(I−T²)f> ≤2aE ||f||².

On bad Z every assignment to S has at least one incident plaquette deficit greater than d. Thus 1_bad≤(βd)⁻² Σ_incident (β E_p)². Bound E[1_bad Var(f(Y)|Z)] by E[1_bad |f(Y)|²] and apply the midpoint quadratic pressure form at each of the m link stars. Repeated plaquettes merely enlarge the nonnegative bound. This costs C_(E,S) β⁻² ||f||². The proof uses no estimate on the density of physical low-energy states. The good event and final projection are gauge equivariant even though a measurable reference need not be chosen equivariantly.

## Limit of this comparison

It provides a bona fide finite cluster on which a collective estimate survives refinement; it is not uniform as the number of links grows. The exponent is still a sum over the omitted set, and interior links with r_e=0 are not covered. Extending this to multiscale physical shear requires a connected estimate that does not pay independently for every omitted link and controls the new action after averaging. Neither the cutoff-to-periodic trace bridge nor the normalized long-time bound in [#64](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/64/files) follows from this local estimate.
