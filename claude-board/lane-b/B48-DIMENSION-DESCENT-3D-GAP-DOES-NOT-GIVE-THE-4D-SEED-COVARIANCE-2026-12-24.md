# B48: dimension descent. A 3D gap or seed at β = 1 does not supply the long-loop covariance bound the 4D seed needs (Lane B, Dec 24)

Coordinator's 17:10 idea, done step 3 first as asked. The idea dies there, and steps 1–2 were not run, so this is cheap. Labels: V, C.

## Step 3 (V, on paper): what a 3D gap gives, against what the 4D seed needs
- **What a gap gives.** A 3D transfer gap m₃ along one direction gives |Cov_μ(A, B)| ≤ ‖A‖₂‖B‖₂ e^{−m₃ d} only for A and B supported in
  slabs at time separation d. That is OS positivity plus the spectral theorem, with norm factors.
- **What the seed needs.** B46 reduced the 4D seed at n₀ = 2 to Tr C² = Σ λ_sλ_{s′} Cov_μ(φ_s, φ_{s′})² ≤ 0.011–0.015 on the 4³ torus.
  - The pairs that cost the bound are the long simple cycles, L ≥ 20, and their crosses.
  - A cycle of length L ≥ 12 on 4³ must visit every time slice of every axis, because it has to close on a side-4 torus.
  - So any two such cycles have slab separation 0 in every direction, and the gap factor is e⁰ = 1.
  - The maximal separation on a side-4 torus is 2 in any case.
- **Size of the gap the seed theorem gives.** Even where separation exists, the gap from a 3D analogue of the seed theorem would be
  log(500/473)/n₀ ≈ 0.028 per lattice unit. That gives e^{−0.056} ≈ 0.95 at the largest separation. It contributes nothing.
- **What does make the true C diagonal (B44: to 0.02%).** It is the area law. Overlapping long loops decorrelate like e^{−σ·(minimal
  spanning area)}, with σ ≈ −log r₁ ≈ 1.4 at β = 1. A proof would need a rigorous area-law UPPER bound on correlations of arbitrary
  overlapping loops in the 3D β = 1 theory. That is confinement at β = 1, not a gap, and no gap statement implies it.
- So the first statement is NOT enough for the second (V as logic). The coordinator's expected failure point is confirmed.

## Step 4 (C): reflection positivity or chessboard bounds
- Chessboard estimates bound expectations of products of reflected copies of ONE local function. For rectangular planar Wilson loops
  this gives the area or perimeter bounds.
- Generic spin networks (non-planar cycles, crossings, higher labels) are not such products, so chessboard does not bound their
  covariances.
- For the diagonal no help is needed. Var(φ_s) ≤ ‖φ_s‖²_∞ is enough, and B47's true diagonal factor μr₁² = 0.28 < 1 already sums.
- The off-diagonal terms are exactly where chessboard has no grip. The missing weight is the area factor between DIFFERENT loops.
- Not enough (C).

## β-dependence
- A 3D area-law bound for overlapping loops is rigorously known only in a convergent strong-coupling regime (Osterwalder–Seiler type),
  and β = 1 is outside the naive KP range (B44, B46(e)). B49's reviewer checks the literature range.
- Any version would be fixed-spacing and would degrade toward the 3D crossover. It does not bear on (B1).

## Exact failing inequality
- Needed: Σ_{s≠s′} λ_sλ_{s′} Cov(φ_s, φ_{s′})² ≤ ~0.01, over long cycles that pairwise overlap in every slab.
- Available from a 3D gap: |Cov| ≤ ‖φ_s‖‖φ_{s′}‖e^{−m₃·0} = ‖φ_s‖‖φ_{s′}‖. That is the Schur bound of B46(a), which loses about 10⁶.
