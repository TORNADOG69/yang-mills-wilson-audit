# F49. What one doubling step needs, and what we have of it
Lane F, Dec 31 2026. Labels V, C, OPEN. Not a gap proof, no runs. Used: F47, F48 (STEP), F29 to F34 (one smoothed step), M98 Lemma BI, M103 ((UVz), (IRz')), M143 (stability of a seed), Theorem B (i).

**Verdict.**
1. **Nothing we have proved gives one step of the needed size.** At strong coupling the proofs cover a bounded range of beta (points up to .62), so our lower bound on b(n) stops growing there. At weak coupling F31 gives the right change of stiffness for ONE blocking by L <= beta^c, but no information about boxes as large as the correlation length.
2. **At large n the missing link is not gap-strength in form (C): its analogue is expected in gapless theories too.** It is an ultraviolet statement: two trajectories of blocked actions, started at beta and at about beta - (11/(3 pi^2)) log L, come together, with errors that can be summed. Size: Balaban's programme with control of differences.
3. **The gap-strength sits in one place, a seed at one large beta (SEED0), but not all the difficulty does.** SEED0 alone gives a gap on one interval of beta only. The ultraviolet part is free of the crossover only if the stiffness b_* at which the two trajectories are compared is large and fixed first. This is M103's splitting, (UVz) and (IRz'), in step form.
F47 and F48 do not remove SEED0; they say what carries it from one beta to all larger ones.

## 1. Strong coupling: a finite start (a)
Known seeds: beta = .5, .6, .62 on the box 3^3 x 2 (Dot, audited M137, Lane B), each at one beta; the cluster expansion for small beta; beta up to 1 only conditionally (M200 to M216). For beta in a proved range the box needed is bounded, so larger n add nothing to what is proved. (Isolated points do not bound b(n) by themselves, since b(n) asks for all smaller beta.) **No step of fixed size beyond the range is known.** From .62 to 2.3, where scaling begins, the correlation length grows by a factor of about 4 to 6 (C, from string tension values), two or three doublings. They are the crossover.

## 2. Weak coupling: from F31 to a step (b)
**The exact link (V, Lemma BI).** Let S_beta^(k) be the exact blocked action after k smoothed steps of side L (F29; the block variable has a normalised product density, so constants per cell cancel). Then for tori of side L^k n' and the matching ones used in the seed
 **z(L^k n', beta) = z[ S_beta^(k) ](n').** No approximation, no exterior.
So a step from n to L n at large n is the comparison, on the SAME coarse torus, of
 S_beta^(k+1) with S_beta'^(k), beta' = beta - (11/(3 pi^2)) log L + ...
This is where F31 enters: it computes the stiffness of S_beta^(1) as beta - (11/(3 pi^2)) log L + O(1) (given input I).
**What is missing, in order.**
 1. *The constant.* The O(1) in F31 is bounded, not shown to converge as L grows or to be the same for the two actions. With O(1) errors and L a large constant one gets at best a rate (1 + small) 3 pi^2/11, not the exact one. Convergence of a one-loop constant: expected routine (C).
 2. *All fields, not only V near 1.* F31 is the second derivative at V = 1. z needs the partition function: all V, with large fields. OPEN after the first step.
 3. *The size of the box.* After one step the coarse torus still has side n' of order e^(c beta). F31 bounds second derivatives at V = 1 with errors that are a power of 1/beta; used directly they cost n'^4 times a power of 1/beta (heuristic). To do better a SPEED-type bound along the interpolation between the two actions, |2<D>_(n') - <D>_(2n')| <= C (size of D) z w for the remainder D, would be enough. **So one step of F31 plus perturbation theory in the large box does not work as it stands (C).**
 4. *Hence repeated steps.* Block both theories down to a fixed large stiffness b_* (the stiffness of the kernel must follow the running one, or the actions need not converge). There n' is a fixed number n_*, and M143 says that a seed survives a change of the action by a fixed amount per cell (about its margin divided by the number of cells). Item 3 disappears. What is needed is that the two trajectories are close at b_*.
**(TRAJ)** Fix b_* large, then n_* (about the correlation length at b_*), then k_0. For every beta >= beta_1 there is beta' with
 beta - beta' = (11/(3 pi^2)) [ log L + (51/121) log(beta/beta') ] + eps_k,
 and on the coarse tori of the seed with side n_* the actions S_beta^(k+1) and S_beta'^(k), k >= k_0 chosen so that the stiffness is about b_*, have |difference of log Z after removing a constant per cell| <= rho_k. eps_k and rho_k summable; k falls by one per step.
 By the exact link this says |z(L^(k+1) n_*, beta) - z(L^k n_*, beta')| <= 3 rho_k: it is (UVz) with a rate. It is purely ultraviolet only if b_* is large and closeness is proved per cell (then |change of z| <= 32 n_*^4 times the error per cell, n_* fixed).
**(SEED0)** z(n_1, beta) <= .022 - 3 (sum of rho_k over k >= k_0) for all beta in I_1 = [beta_1, beta_1 + C log L], n_1 = L^(k_0) n_*.
**Theorem (V, given TRAJ and SEED0).** m(beta) >= c Lambda(beta) for all beta >= beta_1.
*Proof.* Go from beta down to I_1 by beta -> beta'. Each step divides the box by L, multiplies Lambda by L up to e^(C eps_k), and changes z by at most 3 rho_k. So z(L^j n_1, beta) <= .022 with L^j of order 1/Lambda(beta). Theorem B (i). []

## 3. Which part is gap-strength?
| | TRAJ | SEED0 |
|---|---|---|
| free Maxwell, compact U(1) at weak coupling | analogue expected with 0 in place of 11/(3 pi^2): beta never comes down (C) | fails (z >= 1.8, M112) |
| two massless adjoint flavours | analogue expected with its own coefficient, with fermions in the class (C) | fails if massless |
| end point of the mixed action | not at weak coupling; TRAJ says nothing | fails at the end point (C) |
| pure SU(2) | expected (C) | expected (C); size n_1 of order e^(3 pi^2 beta_1/11) |
 - **The analogue of TRAJ is expected in gapless theories, so its form is not gap-strength (C).** It is hard for another reason: F34's list, items 1 to 6, for all steps between beta and b_*, and for the difference of two trajectories, which should shrink by L^(-2) per step (irrelevant terms).
 - **SEED0 is a single inequality for one finite-dimensional integral per beta, on one interval of beta.** It is the gap-bearing input. With the constants of our proofs beta_1 is astronomically large, so it is not a computation anyone can do. If TRAJ could start at b_* about 2.3 to 2.5, the box would be n_1 of about 6 to 12, side 2n_1, but then TRAJ itself contains crossover. A spectral model crosses .022 at box side about 2.1/sqrt(sigma) (C, M103, M124; z itself has not been measured there), and no method proves it: a rigorous version is far beyond the 3^3 x 2 box at beta .62.
 - TRAJ is close to M103's (UVz) with a rate; SEED0 to (IRz'). **The step form is thus not a new reduction. It is a cleaner reading of the old one:** at weak coupling the speed limit is mostly an ultraviolet problem; in the crossover it bears the gap.

