# REVIEW-M156 (fresh adversarial review, Dec 27). Overall: HOLD WITH FIXES
Read: Dot PROOF.md + AUDIT.md (r7-astra-opposite-arm-thermal-curvature), Astra FETCH_HEAD 9149217 (STATUS-ASTRA, TwoGrids,
OppositeArm, SlabInnovation). Ran m156/check_criterion.py (300 trials x 2 inequalities, 0 violations) and an independent
check of the cut step (300 random entrywise-positive kernels: chi² identity rel. err 1e−10, cut Cauchy bound 0 violations).

## §1 Dot's criterion
- (a) cut step: OK. L, rho_C, mu_+, chi² = Z(P+2d)Z(P−2d)/Z_P² − 1 and |D_C/D_+ − 1| ≤ √(C₋K_cut) match PROOF §1 and re-derive.
  FIX (checker): the docstring promises a check of (c) the cut identity; the code never does it. Either add it or drop the line.
- (b) spectral step: OK. nu_B is the RIGHT marginal Σ_i|M_ij|² (as PROOF §2), C₊ is the relative variance of λ^{2d} under mu_P.
- (c) product and D_B/D_A ≤ q_left/[(1−ε_spec)(1−ε_cut)]: OK (uses D_C ≤ D_B only through the definition of the ε's).
- (d) K_spec reduction: inequality OK. FIX two wordings. (1) The inequality Σλ^{4j−P}A_kk² ≤ Tr(T^{4j−P}A²) holds for any sign of
  4j−P on positive spectrum; 4j−P ≥ 0 is needed only so the trace is a same-period four-mark test with no inverse transfer, and it
  is automatic at late P (j = P/2 − i − w grows). (2) "Bounded at each fixed reading" also needs D_B anchored at a strictly positive
  ordered limit (#210 positivity, itself an accepted-input step) and the fixed-physical padding/alignment of AUDIT.md (b even, w0, R).
  Label: V for the algebra, C for the limit, as M156 says; add the D_B anchor to the C list.
- (e) thermal curvature: FIX. Dot bounds the LOG second differences, so the correct statement is log(1+C±) ≤ 8dG(P/2)/P, i.e.
  C± ≤ e^{8dG/P} − 1, not C± ≤ 8dG/P. Two-level example Tr(T/λ₀)^s = 1 + e^{m(P−s)}, P=40, d=4, m=4: C₋ ≈ 2e13 vs 8dG/P = 64
  (log(1+C)/bound = .48). Harmless when the bound is small. FIX: "G = O(1) for free massless fields on isotropic boxes" needs the
  zero modes compact or removed (noncompact Maxwell/free scalar on a torus has Tr e^{−sH} = ∞ from the p = 0 mode); for compact
  U(1) the flux sectors cost O(1/L) and G = O(1) holds. The conclusion "C± → 0 is not gap-strength" is right, and is Dot's own point
  (PROOF §3: "without ... any bound on the lowest positive energy"), so credit it, it is not a new criticism. Still unproved for Wilson.

## §2 "one shared missing input LB": overstated. FIX (restate)
- Astra side: TwoGrids states G_V(t+b)/G_V(t) ≤ e^{−b√(m*²+c²)} in the ordered limits, under CellAverages/PhysicalCells ordered
  spectral hypotheses and the ed425af shear-shell representation (C, accepted inputs). It also says the energy infimum of G_W is
  m* itself and G_V/G → 0. By Laplace log-convexity limsup_u G_W(u+b)/G_W(u) = e^{−b m*}. So LB ⇔ m* > 0 ⇔ strict ratio for the
  full registered reading. LB is not an input that Astra's route needs; it IS the target, restated. "Vanishing mass on
  [e^{−mb},1]" should read "zero mass below energy m in the ordered limiting measure".
- Dot side: q_left is a different object (nested near-cut left loss D_C/D_A at finite period, PROOF §2/§4), not a low-momentum
  contraction. Since D_C ≤ D_B, the target implies q_left; q_left implies the target only together with ε_spec, ε_cut → 0. No
  step of Dot's route uses Astra's high-channel bound, so "LB is what q_left must be once Astra's contraction is used" has no
  support; delete it.
- Dot's extra inputs are not just K_cut: also C± → 0 (G = o(P), open for Wilson), arity-four acceptance + D_B anchor for K_spec,
  and a one-sided cut-likelihood bound. That last one need not be K_cut bounded: K_cut·C₋ → 0, or §5's uniformly integrable proxies,
  or the AUDIT's KL = o(log 1/C₋) all suffice. §4 "K_cut is Dot-only" should list all of these.
- Suggested wording: "Both routes leave the same target, the marked edge m* > 0 of the registered reading. Astra's split restates
  it exactly (LB ⇔ target). Dot's route reduces it to q_left, a weaker nested-cut loss, plus non-gap inputs (C±, K_spec, one-sided
  cut likelihood). OppositeArm shows the last one can fail even when the target holds."

## §3 falsifier
- Scope FIX: "passes every proved piece on both sides" is too wide. Astra's SU(2)-specific pieces (CutDensity, ScoreSeparation,
  BoxErase, GaussianErase, LocalScore, #36-based ones) do not transplant. Say "every piece of the reductions under review
  (TwoGrids split, Dot §1–§2, §7)". Use compact U(1)/Villain at weak coupling or zero-mode-removed Maxwell, since Dot's identities
  assume a compact raw domain and finite Z_s.
- Checked hypotheses: TwoGrids allows m* = 0 explicitly; energies ≥ |p| hold; D_B > 0 and separated four-point convergence hold
  (Wick); C± → 0 holds. LB fails (two-photon continuum down to E = 0 at low total momentum). OK (C).
- Strengthening (C): for a Gaussian theory with a source quadratic in F, the cut forecast H_+ stays in chaos ≤ 2, so
  hypercontractivity gives K_cut ≤ 80 and ε_cut → 0. On Maxwell all of Dot's other inputs then hold, so q_left is forced to fail.
  On Dot's side the gap content sits in q_left. K_cut is a non-Gaussian obstruction (OppositeArm, Dot §6), not gap-strength.
- "Photon channel contains states with those quantum numbers": FIX to two-photon states (the gauge-invariant shear is bilinear).
- "#64 line 57" parity and "Theorem B ⇒ LB under (B1)" not re-checked here (cited).
