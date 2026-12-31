# F38. Screening beyond the smallest scale, the mixing condition on physical blocks, and a check of one known mechanism
Lane F, Dec 30 2026. Labels: V proved, N numerical, C conditional or believed, OPEN. **Not a gap proof.** One hostile referee pass, Dec 30: the first version was wrong on what "good" excludes and on what the test can show; both corrected below. Continues F36, F37.

## 1. Can screening hold beyond the smallest scale? (C)
- **My method cannot (V, F5 section 6 and F32).** F2, F5 and F37 bound the total action. In a cube of side n the fluctuations alone give n^4/beta. Beyond n ~ beta^(1/4) this hides the classical field. A proof on larger scales needs the small scales integrated out first.
- **The statement is not obstructed at tree level (C).** At a scale s let F be the coarse field strength and b(s) the running stiffness. Fields with F s^2 much larger than 1 relax inwards (F2's mechanism, now for the blocked field). Fields with F s^2 below about 7 (F3, constant abelian field) pass through unchanged. But on the next scale 2s the same field has F (2s)^2 = 4 F s^2, and is caught there. So from an arbitrary exterior one expects, at depth of order s, F s^2 <= C on every scale s: action per block bounded by a constant G on every scale, not by the typical 1/b(s).
- On scales with b(s) large this still allows exteriors much stronger than typical. At the physical scale, b of order 1, "bounded" and "typical" are the same order. That is why the criterion can only close there.
- In U(1) the threshold is not there: constant flux of any size below the lattice scale passes on all scales.
- **Verdict:** no obstruction found; the proof is a weak-coupling multiscale construction (OPEN), not an extension of F37.

## 2. What "good" can mean (C)
Block Y of physical side l_0. For each dyadic s from a few lattice units to l_0 let S_s(y) be the action, in cells y of side s, of the field smoothed over time s^2/16 inside Y only (plaquettes not in Y dropped, as in F33); at the smallest s the plain action.
 **Y is good if S_s(y) <= G_s for every s and every cell y of side s in Y.** The levels G_s must not depend on beta except through s/l_0.
**Threshold.** Suppose a cell of side s has S_s > G with probability about e^(-b(s) G) (C at every scale; F33 proves only some rate c_0 b with small c_0). Y contains (l_0/s)^4 cells, l_0/s ~ e^((3 pi^2/11) b(s)). So bad cells of side s are rare only if **G_s > G* = 12 pi^2/11 = 10.77**. This is necessary, not sufficient. (S_phys) below needs b(s)(G_s - G*) >= 10 log(L/delta) + C at every scale.
- Near l_0, b is of order 1, and with L >= 14 the levels must be about 27 or more. Only at the lattice scale, as beta grows, may G_s approach G*.
- **With one G for all scales the idea fails:** G would be at least about 27 and F16's checkerboard wall (cost 20 to 24 per 2^4 cell in the frozen layer) would be good. The first version missed this.
- With G_s falling towards G* at the cutoff, F16's lattice wall is bad for beta large. A similar wall built at scales near l_0 stays allowed. Whether it does harm there is part of (M_phys).
**Thermal part.** At the smallest scale the mean action of a 2^4 cell is about 72/beta: below 10.77 only for beta > 7, and rare excesses need beta above about 30 for a level near 18. **At beta 2.2 to 2.5 every typical exterior is bad** (mean about 33 to 41). The definition makes sense for beta_0 large only, and "good" in section 4 is nominal.

## 3. The mixing condition, exactly
Blocks Y of side l_0 = x_0/Lambda. V = cube of L^4 blocks. dV = blocks outside V that share a plaquette with it.
**(M_phys)** V is a union of L^4 grid blocks. There are x_0, L, levels G_s, delta > 0 and b_0 such that for all beta >= b_0 (all lattice spacings): for any two exteriors whose blocks in dV are good, equal modulo gauge except on A in dV, the two conditional Wilson laws in V have a coupling modulo gauge with
 E #(blocks of V in which they differ) <= sum over Y in A of k(Y), sum over dV of k(Y) <= (1 - delta) L^4.
**(S_phys)** There is r with L >= C r^5 such that from every exterior a block of V not within r of a bad block of dV is good except with probability eps <= c(delta/L)^10. All of r, x_0, L, delta, G_s independent of beta >= b_0.
By F36, (S_phys) + (M_phys) give a mass gap at least c delta Lambda/(x_0 L log(L/delta)), uniform in the lattice spacing (V as an implication, for the lattice theories; the continuum limit itself is a separate matter).
- "Differ" means total variation. It should be finite although a block has infinitely many modes in the limit, because both laws have the same local specification inside V, so their density ratio in a block depends only on the data at its boundary. (C)
- **Size of L.** Neighbours of a changed block always differ, so the sum of k is at least about 8 L^3 and L >= 14 in any case. If the field inside has mass m, a changed block spoils the inside up to depth z with sqrt(b(l_0) G) e^(-m z) ~ 1, and L must be about 8 (1 + 2z/l_0)^3 (1 + z/l_0) or more. Finite, but large.
- **Where the gap sits:** (corrected Dec 31, see F43 sections 2, 4 and 5) free Maxwell fails (S), since strong flux passes to any depth, and it fails (M) at every b for large L, through patches of side L^(2/3) (F43 Proposition 4). A change of the whole wall between two good constant fluxes F in different planes breaks (M) only when b F^2 is large; then almost all L^4 blocks differ (A = dV). A single changed block upsets at least c (b L)^(1/2) blocks in one joint coupling (the earlier "log L in total" counted block by block and was too small), and in the critical Ising model it is the single changes that show the missing gap. For other massless theories F36 says only that (S) or (M) must fail; two adjoint flavours stay a hypothesis (H2A).

## 4. A check of one known mechanism, and what it can say (N, f38/)
**Quantity.** Setup of F16. LOW = beta sum_y <Im H_b Im H_y> is a strict lower bound (up to Monte Carlo error) for D_V(b), the worst-case response, summed over links in V and modulo gauge, per unit rotation of one frozen link b on the cut. Tables give the mean over a link-disjoint subset of the cut links.
**LOW is not the quantity in (M_phys).** LOW is linear response to ONE LATTICE LINK, summed over LATTICE LINKS. (M_phys) changes a whole physical block of data and counts physical blocks in total variation.
- What LOW does show: the lattice criterion of F15 needs side at least 6 LOW. It is closed for a family of walls if 6 LOW stays above the side; for the good wall below 6 LOW / side falls, so these data do not close it.
- What it does not show: growth of LOW with beta does not by itself refute (M_phys). A change that stays within a fixed physical distance of the wall is allowed there however large LOW is. Refuting (M_phys) needs an influence whose RANGE does not stay bounded in physical units. The first version of this file said that growing LOW would make (M_phys) false; that was wrong.
- So this is a check on one known mechanism (F16's soft wall mode), not a test of (M_phys).

**Walls used.** Signs on the crossing links in the frozen layer. Cost = action of the frozen plaquettes in a 2^4 cell. *Dense good wall*: one flip per 2 x 2 square of the frozen layer, none in the next layer, cost 10. *Checkerboard* (F16): cost 20 on a flat face. "Good" means only: cost at most 10.77 at s = 2. On larger scales the exact sign pattern is a critical point of the flow and is not good (S_4 = 40); a small perturbation relaxes it (referee: S_4 about .2 at link noise .05). Read the wall as slightly perturbed.

**At fixed physical side** (side times lattice spacing about 1 fm by the usual scale setting):
| beta, side | dense good wall | 6 LOW / side | checkerboard (bad) | 6 LOW / side |
|---|---|---|---|---|
| 2.2, 5 | .87 | 1.04 | 2.31 | 2.8 |
| 2.3, 6 | 1.11 | 1.11 | 3.83 | 3.8 |
| 2.4, 8 | 1.27(2) | .95 | 7.7(1) | 5.8 |
| 2.5, 12 | 1.45(5) | .73 | 20(4), not settled | 10 |
(2.4 checkerboard: referee's value from cold and random starts, 7.4 to 8.0; F16 had 7.35. My first runs gave 6.5(4), too low, so errors of short checkerboard runs were underestimated. The referee reproduced the dense wall: .88, 1.26 to 1.28, 1.48(7).)
So for the good wall LOW rises slowly, more slowly than the side; for the bad wall it outruns the side.
**Finite size** at beta 2.4, dense good wall, sides 4, 6, 8, 10, 12: 1.09, 1.23, 1.27, 1.37(7), 1.38(8) (referee at 12: 1.28(4)). Compatible with saturation or with a slow logarithm; not decided.
**Settling.** Starts are random, burn-in is one fifth of the run. At 2.5, side 12, 400 sweeps gave 1.30(7), 1600 sweeps 1.45(5): short runs may read low, so the values are if anything too small. Two seeds each; the two checkerboard runs at 2.5 differ (23.8, 16.9).
**Search for the worst good wall** (climb2.py: sign flips of the frozen layer, cost at most 10.77 in every 2 x 2 square, every gain confirmed; 80 to 780 trials):
| beta | side | start | best found | regular dense wall, same side |
|---|---|---|---|---|
| 2.2 | 3 | .72 | 1.01 | |
| 2.4 | 3 | .85 | 1.13 | |
| 2.7 | 3 | 1.00 | 1.58 | |
| 2.3 | 4 | .85 | .94 | |
| 2.4 | 4 | .78 | .82 | 1.09 |
| 2.7 | 4 | .87 | .98 | |
| 2.4 | 5 | .96, .98 | .98, .99 | |
The search is weak: at side 4 it stays below the regular wall. It is no evidence that good walls are harmless. A search with rotations, several layers and sides 6 to 8 is a larger job.
**Older table** (random and f = 1/8 walls at sides 3 to 8, beta 2.4 to 4.0; f38/wall.txt, wall2.txt): f = 1/8 repeated outwards costs 12, slightly above threshold; LOW .90, 1.03, 1.41 at side 8, beta 2.4, 2.7, 4.0. Not at fixed physical side; at 2.7 and 4.0 the box is far smaller than the correlation length, so the rise there says nothing about the limit.

**Result: nothing killed, nothing confirmed, and this test could not have killed (M_phys).** F16's soft mode is absent or weak for the good walls tried.

## 5. Next test
A quantity closer to (M_phys): change ALL data of a wall patch of fixed physical size between two good choices, and measure how the change of block observables (smoothed action and its density at depth z, all modulo gauge) falls off with z in physical units, at beta 2.3, 2.4, 2.5 with side and patch fixed in fm. (M_phys) is in trouble if the range grows in physical units for good walls. A patch change shows a massless mode only as a power law, so also change the WHOLE wall between two good constant fluxes and look at the middle of V. (+F and -F are gauge equivalent in SU(2); use planes 01 and 23, or self-dual and anti-self-dual. Done in F39: undecided.)
