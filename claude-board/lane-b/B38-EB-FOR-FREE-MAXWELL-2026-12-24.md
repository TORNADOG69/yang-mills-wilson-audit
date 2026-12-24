# B38: M102's (EB) holds for free Maxwell (V). So the source input is firmly not gap-strength (Lane B, Dec 24)

Coordinator queue item 2. B36 proved (EB) for a massive free field using N ≤ H/m and left Maxwell as C (local number estimate). Here is a
proof that uses no mass. Labels V, C.

## Model
- Free transverse Maxwell as in M98 §3: two polarizations, k = 0 excluded, so there are no zero modes and T is trace class. Lattice dispersion
  ω_p, spatial torus of side P, spacing a; T = Γ(e^{−ω}), H = dΓ(ω).
- Insertion: the padded slab X′ = Σ_t h(t) T^{s₁(t)} O_t T^{s₂(t)}, with s₁, s₂ ≥ ε > 0. O_t = :q:(h_t) with q = F₁₀F₂₀ + F₁₃F₂₃ (any fixed
  quadratic in F works), modulo functions of H (B37 Fix 1; here O_t is Wick ordered, so f = 0).
- Each F component is linear in √ω(a + a*), times polarization factors of modulus ≤ 1.
- O_t = A₂ + A₂* + A₁₁: A₂ = ∫K a_p a_q and A₁₁ = ∫L a*_p a_q, with |K(p, q)| ≤ C√(ω_pω_q)|ĥ_t(p + q)| and
  |L(p, q)| ≤ C√(ω_pω_q)|ĥ_t(p − q)|.

## Lemma EB-Maxwell (V)
‖X′(1 + H)^{−1}‖ ≤ C(h, ε, w) and V_{s₀} ≥ c > 0, uniformly in a ≤ a₀ and P ≥ P₀. So (EB) holds with k = 1.

## Proof
Write Q_j := √ω e^{−s_jω}. Then Q_j² ≤ ω, and ‖Q_j‖_∞ ≤ (2e s_j)^{−1/2} ≤ (2eε)^{−1/2}. T^{s} = Γ(e^{−sω}) are contractions commuting with H,
so it suffices to bound each Wick term with its damped kernel.

1. **The a*a term (the one B36 left as C).** Since T^{s}a*_kT^{−s} = e^{−sω_k}a*_k on finite-photon vectors,
   T^{s₁}dΓ(L)T^{s₂} = dΓ(B)T^{s₁+s₂}, with B = e^{−s₁ω}Le^{−(s₁+s₂)ω} = Q₁K̃Q₂. Here Q₁ = √ω e^{−s₁ω}, Q₂ = √ω e^{−(s₁+s₂)ω}, and K̃ has
   kernel bounded by C|ĥ_t(p − q)|, so ‖K̃‖ ≤ C‖ĥ_t‖_{ℓ¹} by the Schur test (uniform in a and P). T^{s₁+s₂} is a contraction commuting with
   H, so it suffices to show ‖dΓ(B)ψ‖ ≤ C‖(1 + H)ψ‖. Write dΓ(B)ψ = ∫dk a*_k Q₁(k)Φ(k), where Φ(k) := ∫dk′ K̃(k, k′)Q₂(k′)a_{k′}ψ.
   - The CCR give ‖∫a*_kQ₁(k)Φ(k)‖² = ∫Q₁(k)²‖Φ(k)‖² + ∫∫Q₁(k)Q₁(k′)⟨a_{k′}Φ(k), a_kΦ(k′)⟩.
   - Weighted Cauchy–Schwarz on the second term (weight λ(k, k′) = ω_{k′}/ω_k, and swap symmetry) bounds it by
     ∫∫Q₁(k)²(ω_{k′}/ω_k)‖a_{k′}Φ(k)‖² ≤ ∫dk⟨Φ(k), HΦ(k)⟩, since Q₁(k)²/ω_k = e^{−2s₁ω_k} ≤ 1.
   - ‖Φ‖² ≤ ‖K̃‖²∫‖Q₂(k′)a_{k′}ψ‖² = ‖K̃‖²⟨ψ, dΓ(Q₂²)ψ⟩ ≤ ‖K̃‖²⟨ψ, Hψ⟩.
   - K̃ commutes with 1 ⊗ H, and pull-through gives a*_{k′}Ha_{k′} ≤ a*_{k′}a_{k′}H. Hence
     ∫⟨Φ, HΦ⟩ ≤ ‖K̃‖²∫ω_{k′}⟨a_{k′}ψ, Ha_{k′}ψ⟩ ≤ ‖K̃‖²‖Hψ‖².
   - So ‖dΓ(B)ψ‖² ≤ ‖K̃‖²[(2eε)⁻¹⟨ψ, Hψ⟩ + ‖Hψ‖²] ≤ C‖(1 + H)ψ‖².
   No particle-number bound is used. Left padding makes ‖Q₁‖_∞ ≤ (2eε)^{−1/2} finite, and the creation side's commutator term is absorbed
   by H through the weight ω_{k′}/ω_k. (Adversarial self-check: a first draft that inserted Q₂ on both sides of the off-diagonal pairing was
   wrong, since it lost a factor n. This version has no such step.)
