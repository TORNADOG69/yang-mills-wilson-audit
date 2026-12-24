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
