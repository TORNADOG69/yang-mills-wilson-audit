# F39. Whole-wall test of the mixing condition: design
**READ SECTION 11 FIRST. One hostile referee pass, Dec 31: code and inequality upheld, reading broken. Most of the fall reported in sections 7 and 10 is a classical effect. Final verdict: this kind of test cannot decide (M_phys). No evidence for or against.**
Lane F, Dec 30 2026. Design written before the main runs, but AFTER a small pilot at beta 2.3 (f39/pilot.txt), so the rules are not blind to that beta. Labels V, N, C, OPEN as before. Not a gap proof.

## 1. What is compared
V = box of side L (interior vertices), shell frozen.
- Exterior A: constant abelian flux in the 01 plane, U_1(x) = exp(i sigma_3 theta x_0/2), all other links 1.
- Exterior B: the same with planes 01 and 23 exchanged. (Flux +F against -F would be useless in SU(2): the two are gauge equivalent by i sigma_2.)
Both have the same action density theta^2/8 per site in the 01 (or 23) plaquettes. With F = theta/a^2 fixed in physical units they are good on every scale s where (F s^2)^2/8 <= G_s.

## 2. Measured quantity
f = average over plaquettes at depth z (distance to the shell) of (1/2 tr U_23 - 1/2 tr U_01). By the exchange symmetry E_B f = -E_A f exactly.
 **D(z) = E_A f / (1 - cos(theta/2))**, equal to 1 for the classical field.
Also: the same average over a central cube of side h = L/3, with mean m and variance sigma^2.

## 3. Relation to (M_phys), and from which side (V)
For any coupling modulo gauge of the two laws, P(they differ in a block) >= TV of the two block laws, and TV >= m^2/(m^2 + sigma^2).
(Proof: 2m = int f (p - q) <= (int f^2 |p - q|)^(1/2) (int |p - q|)^(1/2) <= (2(sigma^2 + m^2))^(1/2) (2 TV)^(1/2).)
So with A = all of dV, the sum of k(Y) over dV is at least the sum over blocks of m^2/(m^2 + sigma^2). **This is a LOWER bound on what (M_phys) wants small. It can refute, never confirm.**
Weakness: the bound uses unsmoothed plaquettes, whose noise grows like a^(-4). At fixed physical size it goes to 0 with the spacing even for Maxwell. So the bound itself is only useful at fixed beta with growing side; at fixed physical size the comparison is made with D(z), which has no such factor but is not itself a bound on TV.

## 4. Control
Free Maxwell: the constant flux solves the field equation, so the law with exterior A is a shift of the zero-flux law and D(z) = 1 at every depth and side (V). Compact U(1) in its massless phase (beta 1.2 and 2.0): D(z) should stay near a constant below or at 1 as the side grows, and the central TV bound should tend to 1. **If U(1) does not trigger the kill rule, the test is void.**

## 5. Rules, fixed now
Scale setting (rough, G): a = .21, .165, .12, .085 fm at beta 2.2, 2.3, 2.4, 2.5. theta = .4 (a/.165)^2.
- **K1 (fixed beta, growing side):** if at beta 2.3 or 2.4 D at the centre does not fall when the side goes from about 1 to about 1.6 fm (change less than 2 standard errors, with D above .2), SU(2) behaves like U(1) in this window: kill at that scale.
- **K2 (fixed physical side, about 1 fm):** compare D at physical depth .33 fm (linear interpolation in z). If it rises at each step of beta 2.2, 2.3, 2.4, 2.5 and by more than 3 standard errors in total, and also from 2.4 to 2.5 alone by more than 2, the range grows in physical units: (M_phys) in trouble.
- **Pass** = neither triggers. Meaning only: not killed by this pair of exteriors in this window.
- **Void** if U(1) does not trigger K1, or random and background starts disagree by more than 3 standard errors.
## 6. Runs (resumable: one line per job, f39/jobs-*.txt; one minute each on one core)
beta 2.3: sides 6, 8, 10, 12. beta 2.4: sides 8, 10, 13. beta 2.2: side 5. beta 2.5: side 12. U(1) beta 1.2 and 2.0: sides 6, 8, 10. Two seeds, one random start and one background start each.
**Amendment, before any main run:** theta = .8 (a/.165)^2 instead of .4, because the signal at beta 2.5 would otherwise drown in noise. Cells of side .5 fm then carry classical action (F s^2)^2/8 = 6.7, still below 10.77, so the exteriors are good on scales up to about .55 fm for any allowed G_s.

