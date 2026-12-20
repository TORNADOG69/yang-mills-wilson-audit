# Dense bare-shear redraw variance and repeated-cell weights

20 December 2026. Based on [#248](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/248), the actual selected section in [#64](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/64) and [#236](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/236), and the original Wilson deficit comparison [#36](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/36). These are results about microscopic thermal fluctuations and reflection-aligned repeated marks. They do not establish a separation-uniform lower on the propagated shear or the mass gap.

## 1. The summed quadratic germ is nonzero

Write Q_o for the ordinary homogeneous quadratic Taylor term of the actual selected P_q(o,U) in local link logarithms. #248 proves Q_o has no lower terms and agrees on first radial jets with q(B)=B10·B20+B13·B23. Gauge invariance implies Q_o(A+∇φ)=Q_o(A) for every discrete vertex gradient (compare a gauge transform by exp(sφ) of exp(sA), using the zero first derivative). The polarization therefore kills exact gradients. We need more than a nonzero Q_o at one site: the aggregate of translates cannot be a null lattice divergence.

For a fixed nonzero Lie color T, take a smooth compactly supported abelian connection on R⁴ with A_1=A_2=φ T, A_0=A_3=0 and ∂0φ or ∂3φ nonzero. Choose an auxiliary grid h, and let link tangent v_e be the line integral of A along each h-edge, so only finitely many links are nonzero. In any fixed stencil relative to anchor x, with lattice offset ξ, expand the link tangent:

v_i(x+ξ)=h A_i(hx)+h² Σ_j (∂_j A_i)(hx)ξ_j + (h²/2)∂_i A_i(hx)+O(h³).

Subtract the exact discrete gradient of h A(hx)·ξ+(h²/2)ξ^T Sξ with S the symmetric part of the derivative. The midpoint term cancels because S_ii=∂_i A_i. The remainder is h² B_ij ξ_j+O(h³) with B the antisymmetric half derivative. The affine radial part is exactly the link direction read by Sound.projects, as in #248, so Q_o(v)=h⁴ q(B(hx))+O(h⁵) uniformly on the fixed stencil. Summing over O(h^-4) roots gives in the auxiliary limit

Σ_o Q_o(v) → (||T||²/4) ∫[(∂0φ)²+(∂3φ)²] >0.

Fix one sufficiently small auxiliary h once. This produces a finite-support velocity whose summed quadratic is nonzero; it is not a second continuum limit in the Wilson measure. Since the aggregate is quadratic, there is already a nonzero restriction to at most two oriented link-color coordinates (choose a nonzero diagonal or off-diagonal coefficient). Call the resulting fixed finite direction v and S=Σ_o Q_o(v)≠0. All overlapping anchors are included. Enlarge a rectangular box so the active edges are strictly interior. Its graph remains connected after deleting at most two edges (each removed edge has disjoint plaquette detours), so choose a fixed gauge tree avoiding the active edges. This suffices for the Haar maps of #248 on those edges.

## 2. Variance of an actual dense smooth bare smear

On the actual mesh a, let H_a=Σ_o γ_a h_0(ao) P_q(o,U) for a fixed nonzero compact smooth real weight h_0 and common scalar γ_a. Choose an open physical region where |h_0| is bounded below. Pack fixed microscopic translates of the perturbation box there, spaced so no Wilson plaquette and no source stencil meets active variables from two boxes. There are N_a comparable to a^-4 such boxes at fixed suitable volume. Freeze all complementary links, including each tree; call their information F. Given F, the active blocks are independent because no Wilson plaquette involves two of them, and H_a decomposes as an F-measurable term plus a sum of functions H_i of single active blocks. This does not assume independence within a block.

For a block centered at z, the weighted quadratic evaluated at its translated v is γ_a h_0(az) S+O(|γ_a|a), using bounded first derivative and the fixed finite set of overlapping anchors. Its magnitude is bounded below by c|γ_a| when a is small. The fixed enlarged cap event G_i of #248 has ordinary probability at least 1/2, by Markov plus the finite face count and #36. On G_i use the two conditional Haar perturbations ±v/√β. They preserve the exterior and change the action by a bounded constant. The symmetric second change of H_i is 2γ_a h_0(az) S/β+O(|γ_a|(a/β+β^-3/2)). The proof of #248, fiber by fiber with conditional mean subtracted, gives Var(H_i|F)≥c γ_a² β^-2 Pr(G_i|F). This uses the uniform conditional density comparison only on G_i, not a conditional uniform cap probability.

Conditional variances add, and the individual ordinary cap probabilities suffice. Consequently

E Var(H_a|F)≥c γ_a² a^-4 β^-2.

In particular the unweighted bare smear has variance at least c a^-4 β^-2; the usual a⁴-weighted bare smear has variance at least c a⁴ β^-2. Multiplying by an actual registered scalar multiplies the variance by its square. No inference is made about that scalar or contact divergence relative to the separated B(0) of #64.

## 3. Uniform fourth moment for the conditional innovation

Let U' be a conditionally independent redraw of all active blocks given F, leaving exterior unchanged, and Δ=H_a(U')−H_a(U). Both configurations have the original Wilson marginal. Given F, Δ is a sum of independent centered increments Δ_i. By #248 fixed root moments and the finite number of affected roots in a block, ||Δ_i||_p≤C_p |γ_a| β^-1 for every fixed p. Thus

