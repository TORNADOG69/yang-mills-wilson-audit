# X63: the abelian V_p = −1 sheet is easy-axis with a field: a gapped sector, no extra R3 failure (Lane C, 25 Dec 2026)
Open check from X62's review. Labels V / C / N / GUESS. Same setting and kernel as X62. REWRITTEN after the adversarial review
(REVIEW.md: REJECT of the first draft's conclusions, which claimed an ordered Ising sector and a U(1) failure; both were wrong).

## Result
- (C, effective model; V for its algebra) For V abelian along σ₃ with a V_p = −1 sheet, the inter-slice bond is J[1 − n·Ad(V)n′], an O(3)
  model coupled to an SO(2) background whose holonomy is a rotation by 2Θ₃₄ about e₃. If the background is curved, R fixes only ±e₃ and
  n ⊥ e₃ is frustrated: EASY-AXIS, strength ~J·curv² (C).
- (C) Curvature also makes the in-slice energy axis-dependent: writing staple holonomies as unit quaternions q_k, Re tr(V†A) is axis-blind
  but |A|² = Σ q_k·q_l is not; a core staple q_c = (0, n) on the same coarse link as a curved plaquette q_b = (cos α, sin α e₃) gives
  q_c·q_b = sin α·n₃, a term LINEAR in n₃ through N(κ|A|). So the sector is easy-axis plus a field: a unique minimum, gapped. No easy-plane
  XY sector arises by this mechanism.
- (V) The Z₂ n ↦ −n (conjugation by iσ₁) maps V to V⁻¹, so it is a fiber symmetry only when every V_ℓ = ±1, i.e. center V, where Ad V = 1,
  the background is flat, the stabilizer is all of SU(2), and the sector is X62's O(3), not Ising. "Curved" and "Z₂-symmetric" exclude
  each other (up to special reflection-combined symmetries, C).
- U(1) (X62's control stands, with one addition): holonomy −1 has two degenerate spread minima ±π (V), with a domain-wall cost ∝ β
  between slices (C); charge conjugation is a fiber symmetry only for real (center) V. A 2D Ising model at large coupling is in its GAPPED
  low-temperature phase: in each pure phase, and for sign-even observables (plaquettes, T₁₂-type insertions) in any state, connected
  correlations decay at a rate ∝ β. Only sign-odd observables in the symmetric finite-volume state show a plateau (two coexisting
  phases, not slow decay). So U(1) gives no slow mode for the insertions R3 is about.
- Conclusion (C): the slow fiber mode of X62 needs the CONTINUOUS stabilizer of center V (nonabelian). Abelian curved V and U(1) give
  fast clustering. X62's nonabelian attribution stands; the first draft's "worse failure" and "R3 fails for U(1)" were wrong (withdrawn).
- Useful corollary (C): near-center abelian V carries anisotropy ~J·curv², so ξ_eff ~ min(ξ_O(3), 1/curv), matching X62's B_j
  neighbourhood.
- R3's reading: it concerns fiber cumulants of sign-even gauge-invariant insertions (P_q), so the U(1)/real-V coexistence plateau is not a
  failure of it.

## Falsifiable contrast for Lane D's planted test
(i) center SU(2) sheet pair: slow decay of plaquette / T₁₂-type fiber covariance ALONG the sheet; (ii) curved abelian SU(2) sheet, and U(1):
short-ranged, shrinking as β grows; odd observables plateau only with real V and symmetric b.c.
