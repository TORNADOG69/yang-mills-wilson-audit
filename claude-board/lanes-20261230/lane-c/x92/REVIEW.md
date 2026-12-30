# Referee report on X92 (theory of D(L)), Dec 30

Labels: V verified here, C conditional/standard, N numerical, G guess. Script: rev/indep_gauss.py (python3 -I, argument L).

## Verdict: HOLDS WITH FIXES

The new sum rule (§2) is correct, with the threshold reproduced exactly (V). The free-field table is reproduced independently at L = 1, 2, 3 (V/N). The a priori bound and its arithmetic are right (V). Three logical-position claims are overstated and must be weakened. The twisted-boundary estimate is off by one power of L (G either way).

## (1) Logical position

- **criterion(L*) ⇒ uniform WSM ⇒ gap (V, with RP/torus limit as in F15).** Fine.
- **SSM ⇒ criterion.** This is V only for the report's own definition: a coupling-level, per-link W1-modulo-gauge bound k(z,b) ≤ Ce^{−m|z−b|} from one coupling. Standard SSM (covariance or TV of local observables) does not obviously give one coupling with summable total cost for continuous spins. Fix: label it "V for coupling-SSM, C for standard SSM".
- **"The gap does not imply the criterion" / "strictly stronger than a vacuum gap" (FAILS as stated).**
  - The 2D Ising example (low T, small h, D ~ L² for L ≲ σ/h) is a fine heuristic (C). It shows only that the criterion's scale L* is set by tipping (≳ σ/h ≫ ξ).
  - For 2D Ising at h ≠ 0, complete analyticity/SSM holds (Schonmann–Shlosman 1995, FROM MEMORY). By the report's own SSM ⇒ criterion, the criterion then holds at some large L.
  - So the example does not separate gap from criterion. The Z₂ off-β_t case has the same gap.
  - Fix: "gap ⇒ criterion at any L is not known in d = 4; examples show L* can be ≫ ξ".
- **"The criterion's conclusion gives only D(L) = O(L³)" (labelled V; should be G).**
  - D is a Lipschitz constant. The weak-mixing conclusion bounds the discrepancy on the uncontrolled layer (depth ≲ L*) by π, independently of the size ε of the change at b. That gives no O(L³)·ε bound.
  - Only the a priori O(L⁴) bound is proved. The substantive point stands as "not known": criterion(L*) is not shown to imply D(L)/L → 0 or monotonicity.

## (2) A priori bound (V)

- b lies in exactly one plaquette touching V. I checked this independently for L ≤ 3.
- So ∂_θμ(F) = βCov(F,g) with |g| ≤ 1. Then E|g − Eg| ≤ √Var g ≤ 1 and sup|F − c| ≤ diam/2.
- A spanning forest rooted at outside vertices has exactly L⁴ edges and can be gauged to 1 (outside g fixed). So diam ≤ π(|V| − L⁴) = πL³(3L+4).
- At L = 1: 7πβ/2 < 1/6 ⇔ β < 1/(21π) ≈ 0.0152. Correct.

## (3) Z₂ tipping, D ≥ cL⁴ (C, sound in outline)

- A one-link flip changes the density ratio by e^{±2β}, so the log-odds of any event moves by ≤ 4β.
- The intermediate-value step gives |log-odds| ≤ 2β, so p(1−p) ≥ e^{0.881}/(1+e^{0.881})² = 0.207. Correct.
- F = (1/6)Σσ_p: one link flip changes it by ≤ 2 ≤ π. With dist(±1) = π this is 1-Lipschitz and gauge-invariant.
- Fixes:
  - "for every b" should read "for a positive fraction of b". Δ_b can be small where p_b is dominated by τ.
  - Bimodality of μ_τ along the whole path is an assumption (C).
  - L_× should read σ/|Δf|, not 1/|Δf|.

## (4) Sum rule (V; every step checked)

