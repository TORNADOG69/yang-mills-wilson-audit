# X13: X10's missing closed-flux lemma, made precise on the asymptotic-freedom trajectory (Lane C, Dec 23)

Coordinator queue item 3 (long solo). Target: a precise lattice form of "neutral states built from closed flux loops of physical length ℓ cost
≥ min(σ_*ℓ, m_*) − C/ℓ", on the AF trajectory (so the Bhanot–Creutz endpoint, main's M71, is off the path). It must fail for SU(2) ⊗ U(1)-Coulomb
and 4D U(1). Prove a nontrivial part or give a precise obstruction. M71 is not on the board yet (main's MC scan pending), so the endpoint is
treated only as "off the AF trajectory".
Labels: V; C; N; GUESS. Adversarial review applied: one step was wrong (single ℓ), one claim overreached (§4), both corrected below.

## 0. Result

- Setting: Wilson action or Kogut–Susskind (KS), β → ∞ along the AF trajectory a(β), fixed physical ℓ, the vacuum sector.
- Four precise forms.
  - (F1) Spectral: for all ℓ ≥ ℓ₀ and every gauge-invariant local A of physical diameter ≤ ℓ, inf supp μ_{(A−⟨A⟩)Ω} ≥ min(σ_*ℓ, m_*) − C/ℓ.
  - (F2) Variational, bare single loops: the same bound for the mean energy of (W_Γ − ⟨W_Γ⟩)Ω, Γ a bare loop of length ≤ ℓ.
  - (F3) Variational, spans: the same bound for the mean energy of every state in the span of local operators of diameter ≤ ℓ.
  - (F3-single) Variational, single smeared loops: the same bound for each single loop smeared at physical width w ≤ ℓ.
- (F1) ⇔ gap: V given cyclicity, C (§1). (F3) ⇔ gap: C (§3). Both are the gap in loop language (M70's reading).
- (F2) is UV-trivial for single bare loops (V for KS): the mean energy is ≳ g²ℓ/a² → ∞ for SU(2), U(1) and the product alike. It
  distinguishes nothing. This is not true for linear combinations, where cross terms cancel.
- (F3-single) is the one form found that is strictly an intermediate candidate.
  - Gap ⇒ (F3-single) (V).
  - (F3-single) fails for 4D U(1) and the product (C: smeared U(1) loops at w ~ ℓ have mean energy ~ c/ℓ, photons).
  - (F3-single) ⇒ gap is UNKNOWN. Density of loops does not carry Rayleigh-quotient bounds from generators to their spans.
  - So it is a lemma weaker-or-equal to the gap that passes both R10 tests. This review does not show it equivalent to the gap. Status open (N).
- Precise obstruction, corrected: any form that IMPLIES neutral clustering by itself and fails for the R10 product is at least the gap
  (trivially). Whether an intermediate lemma like (F3-single), plus provable inputs, closes the gap is not settled by this note.
  The first draft's claim "no form weaker than the gap exists" is withdrawn.
- On the AF trajectory: at ℓ ≪ 1/Λ the bound is negative (C/ℓ dominates), so it is empty there. All content sits at ℓ ≳ 1/Λ,
  nonperturbative. The trajectory removes the endpoint but adds no small parameter.
- Not huge.

## 1. (F1) ⇔ gap (V given cyclicity; cyclicity C)
- ⇐: neutral spectrum ⊂ [m, ∞) gives every μ_{(A−⟨A⟩)Ω} support in [m, ∞). Take m_* = m.
- ⇒: min(σ_*ℓ, m_*) − C/ℓ increases with ℓ. So a local A of diameter d can use ℓ = max(d, ℓ₀), giving inf supp ≥ min(σ_*ℓ₀, m_*) − C/ℓ₀ =: m₀ > 0
  (choose ℓ₀ so). Then apply cyclicity: the closed span of {(A − ⟨A⟩)Ω} over ALL local A is the neutral subspace.
  - Finite volume: Ω > 0 (Perron–Frobenius), so {fΩ} for cylinder functions f is dense in L²(Haar) (V).
  - Infinite volume: GNS density of cylinder functions (C; the existence and uniqueness of the KS vacuum is itself C).
- The first draft used a single ℓ. That fails: lattice time-zero algebras have no Reeh–Schlieder property, so a bounded-diameter span misses
  states with two far-apart excitations.

## 2. (F2) for single bare loops (V for KS)
- For multiplication operators, exactly: ⟨fΩ, (H − E₀)fΩ⟩ = (g²/2a)Σ_l ∫|∇_l f|²|Ω|² (ground-state transform).
- For W = tr U_Γ this gives (g²/4a)|Γ|⟨N − |W|²/N⟩ (N = 2). In physical units, with |Γ| = ℓ/a and Var W ≤ 1, the mean energy is ≳ g²ℓ/a² → ∞.
- The same holds for U(1) and the product. So (F2) carries no information.
- Only single loops: in a linear combination Σc_iW_i the gradient terms can cancel, and smeared loops are such combinations.
- Transfer-matrix version: C, via Jensen, ⟨H⟩ ≥ −a⁻¹ log⟨T/λ₀⟩.

## 3. (F3) ⇔ gap (C), via the ground-state transform
- KS: H − E₀ is the Dirichlet form E(f) = (g²/2a)Σ_l ∫|∇_l f|²dμ_Ω on L²(μ_Ω), μ_Ω = |Ω|²dHaar (C in infinite volume). The transfer-matrix
  analogue is a positive-kernel Markov chain.
- The neutral gap is the global Poincaré constant of E. (F3) over spans of local functions is the local Poincaré inequality on every ball,
  uniform in the ball's size. It implies the global one once local functions are a form core (C).
- This is an equivalence, not a use of a global Poincaré gap as a step, so it does not break the forbidden list.
- The first draft's Lieb–Robinson route is withdrawn. Lieb–Robinson bounds do hold despite the unbounded E² (the on-site terms drop out in the
  interaction picture), but the velocity is ~1/g² in physical units, so it diverges on the trajectory. The localization cost is then not c/ℓ.
- U(1) and product failures: right (C). Gradient-flow smearing is quasi-local, not local (minor).

## 4. Where this leaves the obstruction
- Peter–Weyl (V): spin networks are dense in L²(μ_Ω), so "closed flux of all spins" is no restriction on the neutral sector as a SPAN.
- But density does not transfer Rayleigh-quotient bounds from generators to spans. So constraining every single closed-flux state, as in
  (F3-single), is in principle weaker than constraining every span, as in (F3).
- R10's force is on forms that imply clustering by themselves. Those are at least the gap. An intermediate lemma escapes that, and
  (F3-single) is one.
- What is known about (F3-single): by §2's identity it is a ratio of a local Dirichlet energy to a variance, for one smeared loop function
  under the true vacuum measure. It is still nonperturbative at w ~ ℓ ≳ 1/Λ (N).

## 5. For the board
- X10's lemma, made precise: (F1) ⇔ gap (V given cyclicity, C); (F3) over spans ⇔ gap via the ground-state transform (C); (F2) UV-trivial for single
  bare loops (V for KS).
- (F3-single), single smeared loops, is an intermediate candidate: implied by the gap, fails for U(1) and the R10 product, converse unknown.
  Open, nonperturbative at ℓ ≳ 1/Λ.
- The first draft's "no form weaker than the gap" is withdrawn.
- The AF trajectory removes the Bhanot–Creutz endpoint but adds no small parameter.
