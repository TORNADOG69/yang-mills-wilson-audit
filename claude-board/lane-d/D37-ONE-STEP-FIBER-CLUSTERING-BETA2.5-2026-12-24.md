# D37: one-step fiber clustering for SU(2) at the window (beta 2.5), soft averaging block map
24 Dec 2026, 22:10 UTC. Lane D. Labels V/C/N/GUESS. Code lane-d/d36/f37.c, raw + analysis lane-d/d37-raw/ (an37.py).
Target: D36's weakest retention condition R3 (one-step fiber clustering at rate c/a_k, uniform in the coarse field, at the window coupling).

Setup (V that the simulation samples the right law): SU(2) Wilson beta = 2.5 on 12^4, jointly with soft coarse links V on the 6^4 block lattice. Kernel exp(kappa Re tr(V^dag A(U))/2) / N(kappa |A(U)|), N(x) = 2 I_1(x)/x, A = average of 7 gauge-covariant paths per coarse link (straight 2-link path + 6 one-offset staples). The normalization makes the U-marginal exactly Wilson (check: plaquette 0.652 = pure beta 2.5); heat bath + over-relaxation with a Metropolis correction for N (acceptance 0.92 at kappa 8). Fiber: two replicas evolved from the same U with V frozen (10 or 25 sub-sweeps), fiber covariance E[Cov(p(t),p(t+r)|V)] = E[p1 p1] - E[p1 p2] for time-slice plaquette sums; full connected correlator from the same ensemble.

Results (N; jackknife errors; 203 / 341 outer configurations at kappa 8 / 32, 86 at kappa 8 with 25 sub-sweeps):
 r (fine a)   full connected        fiber, kappa 8      fiber, kappa 32
 0            1.38(0.03)e-5         1.32(0.03)e-5       1.25(0.03)e-5
 1            2.2-2.3(0.2)e-6       1.75(0.24)e-6       1.36(0.23)e-6
 2            2.6-2.8(1.4-2.1)e-7   -1.5(3.4)e-7        -0.3(1.7)e-7
 >=3          consistent with 0     consistent with 0   consistent with 0
- The 25-sub-sweep run agrees with the 10-sub-sweep run within errors (replicas equilibrate in the fiber).
- At one fine spacing (half a coarse block) the fiber still carries 60-80% of the correlation; at r = 2a (one coarse spacing) it is consistent with zero: |fiber(2a)| <= 3.6e-7 (2 sigma, kappa 32) = 2.9% of fiber(0), so the fiber decays at least like e^{-1.8 r/a} = e^{-3.6 r/a_k} over the first coarse spacing, against the full theory's 0++ rate ~0.7/a.
Strongest statement (N): at beta 2.5 with a soft averaging map the one-step fiber correlation of slice plaquettes is confined to about one coarse spacing, consistent with R3 at rate c >~ 3.6 per coarse spacing, on average over V.
Limits: one step only (a -> 2a); averaged over the coarse field, so it says nothing about uniformity in V or about large-field configurations specifically (R3 asks sup over V); slice-plaquette observable only, not the bump-smeared T_12; the full correlator itself is resolved only to r = 1-2 at this statistics, so the comparison beyond r = 2 is noise-limited; a different kernel (kappa) changes the r = 1 share (0.79 vs 0.59).
Exact obstruction left: uniformity of R3 over V (large fields at the insertion are typical at this coupling per D28) and the multi-step version.
Next falsifiable step: condition on large-field coarse configurations (bin outer configurations by min |A| over the blocks next to the observable, or by the D28 negative-plaquette criterion) and test whether the fiber covariance at r = 2a stays below ~3% of its r = 0 value in the large-field bin; then two steps (24^4 -> 6^4 coarse) at beta 2.5.

Addendum 22:01 UTC (final kappa 32 statistics, 553 outer configs): full connected r=0..3: 1.389(0.016)e-5, 2.35(0.15)e-6, 3.6(1.4)e-7, 1.95(1.2)e-7; fiber: 1.229(0.026)e-5, 1.28(0.19)e-6, -0.2(1.0)e-7, 0.2(1.6)e-7. So |fiber(2a)| <= 1.8e-7 (2 sigma) = 1.5% of fiber(0), while the full correlator is still 2.6% of its r=0 value (2.6 sigma nonzero): at one coarse spacing the fiber has dropped below the full correlation (fiber/full <= 0.5 at 2 sigma). D37b (large-field-binned, f37b.c, 4 x 28 min, outputs b_k32_s*.txt) running.

