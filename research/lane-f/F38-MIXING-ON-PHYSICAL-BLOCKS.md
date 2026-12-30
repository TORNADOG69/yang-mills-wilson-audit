# F38. Screening beyond the smallest scale, the mixing condition on physical blocks, and a test that could have killed it
Lane F, Dec 30 2026. Labels: V proved, N numerical, C conditional or believed, OPEN. **Not a gap proof. Not refereed.** Continues F36, F37.

## 1. Can screening hold beyond the smallest scale? (C)
- **My method cannot (V, F5 section 6 and F32).** F2, F5 and F37 bound the total action. In a cube of side n the fluctuations alone give n^4/beta. Beyond n ~ beta^(1/4) this hides the classical field. A proof on larger scales needs the small scales integrated out first.
- **The statement is not obstructed at tree level (C).** At a scale s let F be the coarse field strength and b(s) the running stiffness. Fields with F s^2 much larger than 1 relax inwards (F2's mechanism, now for the blocked field). Fields with F s^2 below about 7 (F3, constant abelian field) pass through unchanged. But on the next scale 2s the same field has F (2s)^2 = 4 F s^2, and is caught there. So from an arbitrary exterior one expects, at depth of order s, F s^2 <= C on every scale s: action per block bounded by a constant G on every scale, not by the typical 1/b(s).
- On scales with b(s) large this still allows exteriors much stronger than typical. At the physical scale, b of order 1, "bounded" and "typical" are the same order. That is why the criterion can only close there.
- In U(1) the threshold is not there: constant flux of any size below the lattice scale passes on all scales.
- **Verdict:** no obstruction found; the proof is a weak-coupling multiscale construction (OPEN), not an extension of F37.

## 2. The right notion of good (definition, C for its use)
Block Y of physical side l_0. For each dyadic s from a few lattice units to l_0 let S_s(y) be the action, in cells y of side s, of the field smoothed over time s^2/16 (F33); at the smallest s the plain action.
 **Y is good if S_s(y) <= G for every s and every cell y of side s in Y.**
**Threshold.** A cell of side s has S_s > G with probability about e^(-b(s) G) (F33 for s <= beta^c, C beyond), and Y contains (l_0/s)^4 such cells, with l_0/s ~ e^((3 pi^2/11) b(s)). So good blocks are typical exactly when
 **G > G* = 12 pi^2/11 = 10.77**, the same number on every scale (one-loop, C).
For comparison, an instanton has action 2 pi^2 = 19.74 in these units, a half instanton (F3's bad exterior) 9.87: the latter is good. It is allowed and only shifts the inside by a bounded amount (C).
**F16's wall is bad for this notion.** Checkerboard signs on a hyperplane give action 24 in every 2^4 cell that the wall cuts, against 10.77. A density f of flipped links gives 96 f(1 - f), so at most f = .128 passes.

## 3. The mixing condition, exactly
Blocks Y of side l_0 = x_0/Lambda. V = cube of L^4 blocks, for every offset. dV = blocks outside V that share a plaquette with it.
**(M_phys)** There are x_0, L, G > G*, delta > 0 and b_0 such that for all beta >= b_0 (all lattice spacings): for any two exteriors whose blocks in dV are good, equal modulo gauge except on A in dV, the two conditional Wilson laws in V have a coupling modulo gauge with
 E #(blocks of V in which they differ) <= sum over Y in A of k(Y), sum over dV of k(Y) <= (1 - delta)(L - 1)^4.
**(S_phys)** From every exterior, a block of V not within r of a bad block of dV is good except with probability eps <= c(delta/L)^10, same x_0, G for all beta >= b_0.
By F36, (S_phys) + (M_phys) give a mass gap at least c delta Lambda/(x_0 L log(L/delta)), uniform in the lattice spacing (V as an implication, for the lattice theories; the continuum limit itself is a separate matter).
- "Differ" means total variation. It is finite although a block has infinitely many modes in the limit: deep inside V only smooth shifts are left, and the block touching dV may simply be counted as different. (C)
- **Size of L.** If the field inside has mass m, a changed block spoils the inside up to depth z with sqrt(b G) e^(-m z) ~ 1. So L must be about 8 (1 + z/l_0)^4 or more. Finite, but large.
- **Where the gap sits:** free Maxwell and any theory with massless modes have k(Y) summing to at least a constant times L^4 for every L. Two adjoint flavours: expected the same (hypothesis H2A).

## 4. A test that could have killed it (N, f38/)
If a wall made only of GOOD data already had F16's growing influence, (M_phys) would be false. Setup of F16 (LOW, a strict lower bound on the influence of one wall link, averaged over the cut), with other sign patterns on the wall. Side needed is at least 6 LOW.
| beta | wall pattern | side 3 | 4 | 6 | 8 |
|---|---|---|---|---|---|
| 2.4 | checkerboard, f = 1/2 (F16) | 2.30 | 3.59 | 6.04 | 7.35 |
| 2.4 | random, f = 1/2 (two samples) | 1.60, 2.25 | 2.92, 2.40 | 4.27, 4.60 | |
| 2.4 | random, f = .3 | .89, 1.55 | 1.52, 1.70 | 1.28, 1.79 | |
| 2.4 | random, f = .1 | .57, .57 | .67, .76 | .69, .79 | |
| 2.4 | one flip per 2^3 cell, f = 1/8 | | .75 | .85 | .90 |
| 2.4 | none | .50 | .55 | .61 | |
| 2.7 | random, f = 1/2 | 2.25, 3.48 | 5.13, 4.09 | 10.4, 9.6 | |
| 2.7 | random, f = .1 | .61, .60 | .84, .73 | .76, .86 | |
| 2.7 | f = 1/8 | | .83 | .96 | 1.03 |
| 4.0 | checkerboard | | 23.2 | 60.4 | |
| 4.0 | f = 1/8 | | 1.06 | 1.26 | 1.41 |
(f near .1 is the roughness of a thermal field at beta 2.4 to 2.7: 1 - 4 f(1 - f) equals the mean plaquette .63 to .68.)
**Result: not killed.** Just below the threshold (f = 1/8) the influence stays near 1 and grows slowly, while the frustrated wall grows without visible bound. Reason: the soft mode needs the couplings across the wall to cancel, which needs f = 1/2, that is action 24 per 2^4 cell; with f = 1/8 three quarters of the tie between the halves survive.
Limits: one family of walls, one observable (a lower bound), lattice scale only, no search for the worst good wall. The slow growth at beta 4 is what a nearly massless field gives; it is not a sign of a mass.

## 5. Next test, sharper
Search for the worst GOOD wall (F16's climbing, with the constraint S <= G in every 2^4 cell) at beta 2.4 and 2.7, side 4 to 6. If the best influence still grows with beta at fixed physical side, (M_phys) with this notion of good is dead.
