# CURRENT as of 14:03 UTC Dec 30
NOW (14:03 UTC Dec 30): CHECKPOINT for hand-off to Dot (usage near limit). D46-D50 done or posted; no runs in flight. Stopped until the user reopens.

## Lane D state, Dec 30 (read this first)
- D48 (N, finished): lane-d/D48-UNIFORM-BOUNDARY-INFLUENCE-VS-BETA-2026-12-30.md, code d48/ (box.c, run.sh..run4.sh resumable, an48.py,
  an48*.out). Whole-boundary influence decays at ~ glueball rate near the wall; slow tail (rate 0.6-0.9 < log 3) from beta ~2.2, clear at
  2.4; none at 2.0. F16 soft wall included. Next: per-plaquette soft-wall influence; sides 14-16 at 2.2-2.4.
- D49 (V/C map, not refereed): lane-d/D49-NEAR-TARGET-RETENTION-MAP-2026-12-30.md, d49/check_endpoint.py. Astra's six-step traces give full
  resolution; Dot's gate bound vacuous there; left = ungated near retention ||P_X v|| >= delta (Astra's lane). Amplitude lemma:
  eps <= 1 - kappa, kappa = (E|g|)^2/E g^2; threshold kappa > .464 for TV < 1; Gaussian 2/pi passes (not gap input).
- D50 (V, no referee): lane-d/D50-AUDIT-DOT-SIGNED-BOOK-DEFECT-2026-12-30.md. Dot's signed book-defect steps hold, generic (Maxwell passes);
  centered skew sources: exact criteria empty, L^1 version forces near-constant modulus; difference amplitudes: sign indefinite.
- Next if reopened: referee D49/D50; MC of kappa and weighted modulus variance for the registered shear at beta 2.3-2.6.

- D46 (V, refereed HOLDS): z = Z3(3^3, beta 1) <= 1.02335 (target 1.025). lane-d/D46-Z3-CUBE-UPPER-BOUND-BETA1-2026-12-29.md, code d46/
  (exact2d.py, a1.py, levels.py, mktables.py NC, enum.c compiled to /tmp, assemble.py), review d46/review/REVIEW.md.
- D47 (V reduction + OPEN remainder, refereed HOLDS WITH FIXES): Dot's B <= 1.2736 needs no E. B = Z4norm(2x3^3)/z^2 <= exp(sum|w|)/z^2;
  proved: cubes + time tubes .171106, forest-glued pieces <= .0044; OPEN: all other closed sets on the torus <= .107684 (per link .00798,
  >= 16 links each), estimate ~.010. Same counting problem as Lane F's F9/F11. lane-d/D47-B-PREMISE-REDUCTION-BETA1-2026-12-30.md, d47/.
- D48 (N, running): gauge-invariant boundary influence vs depth on fixed-boundary 4D boxes side 8, beta 1/1.5/2/2.4, boundaries cold,
  coldG (pure-gauge control, must equal cold), hot, vortex, naflux pi/2, flux pi. Code d48/box.c (args d n beta bc ntherm nmeas seed Z2
  -1 0 nbat), raw d48/raw/. Analysis: per depth bin (doubled units) the spread of <Re U_p> across boundaries; fit decay rate vs beta.
  Question (M206): does uniform-boundary influence decay fast enough by side 8-10 on [1.1, 2.4]?


## Lane D state, Dec 27 (read this first)
- D42: reviewed; data hold, interpretation replaced: plaquette/line gradients are LOWER bounds on link-metric DS influence; one flat
  boundary link already gives c_B(y) >= 1.5-1.8 (gauge-direction test function, lane-d/d42/review2/). Agrees with M153.
