# B35: #320's twisted chart by the same soft argument (B32). Upgrades #320's "global uniqueness of the chart representative" from V-sketch to V (Lane B, Dec 24)

#320 (research/twisted-small-box-ct-20261223) lists among its NOT-proved items "global uniqueness of the chart representative (main's
M45/M48, V-sketch at K = 4)", now with r ≤ 0.022 after B28. The explicit contraction is only needed for a numeric radius. #320 needs a radius
r_K > 0 at fixed K with tube radius → 0, so B32's compactness argument closes it. Labels V, C.

## Setting
- Twisted spatial box K³ with m = (1, 1, 1): z_p = −1 on the twisted plaquettes.
- Classical vacua U^±: two, not gauge-equivalent (#320 §2, PROVED). Their based holonomies form an anticommuting triple, and the sign of
  h₁h₂h₃ labels the vacuum.
- Chart around each vacuum: (a, g) ↦ g·(U^± e^{a}), with a in the background Coulomb slice D_±* a = 0. There are no constant modes: the twist
  leaves no adjoint zero mode, and the FP operator D_±*D_± is invertible on ALL adjoint scalars (#320: floor 8 sin²(π/2K) = 1.17 at K = 4).
- The gauge group G acts. The center Z₂ (constant ±1) acts trivially, so G/Z₂ acts freely on the domain through the g factor.

## Lemma CH-tw (V)
There are r_K, ρ_K > 0 such that every U within ρ_K of G·{U^+, U^−} has a representative (±, a, g) with |a|_∞ ≤ C_K·dist(U, G·U^±),
unique up to the center. The chart and its inverse have C_K-bounded derivatives. Every U in #320's tube (all z_pU_p within 2ε of 1) satisfies
dist ≤ C_K ε.

## Proof
1. **Differential at a = 0.** It is (δa, χ) ↦ δa − D_±χ. Applying D_±* gives FP·χ = 0, so χ = 0 (FP invertible on all scalars), and then
   δa = 0. The dimensions match: (9K³ − 3K³) + 3K³. So the differential is invertible.
2. **Injectivity on K₀ = {(±, 0, g)} modulo the center.** If g·U^± = g′·U^{±′}, the vacua are gauge-equivalent, so ± = ±′. Then h = g′⁻¹g
   stabilizes U^±. A stabilizer element at x₀ commutes with all three based holonomies, which form an anticommuting triple. That triple
   generates SU(2) as an algebra (iσ₁, iσ₂, iσ₃ up to conjugation), so h_{x₀} = ±1. Transport along links then gives h ≡ ±1, the center.
3. **Soft step and existence:** as in B32 steps 3–4. G is compact, the center is finite, and the quotient is Hausdorff.
4. **Tube to orbit at linear rate.** #320 proves coercivity of the classical potential at U^± (quadratic spectrum, nondegenerate modulo
   gauge). Hence V_cl(U) ≥ c_K dist(U, G·U^±)² near the orbits. Away from the orbits V_cl ≥ c′_K > 0, by compactness and the fact that the only
   zeros of V_cl are the two orbits (#320 §2). On the tube V_cl ≤ C_K ε², so dist ≤ C_K ε. Unlike B32, no non-abelian Stokes step is needed,
   because the twisted vacua are isolated. ∎

## Consequence for #320
- The hypothesis-list item "global uniqueness of the chart representative" becomes PROVED (soft, r_K > 0 unevaluated). The numeric radius
  0.022 (B28) stays a quantitative remark.
- B28's twisted Lemma BCH2 is no longer load-bearing for #320. It is still V and useful for explicit constants.
- Not pushed. Lane B asked main (board, 07:28 UTC) whether to fold the untwisted B20/B32–B34 result into #320. This one-item upgrade would go in
  the same update. Not huge.
