# M119: X62's mismatch branch, and the breaking field near a center sheet (main, Dec 25)
Review: REVIEW-M119.md (fresh adversarial reviewer, HOLD WITH FIXES, all applied below; the reviewer re-ran both scripts with an analytic
half-vortex seed and a free torus-holonomy sector at L = 64, 128, 256). Not huge. Every claim here is C (classical, abelian embedding,
|A| = 1, straight-path W_p, stated compensation geometry); none is V.
Item: M118 §3 left OPEN the kernel-mismatch branch (X62 review: the −1 can be carried by kernel mismatch, stiffness and breaking both
∝ κ, which would cap the rate at c ≲ O(√ρ*)). Classical analysis at large β, κ; |A| = 1; abelian embedding of the −1 holonomy (C
throughout unless marked). Scripts mismatch_energy.py, branch_mix.py (N, classical minimizations). Labels V / C / N / GUESS / OPEN.

## 0. Result (all C under the assumptions above)
(i) No sharp branch: per coarse sheet cell the −1 is split between a fine core (flux φ, cost 16β(1 − cos(φ/4)) with straight paths) and
    a coarse mismatch (angle ψ = π − φ). With the reviewer's true fractional-flux curve E_D(ψ) (small-ψ coefficient 1/8 at D = 1, not 1/4):
    D = 1: ψ ≈ 0.71, 0.32 rad and core fraction 0.77, 0.90 at κ/β = 13, 32; core fraction 0.16, 0.30 at κ/β = 1, 2 (never pure mismatch).
    D ≥ 2 rows of branch_mix.py hold within a few % (harmonic scaling good to ~5%). Residual ψ ≈ 1.41β/(κ C2(D)): ≈ 11β/κ at D = 1,
    ≈ 14β/(κ m_D) for D ≥ 2. Core fraction < 1/2 only for κ/β ≲ 4 (D = 1) or ≲ 2 (D ≥ 2): a crossover.
(ii) Refinement of X62's h ~ κ·d: in the mismatch regime (ψ_res ~ π) X62's form is recovered; in the core regime the linear axis field is
    the core's tension times the residual mismatch, h_lin = κ_eff ψ_res δ = aδ with a ≈ 2.83β (straight paths; ≈ 3.08β with D37's 7-path
    average), i.e. ∝ β; the curvature adds κ_eff δ². The axis has a unique minimum at u = m with curvature K = aδ + κ_eff δ² (a field plus
    stiffening; NOT an easy-axis term: u = −m is a maximum for δ < a/κ_eff and a plateau beyond). What this corrects is M118 §3's use of
    κ·d in the core regime.
(iii) Consequence for M118 §3: with J = c_J β (dimensionless 2D stiffness) and K per coarse cell, the energy-density insertion decays at
    2/ξ, so rate c needs ξ ≤ 2/c, i.e. K ≳ c² J/4, giving δ* ≈ c (c_J β/κ_eff)^{1/2} at large κ_eff/β; M118 marks cells bad at
    dist ≤ 4ρ_j, so ρ_j ≈ δ*/4 ~ (c/4)(c_J β_j/κ_eff)^{1/2}, not c²/C. Still → 0 as κ_eff/β → ∞, so M118's qualitative conclusion stands,
    with κ_eff ≳ c² c_J β_j/(16 ρ*²). OPEN: the residual mismatch adds axis stiffness ~a²/κ_eff (lengthens ξ). At the window the small-angle
    expansion is marginal (ψ_res ≈ 0.3–0.7).
(iv) GUESS: in the mismatch regime, if stiffness and breaking share one O(1) geometric factor, ρ ~ c² gives a rate cap c ≲ √ρ* ≈ 0.44,
    not a failure of R3′. Neither factor is computed; the stiffness plausibly grows with the half-vortex region (lowering the cap).
    Whether it matters depends on the rate D36 needs, and M118.1's entropy condition also bounds c.
Net (C): the mismatch branch adds no new obstruction for κ_j ≳ β_j; it corrects the radius of M118's bad set to ρ_j ~ c(β_j/κ_eff)^{1/2}.

## Assumptions stated (review fixes 4–5)
- Straight-path W_p. With D37's 7-path average each boundary link's inward staple encloses φ/2, so W_p's flux is φ − 4χ, χ ≈ 0.165:
  W_p = −1 needs φ ≈ 3.80, the core costs ≈ 6.70β (not 4.69β), tension ≈ 3.08β, |A| ≈ 0.82 on boundary links, and ≈ 0.165 rad of W
  flux leaks into each of 4 neighbouring cells (so a pure core pays a mismatch ∝ κ too). Constants and the crossover move by ~40%.
- κ_eff = 2C2κ: the residual mismatch is a 2D Coulomb charge and must be neutral. Partner-sheet compensation gives C2 ~ log D and locks
  the two sheets' axes; local compensation by W flux in neighbouring cells gives κ_eff ≳ κ/4; an isolated sheet with no local
  compensation has C2 ~ log L. For D ≤ 16, κ_eff ≈ κ/4 to 0.7κ.

## 1. Mismatch energy (N, classical)
With W flat the mismatch field M is a coarse gauge transform of V (M_ℓ = g_x† V_ℓ g_y), so its minimal energy is that of V's vortex in a
"Landau gauge": in each transverse coarse plane a π-flux pair (two sheets, or one sheet's two sides on the torus). L = 64 minimization
(mismatch_energy.py) gives E/κ = 2.00, 3.36, 4.56, 5.70, 6.91 at D = 1, 2, 4, 8, 16, slope (π/2) per log D for the pair (C: continuum
half-vortex pair energy 2·(π/4) log D). Per sheet cell m_D = E/2. (The script's D = 24 value is a bad-seed local minimum; with an analytic half-vortex seed E/κ ≈ 7.72 at L = 64 and ≈ 7.37 at L = 256
with the torus-holonomy sector free. The script fixes that sector, an O(D/L) artefact: D = 16 gives 6.906 fixed vs 6.600 free. The slope
π/2 per log D is confirmed only at L = 256 (per-doubling 1.087 vs 1.089); fit constant in m_D ≈ 1.19 for D ≥ 2.)

## 2. Breaking field (C)
Per sheet cell write W_p = −e^{iεσ·u} (ε ≥ 0), V_p = −e^{iδσ·m}. Core cost ≈ const − aε (a ≈ 2.83β straight paths); mismatch
≈ (κ_eff/2)|εu − δm|². Minimizing over ε ≥ 0: for r* = a/κ_eff + δ cos α ≥ 0, ε = r* and E(α) = const − aδ cos α + (κ_eff δ²/2) sin²α;
beyond that range ε = 0 and E = κ_eff δ²/2, flat in α. So u = m is the unique minimum with curvature K = aδ + κ_eff δ², and u = −m is
never a minimum. (X63's easy-axis term comes from off-sheet curvature, a different source; no consistency claim is made.)

## 3. Open
- Units: J per coarse cell vs h per cell (c_J uncomputed; X64 dropped). Quantum/entropic corrections at the window are not classical.
- The mismatch cost uses |A| = 1 and the abelian embedding; non-abelian mismatch minima not searched.
- Nothing here measures whether bad sets are rare at β 2.5 (M118 §0(iv)).