## D37b (22:45 UTC): local, large-field-binned fiber covariance (N)
Code lane-d/d36/f37c.c (binary per-block output), analysis lane-d/d36/an37c.py. Same law (beta 2.5, 12^4, kappa 32, Wilson marginal exact), 696 outer configs. Observable: sum of the 96 fine plaquettes in each 2^4 block, both fiber replicas; local large-field count = number of negative coarse V-plaquettes touching the block (distribution 0:0.14, 1:0.27, 2:0.26, 3:0.18, 4:0.09, >=5:0.06). Fiber covariance between a block and the block d coarse spacings later in time:
 bin                                  share   d=0          d=1/d=0        d=2/d=0
 all blocks                           1.000   1.161e-3     0.041(1)       -0.0011(10)
 >=2 negative coarse plaquettes       0.592   1.170e-3     0.041(1)       -0.0014(12)
 both blocks >=1                      0.858   1.165e-3     0.040(1)       -0.0006(12)
 both blocks 0 (small field)          0.142   1.139e-3     0.035(6)       -0.016(8)
(The first column shares are for d=0; smaller for pairs.)
Strongest statement (N): at the window coupling the one-step fiber covariance falls by a factor ~25 per coarse spacing and is below 0.4% (2 sigma) at two, and it is NOT softer next to large-field coarse plaquettes: R3's uniformity over V shows no failure in this test.
Limits: "large field" here = negative coarse plaquette of the soft coarse field (a coarse criterion; by D28's fine criterion nearly every block at beta 2.5 is large-field); one step; local plaquette observable, not the smeared T_12; d=2/d=0 in the small-field bin is -1.6(0.8)% (2 sigma, probably noise or a small sign effect, worth one more run).
Next: two nested soft averaging steps (U -> V1 on 2a -> V2 on 4a, 24^4) at beta 2.5, fiber given V2.

## D37c (written 02:35 UTC Dec 25): two nested soft averaging steps (N)
Code lane-d/d36/f37m.c; raw lane-d/d37-raw/m_k32_s*.bin (121 outer configs; runs stopped at 23:20 UTC when the session's background jobs ended). SU(2) beta 2.5 on 24^4, U -> V1 (12^4, kappa 32) -> V2 (6^4, kappa 32), both kernels normalized so the U-marginal is exactly Wilson (check on 8^4: plaquette 0.6520(4) vs pure 0.6530(?) at the same statistics); fiber = (U, V1) given V2, two replicas, 8 sub-steps; Metropolis acceptance 0.725.
Fiber covariance of 4^4-block plaquette sums between blocks d coarse (4a) spacings apart in time: d1/d0 = 0.022(2), d2/d0 = -0.004(2). In the >=2-negative-V2-plaquette bin (95.5% of blocks) the same: 0.022(2), -0.004(2). Small-field bin (0.8% of blocks) too rare to say anything.
Comparison: one step (2a coarse) 0.041(1); two steps (4a coarse) 0.022(2). Per coarse spacing the two-step fiber decays at least as fast as the one-step fiber, i.e. no loss of rate when the averaging map is iterated (B29's Gaussian prediction for averaging maps holds here; the straight pivot map loses ~2.25x per step).
Strongest statement (N): at beta 2.5, for one and two nested soft averaging steps, the fiber covariance of block plaquette sums falls by a factor 25-45 per coarse spacing and is consistent with zero (|.| <~ 1% of d0) at two coarse spacings, with no visible dependence on the local coarse large-field count. This is numerical support for R3 at the window, on average over V and for the plaquette observable.
Stop-scale estimate (GUESS, combining D33 and D37): D33 gives separated/contact ~ 5e-4 for the smeared q at 0.75/sqrt(sigma); with fiber decay ~ e^{-3.3 r/a_K} (r in units of the coarse spacing a_K), the fiber remainder falls below 10% of V_s once t_min/a_K >~ log(2000/0.1)/3.3 ~ 3, i.e. a_K <~ 0.25/sqrt(sigma) for t_min = 0.75/sqrt(sigma) (about the beta 2.4-2.5 lattice spacing). So the source part of an RG argument would stop roughly one block step above the beta 2.5 lattice.
Remaining obstructions: sup over V rather than averages (our bins only test the coarse negative-plaquette criterion), the actual smeared T_12 observable, higher fiber cumulants (R4), and the multi-step statement as a proof rather than a measurement.

## REVIEW CORRECTION (blind adversarial reviewer, 03:00 UTC Dec 25) — supersedes the interpretation above
- HOLDS: the samplers draw the stated law exactly (N(x) = 2 I_1(x)/x checked to 1e-13; staples, 7 paths, Metropolis correction incl. over-relaxation; V1/V2 updates in f37m). Sensitivity test on 4^4 (39k configs): plaquette 0.65470(6) at kappa 0 vs 0.65480(11) at kappa 32, and 0.7327 if the N correction is removed. The fiber estimator needs no global mean; residual replica correlation biases it DOWN; 10 sub-sweeps are converged to ~0.5% (checkpoint test 1..40 sweeps). Errors honest.
- Numbers on all data (1,055 one-step, 121 two-step configs): one step d1/d0 = 0.0407(8), d2/d0 = -0.0008(8); two steps 0.0216(25), -0.0041(23).
- FAILS: d=1 is a CONTACT term (time-adjacent blocks share the links of temporal plaquettes on the boundary slice); the drop 0.041 -> 0.022 is surface/volume geometry (the full correlator drops the same way, 0.051 -> 0.032). So "no loss of rate when the map is iterated" and "decay e^{-3.3 r/a_K}" are NOT supported, and the stop-scale GUESS loses its input (its arithmetic, ln(2000/0.1)/3.3 = 3.0, is right).
- FAILS as a test: the full connected correlator of the same block sums is already zero at d=2 (0.075(56)% one step, -0.08(21)% two steps), so the d=2 block test cannot distinguish the fiber from the full theory. The only discriminating point is the slice correlator at kappa 32, r = 2a (full 3.6(1.4)e-7, fiber ~0), not reproduced at kappa 8 / 25 sub-sweeps.
- Minor: the large-field count tags 3 of the 4 corners of each coarse plaquette; "pure 0.6530(?)" should read ~0.652.
Strongest correct statement (N): at beta 2.5 with the 7-path soft map (kappa 32), the V-averaged fiber covariance of block plaquette sums is 4.1(1)% (one step) / 2.2(2)% (two steps) of the variance for link-sharing neighbours and < 0.25% / < 0.9% (2 sigma) at one block gap, where the full correlator is equally small. Consistent with R3 on average for plaquette observables; NOT a test of R3's rate, uniformity or iteration.
Next (D37d): an observable with resolvable long-range full correlation (APE-smeared zero-momentum slice operators, r up to 4-5a), fiber vs full at >= 3 sigma, binned by a nontrivial V criterion.

## D37d (03:50 UTC Dec 25): discriminating test with smeared zero-momentum slice operators (N; fresh review pending)
Code lane-d/d36/f37s.c (one soft averaging step, same exact law as D37: beta 2.5, 12^4, kappa 32, 10 fiber sub-sweeps); observable O(t) = zero-momentum sum of spatial plaquettes of spatially APE-smeared links (alpha 0.5, 4 and 12 iterations), both replicas; raw lane-d/d37-raw/s_k32_s*.txt, analysis an37s.py, output d37d_out.txt. 1,122 outer configs, jackknife (20 blocks).
APE 12 (the cleaner channel):
 r (a)   full connected       fiber               fiber/full
 0       1.738(0.067)e-7      9.83(0.16)e-8       0.565(0.017)
 1       6.50(0.55)e-8        1.123(0.069)e-8     0.173(0.017)
 2       3.13(0.47)e-8        2.24(0.83)e-9       0.072(0.030)
 3       1.69(0.38)e-8        0.49(0.97)e-9       0.03(0.06)
 4       0.92(0.38)e-8        0.14(1.1)e-9        0.02(0.11)
APE 4: fiber/full 0.710(15), 0.256(20), 0.129(59), 0.04(13) at r = 0..3.
- Unlike the block test, the full correlator is resolved out to r = 3a (4.4 sigma) and 4a (2.4 sigma), decaying like the 0++ (effective mass ~0.6-0.7/a from r = 1..3), while the fiber falls from 56% of the full at r = 0 to 17%, 7% (2.4 sigma above 0) and < 9% (2 sigma) at r = 1, 2, 3.
- Fiber decay over r = 1 -> 2: factor 5.0 (rate ~1.6/a = 3.2 per coarse spacing 2a), versus the full theory's ~0.65/a. Since r = 1 still shares one smeared slice boundary within a coarse time block (coarse blocks are 2a in time), the clean comparison is r >= 2, i.e. beyond one coarse spacing.
Strongest statement (N): at beta 2.5, one soft averaging step (kappa 32), the V-averaged fiber covariance of a smeared zero-momentum 0++-channel operator decays at least ~2.5x faster than the full correlator and carries <= 13% (2 sigma) of the full separated correlation at r = 3a (1.5 coarse spacings) and 7(3)% at 2a. This IS a discriminating check of R3's rate on average for a gauge-invariant smeared observable, one step; still not a sup over V, not the T_12 source, not multi-step.
Next: the same smeared test at two steps (f37m + smeared slice operators on 24^4, needs ~2 h of in-turn runs), and binning by a nontrivial V criterion (e.g. smeared coarse plaquette of V below its 10% quantile).

## D37d REVIEW CORRECTION (blind reviewer, 04:05 UTC Dec 25) — supersedes the D37d strongest statement
- HOLDS: apesp staples and gauge invariance (random-gauge test to 2e-16); identical treatment of replicas; table arithmetic and ratio jackknife.
- UNCLEAR errors: the 4 streams disagree (APE-12 stream means 0.997168 / .997343 / .997137 / .997335 vs naive errors ~1e-5; stream 1 tau_int ~17 with drift), so the pooled jackknife misses a slow mode. Their variance (8.8e-9) equals the pooled full plateau at r = 4-6: the "r = 4a resolved at 2.4 sigma" was this offset, WITHDRAWN.
- With per-stream mean subtraction: full = 5.62(40)e-8, 2.25(31)e-8, 0.81(25)e-8, 0.05(28)e-8 at r = 1..4 (resolved to r = 3 at ~3 sigma); fiber/full = 0.200(14), 0.099(43), 0.06(12) at r = 1, 2, 3.
- Decay r = 1 -> 2: fiber 1.61(38)/a; full 0.73(8) pooled, 0.92(8) per stream; ratio 1.8-2.2 (+-0.5). "At least ~2.5x faster" FAILS; the rate ratio exceeds 1 by only ~1.7 sigma. Bound at r = 3: <= 15% (pooled), <= 29% (per stream), not <= 13%.
- Untested bias: 10 fiber sub-sweeps from a common start bias the fiber DOWN, most for slow long-range fiber modes; needs nsub 10 vs 30 on the same outer configs.
Corrected strongest statement (N, consistency check only): at beta 2.5, 12^4, one soft step (kappa 32), the V-averaged fiber covariance of an APE-smeared zero-momentum spatial-plaquette operator is ~60% of the full at r = 0, 20% at r = 1, 10(4)% at r = 2, consistent with 0 for r >= 3; the full correlator is resolved to r = 3 and decays with effective mass ~0.7-0.9/a; the fiber's r = 1 -> 2 decay (~1.6/a) is roughly 2x the full's (+-0.5). Consistent with R3's faster fiber clustering on average, one step; not discriminating beyond ~2 sigma; not a sup over V; not multi-step.
Next: nsub 30 vs 10 check with per-stream subtraction (D37e).

## D37e (04:40 UTC Dec 25): sub-sweep bias check (N)
Code lane-d/d36/f37e.c: same law as D37d, replicas measured after 10 and again after 30 fiber sub-sweeps on the same outer configurations (APE 12 operator); 4 streams x 101 configs; per-stream mean subtraction, jackknife over 5 blocks per stream; raw lane-d/d37-raw/e_k32_s*.txt, analysis an37e.py, output d37e_out.txt.
 fiber at r = 0, 1, 2:  nsub 10: 9.48(30)e-8, 9.3(2.0)e-9, 3.3(1.0)e-9;  nsub 30: 9.24(30)e-8, 7.0(1.0)e-9, 2.2(1.0)e-9.
So 30 sub-sweeps give the same or a smaller fiber covariance: no sign of the downward bias the reviewer worried about (insufficient decorrelation would make the 30-sweep value larger). fiber/full at r = 1: 0.19(4) / 0.15(2). The full correlator per stream is too noisy at 101 configs/stream for r >= 3 ratios.
Track verdict (D36-D37e): strongest verified statement = the exact multi-source identity (V) plus, at beta 2.5 and one soft averaging step on average over V, a fiber that carries ~60% of the smeared 0++ correlation at equal time, ~15-20% at one spacing and ~10% at two, decaying ~2x faster than the full (N, ~2 sigma). Exact obstruction: R3 as a sup over V and across steps (no test or proof). Next falsifiable step: smeared two-step test (24^4) and a planted worst-case coarse field.
