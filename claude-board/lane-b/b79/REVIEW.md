# REVIEW of B79 (fresh hostile referee, Dec 28)

Read: B79 note, b79/neutral.py (re-run, output byte-identical to neutral.out), M124, M125, M126, M114, B75. Not edited, nothing pushed.

## Verdict: HOLDS WITH FIXES (§4, §5 and the bottom line hold; Theorem NG as stated is too broad and must be restricted or re-proved)

The bottom line survives: no smaller-side criterion is in hand, and the window is open. Prop. Z and the §5 numbers check out. But
§0.1, §3 and §6 claim "every sound criterion", and that is not proved. The C-periodic branch is wrong for SU(2). The twisted branch
rests on a false uniqueness claim. Mixed-shape and non-product K are not covered. The "continuity" hypothesis is vacuous.

## Findings

1. HIGH. C-periodic boundaries are trivial for SU(2).
   - Sentences: "C for the small-volume input: twisted perturbation theory converges for twisted and C-periodic shapes"; "This
     covers twisted and C-periodic boundaries. They lift the torelons"; §2(b) "...'t Hooft-twisted (adjoint-rotated) or C-periodic
     boundary conditions. It has no zero modes"; §6 "Twisted or C-periodic boundaries do not rescue it".
   - Reason: SU(2) is pseudoreal, so U* = σ₂Uσ₂. A C-periodic link field is periodic up to a constant gauge transition function
     iσ₂. Those transition functions all commute, so there is no twist, and the box is gauge-equivalent to the periodic box. The data
     are identical to the periodic data: torelons and flux sectors are fully present. On the adjoint, C acts as conjugation by σ₂.
     That flips components 1 and 3 and leaves component 2 periodic, so the C-periodic adjoint comparator HAS zero modes.
   - Fix: delete C-periodic from the SU(2) statements. C-periodic boundaries are nontrivial only for SU(N ≥ 3) or U(1). Say so where
     §0.4 lists "where SU(2) enters".