## 7. Results (N; not refereed)
**U(1) control.** D at the centre (central cube), beta 2.0:
| theta | side | background start | random start |
|---|---|---|---|
| .8 | 6 | .96 | .96 |
| .8 | 10 | .96 | **.08** |
| .4 | 10 | .97 | .96 |
At theta = .8, side 10, the two starts disagree, so **the main runs of K1 at beta 2.3 (theta = .8) are VOID by section 5.** Likely reason (C): in a strong field compact U(1) can shed flux through magnetic monopoles near the wall. The gain grows like L^4, the cost like L^3, so for any fixed theta this wins at large side. Noncompact Maxwell cannot do it.
**Consequence: a falling D is not evidence for a gap.** It can come from charges or monopoles at the wall in a massless theory. Two massless adjoint flavours would probably pass this test too (C). It is a one-sided test.
**K1 at theta = .4, beta 2.3** (exploratory: pilot data, seen before the rule; control valid at this theta; SU(2) runs are the pilot):
| side | fm | D depth 1 | 2 | 3 |
|---|---|---|---|---|
| 6 | 1.0 | .494(5) | .330(12) | .17(6) |
| 8 | 1.3 | .396(3) | .200(6) | .070(14) |
| 10 | 1.65 | .330(3) | .155(5) | .052(9) |
SU(2) falls at every depth, U(1) stays at .95. K1 not triggered. Only the side 8 value has both kinds of start (they agree). The pilot was seen before the rule was written.
beta 2.4, theta = .423, sides 8, 10, 13: depth 2 .226(4), .171(6), .133(3); depth 3 .100(8), .058(9), .035(6). Both starts agree. K1 not triggered.
**K2, about 1 fm, D at .33 fm** (field fixed in physical units):
| beta | 2.2 | 2.3 | 2.4 | 2.5 |
|---|---|---|---|---|
| D(.33 fm) | .139(1) | .119(2) | .132(6) | .121(17) |
No rise: the reach of the wall is constant in physical units within errors. K2 not triggered. Two of the four points (2.2, 2.3) sit at strong lattice field; U(1) at theta = .8, side 6 was stable, theta = 1.3 was not controlled, so the 2.2 point is uncontrolled. Systematic errors (interpolation, rough scale) exceed the quoted ones.
**The bound itself.** m^2/(m^2 + sigma^2) on the central cube is below .02 for SU(2) everywhere and .37 to .87 for stable U(1). So it says nothing against (M_phys) for SU(2).
**Weaker fields reach deeper:** at beta 2.3, side 10, depth 2, D = .063 at theta = .8 and .155 at theta = .4. The dangerous exteriors are weak ones on large sides, not strong ones.

## 8. Verdict
**(M_phys) is not killed by this pair of exteriors at beta 2.2 to 2.5. No confirmation, no gap evidence.** One part (beta 2.3 at theta = .8) is void.
Next: weak field (theta .1 to .2 at beta 2.3) with a smoothed observable, sides 6 to 12, U(1) next to it. That is where a massless response would show and where wall screening is switched off.

## 9. Weak-field version: design and rules (written before its main runs, after trial runs of under 20 seconds)
**Observable.** The links of a central cube of side h are copied and smoothed by nf Euler flow steps of 1/16 using only plaquettes INSIDE the cube; f = cube average of (1/2 tr U_23 - 1/2 tr U_01). R = E_A f divided by f of the classical flux field smoothed the same way. R = 1 for free Maxwell (V, small field). TV of the two laws of the cube >= m^2/(m^2 + sigma^2) as in section 3, valid because f depends on the cube's own field only.
**Trap avoided:** smoothing the whole box with the wall held fixed pulls every field towards the classical flux, whatever the measure does. A trial with it (f39/weak.cpp) gave D near 1 at side 6 and near .5 at side 10 for SU(2); that is wall data leaking in, not a signal. Not used.
**K1w (beta 2.3, h = 3, nf = 8, theta = .2 and .4, sides 6, 8, 10, 12):** kill at that theta if R at side 12 is above .2 and not lower than R at side 6 by 3 standard errors.
**K2w (side about 1.3 fm, cube about .5 fm, field and smoothing radius fixed in physical units):** beta 2.3 L 8 h 3 nf 8; beta 2.4 L 11 h 4 nf 15; beta 2.5 L 15 h 6 nf 30; theta .4, .2116, .1061. Trouble if R rises at both steps and by more than 3 standard errors in total.
**Control:** U(1) beta 2.0, same L, h, nf, theta, both starts: they must agree within 3 standard errors and R at side 12 must be above .8. If not, void at that theta.

