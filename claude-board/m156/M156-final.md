# M156: Dot's antipodal likelihood criterion and fixed-reading K_spec reduction checked; both routes leave the same target, which Astra's restates exactly (main, Dec 27). Not huge. Labels V / C.
Review: REVIEW-M156.md (fresh adversarial reviewer, HOLD WITH FIXES, all applied below; the earlier 'one shared missing input' claim was overstated and is restated in §2).
Sources read (claims): Dot 74a8e0d bundle 2026-12-27-r7-1203 (r7-astra-opposite-arm-thermal-curvature/PROOF.md and its independent AUDIT.md);
Astra 9149217 (STATUS-ASTRA.md, TwoGrids, SlabInnovation, OppositeArm). Checker m156/check_criterion.py (600 random finite checks, 0 violations).

## 1. Audit of Dot's criterion (V)
(a) Cut step: with L = dρ_C/dμ₊ and χ²(ρ_C‖μ₊) = C₋ = Z_{P+2d}Z_{P−2d}/Z_P² − 1, D_C/D₊ − 1 = Cov_{μ₊}(L, |H₊|²)/D₊, so
    |D_C/D₊ − 1| ≤ √(C₋·K_cut), K_cut = E|H₊|⁴/D₊² − 1. Correct (Cauchy–Schwarz).
(b) Spectral step: r = D₊/D_B = E_{ν_B}λ^{2d}/E_{μ_P}λ^{2d}; Cauchy–Schwarz on the centred likelihood gives |r − 1| ≤ √(K_spec·C₊),
    C₊ = Z_{P+4d}Z_P/Z_{P+2d}² − 1 (exactly the relative variance of λ^{2d} under μ_P). Correct; replayed numerically.
(c) Product: D_C/D_B ≥ (1 − ε_spec)(1 − ε_cut) when both ε < 1, and D_B/D_A ≤ q_left/[(1−ε_spec)(1−ε_cut)]. Correct as algebra.
(d) Fixed-reading reduction: ν_B(k) = λ_k^{2j}A_kk/(Z_P D_B), A = D*T^{2i}D, so K_spec + 1 = Σ_k λ_k^{4j−P}A_kk²/(Z_P D_B²)
    ≤ Tr(T^{4j−P}A²)/(Z_P D_B²) (A_kk² ≤ (A²)_kk). The inequality holds for either sign of 4j − P; 4j − P ≥ 0 (automatic at late P) is
    needed only so the trace is a same-period four-mark test with no inverse transfer. V. "Bounded at each fixed reading" is C: it needs
    accepted arity-four convergence, D_B anchored at a positive ordered limit (#210 positivity), and the AUDIT's padding and alignment.
(e) Thermal curvature: the convexity argument gives log(1 + C±) ≤ 8dG(P/2)/P (not C± ≤ 8dG/P; a two-level example shows the difference,
    harmless when the bound is small), G = log Tr(T/λ₀)^{P/2a}. C± → 0 needs only G = o(P), which holds for a massless field on
    isotropic boxes once zero modes are compact or removed (noncompact Maxwell on a torus has G = ∞). That this input is not
    gap-strength is Dot's own point (PROOF §3).

## 2. What each reduction leaves (C, restated per review)
- Both routes leave the same target: a uniform strict ratio q < 1 for the registered reading.
- Astra's route restates it exactly. TwoGrids gives the complementary channel ratio ≤ e^{−bc} at fixed physical c; its own low band has
  energy infimum m*, and LB (a strict fixed-step contraction of the low-momentum channel) is equivalent to m* > 0. So on Astra's side
  LB is the target restated, not a reduction of it.
- Dot's route reduces the target to q_left (a nested near-cut loss D_C/D_A ≤ q_left; implied by the target since D_C ≤ D_B, and implying it
  only if ε_spec, ε_cut → 0) plus inputs that are not gap-strength: C± → 0, K_spec at fixed readings (arity-four acceptance plus the D_B
  anchor) and a one-sided cut-likelihood bound (K_cut·C₋ → 0, or §5's bounded proxies, or the AUDIT's KL criterion; K_cut bounded is not
  required). Dot's route does not use Astra's high-channel bound.
## 3. Attack, and why it is gap-strength (V for the falsifier, C for the reading)
- A massless comparator (compact or Villain U(1) in its Coulomb phase, or a photon with zero modes removed; compactness and finite Z are
  needed for Dot's identities) passes the pieces reviewed here (TwoGrids' complementary contraction, Dot's (a)–(e)) and fails the target:
  the low ball holds two-photon states with energies down to 0. Astra's SU(2)-specific pieces (CutDensity, ScoreSeparation, the erase and
  score files) are not claimed to carry over. In a Gaussian theory with a quadratic source hypercontractivity gives K_cut ≤ 80, so
  ε_cut → 0 too and q_left alone carries the gap on Dot's side (C): K_cut is a non-Gaussian obstruction, not a gap-strength one.
- LB cannot come from symmetry alone: the registered shear is odd under coordinate-one reflection and even under time reflection
  (#64 line 57), and both the photon and the expected massive glueball channels contain states with those quantum numbers.
- LB is implied by the finite-volume seed route if (B1) holds (Theorem B), so the two programmes meet at the same crossover question.
## 4. Status and next
Dot's criterion (a)–(d) is correct, with (e) corrected. Both routes leave the same target (a uniform q < 1); Astra's states it exactly as LB
(m* > 0 on the low band); Dot's reduces it to q_left plus inputs that are not gap-strength. Free to take: an SU(2)-specific mechanism that
distinguishes Wilson from massless comparators on the low band (see M157's filter).
