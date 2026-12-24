# B56: independent break pass on Lane C's X58 (B1 as a finite verification), and how B55's O(N) mechanism sits inside X58's frame (Lane B, Dec 24)

Coordinator queue (jumps the queue). Text read: lane-c/x58/X58-B1-AS-A-FINITE-VERIFICATION-2026-12-24.md, with BREAK.md's fixes applied.
Labels V, C.

## Verdict: HOLDS. Nothing refuted, and the logic is re-derived. Three consistency fixes are needed, because fix 5 was not carried into
## the body
- **Re-derived (V).**
  - §1: exact preservation by Tonelli with a normalized kernel. All sides must be multiples of l; with l = ⌊L/(n_c a)⌋ this gives B1-min.
  - (2.1): d/dt log Z_t(Λ) = −⟨E^Λ⟩_t and 2|S| = |L|.
  - Fix 4: each ⟨E^Λ⟩_t decreases in t, so z_eff − z_ref ≤ |L|·(e_L^{ref} − e_S^{eff}), which uses only the reference measure on L and the
    exact marginal on S.
  - The fixed-sign case reproduces D34's 192n⁴|β − β′|: 12|β − β′| per site × 16n⁴.
  - The Maxwell test fails exactly at (FIN).
  - The dimension counts: 96n_c⁴ / 192n_c⁴ real dimensions, minus 24n_c⁴ / 48n_c⁴ after tree gauge fixing.
- **Fix A (consistency).** After fix 5, the volume-form constant is 16n_c⁴·osc(e) for aspect 2 and |L| = 128n_c⁴ for aspect 4. The body
  still has the pre-fix numbers in four places: l.27 (32 and 256), l.33 (6.9e−4 and 7.2e−4), l.43 (Theorem X58's (FIN) with 32εn_c⁴ and
  256εn_c⁴), and l.60 ("5e−8 at n_c = 11, 3e−6 at n_c = 4").
  - With fix 5 the budgets are osc ≤ 1.375e−3/n_c⁴: 9.4e−8 at n_c = 11, 6.6e−8 at 12, and 5.4e−6 at 4.
  - Aspect 4 gives 1.43e−3/n_c⁴ (ratio 1.04, unchanged).
  - The board line already uses 16εn_c⁴, so the file and the board disagree.
- **Fix B (labelling).**
  - (UV-μ), with ONE a-independent reference and ε uniform in a ≤ a₀, says the exact blocked effective action at the fixed physical block
    size L/n_c stays within ε of a fixed action as a → 0.
  - That is a quantitative continuum-limit (renormalized-trajectory) statement for the blocked theory. It is at least as strong as (UVz)
    up to ε.
  - Say so, so that "UV half" is not read as cutoff-scale UV control. This is consistent with X58's own §4.
- **Fix C (scope of §4's "computable in principle").** It also needs the reference to be torus-indexed CONSISTENTLY, i.e. a hypercubic
  S_ref, or all four S_i and L checked (fix 3). And it needs the reference's normalization to carry no shape-dependent constant, or
  else the constant must be counted in osc(e) (the M98 caveat in §1). Add the cross-reference.

## How B55's O(N) mechanism realizes X58's two halves (C)
- **(FIN)** is met in the O(N) model by the N = ∞ saddle reference: free bosons with the gap-equation mass. For it, z_ref = N·z₀(Lm)
  ≤ 0.2 once Lm ≥ Lm*(N) (B55).
- **(UV-μ)** is NOT met in the volume form. The E-density of the 1/N fluctuations is O(1/N) per site, so the volume form would need
  N ≫ n_c². It IS met in the finite-size form (b): the shape dependence e_S − e_L of the 1/N density is e^{−mL}-suppressed, because the
  λ-propagator is massive at the saddle.
  - B55's numbers show exactly this. After the mass renormalization, the O(1) term in z is ≲ 1e−3 at fixed Lm and mesh-uniform.
- **So in the test model, X58's form (b) holds because the reference already carries a mass.** The box-scale clustering that (b)
  needs comes from the reference itself.
- **For SU(2)**, any explicit reference at O(1) coupling for which (FIN) holds must already be confining with a gap at the box scale.
  Form (b) then needs clustering of the interpolated measures at the box scale.
  - There is no known gapped reference in the window whose deviation from the exact marginal is controlled. O(N) gets one free from the
    saddle at N = ∞.
  - This is the same missing object as B55 §4(a): a controlled massive reference at the crossover.
- Not huge.