- For an abelian τ, g_x = e^{s x_μ X} on the whole lattice leaves ν ≠ μ links fixed, since they commute. Every μ-link becomes τe^{−sX}, so each μ-directed ∂V link moves by exactly geodesic s.
- The law depends only on ∂V. Interior g is in G_V, so the change is admissible modulo gauge.
- **Upper side.** The quotient cost is a pseudometric (G_V acts by isometries) and W1 obeys the triangle inequality. D is a global Lipschitz constant with the sup over τ. Together these give W1 ≤ sΣ_{b∥μ}D(b).
- **Lower side.** The straight μ-lines (transverse coordinates in the cube, μ-coordinate −1…L) partition the μ-links of V, so Σ(L+1)·4L³ = |V| exactly. W is G_V-invariant.
- F = Σ_lines ±⟨W,X⟩ is 1-Lipschitz (|ΔW|_{R⁴} ≤ geodesic ≤ Σ link dists).
- ∂_s⟨e^{−sX}We^{−sLX},X⟩ = −(L+1)·½trW. The constant is 1, and the threshold is reproduced exactly.
- **Numerical confirmation (V/N).** In the free field the response to the linear shift costs exactly L³(L+1) per μ (L = 1, 2, 3). Meanwhile Σ_{b∥μ}D(b) = 4.0, 49.6, 223.5, about 2.07× that: path coupling loses a factor ≈ 2 to cancellations.
- **Missing line (add).** w_cold → 1 as β → ∞ at fixed L. Sweep each line out of the cube transversally: the plaquettes touch V, and the swept line and closing links are ∂V links. So flatness gives W = 1.
- **Caution.** Γ ≥ w_cold < 1 at every finite β. The sum rule alone never shows failure. "Criterion fails at fixed L for large β" rests on the C free-field limit (Γ ≈ 2).
- For compact U(1), w ≢ 1: lines have a perimeter law. Failure there comes only from criterion ⇒ decay versus the massless photon (C, FROM MEMORY), as the report says.

## (5) Free field (V/N)

- My independent code differs from the authors' in three ways:
  - mean from a pseudo-inverse instead of the Lorenz-gauge solve;
  - all b, without symmetry reduction;
  - primal min_λ‖m+Gλ‖₁, certified by a divergence-free dual current from the LP marginals (|c| ≤ 1, G^Tc = 0, values agree to 1e−7).
- Results: mean D_G = 0.3333, 0.6889, 1.0347, so Γ_G = 2.000, 2.067, 2.070 at L = 1, 2, 3. Min/max at L = 3 are .8627/1.3613. All match g1–g3.out.
- The norm is right. Changing τ_b only translates the Gaussian, so W1 modulo gauge is the ℓ¹ norm (Σ_l|·|, matching cost Σ dist) of the mean shift modulo gauge. It is exact by LP duality and β-independent.
- **SU(2) cold limit (C, right).** ½trU_p = cos θ_p with θ the S³ geodesic, so β cos θ ≈ β(1 − θ²/2), the same as U(1).
  - A b-rotation about axis a shifts only A^a at linear order, and the per-link cost is |m_l|ε.
  - The lower bound needs a G_V-invariant Lipschitz F near the trivial orbit. G_V acts freely there, since outside vertices are fixed, so the linearised dual is the leading term.
  - Since D is a sup over τ, the conclusion lim inf Γ ≥ Γ_G follows.

## (6) Twisted-cold soft mode (G; scaling likely wrong)

- The S² degeneracy is right. The boundary is central, so global conjugation is a symmetry of μ_τ that is not in G_V. Lines give a unit tilt a cost ~L³.
- But b couples to n through the curvature of p_b, ~π/L² for a vortex spread over an L² cross-section, not through the link scale π/L.
- Linear response then gives δn ~ βπε/(3L²), so D ~ βL and Γ ~ β (not βL², βL).
- It is still an obstruction growing in β at fixed L. Fix the exponent or mark it as unsized.

## Required fixes (summary)

- Withdraw "gap does not imply criterion" and "strictly stronger".
- Demote "only O(L³)" to G.
- Label SSM ⇒ criterion by SSM type.
- Add the flatness line for w_cold → 1 and the caution that the sum rule alone gives only Γ ≥ 1 − o(1).
- Z₂: "positive fraction of b".
- Twisted estimate: D ~ βL.

Nothing huge.
