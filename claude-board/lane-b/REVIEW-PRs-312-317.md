# Overclaim review: PRs #312-#317 (Lane B reviewer, 21 Dec 2026)

Read only. Sources: PR bodies and files at head refs via gh api. Dependency status checked: #128, #230, #248, #249, #286, #289, #300, #303, #310, #311 are all OPEN and UNMERGED (all drafts except #128).

## #312 Wilson: dimension-free auxiliary near-band cut gradient
Verdict: NO OVERCLAIM (minor label fix suggested)
- Upper-bound-only result, stated as such. Note says it is not a gap of A or of the physical transfer. Section "Physical-scale limitation" admits it gives only C beta sqrt(delta/a) for smooth physical rotations, so not small.
- Re-derived the core chain: D_e P_i f = P_i D_e f + Cov_i(f,S_e); A^j = A_e^j + sum A_e^l C_e A^(j-1-l); sum rho^s (1-delta)^(-1-s) = 1/(p_e-delta); sum l rho^(l-1)(1-delta)^(-1-l) = 1/(p_e-delta)^2. All consistent. Gram-matrix duality for the slice aggregate is fine at fixed mask count.
- "Dimension-free" is honest: constant depends on m and min p_e, not on cut area. Finite-lattice, fixed cutoff.
- Fix: source retention P_C G = h + o(sqrt N) is imported from earlier draft work (unmerged). Label it CONDITIONAL/imported; the gradient bound itself is self-contained. No explicit PROVED/CONDITIONAL/OPEN labels per user spec.
- No checker (pure analysis; none needed).
- Wall/continuum: touches neither in a useful way; it is an auxiliary-operator upper bound that the note itself says fails at physical scale.

## #313 Wilson: actual registered shear second-score response
Verdict: WORDING FIX
- Section 1 identity E[Q_B^2|E] = 2E Tr(BHBH) - E sum B B W_ijkl checked on 1D Gaussian (gives 2 = E(x^2-1)^2). Score bound E Q_ef^2 <= 36 beta^2 consistent with concentration <= 6 beta.
- Title says "actual registered shear second-score response" with no status word. Sections 3-4 are large-beta thermal asymptotics ("at large beta and small a", unquantified c, R = C log beta). Title/body should say "large-beta thermal scale" and "lower bound on projection onto a local detector span", not a response bound at beta ~ 1.
- Built on #248/#249 ("established in #248/#249") and #36 tail; #248/#249 are unmerged drafts. Say "conditional on draft #248/#249".
- Body is otherwise honest: exterior-predictable term and distant response explicitly open; no propagated lower response or gap claimed.
- Wall/continuum: does not touch beta ~ 1 (thermal large-beta only); small-a statement is local, not a continuum limit.

## #314 Wilson: localized near-band cut-gradient obstruction
Verdict: WORDING FIX
- Content is an obstruction (global near-fixed gradient does not control the conditional cut forecast), correctly framed as not a counterexample to the mass gap.
- Conditional on #230 and #310, which the note calls "established"; both are unmerged drafts. Replace "established" with "assumed from draft #230/#310". PR body's "under the established screening and calibration assumptions" same fix.
- Uses #312's inverse-band lemma consistently (lambda0 > rho means 1-lambda0 < min p_e, so the lemma applies); f_mid bound C beta exp(-k delta) with delta = L^2/k is superpoly. Checks out.
- Scope honest: fixed physical extents, beta ~ L = log(1/a), finite-lattice superpoly statements; marginal score covariance left open.
- Wall/continuum: touches the continuum-limit side (a -> 0 at beta ~ log(1/a)), not beta ~ 1, and only as a negative result.

