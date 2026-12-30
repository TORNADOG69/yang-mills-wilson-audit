# B93: does the fine field, conditioned on block-step coarse data, mix fast where the full theory does not?

Lane B, 30 Dec 2026. Coordinator relay 04:28 UTC (piece "the constrained model") and 09:02 UTC (finish, add Lane F's F16 soft wall, do not widen).
Everything measured here is **N (evidence only)**. Where SU(2) and d = 4 enter: the heat bath and pair heat bath are SU(2) in 4D; the vortex observable uses the Z2 centre of SU(2).

## Setup
- 4D SU(2) Wilson action. Block = closed cube of side 8 in a 16^4 torus (cond*.c), frozen exterior; or Lane F's geometry (block = links touching an L^4 vertex cube, outer links fixed; softc.cpp).
- Coarse data = decimation products V = U(x->x+1) U(x+1->x+2) on every pair with even start, midpoint gauge kept (B90's product constraint, no fine link frozen). Conditioned sampler: pair heat bath, U1 drawn with staple A1 + A2^dag V^dag, U2 = U1^dag V (exact conditional of the pair).
- Coarse data types: thermal (read off a thermalized field), Haar-rough (independent Haar pair links), vortex-carrying (a centre half-plane flip applied before V is read).
- Exteriors: thermal, cold, hot, centre vortex (B85), pure-gauge control (random exterior gauge), F16 soft wall (all +1 except checkerboard -1 on the links crossing one hyperplane).
- Validation: pure-gauge control is 0 within ~1.5e-3 at depth 3 (so errors there are ~2x the bin errors); conditioned and free P(0) agree for thermal data (.6296(6) vs .6299(10)); softc.cpp's free values reproduce F16 (.43 at beta 1.5, 1.05-1.09 at 2.0, 7.4 at 2.4 side 8 vs F16's 8.1 at side 10).

## 1. Results (N)
**(a) Ordinary memory is killed by conditioning, for every coarse data type.** Cold/hot exterior, all-plaquette depth profile, beta 2.4, depth 1/2:
free .0070/.0038 (cold), .0096/.0026 (hot); thermal V .0026/.0002, .0056/.0010; rough V .0036/.0011, .0019/.0002; vortex-carrying V .0021/.0009, .0047/.0002. At beta 2.0 free cold .0100/.0012 vs conditioned .0022/.0005. At beta 1.5 both die within depth 1. Depth-2 conditioned values are at the noise level.

**(b) The centre-vortex channel is NOT removed.** Sheet plaquette at the vortex line, dW = P(thermal ext) - P(vortex ext), beta 2.4: free +.0062(11), thermal V +.0067(11), and +.0117 when the coarse data carry the vortex (consistent exterior vs not). Rough V gives 0 (everything disordered, P0 drops to .590). beta 2.0 and 1.5: at noise (|dW| <= .002). So B85/B87's slow channel survives product conditioning at beta 2.4 and is amplified by vortex-carrying coarse data.

**(c) F16's soft wall: thermal and rough coarse data tame it; cold coarse data kill it.** Strict lower bound LOW on the F15/X91 influence D_V(b), mean over the cut, as a TRUE covariance (link-disjoint test function, MC error only; criterion needs < L/6). Correction made during this piece: my first conditioned numbers were uncentred products. Fixed coarse data break the global-conjugation symmetry that makes the means vanish in the free measure, so the uncentred numbers (up to 14.9) were mean-squared terms, not influence. Centred values (softc2/softc3), 2-3 coarse-data samples each:

| beta | L (L/6) | free | thermal V | Haar-rough V | cold V = 1 |
|---|---|---|---|---|---|
| 1.5 | 4 / 6 / 8 | .43 / .43 / .43 | .41 / .42 / .43 | | |
| 2.0 | 4 (.67) / 6 (1.0) / 8 (1.33) | 1.09 / 1.07 / 1.05-1.08 | .61 / .72 / .77 | - / .71 / .80 | - / 1.99 / 2.80 |
| 2.4 | 4 / 6 / 8 | 3.51 / 5.78 / 7.0-7.4 | .70 / .81 / .96 | - / 1.01 / 1.15 | - / 2.96 / 4.23 |

Other wall sign patterns at beta 2.4 side 8, thermal V: random signs .76, stripes .76 (checkerboard .96). So for thermal coarse data the soft wall's lower bound falls below the criterion at sides 6-8 even at beta 2.4, where the unconditioned one is 5x over and rising (F16: side ~48 needed). Rough coarse data sit just under it (1.15 vs 1.33 at beta 2.4 side 8). Ordered coarse data V = 1 are the killer: 2.8 at beta 2.0 and 4.2 at beta 2.4 at side 8, 2-3x over and growing with L (2.96 -> 4.23 from side 6 to 8). Plaquette means near the wall (cond4.c) are blind to this mode (they drop only 2x under conditioning).

## 2. Smoother or gauge-covariant averaging (step 2): not run (C/GUESS)
Per the 09:02 relay this stays unwidened. Two channels survive product conditioning in the worst case: the Z2 vortex sheet (b), which any gauge-covariant coarse map transmits through the sign of coarse holonomies, and the soft wall under ordered coarse data (c). GUESS: smoothing changes constants, not either channel, since both are set by what the coarse data fix (the Z2 flux; the absence of coarse disorder), not by how the products are formed. Testing it needs a sampler for a nonlinear constraint, which I did not build.

## 3. What would follow, and what kills it
**The theorem a uniform answer would give (V as an implication, standard):** if for some side L* the conditioned block laws satisfy sup over coarse data V and over boundaries of sum_b D^cond_V(b) < |V| (F15/X91 applied to the conditioned measure), then the conditioned measure is weakly mixing uniformly in the coarse data, which is main's M226 hypothesis (H1); with mixing of the coarse marginal (not touched here) this gives exponential decay of the full measure. A certificate needs (i) that supremum over ALL coarse data and boundaries, bounded rigorously at one L*, and (ii) the coarse marginal's mixing.
**What kills it (N):** ordered coarse data. With V = 1 on every coarse link and F16's soft-wall boundary, the conditioned influence's lower bound is 2.8 (beta 2.0) and 4.2 (beta 2.4) at side 8, against 1.33 needed, and grows with the side. Vortex-carrying coarse data double the vortex-sheet memory at beta 2.4 (.0117 vs .0062 free). So a supremum over all coarse data fails at beta >= 2.0. Restricting to typical (thermal or rough) coarse data passes the soft-wall test at sides 6-8 even at beta 2.4: that is the one positive finding, and it is only a lower bound for one boundary family, not a supremum.
**Why (GUESS):** disorder in the coarse data is what keeps the wall soft mode short-ranged; with the coarse field frozen in the vacuum, the fine field across the wall behaves like a stiffer sigma model (F16/M223's mechanism, with no coarse fluctuations to break it). Using only typical coarse data brings back a "bad = too ordered" set, i.e. a rare-bad argument, which main's M227 has closed at a fixed cut through beta 1.5-10. So the constrained model does not give a uniform criterion at the wall; what it gives is a typical-data improvement that would need its own rarity theory.
**Where SU(2) and d = 4 enter:** the Z2 centre (vortex channel), the 4D plaquette count in the cut geometry (|dV| = 24 L^2 (L+1)), the SU(2) pair heat bath.

## Files
cond.c, cond2.c (sheet), cond3.c (rough and vortex-carrying V), cond4.c (soft wall + wall profile); run*.sh; analyse*.py/.out; soft/softc.cpp (F16 soft.cpp + decimation constraint; UNCENTRED, superseded), softc2.cpp (centred), softc3.cpp (coarse data types), out*/, summary*.out. Binaries build in <scratch>
