# REVIEW of DRAFT-M119 (fresh adversarial reviewer, Dec 25)
Overall: HOLD WITH FIXES. The main mechanism holds. The linear axis field comes from the core's tension times the residual mismatch,
it is ∝ β, and the curvature adds a term ∝ κ_eff δ². So ρ_j ~ c(β/κ)^{1/2} survives. Three things are wrong: the D = 1 numbers in §0(i),
the ψ formula for D > 1, and the "easy-axis" reading. Two hidden assumptions need stating: the straight-path W_p, and per-cell neutrality.
§0(iv) is GUESS, not C.
How I checked: I ran both scripts. Then I re-minimized with an analytic half-vortex seed q(arg(z−z1) − arg(z−z2)), with the flat
torus-holonomy sector set free (two uniform link shifts), at L = 64/128/256. I computed the true fractional-flux curves E_D(ψ) and redid
branch_mix with them (scripts kept in reviewer scratch, not on the board).

## (1) Mismatch minimization
- M = gauge transform of V when W is flat: OK. The minimum also runs over the flat Polyakov sector, which is free in the fine field.
  The script fixes it to trivial, so its numbers carry an O(D/L) artefact. At L = 64 it gives D16 = 6.906; with the sector free it gives 6.600.
- π-flux pair, normalization 1 − cos φ ↔ Re tr/2: OK. Same half-angle convention as Wilson β(1 − cos θ); −1 sits at θ = π.
- Slope π/2 per log D: OK, but it is not visible at L = 64. At L = 256 (free sector) the per-doubling increment is 1.356, 1.194, 1.111,
  1.087, against (π/2)log 2 = 1.089.
- m_D ≈ (π/4) log D + 1.0: FIX. For D ≥ 2 the constant is ≈ 1.19. The 1.0 is the D = 1 single-link value, which is not on the log curve.
- D = 24 "glitch, ignore": FIX. It is a bad seed, not a feature. With the analytic seed, E/κ = 7.72 (L = 64, fixed sector) and
  ≈ 7.37 (L = 256, free sector). Seed the minimizer this way and report the value.
- Abelian minimum: C, plausible. A Z2 twist end costs ≥ (π/4)log per end in any O(N), since a loop from n to −n has length ≥ π.

## (2) Core cost and per-cell footing
- 16β(1 − cos(φ/4)) as 4 slices × 4 fine plaquettes, half-angle convention: OK for STRAIGHT-PATH transports. 4.69β at φ = π.
- FIX (unstated assumption): W_p is built from the 7-path average of D37, not from the fine holonomy. Each boundary link has one
  inward staple enclosing φ/2, so W_p's flux is φ − 4χ, with χ = atan(sin(φ/2)/(6 + cos(φ/2))) ≈ 0.165. Getting W_p = −1 takes
  φ ≈ 3.80, so the core costs ≈ 6.70β (not 4.69β) and the tension is ≈ 3.08β (not 2.83β). |A| ≈ 0.82 on those links. The 4 neighbouring
  cells get W flux ≈ χ each, so a "pure core" pays a mismatch ∝ κ too. The structure (tension > 0 plus a spring) survives; every
  constant and the crossover κ/β move by O(40%). Either state "straight-path kernel" as an assumption, or redo the minimization with A.
- Same footing: OK. One coarse transverse plane ↔ one coarse sheet cell (4 fine slices); both use per-sheet-cell E/2.
- D > 1 harmonic scaling m_D(ψ/π)²: OK to about 5%. True small-ψ coefficients C2(D) = 0.182, 0.239, 0.294, 0.349 (D = 2, 4, 8, 16),
  against m_D/π² = 0.170, 0.230, 0.286, 0.340.
- D = 1 model κ(1 − cos ψ)/2: REFUTED away from ψ = π. A fractional flux spreads over the whole plane: C2(1) = 1/8, not 1/4, and
  E(π/2) = 0.30, not 0.50. With the true curve:
  κ/β = 13 → ψ = 0.71, core fraction 0.77 (draft: 0.40, 0.87);
  κ/β = 32 → ψ = 0.32, core fraction 0.90 (draft: 0.17, 0.95);
  κ/β = 1, 2 → core fraction 0.16, 0.30 (draft: 0). There is no pure-mismatch endpoint at D = 1.
  D ≥ 2 rows reproduce within a few %. So "ψ ≈ 0.40, 0.17" and "mismatch-dominated only for κ/β ≲ 1–2" need the corrected rows.
