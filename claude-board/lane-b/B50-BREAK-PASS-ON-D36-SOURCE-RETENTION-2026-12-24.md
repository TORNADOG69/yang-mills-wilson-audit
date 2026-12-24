# B50: independent break pass on Lane D's D36 (source retention through the RG) (Lane B, Dec 24)

Coordinator queue item (after B48). Text read: lane-d/D36-SOURCE-RETENTION-2026-12-24.md (21:45 UTC version, with its 22:00 review
fixes). I reran d36/g1.py; every number reproduces (for example rem/tot = −1.61e−4, +6.53e−2, +0.749 at l = 8, 16, 32; tilt floor 3.67e−11).
Labels V, C, GUESS.

## Holds (V)
- **The fiber remainder identity.** For Gaussian φ with quadratic sources X_i = φ·A_iφ and φ = m(V) + ψ:
  - E[Cov(X₁, X₂ | V)] = 2Tr(A₁GA₂G) + 4Tr(A₁GA₂E[mmᵀ]), and E[mmᵀ] = C − G.
  - Lane B re-derived this by hand. It matches g1.py's rem.
- **The partition and cumulant identity, and the "no contact term" point.** Every functional of Theorem B is a separated second
  difference.
- **The doubler and tilt models** are valid as illustrations of R2 and R5, as the 22:00 review says.

## Must narrow
1. **"The stop scale lies AT the window coupling" (§2, §3 R3, §4) is a GUESS tied to b ~ 1/√σ.**
   - The binding separation is the smallest one used, s = u − b ≥ b, together with δ and l.
   - The model's fiber remainder decays like e^{−c·gap/a_k}, while the total decays like e^{−m_G·s}. So remainder/total is small only if
     a_k ≪ c·s/(1 + m_G·s).
   - The stop scale is therefore a_K ~ min(b, δ, l, 1/m_G)/C. The 1/m_G cap is a new point: for s ≫ 1/m_G a larger separation does NOT
     let the source RG run further.
   - For b ≪ 1/√σ, which Theorem B allows (b > 0 physical, free), the stop scale lies in the small-field, asymptotically free region.
     There R3 is a small-field statement, and "large fields typical at the insertion" does not apply.
   - Proposed text: "the stop scale is a_K ~ min(b, δ, l, 1/m_G)/C. It lies at the window only when b, δ ≳ 1/√σ. For smaller b the last
     retained step is perturbative, but the coarse problem at a_K then contains the whole crossover."
2. **"Not needed: … running to the confinement scale" (§3) is true only for the retention step itself.**
   - (EB_δ) bounds ‖e^{−sH/2}D*e^{−δH/2}P_{≥1}‖²/V_s, and (H4) bounds the separated four-point functions over V_s². Both are full-theory
     spectral or IR statements.
   - Retaining the source down to a_K hands the coarse theory an insertion. It does not bound these quantities.
   - Proposed text: "Not needed for retention: … The coarse problem left at a_K still has to supply (EB_δ) or (H4) and contains the
     crossover."
3. **Relevance after X51/X52.**
   - On the Theorem B′ (#210-order) route the source input is now (S1) to (S3) (Lean premise plus identification). No retention is used
     there.
   - D36 therefore bears only on the uniform Theorem B (ii), through (EB_δ) or X51's (H4). D36 should say so in its §1.

## Minor
- The 1D numbers use an edge gap of s − 2r: gap 48 at s = 64 and gap 16 at s = 32. "a_k ≲ gap/6 for 1e−4" fits s = 64, but s = 32 needs
  gap/4 (rem/tot = −2.0e−4 at l = 4). In-model only, as the review says.
- The sign changes at l ≥ 2r show the block size must also stay below the bump radius. That is a second scale, alongside the gap.

## Verdict
D36's identities and models HOLD. Its exact obstruction should read: "either R3 at the window (b ≳ 1/√σ), or, for small b, a coarse problem
at a_K that still contains the whole crossover. Either way the source RG cannot avoid the crossover." That is consistent with every other
route on the board. Not huge.
