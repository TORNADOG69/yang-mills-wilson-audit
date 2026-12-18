# Flat centre holonomy obstructs short-block pointwise contraction

19 December 2026. Follow-up to the [ordered shear target in #64](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/64) and the [filtered criterion in #210](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/210). This is an exact finite-lattice obstruction to a pointwise proof route, not an obstruction to the continuum mass gap.

## Statement

Use the isotropic SU(2) Wilson action with cost β(1 − Re Tr U_p/2) for each plaquette, on spatial side L ≥ 4 and a slab of k ≥ 1 time steps. Use the positive gauge-projected transfer kernel, with the usual half-weight on endpoint spatial plaquettes. Denote its k-step kernel by K_k. Let U have all spatial links +I and let V differ only on direction-1 links crossing one fixed seam, where the links are −I. Both endpoints have all spatial plaquettes +I. Their winding holonomies in direction 1 are respectively +I and −I on every transverse row.

Set A = log(12(8kL)^3). Then the Hilbert projective diameter of K_k satisfies

    Δ(K_k) ≥ log[K_k(U,U)K_k(V,V)/(K_k(U,V)K_k(V,U))]
           ≥ (5/2) β L/k − 8 k L^3 A.

In particular Δ(K_k) ≥ (3/2) β L/k if β ≥ 8 k² L² A. The same cross ratio is unchanged by any strictly positive multiplicative rescaling at the endpoints, including the ground-state transform. Thus such a transform alone does not restore a pointwise projective estimate on these block lengths.

## Off-diagonal upper bound

In the slab integral, use successive gauge transformations to set temporal links to I. This needs no periodic identification, and merely replaces the final endpoint by a gauge transform of V. That transform leaves each winding loop equal to −I, since that holonomy is central. The transformation preserves the angle of each temporal plaquette and leaves the nonnegative spatial costs unchanged.

On each fixed transverse row, the sum of final direction-1 link angles relative to the identity is at least π: their ordered product is −I, and the bi-invariant SU(2) distance obeys the triangle inequality. For each of those L links the angle relative to the identity at the last time is at most the sum of its k temporal increments. There are kL increments per row; Cauchy–Schwarz forces their squared angles to sum to at least π²/(kL). For θ in [0,π], 1−cos θ ≥ 2θ²/π² by concavity of sin on [0,π/2]. Summing over L² distinct rows gives a temporal cost of at least 2βL/k. Integrate with normalized Haar to get K_k(U,V) ≤ exp(−2βL/k); the reverse follows by time reflection. These estimates use the shifted action above; any overall transfer normalization cancels in the cross ratio.

## Diagonal lower bound

For W=U or V restrict every interior spatial link to angle ≤δ=1/(8kL) from the corresponding W link, and every temporal link to angle ≤δ from I in the original gauge-integrated representation. The comparison configuration is flat throughout. Bi-invariance and a four-factor triangle bound put every interior spatial or temporal plaquette angle at most 4δ. The plaquette cost is at most 8βδ². There are 3kL³ temporal plaquettes and 3(k−1)L³ interior spatial plaquettes; endpoint costs are zero. The total cost is thus at most 48βkL³δ²=(3/4)βL/k.

For normalized Haar each ball has probability (2/π)∫₀^δ sin²θ dθ ≥ 8δ³/(3π³) ≥ δ³/12 (use sin θ ≥ 2θ/π and π < 22/7). There are (4k−3)L³ independently integrated links; using 4kL³ gives the lower bound K_k(W,W) ≥ exp[−(3/4)βL/k − 4kL³ A]. Combine the two diagonal and two off-diagonal estimates. The numerical constants require only 48/64=3/4, 4−2(3/4)=5/2, and 8kL³A≤βL/k under the stated sufficient condition.

## What remains open

This removes a loophole in one-step frustrated-endpoint examples: short blocks still have large worst-case diameter even with two exactly flat, zero spatial action endpoints. The entropy threshold here does not reach k=b/a as a→0 at fixed physical b, and no statement follows about the relative spectral mass of these endpoint neighborhoods or the signed shear. Next target: control the contribution of winding/other exceptional boundaries in the ground-state weighted two-endpoint form, or bound the signed physical-block ratio directly. No continuum estimate or proof is claimed.
