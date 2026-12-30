# X92: theory of the worst-case boundary influence D(L) in X91/F15's criterion (Lane C, Dec 30)

Labels: V verified/proved here, C conditional or standard-but-not-rechecked, N numerical, G guess. Scripts (python3 -I): gauss_u1.py (free-field D_G(L), exact LP), profile.py; outputs g1-g10.out, prof8.out.

## Summary

- **Logical position (V/C).** The criterion is not the gap in disguise. It is a boundary-uniform, finite-volume condition: the Dobrushin–Shlosman constructive criterion modulo gauge. SSM implies it at large L; it implies uniform weak mixing, hence the gap (X91/F15). It is strictly stronger than a vacuum gap. It is not known to be equivalent to SSM.
- **A priori bound (V).** D_V(b) ≤ (β/2)·diam ≤ (πβ/2)·L³(3L+4) for every compact group and every β. No bound C(β)·L can hold for all compact groups: 4D Z₂ at its first-order point has D(L) ≥ c·L⁴ (C).
- **New sum rule (V).** For any boundary τ valued in a U(1) subgroup, Γ(L) := Σ_b D_V(b)/|V| ≥ w_τ(L). Here w_τ(L) is the mean of |⟨½tr W⟩_τ| over the 4L³ straight Wilson lines crossing the block. So Γ ≥ 1 − o(1) as β → ∞ at fixed L.
- **Free field (V numerics, exact LP).** Γ_G = 2.00, 2.07, 2.07, 2.06, 2.04, 2.03, 2.00, 1.98 at L = 1, 2, 3, 4, 5, 6, 8, 10. Equivalently D_G(L) ≈ 0.33·L, twice the threshold L/6. This is the β → ∞ limit of compact U(1) and of SU(2) with a cold boundary (C). So at every fixed L the criterion fails for large β, and L*(β) → ∞.
- **Separating input.** The UV cannot supply it, since asymptotic freedom makes SU(2) look like this free field at L ≪ ξ(β). What is needed is IR screening at scale L* ≳ ξ, uniformly over boundaries. No proof strategy at β ≥ 1.2 is in hand. Explicit worst-boundary candidates and cheap necessary tests are given in §3.
- **Nothing huge.**

## 1. A priori bounds and the logical position

**Bound (V).** b enters exactly one plaquette p_b touching V (checked in gauss_u1.py for L ≤ 10). So ∂_θ μ_τ(F) = β·Cov_τ(F, g), where g = ½tr(Xτ_bW_b) and |g| ≤ 1.

For F 1-Lipschitz in the quotient cost, put c = midpoint of F. Then |Cov| ≤ (diam/2)·E|g − Eg| ≤ diam/2.

Gauge-fixing a spanning forest of L⁴ V-links, rooted at outside vertices, gives diam ≤ π(|V| − L⁴) = πL³(3L+4). Hence D ≤ (πβ/2)L³(3L+4). Against L/6 this certifies only β < 1/(21π) at L = 1. It is useless, but sharp in order:

**Z₂ at β_t = ½ln(1+√2) (C: needs finite-volume bimodality, i.e. the first-order transition; N in the literature).**

- Flip boundary links one at a time, from all +1 (interior ordered, p ≈ 1) to i.i.d. ±1 (p ≈ 0).
- Each flip moves the log-odds by at most 4β. So some τ on the path has |log-odds| ≤ 2β, i.e. p(1−p) ≥ 0.2.
- At that τ, flipping any b moves p by about p(1−p)·Δ_b. Here Δ_b ≈ 2β(⟨σ_{p_b}⟩_A − ⟨σ_{p_b}⟩_B) = O(1).
- The test function F = (1/6)Σ_p σ_p is 1-Lipschitz and separates the phases by L⁴Δe.
- So D(b) ≥ (0.2/π)|Δ_b|·Δe·L⁴ − O(1) for every b, and Γ ~ L³.
- Off β_t: D ~ L⁴ for L ≲ L_× ~ 1/|f_A − f_B|; the criterion can hold only at L* ≫ L_×.

