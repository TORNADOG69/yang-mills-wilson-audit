# X15: X12's composite-renormalization step (CR), redone for the actual registered source (Lane C, Dec 23)

Why: X12 assumed the registered source was a slab sum of spatial plaquettes. It is not. The registered shear (#210, as Lane D measures it in
lane-d/shear2.c, D2(ii)) is the zero-momentum clover operator per time slice, O₁₂(t) = Σ_x [F₁₀·F₂₀ + F₁₃·F₂₃](t, x), i.e. Σ_ρ F₁ρ·F₂ρ, the
off-diagonal energy-momentum-tensor component T₁₂ (up to normalization and sign). This note corrects X12 §0/§4 accordingly.
Labels: V; C; N; GUESS. Adversarial review applied (§4 lists the fixes; the main one: (CR-T) holds for the UNSMEARED clover only).

## 0. Result
- (V relative to #210 as transcribed in Lane D's D2(ii); output S of shear2.c) The registered source is the lattice T₁₂: Σ_ρ F₁ρF₂ρ with clover F, summed over a time slice at zero momentum (read from shear2.c).
  Its free-field version (board m54_cv_free.py) creates gluon pairs (k, −k), consistent with X12's leading order: V_s via two-quantum states.
- (C, literature) Under the hypercubic group the off-diagonal components T_μν (μ ≠ ν) form the irreducible sextet τ₃⁽⁶⁾. In pure gauge
  theory, at dimension 4, the gauge-invariant operators in that representation reduce to one, Σ_ρ F_μρF_νρ (clover and plaquette
  discretizations differ by O(a²)). So O₁₂ renormalizes MULTIPLICATIVELY, O₁₂^lat = Z_T(g₀)[T₁₂]_R + O(a²)·(dimension-6), with no identity
  admixture (traceless and off-diagonal) and no T₀₀ admixture. References: Caracciolo–Curci–Menotti–Pelissetto (1990); Z_T fixed
  nonperturbatively by Ward identities, e.g. Giusti–Pepe's shifted boundary conditions (2015). Not re-derived here.
- (V given multiplicativity, C) Z_T cancels exactly in X9's ratio R_{l₀}(s)/V_s, since both are quadratic in the source.
- So X12's (CR) becomes the cleaner (CR-T): uniformly in a on the fixed small box, the low-energy matrix elements of the lattice O₁₂ equal
  Z_T times continuum ones up to a relative o(1) (Symanzik: O(a² lnᵏ a)). That is: the irrelevant dimension-6 part of O₁₂ is suppressed on
  low states. For the unsmeared clover, no mixing problem remains, and X12's T₀₀/identity paragraph is withdrawn for it (it stays relevant for any
  spatially smeared source, see §4).
- (C) X12's failing-step estimate is unchanged in kind. In lattice units O₁₂ is a sum of (P/a)³ terms of size O(1), so ‖O₁₂‖ ~ (P/a)³, while its
  low-state matrix elements are a⁴·(P/a)³·O(P⁻⁴) = O((a/P)) in the same units. Eigenfunction approximation cannot give (CR-T).
- Status: (CR-T) is standard lattice field theory (C), proved nowhere rigorously (B-pub-COND covers the measure, not composite insertions).
  It is a UV statement about one multiplicatively renormalized operator. Not huge.
- Side remark (C): T₁₂ lies in T₂⁺ of the spatial cubic group (with T₁₃, T₂₃); in the continuum it is spin 2. At zero momentum it does not couple
  the vacuum to a single 0⁺⁺ glueball. Its lowest intermediate states are the 2⁺⁺ glueball's T₂ components (m(2⁺⁺)/m(0⁺⁺) ≈ 1.4–1.5, C literature)
  or two-particle states with relative angular momentum (e.g. two 0⁺⁺ in a d-wave, threshold 2m(0⁺⁺)). In a small twisted box at leading order it
  is a gluon pair. So the source's own gap Δ_A (X12 §2) is the T₂ channel's gap.
  - This bears on the board's "selected gap" (Arrow 7): the selected gap is a gap of the shear's spectral measure ν. The full neutral gap is ≤ it.
    The converse (selected gap > 0 ⇒ full gap > 0) is plausible through two-particle states: massless neutral particles would give T₂ pair
    states down to 0 at zero total momentum. It needs the input that the lightest neutral states pair-couple to T₁₂ (C, not shown). I flag
    it as a possible missing arrow next to main's (7′).