- ψ ~ 5.7β/(κ m_D): REFUTED for D ≥ 2. It mixes the two normalizations. The correct form is ψ ≈ 1.41β/(κ C2(D)): ≈ 11β/κ at D = 1 and
  ≈ 14β/(κ m_D) for D ≥ 2.

## (3) §2 expansion
- Signs, 2.83 (= 4 sin(π/4), straight path), and the algebra: OK. Minimizing over ε is legitimate: it is a classical effective
  potential for the axis, and ε is massive with curvature κ_eff. The tension couples only to |e| (e = εu, ε ≥ 0). The cos α term is the
  spring's cross term, κ_eff·r*·δ cos α, at r* = a/κ_eff. So h_lin = κ_eff·ψ_res·δ = aδ. State ε ≥ 0 explicitly.
- "easy-axis QUADRATIC term": REFUTED as easy-axis. The formula needs r* = a/κ_eff + δ cos α ≥ 0. For cos α < −a/(κ_eff δ), r* = 0 and
  E = κ_eff δ²/2, flat in α (W_p = −1 exactly). Also u = −m is a local maximum when δ < a/κ_eff, and a plateau, not a minimum, when
  δ > a/κ_eff. So the axis potential has a UNIQUE minimum u = m with curvature K = aδ + κ_eff δ². That is a field plus stiffening, not
  easy-axis. Drop "consistent with X63 (easy-axis …)": X63's easy-axis term comes from off-sheet curvature, a different source.
- κ normalization "absorbed": FIX, and it matters. The residual mismatch flux is a 2D Coulomb charge. On a torus or in infinite volume
  it must be neutral: it is compensated by the partner sheet (C2 ~ log D, and the two sheets' axes lock relative to each other) or
  locally by extra W flux in neighbouring cells (κ_eff ≳ κ/4). For an isolated sheet with no local compensation, C2 ~ log L. State
  κ_eff = 2C2κ with its geometry: κ_eff ∈ [~κ/4, ~0.7κ] for D ≤ 16.
- Versus X62's h ~ κ·d: REFINES it, does not contradict it. In the mismatch branch (ψ_res ~ π), h ~ κd is recovered. In the core
  branch it is suppressed by ψ_res ~ β/κ_eff. What M119 corrects is M118 §3's use of κd in the core-dominated regime. Reword (ii).

## (4) §0(iii) ξ_eff and units
- Structure: OK (C). J is the dimensionless 2D stiffness (the fine inter-slice bond); h is energy per coarse cell; ξ in coarse units is
  (J/K)^{1/2}. "J per coarse cell" is a misnomer but harmless.
- FIX (constants):
  - Use K = aδ + κ_eff δ², not max(aδ, κδ²/2).
  - The smaller root is δ* ≈ c(c_J β/κ_eff)^{1/2} at large κ_eff/β.
  - The energy-density insertion decays at 2/ξ, so the condition is ξ ≤ 2/c.
  - M118 marks cells bad at dist ≤ 4ρ_j, so ρ_j = δ*/4.
  - Keep c_J and κ_eff in "κ_j ≳ c² c_J β_j/ρ*²".
  - At the window (κ/β ≈ 13, corrected ψ_res ≈ 0.3–0.7) the small-angle expansion is marginal: label C at best.
- OPEN, add: the residual mismatch adds axis stiffness ~κ_eff r*² (log D for a pair) ~ a²/κ_eff. This is subleading for κ ≫ β, but it
  makes ξ longer, not shorter.

## (5) §0(iv) rate cap
- Arithmetic √(π/16) ≈ 0.44: OK.
- Downgrade to GUESS. It assumes the stiffness J_m and the breaking h_m of the mismatch branch carry the same O(1) geometric factor.
  Neither is computed, and J_m plausibly involves the whole half-vortex region (log D or larger), which would lower the cap.
- The mismatch-dominated regime is a crossover: core fraction < 1/2 for κ/β ≲ 4 (D = 1) and ≲ 2 (D ≥ 2).
- It lies outside M118's intended κ_j ≳ Cβ_j regime anyway.
- "Harmless at weak-coupling steps" depends on the rate D36 actually needs, and M118.1's entropy condition also bounds c: label GUESS.

## (6) Labels and overclaims
- Net line: C, conditional on classical, abelian, |A| = 1, straight-path W_p and the stated compensation geometry.
- (i) N only after the D = 1 rows and the ψ formula are fixed.
- (ii) C, reworded as above.
- No claim here is V.
