# B61: largest β* for a complete strong-coupling gap proof by the seed method (Lane B, 22:55 UTC Dec 24)

Assignment (coordinator 22:30): fixed-lattice-spacing theorem, 4D SU(2) Wilson, gap at every β ∈ (0, β*]. Separate from
Dot's β = 1 seed. Stop after step 2 if β* is not clearly beyond published ranges. **Verdict: STOP after step 2.** The
best bound I can make rigorous reaches β* ≈ 0.10, about 1.2× the published 0.083, and it still rests on one
unproved counting lemma. Not huge. Normalization: plaquette weight exp((β/2) Re Tr U_p), r₁(1) = 0.2402.

## Step 1: published and repo ranges (literature scout + my checks)
| source | statement | range in our β |
|---|---|---|
| Shen–Zhu–Zhu (Bakry–Émery / log-Sobolev) | mass gap, 4D SU(N), infinite volume | β < 1/12 ≈ 0.083 (their β′ range ×4 for N = 2) |
| Cao–Nissim–Sheffield arXiv 2509.04688 | area law only (no gap) | β < 1/6 ≈ 0.167 |
| CNS arXiv 2505.16585, Shen arXiv 2611.39042 | tiny ranges (U(N); ~1e−11) | below the above |
| Osterwalder–Seiler 1978, Seiler LNP 159 | gap at strong coupling, no explicit number | small β |
| Mihajlovic arXiv 2611.11534 (unverified, source not found) | mentions "β_W < 1/3 perfect-forest framework" | unverified |
| repo | #23 (β < 3e−4, different criterion), D19 seed frontier β ≤ 1.21 at n₀ = 2 (not rigorous) | none relevant |

## Step 2: feasibility of the best full bound (HS route, n₀ = 2, 4³ fibre)
Chain used: z(2) ≤ 2X₂, X₂ ≤ TrC²/g₀² ≤ (TrC)² with g₀ ≥ 1 (rigorous, B46), seed needs X₂ ≤ 0.011.
TrC = Σ_s λ_s Var_μ φ_s over ALL spin networks s on the 4³ torus (all loop lengths, all labels, all supports).
- (V) r_n ≤ r₁ⁿ: Bessel ratios I_{k+1}/I_k decrease in k, so λ_s ≤ r₁^{|n|}, |n| = Σ_e n_e.
- (C, not proved in general) Counting lemma: Σ_{s with label vector n} 1 ≤ 2^{|n|} × #(non-backtracking strand routings),
  so Σ_s r₁^{|n|} ≤ ζ_Ihara(2r₁) − 1, with ζ evaluated exactly by Ihara–Bass on the 4³ torus
  (b61/ihara.py checks Tr B⁴ = 1920 = 8 × 240 plaquettes). Checked by hand only at degree ≤ 4; the general intertwiner
  dimension bound at 6-valent vertices is the missing lemma.
- (V) Haar → μ: φ_s depends only on the links of its support S; the marginal density of the 3D β Wilson law on S w.r.t.
  Haar is ≤ e^{2β·#plaquettes touching S} ≤ e^{8β|S|} (each 3D link lies in 4 plaquettes, plaquette action oscillates by 2β),
  so Var_μ φ_s ≤ E_μ|φ_s|² ≤ e^{8β|n|}. Effective activity x = 2 r₁ e^{8β}.

| β | Haar-reference bound on X₂ (not rigorous: drops the μ factor) | margin | rigorous-modulo-(C) bound on X₂ | margin |
|---|---|---|---|---|
| 0.083 | 2.1e−6 | 5200× | 4.9e−4 | 22× |
| 0.10 | 9.5e−6 | 1160× | 8.1e−3 | 1.36× |
| 0.15 | 2.6e−4 | 42× | diverges | — |
| 0.20 | 3.1e−3 | 3.6× | diverges | — |
| 0.30 | 0.165 | 0.07× (fails) | diverges | — |
| 0.5, 0.7, 0.9 | ζ series diverges (2r₁ past Ihara radius 1/5) | fails | diverges | fails |
β* (Haar reference) = 0.2305; β* (rigorous modulo (C)) = 0.1019. Code: b61/ihara.py, b61/ihara2.py.

## Why it stops
- The only rigorous Haar → μ comparison I have (marginal-density oscillation) costs e^{8β} per link and cuts β* from 0.23 to 0.10.
  Anything better needs uniform second moments of every spin network under the 3D β law, i.e. a 3D polymer (KP) expansion for
  plaquette surfaces; its convergence radius is r₁·(surface growth)·e < 1, of the same order as the rigorous 3D ranges
  (SZZ 3D 0.125, CNS area law 0.25; B49). So even a full polymer treatment cannot reach β ≈ 0.3, and β ≥ 0.5 fails already in
  the Haar reference (Ihara radius).
- 0.10 vs 0.083 is not "clearly beyond", and it still needs (C) plus the passage to infinite volume. Per the assignment, no
  full proof, no checker, no reviewers.

## Exact obstruction
Uniform control of E_μ|φ_s|² over all spin networks under the 3D β Wilson law, beyond the marginal-density bound. The Ihara
radius also caps this walk-count bound (not the HS route itself) at 2r₁ < 1/5, i.e. β < 0.40, whatever the μ control.

## Next falsifiable assignment (only if someone wants it)
Prove (C) at 6-valent vertices and redo the μ step with a KP bound for 3D plaquette polymers. Prediction to falsify: β* stays
below 0.15. Not recommended: it is a strong-coupling constant, which the Dec 21 refocus says to drop.