## 4. Ranking of the open targets (judgement, C)
| target | bears the gap? | stronger than needed? | status |
|---|---|---|---|
| SEED0 / (IRz') / STEP through the crossover | **yes** | not known | no method; one box. From .62 to 2.3 two or three doublings, but up to a large beta_1 about 3 pi^2 (beta_1 - 2.3)/(11 log 2) more |
| TRAJ / (UVz) | no | no | method known in kind (Balaban), very large; first step done here (F31, given input I) |
| SPEED at every beta (F47) | yes | yes | OPEN |
| (S') + (M'), every exterior forgotten (F45, F46) | yes | yes, much | OPEN; false in Z2 gauge theory |
| strong coupling up to beta = 1 (M200 to M216) | no (finite start) | - | conditional; shortens the crossover by about .4 in beta |
**Recommendation.** Stop looking for a step at large n as if it were the gap. Two honest lines remain.
 (i) *The crossover:* steps between the proved range and the start of scaling, two or three doublings. This is a finite problem only if TRAJ can start near 2.3. It needs a bound that uses a seed at box n and beta as input and gives a seed at box 2n and beta + step.
 (ii) *Item 1 of section 2,* expected provable, not gap-bearing.

## 5. How far a seed extends by itself
At fixed beta z(2n) <= 43 z(n)^2 (Dot). At the threshold z(n) = .022 this gives .0208, about 5 percent of room; with z(n) = .01 the next boxes have .0043 and .0008. Raising beta at box N costs at most dz/dbeta = I_N(beta) <= C N^4 (trivial).
**So the set of beta with a seed is open (V: continuity, and one doubling at equality), and a seed extends a little.** But each move uses up the room at its size and the box must be doubled before the next one. The total extension by this method is at most of order n_0^(-4): it converges. **To go on without end one needs a better a priori bound on I_N for boxes that are already seeds.** SPEED (of order z w) is enough; weaker bounds may be: over one doubling the integral of I_N/(z w) only has to stay bounded while beta moves by a fixed amount.
**Next piece:** the best bound on I_N that follows from a seed at N and 2N alone (spectral bound on the excess of the plaquette sum in light states). Test it against a first order transition, where the excess is of order N^3.

*Status:* one referee pass, ten corrections applied (among them a sign in the two-loop term and the order in which b_*, n_*, k_0 are fixed).