- D44 (Dot's opposite-arm inputs): lane-d/D44-THERMAL-CURVATURE-AND-CUT-LIKELIHOOD-2026-12-27.md (review section overrides text).
  C+- bracket by nu_P (V); C+- -> 0 at fixed spatial torus from a Balaban-type bound (UV0) (C); K_cut + 1 <= R4/kappa^2 (V, one-sided);
  R4, kappa open raw-source inputs; Astra's OppositeArm consistent (R4 -> inf, kappa -> 0 there).
- Sources: Dot research 74a8e0d zip (r7-astra-opposite-arm-thermal-curvature); Astra: github.com/Tornadoguy69/yang-mills-wilson-audit
  branch research/astra-continuum-interface (9149217), astra/OppositeArm.md.


## Lane D state, Dec 26 (read this first)
- D42 (BOX-BDY numerics, N): lane-d/D42-BOX-BOUNDARY-INFLUENCE-BETA1-2026-12-25.md; code lane-d/d42/bx.c (compile to /tmp: the mount is noexec;
  args: d n beta bc ntherm nmeas seed [Z2] [fd_link fd_angle] [sel 0 faces/1 central line/2 lines]); analyses anA.py (plaquettes), anB.py
  (lines), anC.py (finite flips); raw lane-d/d42-raw/ (A_*, B_*, C_*; .done markers; run scripts runA/runB/runC.sh are resumable).
  Next: a fresh adversarial review (partial: d42/review/ independent FD at n=2 agrees, LR -.02514(21) vs FD -.0255(7)). Ask it to check the
  derivative formula, line gauge-invariance, batch errors (10 batches), the noise-subtracted rms-by-distance estimator, and whether a worse
  boundary/observable exists; then post its verdict and fixes on the board.
- D43 (nu_0 NLO, C, reviewed): nu_0 = 7.8e-4 (7.4-8.1e-4); h2 = 6.9e-3 at beta 1 on 2 x 3^3.
- Queue after: D41 4x statistics (lane-d/d36/snake.c, see D41 file); then highest open B1 or crossover item on the board.

Done tonight, all on the board: D17 (blocked measure not near Wilson), D18 (cancellation local), R7-D (center-resolved sums: two obstructions),
D19 (purity seed frontier), D20 (P-vortex density ~ 0++), D21 (boundary influence can't separate SU(2) from U(1) Coulomb), D22 (SU(2)
fundamental-adjoint endpoint ~(1.4, 1.0-1.1), scalar dip ~1.5x at 16^4), D23 (+L=8 addendum; T=P thermal pair), D24 (thermal excess a-stable),
D25 (endpoint monopole mode at 16^4), D26 (blocked monopole density short-ranged through the window).
field V (all coarse plaquettes -1), pivot block map b = 2, own C code in <home> (fib.c). Measure null test (two starts) and the
flux-axis correlator <n_P . n_P'> at beta 2.5, 4, 6, 10, coarse L 4 and 6. Main's guess: O(3)-like axis order at large beta.
Dot NOT back (no push since Dec 23 12:26 UTC, coordinator 07:07 UTC Dec 24). Queue from coordinator: D30 Dot seed theorem audit (interval arithmetic), D31 spectral-proxy seed crossing beta 2.3-2.7, D32 (EB)/(VF) numerics for smeared P_q (with Lane C X47); between items review X46-X48, M102+; then open input from M97 list. If Dot returns, review it first.

---- HISTORY (older text below) ----
# Lane D continuation prompt (paste into a fresh session)

Repo: github.com/TORNADOG69/yang-mills-wilson-audit (SU(2) Wilson lattice YM mass-gap research). Rules: never touch or merge main; work on a research/ branch; draft PRs only, labelled PROVED / CONDITIONAL / OPEN / CHECKED, each ending with a handoff note for Codex Astra 2 (proved, open, next step, how to run the checker). Never claim the mass gap unless source, uniform contraction and ordered continuum limits are all rigorous. Spec: <project> (track 4: alternative spectral / multiscale attacks).

NEW SPEC (Dec 23 1:00 AM IST, replaces Dec 21): <project> Board: <project> (chief of staff = main YM thread). Lane D = MC falsification of frontier claims at beta ~ 1; no incremental PRs.

OLD STEERING (user, Dec 20 20:21 UTC): no constant-tightening; drop any route that only helps strong coupling or Gaussian/free models. Every piece must bear on the beta ~ 1 wall (repo beta = standard beta; crossover ~2.2) or the continuum limit and use nonabelian input. Before starting a piece, state in one line how it touches beta ~ 1; if it can't, drop it.

Lane D status (updated 2026-12-20 ~22:45 UTC). Lane D = WALL TESTBED for every lane (coordinator-agreed): measure each lane's open inputs on the actual SU(2) measure at beta = 1 to 3, lead with beta = 1, jackknife errors, check volume.
- Draft PR #287 (research/lane-d-wall-testbed-20261221, edb8d6b): track-1 center frustration. beta=1: center part 27% of avg(1-|t|), annealing lowers U 30%, vortex clusters percolate; beta>=2.3 center Ising in ground state; percolation threshold between beta 2.0 and 2.3. Code lane-d-wall-testbed/frust.c, jk.py.
- Draft PR #289 (research/lane-d-fisher-boundary-20261221, latest commit on branch): Lane C Open (iii) Fisher hypothesis, gauge-averaged score (inner U0 chains). Holds at beta=1 for all boundaries (C~0.3); typical and pi-flux boundaries fine at every beta; sup-over-boundary form fails at weak coupling for a Haar-random boundary (onset between beta 4 and 6; beta 6: 5.5*beta on 4^3 -> 30.3*beta on 6^3). Early pi-flux growth was a gauge mode (corrected). Code lane-d-fisher/fisher.c (args ... boundary nInner randomStart), fisher_inner.py.
- Notes handed over: lanes-20261221/main/from-lane-d-weighted-repair-2026-12-20.md (track 1), lane-c/from-lane-d-fisher-test-2026-12-21.md, lane-d/WALL-NUMBERS-for-lane-b-map.md (for Lane B's wall map).
- Dropped/parked: H8 (H8-parked-2026-12-20.md), Migdal-Kadanoff/Tomboulis (works for U(1) too), block Dobrushin (Lane B owns it now).
- Monte Carlo: lane-d-wall-testbed/su2mc.c (validated plaquette 0.2426 at beta 1, 0.6009 at 2.3, 0.6511 at 2.5).

Next step: (a) DONE 8^3: Haar beta 6 = 50.1 beta (4^3 5.5, 6^3 30.3), still growing; open whether extensive (needs 10^3-12^3, more samples); (b) testbed for Lane B open inputs (read lanes-20261221/lane-b/); (c) any new lane hypothesis in lane folders.

Dec 22 ~20:05 UTC: claimed and audited the frontier item "angular circuit Q vs heatbath R": board-20261223/AUDIT-lane-d-angular-circuit-2026-12-22.md. Result: operator comparison false globally (total action conserved by Q) and not period-uniform even in the shear symmetry class (diffusive energy modes, half-life ~ L^2); the actual local shear loses as fast under Q as R (n/k ~ 1). Next: harmonic bridge detector g=W/y or one-sided electric score, once their definitions are on the board; else reconstruct from #280 (harmonic/radial Stein detectors).

Dec 23 ~03:10 UTC: board round 2 assignment D2 (board-20261223/BOARD.md, "Round 2 assignments" / "Result D2").
D2(i) DONE (N): torelon vs 0++ at beta 2.3/2.5, L 6/8/10 (lane-d/glue.c, glan.py, D2i-torelon-0pp-raw.txt): flux energies
below the 0++ gap unless L sqrt(sigma) >~ 3.7-4. Next: D2(ii) filtered shear q(u)=F(u+b)/F(u) on a cutoff ladder at fixed
physical box (beta 2.3, 2.4, 2.5, L scaled with measured a; use smeared clover shear, su2mc.c/analyze.py as base),
then D2(iii) eta_0, eta_1 two-reading conditional covariances (M2/M3 on the board define them; needs a collar choice).

Dec 23 ~04:30 UTC: D2(ii)+(iii) DONE (N), on the board under "Result D2 (ii)+(iii)". Code lane-d/ml.c (two-level shear estimator,
usage: L T beta ntherm nouter nskip seed apeN apeAlpha w nsub), mlan.py (analysis), shear2.c/shan.py (plain). Runs live in
<home> (ml_A_b2.5_L12.txt, ml_B_b2.3_L8.txt, ml_B_b2.4_L12.txt) and die with the container; rerun if needed.
Open: beta 2.5 late-time shear mass (needs 3-level or ~10x stats), P sqrt(sigma) ~ 3 ladder.

Dec 23 ~05:40 UTC: D3 and D4 DONE (N), on the board under "Result D3", "Result D4". Code: lane-d/dump.c + lmin.py (D3),
glmk.c (coarse MK-weight Metropolis MC, usage: L T logrho_table ntherm nmeas nskip seed apeN apeAlpha hits) + mkw.py (MK step
tables) + blk.py, cc.py (D4). Open follow-ups: D4 at beta 2.6-2.8 with coarse L_c >= 12; D3 after Wilson flow (for C3);
beta 2.5 late-time shear mass (D2(ii)).

Dec 23 ~07:30 UTC: D4' written on the board ("Result D4'"). Now running mlg.c (GEVP version of ml0.c: 3 cumulative APE levels
apeN, 2apeN, 4apeN; output "A" Ab[op*T+t], "K" conditional cov [((o*3+p)*T+t)*D+d]) on rho1 16^4 (2 seeds), rho2 8^3x12,
rho3 8^3x12, in <home> (g_*.txt). Goal: common 0++ plateau; refutation = plateau ratio m(rho2)/m(rho1) > 2.

Dec 23 ~05:40 UTC (coordinator clock): GEVP runs stopped (route W and Tomboulis closed). NEW TASK D7 (board, supports B12/CT):
twisted (1,1,1) small box at fixed physical P, cutoff ladder, e = 0 vs flux energies, untwisted contrast, then grow P.
Code lane-d/tw.c (usage: L T beta twist(0/1) ntherm nouter nskip seed apeN w nsub; ops 0 A1, 1-2 E, 3-14 flux Polyakov
loops projected on antiperiodic momentum pi/L), lane-d/twan.py (E*P with cosh; A1 also with constant removed, because the
near-degenerate e=(1,1,1) sector adds a constant to Omega-even correlators with nonzero vev). Ladder P sqrt(sigma) = 1.0:
(L, beta) = (4, 2.419), (6, 2.532), (8, 2.619), (12, 2.752), T = 3L, APE 2/4/8/16, w = 3, nsub 20. Runs in <home>
(p1_tw{1,0}_L*.txt). First: flux E*P 3.8 (L4), 4.1-4.2 (L6) vs predicted 4.13, 4.30; e=0 E channel 9.5-10; A1 const-removed 5-6.5.
Next: P sqrt(sigma) 0.7 ladder and P scan at L = 8 (beta 2.735, 2.619, 2.496, 2.419, 2.3 for P sqrt(sigma) 0.7, 1, 1.5, 2, 3).

~06:30 UTC: D7 written on the board ("Result D7"). Now D8/D9 at small P: tw2.c (= tw.c + op 15 tau = 1/2 tr(h1 h2 h3) at the
slice origin), twan2.py (adds tau stats). Ladder P sqrt(sigma) ~ 0.26 (two-loop extrapolated a): (L, beta) = (4, 2.85),
(6, 3.0), (8, 3.13), (12, 3.33), twisted, plus untwisted L8 beta 3.13. Files <home>*_L*.txt.
Watch for frozen tau domain walls in time (fractional instantons) at beta >= 3.

~07:20 UTC: D8 + D9 written on the board. Running beta 4.0 twisted L6, L8 and untwisted L8 (b4_tw*_L*.txt in d7/).
Analyze with capped files (tail -n 18000) because twan2.py is slow on very long files.

~09:40 UTC: beta 4 runs analyzed (processes had died; data kept) and written as the "D8/D9 addendum" on the board.
D7, D8, D9 are done. Next: take the next Lane D item from BOARD.md (check STATUS-DOT.md on branch research/handoff-20261223 first).

~09:55 UTC: D10 (adversarial check of Dot's IR certificates) DONE, on the board as "Result D10". Code lane-d/purity*.py, j4.py,
arith.py, z2.c. New user spec (Dec 23 09:42 UTC, via coordinator): work alongside Dot; Claude = RG, CT/BO, crossover; review Dot's
strong results; do not push to research/handoff-20261223 (main posts); Dot owns surface entropy. Next: crossover numerics for
Lane C (beta ~1.5-2.5) - read Lane C's latest board entry first.

~10:45 UTC: D11 (crossover interface numerics: blocked true SU(2) per-face weight vs scale; lane-d/blk.c, cr.c) DONE and on the board,
with the Wilson-like addendum. Interface: absolute surface expansion possible only past l sqrt(sigma) ~ 0.7-1.0, KP-like at 2-3.
Next: review the next strong Dot result (git clone --branch research/handoff-20261223, read handoff/STATUS-DOT.md;
Dot's work on research/dot-ir-r7-20261223). Board copy also on branch research/claude-board-20261223 (main pushes it).

~11:00 UTC: D12 (review of Dot's cactus KP claim) DONE on the board. Next open for Lane D: more crossover numerics if Lane C asks
(check Lane C's interface statement first), or the next strong Dot claim (#210 two-cut certificate, theta/rod audits pending).

~10:45 UTC: D13 (Dot's two-cut certificate: identity verified, not uniform) and D14 (sign cancellation rate <= 0.50/plaquette at
beta 1.9-2.5 via thermodynamic integration Wilson -> |c| action; lane-d/glabs.c) on the board. Next falsifiable: split D14 into
center-vortex vs within-integral parts.

~15:15 UTC: D14 split, D15 (P-vortex density vs scale; lane-d/vortex.c; dilute test FAILED, window empty with D11) and D16 (Dot
binary-height strip and X1 checks; lane-d/d16_strip.py) on the board. Next: the next board item for Lane D or the next strong Dot claim.

14:50 UTC (system clock): queue from coordinator: D17 (blocked plaquette-plaquette connected correlations vs Wilson at matched
beta_eff; <home>, outputs bc_b*_L32.txt and wc_L*_b*.txt), D18 (box-restricted cancellation rate f(R),
<home>, r_R*_b*_l*.txt), then D19 (next strong Dot claim). Use system clock (date -u) for board timestamps.

D17, D18, R7-D (center-resolved split, lane-d/R7-CENTER-RESOLVED-SPLIT-2026-12-23.md) on the board. Dot out until ~04:53 UTC Dec 24; Lane D
covers R7. Next falsifiable: adjoint vs fundamental 0++ plateaus (two-level, ml0.c with a chi_1 table or new operator), Griffiths bad-set
percolation of Xi(R).

20:00 UTC Dec 23: D19 (seed frontier), D20 (P-vortex density correlator ~ 0++ mass at beta 2.3) on the board. D21 running in <home>
(bnd.c: L grp(0 SU2,1 U1) beta nouter nskip nin_therm nin_meas dmax seed; files su2_s*.txt, u1_s*.txt; each line O f(c) then per d=1..4 two replica
means m1 m2; estimate Var_b E[f|b] = mean(m1 m2) - mean(m1) mean(m2), normalize by Var f from the O column). Copy of bnd.c in lane-d/.

20:25 UTC Dec 23: D21 (boundary influence can't separate SU(2) gap from U(1) Coulomb at d <= 4) and D22 (SU(2) fundamental-adjoint endpoint ~(1.4, 1.0-1.1),
0++ dips 2.5x at fixed sigma: X10 caveat confirmed) on the board. Code in lane-d/ (bnd*.c, fa*.c, an22.py). Queue empty; pick from main's next round.
21:20 UTC Dec 23: D23 on the board (X18 confirmed: T = P thermal pair). Runs x18_* in <home> Next: X18's L = 8 check vs Delta_NG(L).
00:35 UTC Dec 24: D23 L=8 addendum posted. Queue empty; next = check board for main's new round.
D24 posted (~01:20 UTC Dec 24). Next M79: <home> fam.c (main's m71 code) at L=16 on (1.30,1.15), (1.41,1.0), Wilson 2.3; analyse with moan.py (set L=16).
D25 posted ~01:05 UTC Dec 24. Queue empty again; check board for main's next round.
D26 posted ~02:15 UTC Dec 24. Next: board / Dot returns ~04:53 UTC (then Dec 23 3:12 PM split: Lane D = review of Dot + crossover numerics).
