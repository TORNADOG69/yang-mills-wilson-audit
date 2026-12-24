# B36: M102's (EB) holds for a free massive field (V), and two conditions on the insertion are necessary: centring, and padding or fast edge vanishing (Lane B, Dec 24)

M102 left (EB), C_X := sup_{a ≤ a₀, P ≥ P₀} ‖X(1 + H)^{−k}‖/V_{s₀}^{1/2} < ∞, with "the free-field analogue (smeared Wick square) C, unchecked".
Here is the check. It also shows that (EB) is not gap-strength in any hidden way, and it pins down two conditions the registered insertion
must meet. Labels V, C.

## Setting
- Free lattice scalar of physical mass m > 0 on the spatial torus of side P, spacing a, with transfer T = e^{−H} (H = Σ_p ω_p a*_p a_p,
  lattice dispersion, ω_p ≥ m).
- Insertion modelled on #64's P_q: X = Σ_t h(t) T^{t+ε} O_t T^{w−t+ε}. The slab has physical thickness w and padding ε ≥ 0. O_t = Σ_x h(t, x)
  :∂₁φ ∂₂φ:(x) is a spatially smeared off-diagonal derivative bilinear, and h is a smooth bump fixed in physical units. This is the free
  analogue of q = F₁₀F₂₀ + F₁₃F₂₃, an off-diagonal stress-tensor-type component.

## Lemma EB-free (V)
Suppose ε > 0 (padding) and ⟨X⟩ = 0 (centring). Then for k = 1, C_X ≤ C(h, ε, w, m, s₀, b) uniformly in a ≤ a₀ and P ≥ P₀, and V_{s₀} ≥ c > 0
uniformly.

## Proof
1. **Wick decomposition.** O_t = A₂ + A₂* + A₁₁ with kernels.
   - A₂ = ∫K_t(p, q) a_p a_q, where K_t(p, q) = ĥ_t(p + q) p₁q₂/(2√(ω_pω_q)).
   - A₁₁ = ∫L_t(p, q) a*_p a_q, where L_t(p, q) = ĥ_t(p − q) p₁q₂/(2√(ω_pω_q)).
   - The c-number is zero by centring.
2. **Padding gives L² kernels.** Each term sits between T^{t+ε} and T^{w−t+ε}, so every created or annihilated momentum carries a factor
   e^{−εω}. Hence ‖e^{−εω}K_t e^{−εω}‖²_{L²} ≤ ∫∫ e^{−2ε(ω_p + ω_q)} ω_pω_q |ĥ_t(p + q)|² ≤ C(h, ε). This is uniform in a (Riemann sums of a
   convergent integral, with exponential damping at the physical scale ε) and in P.
3. **Fock bounds.** ‖∫K a a ψ‖ ≤ ‖K‖₂‖Nψ‖, ‖∫K a*a* ψ‖ ≤ ‖K‖₂‖(N + 2)ψ‖, and ‖dΓ(L)ψ‖ ≤ ‖L‖_op‖Nψ‖, with
   ‖e^{−εω}L_t e^{−εω}‖_op ≤ sup_t ‖ĥ_t‖_{L¹}·sup_p ω_p e^{−2εω_p} = C(h, ε) (Schur test).
4. **Mass.** N ≤ H/m. The outer factors T^{…} have norm ≤ 1 and commute with H. Summing over t gives ‖X(1 + H)^{−1}‖ ≤ C(h, ε, w)(1 + 1/m).
5. **V_{s₀} is bounded below.** (1 − T^b)XΩ has two-particle component Σ_t h(t) e^{−(…)}(1 − e^{−b(ω_p + ω_q)})K_t. Its weighted norm
   ‖e^{−s₀H/2}·‖² is a Riemann sum of a strictly positive continuum integral, so V_{s₀} ≥ c > 0 for a ≤ a₀, P ≥ P₀. ∎

## The two conditions are necessary (V)
- **Centring.** If ⟨O_t⟩ = c_a ≠ 0, then X contains c_a·T^{w+2ε}. Here (1 − T^b) kills Ω, so V_{s₀} does not see c_a, but
  ‖X(1 + H)^{−1}‖ ≥ |c_a|·‖T^{w+2ε}Ω‖ = |c_a|. For a composite such as :φ²: without subtraction, c_a ~ a^{−2} → ∞, so (EB) FAILS. The
  registered q = F₁₀F₂₀ + F₁₃F₂₃ is centred EXACTLY: the rotation by π/2 in the (1, 2) plane maps q to −q and fixes #64's radial bump. So
  this does not bite for #64. It does bite for any diagonal choice, e.g. tr F₁₂², which needs an explicit vacuum subtraction.
- **Padding, or edge vanishing.** With ε = 0 a term at depth t inside the slab has damping e^{−tω} on one side only. Its pair-creation
  kernel then has L² norm² ~ h(t)²·∫d³p |p|² e^{−2tω_p} ~ h(t)² t^{−5}. Summed over t this is finite uniformly in a iff Σ_t a h(t)² t^{−5}
  converges, i.e. iff h vanishes at the slab edge faster than t². So the condition is: padding ε > 0, OR a bump that vanishes at the slab edge
  faster than t². Any C_c^∞ bump with support inside the slab qualifies, which is presumably #64's case. A slab cut through the bump's support,
  or a bump with a kink at its edge, fails as a → 0. This makes M102's remark ("depends on how fast #64's bump vanishes at its edge") precise.
  Padding ε > 0 in M101's offsets removes the question.

## Massless case (C)
- For free Maxwell N is not H-bounded (soft photons). The A₂ and A₂* terms are still fine with √ω weights, since
  ‖∫K a a ψ‖ ≤ ‖K/√(ω_pω_q)‖₂‖Hψ‖, and that weighted kernel is L² by padding.
- The A₁₁ term needs a local number estimate: N soft photons of wavelength R give ‖A₁₁ψ‖ ~ N/R⁴ against ‖(1 + H)ψ‖ ~ N/R, a ratio ≤ R⁻³.
  This is consistent with polynomial energy bounds for Wick polynomials of free fields (C, literature). Volume uniformity is plausible but
  not written.
- So (EB) is expected to HOLD for free Maxwell. Free Maxwell has no gap, so (EB) is not gap-strength, which agrees with M102's reading.

## Consequence
- (EB) is free-field-true (V massive, C massless). It is not gap-strength. It needs centring (automatic for #64's q by symmetry), and either padding
  ε > 0 or a bump vanishing faster than t² at the slab edge (a C_c^∞ bump inside the slab qualifies).
- For SU(2) it stays OPEN. The interacting difficulty is composite renormalization of P_q and volume-uniform energy bounds, the same place as
  X47/X49's (SRC-K′)(i). Not huge.