## #315 Wilson: full 2x2 fixed-coupling strip transfer gap
Verdict: WORDING FIX (close to OVERCLAIM on certification)
- Earlier spot check holds (rows sum to 10^6, roots .50058/.09556, pi0 = .8451). New checks all pass: exp(.1261) = 1.13440 < 1.135; exp(.109) = 1.11516 < 1.116; Uwide = .000638 < .00064; Mwide = .012950 < .01297; RHS0 = 1.147978 < 1.15; RHS1 = .558345 < .56; row = .606426; bare = .119671 < .12; total .726097 < .728; ||R|| bound .0059274 < .005928; c = delta/64 = 1.5625e-6; t0 table symmetric.
- Scope honest: fixed beta = 1, fixed 2x2 cross-section, uniform only in longitudinal length N; explicitly no continuum, no transverse growth, no mass-gap claim; cites Shen-Zhu-Zhu strong-coupling literature.
- Problem: stated as a theorem with "certified", "exact rational", "integer arithmetic" claims (64 max-product relaxations, 256 inequalities, n <= 11 shape enumeration, 10^15/10^24 accumulators), but NO checker or data is in the PR. Not reproducible from the PR. Should say "certificate claimed; checker not included".
- Depends on unmerged drafts #300, #303 (reduction, even-spin projection) and #311 (block bounds T, J). Should be labelled CONDITIONAL on those.
- Section 4 (periodic pressure extraction, winding components "charged conservatively", "harmless smaller rate") is a sketch, not a proof at the level of sections 1-3. The note also records a repaired earlier conditioning flaw. Title "transfer gap" should carry "claimed / conditional on #300 #303 #311, checker pending".
- "Nonzero coupling interval above beta = 1 by continuity" is unquantified; fine as stated but should not be repeated as a result.
- Wall: yes, it sits at beta = 1, but on a fixed 2x2 strip (effectively 2D plane longitudinal x time), so it says nothing about 3D volume growth or the 4D wall.

## #316 Wilson: uniform real occupation deletion bounds for the 3x2 strip
Verdict: NO OVERCLAIM
- Scope is unusually clear: real positivity of Xi(D) and deletion-ratio bounds only; explicitly not complex zero-freeness, class contraction, transfer gap or mass gap. Says full spin and head-count data are not in the PR and are needed for external reproduction.
- Checked geometric deletion cost: c0 = .04765, n coefficient .1703, constant .12255, kH .06785, kV .075 all reproduce from A, dH, dV. Effective exponent .1703 + .00035*(4/3) = .170767 < log 1.19 = .173953; K coefficient sign handled correctly (needs the upper bound on K, which is what is used).
- Singleton lower .00259654*(8/9)^(4-|B|) matches 1/1.125 = 8/9.
- "Uniform" in title means uniform over finite domains and class data at fixed beta = 1 and fixed 3x2 cross-section; suggest "domain-uniform" to avoid reading as beta- or width-uniform.
- No checker in PR (acknowledged).
- Wall: at beta = 1 on a fixed 3x2 strip only; an intermediate step, not a gap.

## #317 All-beta mixing target: lossless Fisher x vacuum-Poincare reduction
Verdict: WORDING FIX
- Checker included; ran `python3 -I mix_20261221/check_theorem_r_20261221.py` from a separate directory: ALL PASS (G1 x16, G2 x3, S1-S4 x6), 2.3 s wall time (note says ~20 s).
- Proof chain of Theorem R and the h1 form re-derived; correct. Asymptotic-scaling constant c0 = 3 pi^2/11 (b0 = 11/(24 pi^2), beta = 4/g^2) correct; 6 pi^2/11 = 5.383.
- Overclaim in wording: "lossless" / "turns it into a transfer gap with no loss" is PROVED only for Gaussian (mode-diagonal, identity-kinetic) transfers. In the SU(2) toy the "within 1.06" is measured in 1 - lambda1^2 while lambda1^2 ~ 0.03, so it does not test the small-gap regime. In the gap itself the h1 bound loses: beta = 6 exact a*Delta = 1.83 vs bound 1.25 (factor 1.46); beta = 2.3: 1.65 vs 1.23. The sup form loses more. Title should drop "lossless" or say "lossless for Gaussian transfers".
- The h1 form is a reformulation: kappa1 depends on the unknown h1, so it is not an a priori bound. The note does say "No lower bound at beta ~ 1 is proved"; keep that in the PR body headline too.
- Prop LZ(i) "pi is mu's marginal on one slice" holds only in the T -> infinity limit (finite periodic T has a trace-weighted marginal); add that qualifier. Lemma NL is correct and elementary.
- Wall: yes, directly targets the beta ~ 1 a priori mixing input (#288 open item 1), but only restates it as one inequality; nothing proved at beta >= 1.

## Serious items
- #315: theorem-level claim with "certified" arithmetic but no checker/data in the PR, and resting on three unmerged drafts plus a sketched Section 4. Needs relabel before any external use.
- #313/#314 describe unmerged draft inputs as "established".
- #317: "lossless" wording overstated outside the Gaussian case.
