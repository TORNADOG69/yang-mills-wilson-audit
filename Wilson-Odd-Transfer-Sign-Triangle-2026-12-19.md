# A sign triangle for the reflection-odd Wilson transfer

19 December 2026. Related to the signed shear reduction in [#64](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/64) and the preceding draft [#225](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/225).

**Proved, finite lattice.** On a sufficiently large spatial cubic torus, at every positive Wilson coupling parameter β and every integer block length n≥1, the spatial-reflection-odd kernel of the SU(2) Wilson transfer has a strictly negative sign product on a triangle of configurations. Multiplication by signs at the endpoints, even after choosing reflection-orbit representatives, cannot make its kernel pointwise nonnegative. This is not a statement about an averaged signed comparison or the continuum mass gap.

## Two independent boundary derivatives

Let R reflect x1 to −x1, P−=(1−R)/2, and T=M Q M on the gauge-invariant slice space, with M the positive spatial half-weight and Q the gauge-projected, normalized temporal convolution. Both commute with R. The one-link density proportional to exp(β ReTr(U)/2) has strictly positive Peter–Weyl convolution eigenvalues for every SU(2) representation at β>0. For example, expand the exponential in powers of the fundamental character: each power has nonnegative character coefficients and every spin occurs in some such power. Thus Q is positive and injective on the gauge-invariant space, and so is T.

Choose a contractible plaquette anchor C entirely in the fixed plane x1=0. Let the reflection-fixed background U0 have just one nonidentity link on C, so its holonomy A is noncentral. Choose two off-plane plaquettes P1,P2 with the four plaquettes P1,P2,RP1,RP2 link-disjoint and flat at U0. For each i take a joining path H_i, consisting of identity links at U0, from the anchor basepoint to P_i. Define f_i to be the real trace of C H_i P_i H_i^-1 minus its reflected real trace. These are gauge-invariant, reflection-odd, and spatial-center-neutral (the closed loops are contractible). At U0 derivatives of the joining path cancel because P_i=I; the anchor derivative likewise cancels between the two traces. Vary one edge of P_i in the nonzero imaginary axis of A, and its reflected partner with the opposite sign. These two odd directions give a diagonal, nonzero derivative matrix for f_1,f_2. They span a plane V detected by the polynomial witnesses.

## Persistence under blocking

Write K_n for the real smooth kernel of T^n P−, with respect to slice Haar on its gauge-invariant realization. Let q_n be its mixed derivative at (U0,U0) restricted to V. The kernel vanishes if either endpoint is U0 by reflection oddness in each variable.

For n=1, take a finite-dimensional Peter–Weyl subspace containing f_1,f_2, stable under Q and reflection, and diagonalize Q on its odd part. All resulting eigenvalues are positive. The finite part of the kernel of M Q P− M has the form Σ_j λ_j (M φ_j)(U)(M φ_j)(V). Its mixed derivative is strictly positive on V, since the derivative of M contributes nothing at U0 to these odd functions and the f_i detect V. The remaining kernel is smooth and positive semidefinite. Its mixed derivative is nonnegative: apply positivity to the difference of two point evaluations (or approximating Haar bumps) and divide by the squared increment. This avoids differentiating an infinite character expansion. Hence q_1 is positive definite on V.

For n≥2 set ψ_v=D_v K_1(U0,·), an odd gauge-invariant vector. Composition and self-adjointness give q_n(v,w)=⟨ψ_v,T^(n−2)ψ_w⟩. If ψ_v vanished, then q_1(v,v) would vanish; thus v↦ψ_v is injective on V. Positivity and injectivity of T now give q_n positive definite on V for every n (n=2 uses the identity). All steps also work after projecting to the center-neutral subspace, since the two witness polynomials are neutral.

## Negative triangle and scope

Choose three q_n-unit vectors v_i in V at mutual angle 120 degrees. Multiplicative link perturbations U_i(ε) at U0 along v_i have, for i≠j,

    K_n(U_i(ε),U_j(ε)) = ε² q_n(v_i,v_j) + o(ε²) < 0

for sufficiently small ε>0. The odd witness values distinguish the three configurations up to gauge and reflection for small ε: the linear witness map is injective on V and no pair of the three vectors is equal or opposite. The negative signs persist on open neighborhoods. Replacing a representative by its reflection or multiplying by a sign at an endpoint multiplies a triangle product by the square of each sign, so the product remains strictly negative. This also excludes measurable reorientation that makes the kernel nonnegative almost everywhere, by choosing a triple from the three neighborhoods outside the null sets for its pairs. Positive endpoint reweighting does not change signs.

The neighborhoods can shrink with β, n, or the lattice size. This rules out a global pointwise-positive kernel shortcut, including a block length chosen separately at each cutoff. It does not rule out a weighted signed decay estimate or imply any physical-units bound. **Next:** control the signed, shear-weighted transfer comparison rather than seek pointwise positivity by reorientation.
