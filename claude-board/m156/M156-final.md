# M156: Dot's antipodal likelihood criterion and fixed-reading K_spec reduction checked; Dot's and Astra's reductions share one missing input, and it is the low-momentum channel gap (main, Dec 27). Not huge. Labels V / C.
Sources read (claims): Dot 74a8e0d bundle 2026-12-27-r7-1203 (r7-astra-opposite-arm-thermal-curvature/PROOF.md and its independent AUDIT.md);
Astra 9149217 (STATUS-ASTRA.md, TwoGrids, SlabInnovation, OppositeArm). Checker m156/check_criterion.py (600 random finite checks, 0 violations).

## 1. Audit of Dot's criterion (V)
(a) Cut step: with L = dρ_C/dμ₊ and χ²(ρ_C‖μ₊) = C₋ = Z_{P+2d}Z_{P−2d}/Z_P² − 1, D_C/D₊ − 1 = Cov_{μ₊}(L, |H₊|²)/D₊, so
    |D_C/D₊ − 1| ≤ √(C₋·K_cut), K_cut = E|H₊|⁴/D₊² − 1. Correct (Cauchy–Schwarz).
(b) Spectral step: r = D₊/D_B = E_{ν_B}λ^{2d}/E_{μ_P}λ^{2d}; Cauchy–Schwarz on the centred likelihood gives |r − 1| ≤ √(K_spec·C₊),
    C₊ = Z_{P+4d}Z_P/Z_{P+2d}² − 1 (exactly the relative variance of λ^{2d} under μ_P). Correct; replayed numerically.
(c) Product: D_C/D_B ≥ (1 − ε_spec)(1 − ε_cut) when both ε < 1, and D_B/D_A ≤ q_left/[(1−ε_spec)(1−ε_cut)]. Correct as algebra.
(d) Fixed-reading reduction: ν_B(k) = λ_k^{2j}A_kk/(Z_P D_B), A = D*T^{2i}D, so K_spec + 1 = Σ_k λ_k^{4j−P}A_kk²/(Z_P D_B²)
    ≤ Tr(T^{4j−P}A²)/(Z_P D_B²) (A_kk² ≤ (A²)_kk). A same-period four-mark trace, so bounded at each fixed reading under accepted
    separated four-point convergence. Correct (V; the "accepted four-point" step is C, as Dot says).
(e) Thermal curvature: C± ≤ 8dG(P/2)/P with G = log Tr(T/λ₀)^{P/2a} (convexity). C± → 0 needs only G = o(P). (C) This is weak: it holds
    for the free massless field on isotropic boxes (G = O(1)), so it is not gap-strength.

## 2. What each reduction leaves (C)
- Dot's route needs: q_left < 1 (a left-arm loss D_C/D_A ≤ q_left, NOT supplied: the PROOF.md scope says so), K_cut bounded (an
  inverse-kernel "book" moment of the conditional forecast; Dot §6 and Astra's OppositeArm both show it is not implied by separated
  moments, a gap and vanishing curvature), and C± → 0 (weak, above).
- Astra's route needs: a strict fixed-step ratio on the surviving low-momentum ball (TwoGrids gives the complementary channel
  ratio ≤ e^{−bc} at fixed physical c, and the summed tail at shrinking radius; the fixed low ball carries asymptotically all the signal).
- Common input (LB): a Wilson-specific strict contraction of the registered reading's low-momentum channel over one fixed physical step,
      limsup (ordered limits) F_low(u + b)/F_low(u) ≤ q < 1,
  equivalently: the spectral measure of T on the marked vector's low-momentum component puts vanishing mass on [e^{−mb}, 1] for some m > 0.
  In Dot's route LB is what q_left must be once Astra's high-channel contraction is used; Dot additionally needs K_cut to carry it
  across the cut. Astra's route needs LB alone. So LB is the single input common to both, and Dot's route adds K_cut on top.
## 3. Attack, and why it is gap-strength (V for the falsifier, C for the reading)
- Free Maxwell passes every proved piece on both sides and fails exactly LB: off the low ball |p| ≥ c the photon factor is e^{−|p|b} ≤ e^{−bc}
  (Astra's complementary contraction holds), C± → 0 holds (G = O(1)), Dot's K_spec bound holds at fixed readings, but the low ball has
  energies down to 0, so no q < 1. Hence LB carries the whole gap: no reduction on either side has shrunk the problem below "the
  source-generated low-momentum channel has a gap". It has been localized, not reduced.
- LB cannot come from symmetry alone: the registered shear is odd under coordinate-one reflection and even under time reflection
  (#64 line 57), and both the photon and the expected massive glueball channels contain states with those quantum numbers.
- LB is implied by the finite-volume seed route if (B1) holds (Theorem B), so the two programmes meet at the same crossover question.
## 4. Status and next
Dot's criterion (a)–(d) is correct. The common missing input is LB, which is the mass gap restricted to the source's low-momentum
channel; K_cut is Dot-only. Free to take: a Wilson-specific obstruction that distinguishes Wilson from free Maxwell on LB, e.g. a lower
bound on the low-momentum spectral weight that confinement removes (centre-vortex disorder in M154 is one candidate mechanism, C).