2. HIGH. Spatial twists neither give a unique classical vacuum nor lift the torelons.
   - Sentences: §3 "twisted SU(2) has a unique classical vacuum and its perturbative expansion around it is the free adjoint field";
     §0.1 "They lift the torelons".
   - Reason (C, standard: 't Hooft E(e, m); van Baal): on T³ with magnetic twist m ≠ 0, SU(2) has two gauge-inequivalent flat
     connections. Take m = (0,0,1): Ω₁ = iσ₁, Ω₂ = iσ₂, and Ω₃ = ±1. The two are related by a centre transformation, which is a
     symmetry and not a gauge transformation. All Z₂³ electric-flux sectors still exist in a twisted box. At small volume the two
     vacua are split only by fractional-instanton tunnelling (~ exp(−4π²/g²), from memory).
   - Consequence: the full-trace twisted data D₀ is degenerate, not comparator (b)'s. The conclusion still holds for purity entries,
     because ν → ≥ 1 > c (M126 (2): every purity cap is < 1). It holds via degeneracy, not via Lemma S. Only e-projected twisted
     entries tend to free-adjoint data, and e-projection is what breaks (T) (M124 §2).
   - Fix: restate the twisted branch along these lines, labelled C. Drop "lift the torelons".

3. HIGH. Theorem NG does not cover "every sound criterion".
   - Sentences: §0.1 "every sound criterion that is continuous in its box data fails for SU(2) below some side ℓ_c > 0"; §6
     "Universal: no sound finite-size criterion works in the small-volume regime".
   - (a) Periodic branch. "D₀ lies outside every K with ν ≤ c < 3" excludes only full-trace purity K. For a periodic shape with (M)
     entries, (B) entries, or e-projected entries, no D₀ and no comparator is given. By the note's own Prop. Z, flux degeneracy is
     not evidence of gaplessness, so a sound K may contain degenerate data.
   - (b) Mixed lists. D₀ must be the data of ONE model on ALL shapes at once. A list with a periodic and a twisted shape gives
     (degenerate, free-twisted), and that is no comparator's data. Exclusion of one coordinate block suffices only if K is a product.
     The twisted-ratio entries Z_m/Z, which §1 puts in the class, mix the two shapes inside a single entry. None of this is treated.
   - (c) Fixed boundaries. Fixed boundaries with a sup over boundary data are in the class but never treated in (SV).
   - (d) Antiperiodic matter. "Antiperiodic matter shapes are similar" is meaningless for pure SU(2), which has no matter field.
   - Fix: state NG for the class actually covered. That is K whose entries are full-trace purity on periodic, twisted or C-periodic
     shapes, plus e-projected twisted entries for which (b) is admissible. List the rest (M/B entries, mixed-shape ratios, non-product
     K, fixed boundaries) as OPEN.

4. MEDIUM. The continuity hypothesis is vacuous, and (SV) "converges" is false for periodic shapes.
   - Sentence: "if K is sound and continuous in the sense that D ↦ dist(D, K) is continuous".
   - Reason: dist(·, K) is 1-Lipschitz for every set K, so this hypothesis says nothing. The hypotheses that matter are that K is
     fixed (independent of a and ℓ) and that the data converge.
   - Periodic shapes: the toron valley has a tower of levels ~ g^{2/3}/ℓ, so ν(ℓ/ρ) ~ g^{−2} → ∞. The data diverge and do not converge
     to a point D₀. The deviation is O(g^{2/3}), not "O(g²(ℓ))" as §3 says.
   - Fix: drop the continuity clause. Replace "converge to D₀" by "liminf_{ℓ→0} dist(D_SU2(ℓ), K) > 0". Correct O(g²) to O(g^{2/3})
     for periodic shapes.

5. MEDIUM. Closed K versus Dot's actual criterion.
   - Sentence: §1 "Dot's purity chain (B75) is (P), with K = {h ≤ c(ρ)}".
   - Reason: B75 §4 says a strict margin is needed, because the chain length diverges as h → c. So the sound set is {h < c}, which is
     not closed, or K_ε = {h ≤ c − ε}. Lemma S's "δ_M > 0 (a point outside a closed set)" needs the closed version.
   - A second point: soundness is phrased on D_M(ℓ), but membership is defined uniformly in a. The contrapositive of
     uniform-in-a soundness only gives D_{M,a} ∉ K along a sequence a → 0, not a positive distance of the limit.
   - Fix: use K_ε. State soundness in limit form, and say that the board's theorems are of uniform form, so limit-form soundness is an
     added assumption.

6. MEDIUM. Comparator (b) is not in 𝓜 as defined.
   - Sentences: "Model class 𝓜: local lattice theories with reflection positivity, compact fields and finite Z ... The comparators
     below are in 𝓜"; §2(b).
   - Reason: a free massless vector field is Gaussian and noncompact. Its gauge-orbit volume also needs fixing before Z is finite.
     "E-sector" data for an abelian triplet (needed for e-projected entries) is not defined in the class.
   - Fix: enlarge 𝓜 to RP Gaussian fields with gauge-fixed finite Z (label C). Or use three compact Villain U(1) copies in the Coulomb
     phase with the sign-flip twists (gapless by Guth / Fröhlich–Spencer, C). Gaplessness of the infinite-volume free Maxwell field is
     fine: F–F correlations decay as a power.

7. MEDIUM. With the note's own soundness definition, the universal part has a trivial proof.
   - Reason: soundness demands a clustering rate ≥ μ(K)/ℓ. If continuum SU(2) has a finite clustering rate m (it does if the theory
     is nontrivial: some local O has ⟨OO⟩_c ≠ 0, so its spectral support sits at finite mass; C), then D(ℓ) ∈ K forces m ≥ μ/ℓ.
     So every sound K fails for ℓ < μ(K)/m. That needs no (SV), no comparators and no small-volume physics, and it gives ℓ_c
     explicitly in terms of μ. It does not reach the window either: passing at ℓ√σ = 1.5 only needs μ ≲ 5.7 with m = 3.78√σ (N).
   - Fix: say this. The comparator route adds content only under weak soundness ("D ∈ K ⇒ some exponential clustering"). State NG
     under weak soundness if that is the intent.

8. MEDIUM (overclaim). "The deep small-volume regime ℓ√σ ≲ 0.25–0.5 is excluded for every criterion" (§0.1).
   - Reason: NG gives ℓ_c(K) > 0 with no uniformity in K. §3 itself only says "no sound criterion with δ ≫ g²(ℓ)". A K with tiny δ,
     or with tiny μ per finding 7, can have ℓ_c far below 0.25/√σ.
   - Fix: "...is excluded for every criterion whose distance δ from the small-volume limit is ≫ g²(ℓ) (resp. g^{2/3} for periodic)."
     Also, the board's window elsewhere is 1.3–1.7 (M114, M124, B75). Say explicitly that the note uses 0.5–1.7 and why.

9. LOW. Prop. Z holds (C, literature).
   - Checked: 4D Z₂ at large β (the deconfined/Higgs-like phase) clusters exponentially (convergent low-temperature expansion). It is
     in 𝓜: compact, RP, finite Z.
   - Checked: temporal twists cost free energy that grows with area, so Z_e → Z/8 for all e, E_e(L) → 0, and each e sector has one
     ground state. The count 2^{d−1} − 1 = 7 is right, and c < 3 is a weaker sufficient version.
   - Two clarifications to add. First, the rate condition μ/ℓ holds because ℓ/a → ∞ at fixed β. Second, Prop. Z shows only that
     soundness does not force the full trace. It is not evidence that SU(2)'s flux states are harmless: SU(2) is confined, and its flux
     share comes from E₁ ≈ σL being light at L√σ ~ 3, not from degeneracy.
   - Wording: "2.94 → 3.3 with flux" (§4) mixes B75's flux-only floor (2.94, C+N) with its full spectral threshold (3.3, N). Compare
     3.3 (full spectral) with 2.4 (neutral only).

10. LOW. The §5 numbers hold (N).
    - Re-ran neutral.py: identical output.
    - Checked: ν₀(T = 1.5/1.3, L = 1.5) = .0541, one-state e^{−3.78·1.154} = .0128, and .05/.003829 = 13.06×. So "about 13×" holds
      (14× with .054).
    - Caveats to state. The ".0038" is B75's float-searched cap (N), not a certified value of Dot's. Applying c(ρ) to ν₀ is
      hypothetical, since the chain's purity lemma is for full traces. The note already labels this.
    - Add: the cubic group splits the 2⁺⁺ fivefold into E ⊕ T₂. Finite-volume 0⁺⁺ masses are already falling at L√σ ≈ 1.5 (C), which
      raises the thresholds, as the note says.

11. LOW (labels).
    - §0.1 "V as logic" is not right while findings 3 and 5 stand: the logic has gaps for mixed lists and non-product K.
    - §2 "(b) ... (C)" should mention that (b) is not in 𝓜 as defined.
    - §1 "Every board criterion is of this form" should say "with K_ε closed, and (M)/(B) entries whose a → 0 limits are not known to
      exist (M143–M151)".

## What survives unchanged
- §4: Prop. Z, so the full-trace form is not forced by soundness.
- §5: a neutral-sector criterion with Dot's caps needs L√σ ≈ 2.4 (spectral model) or ≥ 1.87 (one state), both N. Getting into the
  window needs caps of about 13×. No such criterion is constructed.
- §6's "undecided: window open" and "Not huge".
