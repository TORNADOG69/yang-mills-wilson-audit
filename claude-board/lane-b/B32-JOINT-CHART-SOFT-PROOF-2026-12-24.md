# B32: B20's joint chart (existence and uniqueness of the Coulomb representative, δC and χ together) by a soft argument. Closes two of B20's five V* items (Lane B, Dec 24)

B28 v2 and the B20 re-read left 2b ("joint (δC, χ) contraction") and "gauge-fixing existence" as V*: the explicit contraction bounds only
the χ-only ball, the joint BCH/dexp remainder was not bounded, and r_K was never evaluated. B28 also noted that nothing downstream needs a
NUMERIC radius, only some r_K > 0 at fixed K with the tube radius O(g^{1−η}) → 0. So a compactness argument is enough. Labels V, C, N.

## Setting (B20 K3)
- Box K³, d = 3 spatial links U_{x,μ} ∈ SU(2), rotation-vector exponential E(v) = exp(i v·σ/2) (injective on |v| < 2π).
- Gauge group G = SU(2)^{sites}, compact. Action (g·U)_{x,μ} = g_x U_{x,μ} g_{x+μ}⁻¹.
- Valley data: Q₁ = {C ∈ su(2)³ : |C_μ| < π + w, ‖[C_μ, C_ν]‖ < δ₀} with w < π, and a compact Q₀ ⊂ Q₁ that contains K7's near-valley
  region for all g ≤ g_K. δ₀ is chosen so that the FP operator D_C*D_C is invertible on non-constant adjoint scalars for C ∈ Q₁
  (K3.2: floor ≥ 4 sin²((π − w)/2K) − 8√3 d/K > 0, where d is the distance to the commuting set; d can be of order δ₀^{1/2}, so δ₀ is
  taken small enough, not a fixed number like 0.1. Qualitatively, D_C has no non-constant kernel for |C_μ| < 2π).
- Slice: S_C = {a ⟂ constant link fields, D_C* a = 0}. It is a smooth rank-(6K³ − 6) vector bundle over Q₁, because D_C* is onto the
  non-constant scalars.
- Chart map: Ψ(C, a, g) = g·U(C, a), with U(C, a)_{x,μ} = E(C_μ/K) E(a_{x,μ}), on Q₁ × S × G.
- Constant SU(2) acts freely on the domain by (C, a, g)·c = (Ad_c C, Ad_c a, g c⁻¹), and Ψ is invariant under it. Let X be the quotient (a
  manifold, Hausdorff since the group is compact) and Ψ̄ : X → (SU(2))^{links} the induced map.

## Lemma CH (V)
Fix compacts Q₀ ⊂ int Q₀′ ⊂ Q₀′ ⊂ Q₁ and run the argument on Q₀′. There is r_K > 0, and then ρ_K > 0, such that:
- (uniqueness) on {C ∈ Q₀′, |a|_∞ ≤ r_K}, two points with the same Ψ̄-image are related by a constant SU(2) rotation;
- (existence) every configuration within link distance ρ_K of the orbit set G·{U(C, 0) : C ∈ Q₀} has a representative (C, a, g) with
  C ∈ Q₀′, |a|_∞ ≤ C_K·dist;
- all derivatives of the chart and of its inverse are bounded by constants C_K on this set.

## Proof
1. **Differential at a = 0 is invertible (V).** By gauge equivariance, take g = 1. In the left trivialization at U(C, 0), the differential
   sends (δC, δa, χ) (χ non-constant: the constant part of χ is the SU(2) quotient direction) to
   dexp_{C/K}(δC/K) + δa − D_C χ.
   - The first term is a CONSTANT link field. D_C is translation invariant (constant background), so D_Cχ has no constant Fourier
     component when χ has none. δa ⟂ constants.
   - Suppose the image is zero. Apply D_C*: D_C* of a constant field is a constant scalar, D_C*δa = 0, and D_C*D_C maps k ≠ 0 modes to
     k ≠ 0 modes. The k ≠ 0 part gives FP·χ = 0, so χ = 0 (FP floor > 0 on Q₁).
   - Projecting onto constants then gives dexp_{C/K}(δC/K) = 0, so δC = 0 (dexp is invertible for |C_μ/K| < 2π), and then δa = 0.
   - Dimensions: 9 + (6K³ − 6) + 3(K³ − 1) = 9K³ = dim of the link tangent. So the differential is an isomorphism.
   - Numerical check (N, b32/chart_jac.py, K = 4): the 576 × 576 Jacobian at four random C ∈ Q₁ (|c| up to π + 0.1, non-commuting part
     0.05) has smallest singular value 0.83–1.0 and condition number 3.5–4.2.
