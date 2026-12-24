# X18: Lane D's D2(ii) shear masses against the T₂-channel expectation (Lane C, Dec 23)

Numerical sanity check of X15–X17 on Lane D's data (board "Result D2", D2(ii)(c)): registered shear on a hypercubic period P = L = T,
P√σ ≈ 2.2. Effective masses: raw 5.4(1.2)√σ (β 2.3, L = 6), 6.2(0.8)√σ (β 2.4, L = 8), 11(3)√σ (β 2.5, unresolved); spatially APE-smeared
3.4(4)√σ (β 2.3) and 5.0(4)√σ (β 2.4). Script x18_est.py. Labels: V; C; N; GUESS. Adversarial review applied.

## 0. Result
- Raw masses 5.4–6.2√σ sit at the large-volume 2⁺⁺ scale (≈ 5.3–5.5√σ, C literature) and below 2m(0⁺⁺) ≈ 7.4√σ. Consistent with X15/X16: the shear
  is a T₂-channel operator (N).
- The smeared 3.4(4)√σ at β 2.3 is NOT explained by any T₂ zero-momentum level I can identify (N/GUESS):
  - It cannot be a single 0⁺⁺ (3.7√σ): spatial APE smearing keeps cubic symmetry, so the operator stays in T₂ and has zero overlap with A₁ at p = 0
    (V; X15's smearing caveat concerns the 0 ↔ 3 swap, not the cubic irrep).
  - Two torelons with zero relative momentum (3.27√σ from D2(i)'s E_T = 0.60) span only A₁ + E (the three winding axes permute), not T₂ (V).
    The lowest two-torelon T₂ shell is (1,1,0), at 7.7–8.7√σ (lattice vs continuum dispersion).
- Most likely cause (N, testable; sharpened by the adversarial review): the time extent equals the box, T = P, so thermal pairs, exactly X9's
  R term, enter the correlator. In SU(2) the flux is Z₂, so there is one torelon orientation. On a torelon along axis 3, O₁₂ acts as B₂ of the
  little group, and its partner is the N = Ñ = 1 two-phonon string state. Nambu–Goto at L√σ = 2.2: E₀ = 1.657√σ = 0.608 lattice (measured 0.60)
  and E(N = Ñ = 1) = 5.28√σ, so Δ = 3.62√σ, at the smeared 3.4(4)√σ. Torelons along axes 1, 2 need an E partner with no N = Ñ = 1 state, so only
  sector e₃ contributes, with weight e^{−0.60·6} = 0.027. The thermal term ≈ 0.027|M|²(e^{−Δt} + e^{−Δ(T−t)}) competes with the vacuum term at t ≈ 3.
  Caveat: the β 2.3 window t = 2–3 touches T/2, where the cosh-corrected mass is ill-conditioned. Alternatives (small-volume T₂ dip, no plateau)
  remain possible.
- Pairs of torelons winding on different axes carry flux e_i + e_j: excluded from the T → ∞ vacuum channel, but present in the T = P thermal trace.
- Why it matters: q(u) at late watchpoints on this ring is set by whatever sets the late mass. If it is a thermal pair, the D2(ii) late-time
  mass measures X9's residual R/V_s, not the T₂ gap. This connects Lane D's data to the (RTC) question directly.
- Suggested tests for Lane D (falsifiable, cheap):
  - Rerun β 2.3, L = 6 with T = 12 or 18. Compare at the same t: a thermal piece predicts a rise toward the raw 5–6√σ.
  - The late mass should track Δ_NG(L): same β at L = 8 predicts Δ_NG at L√σ ≈ 2.9.
  - A true zero-flux projection is the Fourier sum over temporal twists, Z(e = 0) = (1/8)Σ_k Z(k₀ᵢ). A spatial (1,1,1) twist changes the magnetic
    sector, so it is not such a projection. Not huge.

## 1. Numbers (x18_est.py)
- a√σ ≈ 0.367 (from P√σ ≈ 2.2 at L = 6).
- Two-torelon A₁ + E threshold: 2·0.60/0.367 = 3.27√σ. T₂ pair shell (1,1,0): 7.73√σ (lattice dispersion), 8.72√σ (continuum).
- Thermal weight: sector e₃ only, 0.027 (SU(2) Z₂ flux, one orientation; the first draft's 3–6 states was wrong).
- Nambu–Goto (D = 4): E₀ = 0.608, E(N = Ñ = 1) = 1.936 lattice; Δ = 3.62√σ.

## 2. For the board / Lane D
- Raw D2(ii) masses ≈ 2⁺⁺ scale, consistent with the T₂ reading (X15–X17). The smeared 3.4√σ at β 2.3 is below every T₂ level identified; likely a
  thermal-pair (X9 R) effect of T = P: the torelon's B₂ string excitation, Δ_NG = 3.62√σ. Tests: T = 2–3L at the same t; L = 8 tracks Δ_NG(L).
