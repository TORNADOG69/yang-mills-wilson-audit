# B51: what B49's one live lead (a gauge-quotient block condition) would have to deliver, and its β ceiling (Lane B, Dec 24)

Self-chosen after the coordinator's queue ran out (β ≈ 1, nonabelian). This is a scoping note: logic plus one counting estimate. No
proof. Labels V, C, N.

## 1. Literature (read: Chatterjee, arXiv 2006.16229, Def. 2.3 and Thm 2.4)
- Chatterjee's "strong decay of correlations" condition holds for all cubes, all boundary conditions and all local functions in [−1, 1]:
  |⟨fg⟩ − ⟨f⟩⟨g⟩| ≤ K₁e^{−K₂ dist}. It implies unbroken centre symmetry and an area law for single RECTANGULAR loop expectations on ℤ^d.
- The paper says this condition is known only at small β, by Dobrushin–Shlosman methods. It says nothing about finite tori or about
  covariances of overlapping loops.
- Dobrushin–Shlosman's constructive criterion is a finite-box condition. In principle it can be checked by computer, and it implies such
  strong mixing. It applies to any compact single-site space with finite-range interactions, so it applies to links in SU(2).
- B49 measured the link-metric version on 2×2×2 blocks at α_B ≳ 1.4, which fails. The gauge-quotient response, ~0.03–0.05, is only a
  heuristic.

## 2. Even strong mixing is not enough by itself (V, as in B48)
- Strong mixing gives decay in DISTANCE. The long cycles on 4³ overlap in every slab (B48), so distance decay alone gives back B46(a).
- What the seed's off-diagonal sum actually needs is decay in the SYMMETRIC DIFFERENCE. Call it hypothesis (SD):
  |Cov_μ(φ_s, φ_{s′})| ≤ C·u^{|s Δ s′|/4} for s ≠ s′, where |s Δ s′| counts links whose labels differ and u ≈ r₁. The 1/4 comes from
  "spanning area ≥ |Δ|/4".
- (SD) is a confinement-type (area-law) statement for pairs of loops. A convergent cluster expansion of the blocked theory would give
  something of this shape (Olivieri–Picco style "strong mixing ⇒ cluster expansion after coarse graining"), with a C that depends on the
  block scale. That step is C, not checked.

## 3. Counting: (SD) would suffice at β = 1, and where it stops (C/N)
- With λ_{s′} ≤ λ_s·r₁^{|Δ|} roughly, and at most μ^{|Δ|} networks s′ at symmetric difference |Δ| from s (μ ≈ 4.684 bulk, ≈ 3.6 on
  4³), the off-diagonal sum is ≤ Σ_s λ_s²·C²·Σ_Δ (μ r₁ √u)^{|Δ|}.
- At β = 1, μr₁√u = μr₁^{3/2} = 0.55 (bulk μ) or 0.42 (4³ μ). So it converges, and the diagonal sum already fits (B47: μr₁² = 0.28). The
  seed would then follow with C² of order a few.
- The ceiling: μr₁(β)^{3/2} reaches 1 at β ≈ 1.57 (bulk μ) or ≈ 1.95 (4³ μ). An IDEAL (SD) area-law bound therefore dies at β ≈ 1.6–2.0,
  below the crossover (2.2–2.5). This tightens B47's in-principle diagonal ceiling (≈ 2.2–2.65).

## 4. Verdict
- The lead is a computer-assisted Dobrushin–Shlosman certification for 3D SU(2) at β = 1 (a sup over continuum boundary conditions on a
  box larger than 2³), PLUS a strong-mixing ⇒ (SD) theorem that has not been written.
- Even then it is a fixed-spacing seed at β ≲ 1.6–2.0. It cannot carry (B1) into the scaling window.
- Lane B does not pursue it further without a go from main or Dot. Not huge.