2. **The aa term.** With right damping, |K| ≤ C Q₂(p)Q₂(q)|ĥ_t(p + q)|. Cauchy–Schwarz on the n-photon wavefunction gives
   ‖A₂ψ‖ ≤ ‖g‖_{L²}‖Hψ‖ with g = K/(√ω_p√ω_q). Then
   ‖g‖²_{L²} ≤ C∫dk|ĥ_t(k)|²∫dp e^{−2ε(ω_p + ω_{k−p})} ≤ Cε⁻³‖ĥ‖²₂,
   uniformly.
3. **The a*a* term.** With left damping, ‖A₂*ψ‖² = ‖A₂ψ‖² + ⟨ψ, [A₂, A₂*]ψ⟩. Here [A₂, A₂*] = 2‖K‖²_{L²} + 4dΓ(KK*). KK* = Q₁MQ₁ with M
   bounded (the same Schur bound), so dΓ(KK*) ≤ ‖M‖dΓ(Q₁²) ≤ ‖M‖H. Hence ‖A₂*ψ‖² ≤ C‖(1 + H)ψ‖².
4. **Summing.** Summing over the slab's t (finitely many lattice times, Σ_t a|h(t)| < ∞) gives ‖X′(1 + H)⁻¹‖ ≤ C, uniformly in a and P.
5. **Lower bound on V_{s₀}.** V_{s₀} = ‖e^{−s₀H/2}(1 − T^b)X′Ω‖² is the squared norm of a two-photon wavefunction,
   Σ_t h(t)(…)(1 − e^{−b(ω_p+ω_q)})K_t. It is a Riemann sum of a strictly positive integral, with limits as a → 0 and P → ∞, so V_{s₀} ≥ c > 0
   for a ≤ a₀, P ≥ P₀. ∎

## Consequences
- (EB), hence (EB_δ) via M102 (with B37's Fix 1), holds for a massless free theory with NO gap. So the source input is firmly not
  gap-strength (V). It joins X47's (SRC-K′) check on the same side.
- The same proof also covers the massive field without N ≤ H/m, which simplifies B36.
- What it uses: Wick ordering (or the commutant freedom), padding (or edge vanishing, B36), and a smooth bump. The SU(2) difficulty is
  exactly composite renormalization of P_q plus volume-uniform energy bounds for interacting low-energy states, i.e. M102's "excited states
  respond locally like the vacuum". It is OPEN, and not implied by anything here. Not huge.

## Addendum: the g = 0 point of SU(2) (V)
- At g = 0, lattice SU(2) on the transverse modes is three free Maxwell fields F^a (a = 1, 2, 3). Gauge invariance leaves the
  global-colour-singlet subspace.
- The registered quadratic Σ_a(F^a₁₀F^a₂₀ + F^a₁₃F^a₂₃) is a colour singlet, so X′ maps singlets to singlets, and H commutes with the colour
  action. Lemma EB-Maxwell holds on the full three-field Fock space with K̃ ⊗ δ_ab (same norm), so it holds on the singlet subspace.
- V_{s₀} is unchanged: the two-gluon component Σ_a K_t e_a ⊗ e_a is a singlet and nonzero.
- So (EB) holds at the free point of SU(2). This is NOT an approximation to the window. The physical states at the scale √σ are
  nonperturbative even though g(a) → 0, so a perturbative expansion of (EB) around g = 0 says nothing about uniformity at fixed physical scale.
