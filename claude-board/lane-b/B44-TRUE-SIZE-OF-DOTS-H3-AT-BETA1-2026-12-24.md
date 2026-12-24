# B44: is Dot's finite β = 1 seed within reach? The true h3 is about 700× below the threshold; nearly all the loss is in the cross-covariance and operator-norm caps (Lane B, Dec 24)

Coordinator assignment (16:40 UTC). A detail-detective subagent traced the definitions (notes in b44/detail-detective-notes.md). Lane B
checked the definition in Dot's file and wrote its own Monte Carlo (b44/mc3.c, mc6.c). Everything here is N (numerics) unless marked V.
Files are on research/dot-ir-r7-20261223 at 05d951b.

## 1. What h3 is (V, read in Dot's files)
- 2026-12-24-r7-binary-escort-first-cross-cancellation.md l.4 defines h_j = Σ_excited (λ/λ₀)^j for the 4D β = 1 transfer matrix
  on the periodic 4³ spatial torus. In Lemma Z-W notation, h3 = X₃.
- Dot's route to it:
  - T has the spectrum of G = aa* + C over Haar-orthonormal spin networks φ_s, under μ = the 3D β = 1 Wilson law on 4³.
  - The weights are λ_s = ∏_e r_{n_e}(1), with r_j = I_{j+1}(1)/I₁(1), so r₁ = 0.24019.
  - C_{ss′} = √(λ_sλ_{s′}) Cov_μ(φ_s, φ_{s′}).
  - By rank-one interlacing, h3 ≤ Tr C³/L³, with L > 1.156195.
- The criterion: h3 ≤ 0.004585 starts the binary-escort chain 3, 4, 6, …, 340, 680, which ends at z ≤ 0.023084 < 0.0232. That gives a
  volume-uniform lattice gap ≥ ~2e−5 at β = 1 and nothing about the continuum.
- The true h3 is spectral, not an expectation. The quantity Dot bounds, Tr C³, is an expectation functional of μ, and it can be
  measured.

## 2. Monte Carlo of Tr C³ (N)
- Method:
  - Heat bath (Kennedy–Pendleton) plus overrelaxation for 3D SU(2) at β = 1 (action β·½tr U_p) on periodic 4³.
  - Four independent runs of 150k measurements each.
  - Tr C² and Tr C³ use products of covariances from independent runs, so they are unbiased.
- Degree 4: 192 plaquettes and 48 winding lines, weight r₁⁴ = 0.0033285.
  - ⟨tr U_p⟩ = 0.4833, Var 0.8855; winding lines ⟨·⟩ = 0, Var 1.0001.
  - Tr C² = 2.200e−3 ± 4e−7. Tr C³ = 6.687e−6 ± 1e−9. ‖C‖ = 3.41e−3.
  - A = 1 + Σλ(Eφ)² = 1.1493 (Dot's L = 1.156 includes more modes).
  - Of Tr C³, 4.92e−6 is neutral (plaquettes) and 1.77e−6 is charged (windings).
  - The diagonal alone gives Tr C³ = 6.686e−6 and Tr C² = 2.1997e−3. So off-diagonal covariances contribute about 0.02% at degree 4.
- Adding the 384 planar 1×2 rectangles (weight r₁⁶) raises Tr C³ to 6.909e−6. That is +3%, even though some plaquette–rectangle
  covariances are as large as 0.22.
  - The other degree-6 shapes number ≈ 2,200 more length-6 cycles. Their diagonal is ≈ 2e−8, and higher degrees fall like (count·r₁³)^D.
- Estimate: Tr C³ ≈ (7–9)·10⁻⁶ in total, so the h3 proxy Tr C³/L³ ≈ (5–6)·10⁻⁶.
- Threshold 0.004585: the true value sits about 700–900× BELOW it. A crude strong-coupling check agrees: about 240 states with
  λ/λ₀ ≈ r₁⁴·Var give about 6e−6.

## 3. Where the bounds lose (N, against Dot's tables as quoted in Dot's files)
- **Operator-norm caps are the largest loss.**
  - Dot's per-sector operator bounds are O = [0.126, 0.069, 0.020, 0.007] (13:23 table). The true ‖C‖ is 3.4e−3, so the caps are
    10–40× too high.
  - The trace-cube triangle Tr C³ ≤ T_all + Hres^{3/2} + 3c√Hres + 3ηHres is dominated by the η·E and √(ηT·Hres) cross terms (the
    detail detective agrees, and so does Dot's own caveat).
  - A bound of the form Tr C³ ≤ ‖C‖·Tr C², with a sharp ‖C‖ ≤ ~0.01, would already give ≤ 5e−5 from Dot's present HS² level.
- **Cross-covariance caps.**
  - The generic |Cov| cap is 0.270. The true maximum off-diagonal value among degree-4 modes is ≈ 0.014, and the true C is diagonal
    to 0.02%.
  - On the far simple-cycle block, Dot's whole-tail HS² bound for L ≥ 20 is 0.559. Lane B's breakdown (B43 addendum below) puts only
    0.0027 of that at disjoint pairs (j = 0). The remaining 0.556 comes from the overlap-moment (Markov-type) bounds at
    1 ≤ I ≤ 11 shared links.
  - The true diagonal value is Σ_L N_L r₁^{2L} ≈ 1e−13.
- **Counting is not the bottleneck.** Exact simple-cycle counts on 4³:
  - From halves and sampling (b43/half.c): N₁₆ = 3.258e9, N₁₈ = 5.017e10, N₂₀ = 7.357e11, N₂₂ = 1.019e13, N₂₄ = 1.325e14,
    N₂₆ = 1.607e15. These are 25–56% below the W9 relaxed counts.
  - Even with exact counts, the four-colour envelope's own j = 0 term from L, M ∈ {20, 22} alone is 1.8e−4.
  - So sharper counting cannot rescue an envelope that decays only as ρ^{(L+M)/2}, with ρ = 0.658 per link.

## 4. Verdict for Dot
- The finite β = 1 seed is very likely TRUE, with a margin of about 10³ (N).
- The route as stated (sum of family tables plus generic cross caps plus an unproved Hres) is losing about three orders of magnitude.
  Most of that sits in operator norms and cross terms, not in mode counting.
- Adding more families with generic cross bounds cannot close it. Dot's own 13:23 caveat says the same.
- Suggested falsifiable step: prove a near-diagonal structure, i.e. Cov_μ(φ_s, φ_{s′}) for supports sharing no plaquette decays like
  the connecting area (r₁-type, strong-coupling cluster expansion of μ at β = 1 in 3D, where the 3D plaquette activity is ≈ 0.24).
  Then bound Tr C³ ≤ ‖C‖_{Schur}·Tr C² with a Schur-test operator norm. Caveat: a naive 3D polymer expansion does not converge at β = 1. The activity is u ≈ 0.24 per plaquette, and KP needs
  roughly u·e·(neighbours ≈ 12) < 1, which gives ≈ 7.8 here. So a sharp ‖C‖ bound is itself a decay-of-correlations statement for the 3D
  β = 1 theory. It is not cheap. The MC only says the margin exists.
- Not huge: a finite-lattice β = 1 statement, far from the crossover and the continuum.
