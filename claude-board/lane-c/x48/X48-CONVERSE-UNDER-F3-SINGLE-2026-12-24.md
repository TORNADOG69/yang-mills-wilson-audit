# X48: does "every single smeared loop costs at least the gap" control all neutral states? (Lane C, Dec 24)

Coordinator's 06:58 queue, item 3. From X13/X14: (F3-single) (= X14's (F3-0)): for every single spatially smeared loop W of size ≤ ℓ and width w ≤ ℓ, the mean energy of (W − ⟨W⟩)Ω is
≥ min(σ_*ℓ, m_*) − C/ℓ. X14: gap ⇒ (F3-single) (V); (F1-loop) (the t → ∞ spectral version) ⇔ zero-flux gap (V); (F3-0) carries nothing to t > 0 (V). Labels V; C; N; GUESS.
Adversarial review applied (v2): the (SLD) sufficiency proof was wrong and is redone; the model's RP, the definition of the loop gap and the spectral claims are fixed; pure YM is untouched.

## 0. Result
- Slightly stronger loop statements: (F3-t) for a fixed physical Euclidean time t ≥ 0: every single smeared loop has m_eff(t) := −C_W′(2t)/C_W(2t) ≥ m_* (the mean energy of
  e^{−tH}(W − ⟨W⟩)Ω). (F3-0) is the t = 0 case; (F3-∞) is X14's (F1-loop) ⇔ gap. Loop gap: gap_L := inf over single smeared loops W of inf supp μ_W (the bottom of the spectrum on the
  H-cyclic closure of the loop states; L itself need not be H-invariant once matter is present).
- Counterexample in gauge theories WITH matter (C; explicit model, standard expansions, not written out). For every fixed t and every μ > 0 there is a reflection-positive lattice SU(2)
  gauge theory coupled to a neutral scalar with gap_L ≤ μ, while (F3-t) holds with an m_* independent of μ:
  - Model: SU(2) Wilson at small β (gap m > 0) ⊗ a free lattice scalar φ of mass μ, coupled by λ Σ_x φ(x)O(x) with O(x) a sum of SPATIAL plaquettes in one time slice (then time-reflection
    positivity holds: Osterwalder–Seiler for the gauge part, the coupling is slice-local, φ Gaussian; enough for a positive transfer matrix). Integrating out φ gives (λ²/2)O G_μ O with
    Σ_y G_μ = μ^{−2}, so the joint expansion converges for λ ≤ cμ (C). Shift away ⟨φ⟩ = O(λ); mass shifts are O(λ²).
  - Loops see the light states: the one-φ band starts at μ and ⟨one-φ|W_ΓΩ⟩ = λ·(gauge-theory ⟨W_Γ O⟩_conn)·(norm.) + O(λ³) ≠ 0 for a plaquette Γ (the zero-momentum one-φ state alone
    carries weight O(λ²/(μV))), so μ ∈ supp μ_W: gap_L ≤ μ.
  - Every single loop passes (F3-t): the loop's spectral weight below m − δ is O(λ²) (whole one-φ band λ², k-φ states λ^{2k}), so by Jensen m_eff(t) ≥ (heavy mean)·(1 − O(λ²e^{2tE₀})) with E₀
    the heavy mean energy (≈ m at strong coupling); with λ ≤ min(cμ, εe^{−tE₀}) this is ≥ m/2. So no fixed-t single-loop statement implies a gap in this class.
  - Spectral arithmetic (V, toy: light weight λ² at μ = 0.01, heavy weights 0.5/0.3/0.2 (times 1 − λ²) at 1/2/4): m_eff(t) at t = 0, 1, 2, 4, 8 = 1.88, 0.95, 0.50, 0.03, 0.01 (λ² = 10⁻²);
    1.90, 1.08, 1.00, 0.65, 0.01 (10⁻⁴); 1.90, 1.08, 1.01, 0.995, 0.07 (10⁻⁶); crossover t ≈ log(1/λ²)/(2(m − μ)) = 2.3, 4.7, 7.0 (dropping a log of the heavy weight).
  - Scope, honestly: the model's own local observables (φ) are outside the hypothesis, and loops are not dense in its full Hilbert space. So it refutes "(F3-t) ⇒ gap" for gauge theories with
    weakly coupled light matter only (R10's product made interacting, so that the light states enter the loop spectral measures). Pure SU(2) YM is UNTOUCHED: no counterexample within pure
    YM was found, and none can come from a free parameter there.
- What is missing, precisely: not density (loops are dense in the gauge sector, X14; density gives approximating spans, not one loop with a uniform weight) but a WEIGHT statement:
      (SLD) single-loop dominance: if gap_L ≤ m_* − 2δ, then some single smeared loop W of size ℓ ≤ ℓ(δ) (large enough that min(σ_*ℓ, m_*) = m_*) has
            ‖Π_{m_*−δ}W̃Ω‖²/‖W̃Ω‖² ≥ κ(δ) > 0, uniformly in the volume and in a   (Π_E the spectral projector onto [0, E]).
  (A fixed-E version "weight ≥ κ on [0, E] for every E above the bottom" fails in infinite volume: near a threshold the weight vanishes like (E − E_th)^{3/2}; hence the δ-form.)
- Lemma (V, spectral arithmetic): (F3-t) for one t ≥ T(κ, δ) plus (SLD) gives gap_L ≥ m_* − 2δ. Proof: suppose gap_L < m_* − 2δ and take W from (SLD) with E := m_* − δ. Split its spectral
  measure at E and at E′ := m_* − δ/2: the part on [0, E] has weight ≥ κ (normalized) and energies ≤ E; the part on (E, E′] has energies ≤ E′; the tail (> E′) contributes to the numerator
  at most sup_{x>E′}x e^{−2t(x−E′)}·e^{−2tE′}·(1 − κ) and the denominator is ≥ κe^{−2tE}, so
      m_eff(t) ≤ E′ + (1 − κ)κ^{−1}·sup_{x>E′}x e^{−2t(x−E′)}·e^{−2t(E′−E)} ≤ E′ + (1/κ)·max(E′, 1/(2t))·e^{−tδ} < m_*
  for t ≥ T(κ, δ) ~ (2/δ)log(m_*/(κδ)). This contradicts (F3-t). ∎ (The first draft split only at E and used sup_{x≥E}x e^{−2t(x−E)}, which equals E for 2tE ≥ 1 and does not decay; corrected.)
  The model above is exactly a theory where (SLD) fails (κ ~ λ² → 0).
- Status of (SLD) for pure SU(2): N/OPEN. It is a statement about hypothetical light states (it holds vacuously given the gap), likely as hard as the gap itself (compare X14 §2). Heuristic
  analogue only: lattice glueball spectroscopy reaches high ground-state overlaps with smeared-loop operators, but those are zero-momentum, variationally combined operators (spans of
  translates), not single loops. So (F3-t) + (SLD) is a pair equivalent to the gap, with neither half shown easier. Not huge.