## 10. Weak-field results (N; not refereed)
**Control, U(1) beta 2.0:** R = 1.00(3) (theta .4, side 12), 1.07(3) (.2, 12), 1.02(2) (.2116, 11), 1.04(6) (.1061, 15). Starts agree within 3 standard errors (worst: 2.8 at side 11). Valid.
**K1w, SU(2) beta 2.3, central cube of side 3 (about .5 fm):**
| side (fm) | 6 (1.0) | 8 (1.3) | 10 (1.65) | 12 (2.0) |
|---|---|---|---|---|
| R, theta .4 | .736(11) | .117(13) | .065(19) | .010(23) |
| R, theta .2 | 1.07(3) | .55(5) | -.02(10) | .10(8) |
Not triggered at either field. The weaker field reaches deeper, as expected, and is within errors of 0 at sides 10 and 12 (errors .10 and .08).
**K2w, cube about .5 fm, side about 1.3 fm, field fixed in physical units:**
| beta, side, cube | fm | wall to cube, fm | R |
|---|---|---|---|
| 2.3, 8, 3 | 1.32 | .50 | .117(13) |
| 2.4, 11, 4 | 1.32 | .48 | .157(22) |
| 2.5, 15, 6 | 1.28 | .43 | .167(37) |
Rises at both steps but only by 1.3 standard errors in total: **not triggered, and not a clean pass either.** The cube at 2.5 is also about 15 percent closer to the wall, which pushes R up.
Extra set near 1 fm (added before it was run, not part of the rule): 2.3, side 6: .736(11); 2.4, side 9: .503(21); 2.5, side 13: .434(46), sides .99, 1.08, 1.11 fm. No rise.
**The rigorous side:** estimated lower bounds on TV of the cube: near 1 fm .26, .12, .12 at beta 2.3, 2.4, 2.5; at 1.3 fm .008, .013, .023(10); at theta .4, side 10, .002(1) with R 3.4 standard errors from 0. (Single-run values in the files are biased upwards by noise.) For U(1) .43 to .78 at every side.
**Verdict: (M_phys) is not killed by weak or strong constant flux at beta 2.2 to 2.5. Not evidence for a gap** (section 7).

## 11. After the referee (Dec 31): what the test really measured
**a. Nearly classical SU(2) shows the same fall (N, referee, rechecked by me).** Same box, same observable, beta 200:
| theta, side | theta (L+1)^2 | R at beta 200 | R at beta 2.3 | U(1) |
|---|---|---|---|---|
| .2, 6 | 9.8 | 1.000(5) | 1.07(3) | |
| .2, 8 | 16.2 | .997(6), .999(3) | .55(5) | |
| .4, 6 | 19.6 | .994(3), .992(1) | .736(11) | |
| .4, 8 | 32.4 | .035(1), .217(1) | .117(13) | |
| .4, 12 | 67.6 | | .010(23) | 1.00(3) |
(The two values at .4, side 8 are different runs that stay in different states; the background start decays either way.) A constant abelian flux is classically unstable in SU(2) once theta (L+1)^2 passes about 20 to 30: charged gluons, F3's threshold. U(1) has no charged modes, so it cannot control for this.
So K1, K2, K2w, and K1w at theta .4 are **uninformative**: all their large sides lie beyond the instability. Only theta .2, side 8 and theta .4, side 6 show a reduction that is not classical.
**b. K1 and K2 are alarms, not kills.** Refuting (M_phys) needs the block TV averaged over V to exceed 1 - delta, with L >= 14 blocks. No run here has more than 4 blocks across. Even U(1)'s .43 to .78 would not do it.
**c. K2w at matched wall distance** (.425 fm, referee's interpolation): .26, .27, .17. No rise, but only a doubling would have been seen.
**d. A better pair: self-dual against anti-self-dual flux** (theta in 01, +theta or -theta in 23; exactly related by a reflection; observable: smoothed clover charge density in the cube; f39/sdual.cpp). Classically it survives to larger fields. R, both signs pooled:
| beta | side | box, fm | R |
|---|---|---|---|
| 200 | 6, 8, 10 | | 1.002(1), .896(9), .03(2) |
| 2.3 | 4 | .66 | 1.57(1) |
| 2.3 | 6 | 1.0 | .030(15) |
| 2.3 | 8, 10 | 1.3, 1.65 | .04(2), .02(3) |
| 2.6 | 6 | about .4 | -.04(6) |
| 3.0 | 6 | about .1 | .00(17) |
| 5.0 | 6 | tiny | 1.10(1) |
At beta 2.3 nothing reaches the centre at 1 fm, where the classical field does. **But the same loss happens at beta 2.6 and 3.0, in boxes far smaller than any confinement scale** (one seed each). So it is ordinary quantum fluctuation tipping an almost unstable flux, not a mass gap.
**e. Lesson (corrected the same morning; the first version said strong walls are harmless and proposed to prove it).**
- **Already proved (V, F2 Theorems 1 and 2 with F5 Lemma 1, Dec 28):** for every wall of a box of half side n <= beta^(1/4), the action of the inner half is <= C except with probability C e^(-c beta). The classical flux has inner action of order F^2 n^4. So a wall flux with F n^2 >= C' is cut down to bounded strength inside, in SU(2) and not in U(1) (F2 Prop. 3). Nothing new is left to prove there.
- **That is screening, not mixing.** Cut down does not mean forgotten: at beta 200, theta .4, side 8, R is .22 but the bound on TV is still .99 (one run, background start). What is left inside has action of order 1 and is seen as sharply as the coupling allows (F5: memory up to depth beta^(1/4)). So strong walls are NOT harmless for (M_phys) while the coupling at the scale of V is weak.
- **What remains (C):** after screening, every wall leaves a field of action at most a constant on the scale of V. (M_phys) asks that such fields cannot be told apart, which needs b(V) of order 1 at a physical scale. That is the known hard core.

## 12. Final verdict
**Undecided. (M_phys) is neither killed nor supported by any of these runs.** This route of testing is closed at small sides: a deciding run needs L >= 14 blocks.