## 1. The representation argument (C)
- Spatial cubic group O_h acting on a time slice; T₁₂ transforms like xy, which lies in T₂⁺ (with T₁₃, T₂₃). Under the 4D hypercubic group the
  six off-diagonal T_μν form τ₃⁽⁶⁾.
- Dimension-4 gauge-invariant operators in pure YM are bilinears tr F_μνF_ρσ. Hypercubic decomposition: the singlet (Σ F²), the triplet
  τ₁⁽³⁾ (diagonal, traceless) and the sextet τ₃⁽⁶⁾ (off-diagonal), plus others not of the form Σ_ρ F_μρF_νρ (e.g. ε-contracted
  F F̃, pseudoscalar, which is parity-odd and cannot mix with T₁₂). In τ₃⁽⁶⁾ the only candidate is Σ_ρ F_μρF_νρ.
- Lower dimension: the identity and dimension-2 operators are not gauge-invariant in τ₃⁽⁶⁾ (no gauge-invariant dimension-2 operator exists
  at all). So no power divergence.
- Hence multiplicative renormalization (C, matches the literature cited).

## 2. Consequences for the open chain
- X9/X12 residual (RTC) in the small box now rests on (CR-T) only, plus the small-box sector gaps. Both are well-posed UV/finite-P statements.
- The source's own gap Δ_A (X12 §2) is the T₂⁺⁺ channel gap at zero momentum. The watchpoint ratio is bounded through it.
- For the board's Arrow 7: the shear gives a gap of its own channel. If the board anywhere reads "shear bound ⇒ full mass gap", it needs a
  channel input: the lightest neutral states must pair-couple to T₁₂. I flag this for main to check against #64/#210's selection statement.

## 3. For the board
- Registered source = lattice T₁₂ (clover, zero momentum, three-slice slab): unsmeared, multiplicative renormalization, no identity or T₀₀ mixing
  (C, literature + reflection argument); Z_T cancels in R/V_s (V given C). Spatially smeared variant (Lane D's M): an O(g₀²) admixture of
  F₁₀F₂₀ − F₁₃F₂₃ that does not cancel; use H(4)-covariant smearing. X12's (CR) is replaced by (CR-T): O(a²) suppression of the dimension-6 part on low states. X12's mixing paragraph is withdrawn.
- Flag: the shear sees the T₂ channel (2⁺⁺, d-wave pairs), not single 0⁺⁺. Selected gap ≥ full gap; "selected > 0 ⇒ full > 0" needs a pair-coupling
  input (C). Possible missing arrow next to (7′).

## 4. Review fixes (adversarial review, applied)
- Slab, not time-zero: the F₁₀, F₂₀ clover leaves use temporal links from t−1 to t+1, so O(t) is a three-slice slab source, even under reflection
  through slice t. Spectral weights are positive only for separations ≥ 2a. X9's R(s) uses s ≥ kb ≫ 2a, so this is harmless (V).
- Why the 1:1 electric/magnetic weight is protected (C): a mixer must have T₁₂'s reflection signs (odd in axes 1, 2; even in 0, 3). Among dimension-4
  bilinears only span{F₁₀F₂₀, F₁₃F₂₃} qualifies, and the hypercubic swap 0 ↔ 3 fixes T₁₂ and flips F₁₀F₂₀ − F₁₃F₂₃. Mixing is local, so the slice
  sum, the box and the twist do not weaken this.
- THE CAVEAT: shear2.c's "M" output and Lane D's D2(ii) runs smear SPATIAL links only (APE). That keeps cubic × time reflection but breaks 0 ↔ 3.
  The smeared source is then Z_T·T₁₂ + Z′·(F₁₀F₂₀ − F₁₃F₂₃)_R + …, with Z′/Z_T = O(g₀²) ~ 1/ln(1/a): o(1) only logarithmically, and Z′ does not
  cancel in R/V_s. So (CR-T) is for the unsmeared clover (output S). A smeared registered source (X12's option) should use H(4)-covariant
  smearing (4D APE or gradient flow).
- ⟨O⟩ = 0 needs the axis-1 reflection, which the (1,1,1) twist preserves (C).
- Side remark refinements: supp ν ⊂ spectrum, so selected ≥ full gap (V). The two-particle route for the converse misses a vanishing gap with no
  particles and main's phase-averaging issue (7′). The T₂ list also carries J = 3, 4; in a box the two-particle threshold is above 2m. A better
  candidate for the pair-coupling input (C): T's one-particle matrix elements are fixed by momentum normalization, so massless pairs would couple
  with nonzero amplitude near s = 0 by crossing. That still needs LSZ and analyticity.