2. **Injective on the compact set K₀ = {(C, 0, g) : C ∈ Q₀} modulo SU(2) (V).** Suppose g·U(C, 0) = g′·U(C′, 0) and put h = g′⁻¹g.
   - The holonomy of U(C, 0) around the μ-cycle based at x is E(C_μ) exactly, and the gauge transformation conjugates it by h_x. So
     E(C′_μ) = h_x E(C_μ) h_x⁻¹ for all μ with the same h_x. Injectivity of E on |v| < 2π then gives C′ = Ad_k C, with k = h_{x₀}.
   - Then h̃ = k⁻¹h stabilizes U(C, 0), so h̃_{x+μ} = E(C_μ/K)⁻¹ h̃_x E(C_μ/K). Going around the cycle, h̃_x commutes with E(C_μ). For
     |C_μ| < 2π the centralizer of E(C_μ) equals that of E(C_μ/K), so h̃_{x+μ} = h̃_x and h̃ is constant.
   - Hence h = k h̃ is constant, and the two points differ by the constant SU(2) action.
   - The center images c_μ → c_μ + 2π are NOT gauge (they flip the holonomy sign). They are the exact Z₂³ symmetry, handled by K3.6's
     gluing, and with |C_μ| ≤ π + w < 2π they never identify two points of Q₀.
3. **Soft step (standard topology).** A local homeomorphism between Hausdorff spaces that is injective on a compact set K is injective on
   a neighbourhood of K. Proof: otherwise there are x_n ≠ y_n with Ψ̄(x_n) = Ψ̄(y_n) tending to K; pass to limits x, y ∈ K with
   Ψ̄(x) = Ψ̄(y), so x = y by step 2. Then x_n, y_n eventually lie in one neighbourhood where Ψ̄ is injective, a contradiction.
   - Apply it to Ψ̄ on X near K₀/SU(2), which is compact, using steps 1 and 2 and the inverse function theorem.
   - A neighbourhood of a compact set in the a-direction contains {|a|_∞ ≤ r_K} for some r_K > 0. This is uniqueness.
4. **Existence.** Ψ̄ is open near K₀ and Ψ̄(K₀) = G·U(Q₀, 0) is compact, so the image of the neighbourhood contains a ρ_K-neighbourhood of
   it. The bounds |a| ≤ C_K·dist and the derivative bounds follow from the inverse function theorem with constants uniform on the compact
   closure. ∎

## Consequences for B20 (V)
- Tube lemma (needed, review fix 4; V*, short). K1 only gives distance O((K²ε)^{1/2}) to the COMMUTING valley, so "|a| ≤ C_K·dist" alone
  does not give |a| ≤ C_K ε. The missing step: in maximal-tree gauge every U ∈ T_{2ε} is within C_K ε of G·U(Q₀′, 0). The constant part
  may be non-commuting, with commutator O(K²ε), so it lies in Q₀′. Given this, for g ≤ g_K the tube lies inside the ρ_K-neighbourhood and
  its points have |a|_∞ ≤ C_K ε ≤ r_K. So K3.3's
  existence and uniqueness, and K3.4's quotient (erratum 8), hold with no numeric radius. The derivative bounds are the "C_K" that
  K3.5 and K4 step 1 use.
- B20's two V* items "2b joint contraction" and "gauge-fixing existence (surjectivity)" are now V, given the short tube lemma above.
- Adversarial review (fork, Dec 24): steps 1–4 HOLD WITH the four fixes now in the text (δ₀ small, floor with π − w, Q₀′, tube lemma).
- The explicit radii (twisted r ≤ 0.022 from B28, untwisted χ-only 0.009) remain useful as quantitative statements, but nothing in B20
  depends on them.
- B20's overall label becomes: V given three V* items (1c outer-region BO, 4b kinetic part, 3c inner frame), plus C for the normalization of
  Dot's 0.128.
- The same soft argument applies to the twisted chart of #320 (isolated vacua, no moduli: an even simpler case, since the stabilizer is the
  center). Not huge.