**Logical position.**

- (V) The criterion at one L* implies uniqueness, exponential decay and the gap (X91 Thm 1 / F15).
- (V) SSM implies the criterion, where SSM means single-link influence k(z,b) ≤ Ce^{−m|z−b|}, uniform over boundaries and volumes, in W1 modulo gauge. Then D ≤ C·Σ_z e^{−m|z−b|} = O(1), so L* > 6·O(1) works.
  - Summable decay (faster than r^{−4} in d = 4) gives D bounded. Decay r^{−3} gives D ~ L, which is the U(1) case below.
- (V) The criterion's own conclusion (uniform weak mixing) gives only D(L) = O(L³) at larger L. Influence of b can run along the uncontrolled face layer. So the criterion at L* does not imply D(L)/L → 0, and is not known to be monotone in L.
- (C) The gap does not imply the criterion:
  - The low-T 2D Ising model in a small field h has a unique gapped phase but D(L) ~ L² for L ≲ σ/h.
  - The relevant scale is set by boundary tipping, not by the correlation length.
- **Is it equivalent to SSM at scale L? No (C).**
  - It averages over b, sums the whole response, and uses full cubes only.
  - SSM needs the same bound for truncated blocks B∩Λ near ∂Λ (X91's open LP; Weitz-type covering families, FROM MEMORY).
  - So: vacuum gap ⇐ uniform WSM ⇐ criterion(L*) ⇐ SSM. No converse is known in d = 4.

## 2. Comparators

**(a) 4D U(1), Coulomb phase.** At weak coupling the boundary change at b only shifts the Gaussian mean m, with the covariance fixed.

- W1 modulo gauge = min_λ‖m + dλ‖₁. This is exact by LP duality with divergence-free test currents |c_l| ≤ 1. It is independent of β. The Lorenz-gauge ‖m‖₁ is optimal to within 5e−4.
- gauss_u1.py solves the Dirichlet Maxwell problem on the true block and averages over all b (by symmetry classes):

| L | 1 | 2 | 3 | 4 | 5 | 6 | 8 | 10 |
|---|---|---|---|---|---|---|---|---|
| mean D_G | .333 | .689 | 1.035 | 1.371 | 1.700 | 2.025 | 2.666 | 3.300 |
| Γ_G = 6D/L | 2.00 | 2.07 | 2.07 | 2.06 | 2.04 | 2.03 | 2.00 | 1.98 |

- **Mechanism (N, prof8.out).** The response is a current element against a Dirichlet wall, so the potential falls like r^{−3}.
  - The depth-0 layer grows like log L (1.83 at L = 8, central b). Every depth layer saturates only when the side walls intervene.
  - So D = Σ_z r^{−3} over a half-ball of radius L grows like L, with D/L ≈ 1/3.
- **Can the criterion hold here?** No, at any L.
  - Non-compact Gaussian: Γ_G ≥ 1 rigorously (sum rule below with w ≡ 1).
  - Compact U(1) at large β: the theorem plus the massless photon (Guth; Fröhlich–Spencer, FROM MEMORY) forces sup_τ Γ ≥ 1 for every L. The sup can also use holonomy-π boundaries (±π flux degeneracy), which are worse.
- **SU(2) at β → ∞ (C).** With a cold boundary the block law concentrates on pure gauge, and the response tends to three copies of the same free field (dist = geodesic angle). So lim inf_β Γ_SU(2)(L, β) ≥ 2.0 at L ≤ 10.
  - **Side remark (C).** The near-field floor I₂/I₁ → 1 (X91 REVIEW) holds only in a Haar environment. For cold boundaries, D_G(1) = 1/3.

**(b) Z₂ at β_t: D(L) ≥ cL⁴**, for every boundary link, at one tipping boundary (§1).

**Sum rule (V; proof).**

- Take τ in the subgroup {e^{tX}} and the outside gauge transformation g_x = e^{s·x_μ X}.
- Then τ^g moves only the μ-directed boundary links, each at unit speed; the others commute.
- Covariance gives μ_{τ^g} = g̃_*μ_τ. So each straight μ-line (L+1 links, from μ-coordinate −1 to L) has W ↦ e^{−sX} W e^{−sLX}.
- **Upper side.** Path coupling, one link at a time, with the sup in D: W1 ≤ s·Σ_{b∥μ} D(b).
- **Lower side.** The lines are disjoint, so W1 ≥ Σ_lines |∂_s E⟨W, X⟩| = s(L+1)Σ_lines |⟨½tr W⟩_τ|. Here ⟨W, X⟩ is the R⁴ inner product, 1-Lipschitz on S³.
- Sum over μ and divide by |V| = 4L³(L+1). ∎

## 3. Separating input, worst boundaries, strategy

**What separates SU(2) from U(1).**

- It is not short-distance structure. For L ≪ ξ(β) ~ e^{(3π²/11)β}, SU(2) is the §2 free field: Γ ≈ 2 (C), and the sum rule gives Γ ≥ w_cold → 1 (V).
- What must hold at L* is boundary-uniform IR screening, in two parts:
  - (i) **Frame forgetting.** w_τ(L*) small for every abelian τ: lines across the block disordered. Centre disorder and holonomy averaging are the candidate mechanisms.
  - (ii) **No long-range response.** No boundary may induce a massless or soft mode inside. U(1) fails (ii) in bulk. SU(2) has no emergent U(1), and Elitzur means no boundary Higgses the interior, but a boundary can create soft collective modes.
- So the criterion is SSM-type confinement at scale ≳ ξ in disguise. That is stronger than the gap.

**Worst boundaries (explicit).**

1. **Cold / abelian τ.** It maximises line memory (sum rule) and the perturbative response. It is the smallest at β ≤ 2, side ≤ 3 (F15: .38–.47), but it must take over at large β or large L. The benchmark is D_G = .33L.
2. **Frustrated near field** (F15's two-cluster star). This dominates at sides 1–2.
3. **Centre-twisted cold boundary** (one stack of boundary links set to −1; G, the main candidate obstruction).
   - It is invariant under global conjugation.
   - At large β the interior minimiser is a thick abelian vortex with direction n ∈ S², so there is an S² of degenerate minima: an exact soft mode.
   - One boundary rotation tilts n. The rough estimate is D ~ β·L²: a unit tilt of n moves ~L⁴ links by ~π/L each, so it costs ~L³, and one boundary rotation tilts n by ~β·π/L. That would give Γ ~ βL.
   - Vortex condensation must kill this at L ≫ ξ. B86–B88's slow vortex memory (.002–.008, rate ≲ .5√σ) is the same channel seen in expectations.

**Strategy / obstruction.**

- A certificate must bound one boundary-uniform quantity at L* ≈ 5 (β = 1.2). It must beat:
  - the frame sum rule (w_τ(5) for all abelian τ);
  - the free-field factor 2;
  - the twisted-boundary soft mode.
- The near field (z ∈ p_b, sup over the environment) is a finite interval computation.
- The far field needs a contraction of influence through the block's interior at β ≥ 1.2. That is the β ~ 1 wall: single-site Dobrushin stops at .13, and recursive D_L ≤ a + K·D_{L−2} needs K < 1, which is the criterion itself.
- So I see no route; what is left is a set of necessary tests.

## For Lane F (F16) / Lane D (D48)

- **(N, cheap; any outcome is informative).** Measure w_cold(L) and w for the centre-twisted cold boundary at L = 3–8, β = 1.2, 1.5, 2, 2.4. These are rigorous lower bounds on Γ.
- **(N).** Measure D at cold, Haar and twisted-cold boundaries at sides 3–6, β = 2.4, against the 0.33L free-field benchmark. Linear growth, or twisted-cold above Haar, would locate the obstruction.
  - Already visible: at side 3 and β = 2.4, Haar Γ = 1.84 (F15) is close to the free-field value 2.07.