EΔ²=2E Var(H_a|F) has matching upper and lower bounds of order γ_a² β^-2 N_a.

The exact fourth moment expansion conditional on F gives

EΔ⁴=Σ_i EΔ_i⁴+6Σ_(i<j) E[M_i M_j], M_i=E[Δ_i²|F].

Jensen gives E M_i²≤EΔ_i⁴, so Cauchy–Schwarz bounds the cross terms. Therefore EΔ⁴≤C γ_a⁴ β^-4 N_a², without any joint independence of the exterior. Paley–Zygmund on Δ² gives a probability bounded below, independently of mesh and coupling, of |Δ|≥c |γ_a| β^-1 √N_a. The same second/fourth bound holds for H_a−E[H_a|F] by applying the conditional expansion to centered individual block terms. In particular its squared-source tilted law obeys a cutoff-independent Hölder bound on rare ordinary events. This is an actual conditional residual, not the full signed mark.

For any exterior-measurable mark K with integrable product, E[Δ K]=0 exactly, and likewise for the centered residual. For two reflected marks in separated conditional interiors, the reflected pair correlation is the inner product of their exterior forecasts by conditional independence. It has no such local residual term. Thus even this quantitative aggregate noise lower cannot by itself prove propagation loss, a lower reflected denominator, or late shear contraction.

## 4. A separate repetition estimate for identical guarded cells

At a fixed compatible finite periodic lattice divide one transfer direction into k identical cells, k even≥2, with each real local P_q² mark centered and its reflected supports inside the cell, free equal positive guards, and gauge-invariant transfer. Let A be its selfadjoint marked cell transfer, B≥0 the unmarked cell transfer. Then Z=Tr B^k, E P_q²=Tr(A B^(k−1))/Z and E∏_i P_q(o_i)²=Tr A^k/Z. A need not be a positive operator. It is selfadjoint by reflection of the marked cell, and the guards give trace ideals at finite cutoff.

In a B-eigenbasis, convexity of x↦x^k (k even) gives Tr A^k≥Σ_i A_ii^k. For b_i>0 use weights b_i^k/Z and d_i=A_ii/b_i; the zero eigenvalues make no contribution to the adjacent reference. Jensen gives

Tr A^k/Z ≥ [Tr(A B^(k−1))/Z]^k ≥ (c_q β^-2)^k.

This simultaneous normalization uses neither a global good event nor factorization of marks. Assume the local stencil plaquette sets A_i have fixed bounded multiplicity m and size, allowing k to grow with compatible periodic cell count. The squared repeated mark tilt ν_k is proportional to ∏_i P_q(o_i)². Use #248 local deficit envelope and #36 with dimensionless source α1_J+εΣ_i1_(A_i), ε=(1−α)/(2m), for any deterministic finite J. Dividing by the repeated normalization gives

E_{ν_k} exp(αΣ_J βd_p) ≤ C_(q,α,m)^k (1−α)^(-3|J|/2).

Indeed absorb each polynomial into the unused exponential margin; relative to the J-only product, the extra logarithmic factor is bounded by a constant times Σ_i|A_i|. The constant is per mark, not per lattice volume. Similarly Hölder and #36 yield ν_k(E)≤C_(q,p,m)^k μ(E)^(1−1/p) for p>1 fixed. Thus a rare seam of size much larger than k can retain its exponential rarity, but arbitrary signed-source weighting is not covered.

For identical real signed reflection-even marks use their selfadjoint A instead. Apply convexity first to A² and exponent k/2, then Jensen with d_i=(A²)_ii/b_i², giving the exact signed trace inequality

Tr A^k / Z ≥ [Tr(A² B^(k−2))/Z]^(k/2).

The adjacent reflection-paired reading on this same torus supplies an even repeated product lower. It is not a farther two-point estimate, and it does not make the pointwise product of signed marks nonnegative. A rank-one transfer with nonzero local variance and every separated orthogonal mean-zero mark correlation zero illustrates the limitation. Irregular cell geometries cannot use the identical-operator proof.

**Scope:** the actual selected polynomial's summed quadratic and all the conditional variance/moment formulas were independently checked. The local normalized tilt, residual tilt, and repeated-cell tilt are different from the late Wilson shear's propagated tilt. Controlling that actual propagated source (including signed alignment) is still needed for #247 and #64. No continuum mass-gap proof is claimed.
