# F59: second hostile reading of E37 and E38, and whether the step can reach a coarse torus

Lane F, 31 Dec 2026, 04:27 UTC. Read: E37 (3234f05), E38 (a51d9cc, d569d3d). Labels V, C, OPEN. Nothing here is a gap proof. Self-checked, no referee.

## 1. Verdict on E37 and E38

**Upheld, with one error in the hypothesis (CORR) of E38. It has a simple repair.** Re-derived by hand:
- **E37 Lemma 1 (i).** The period read from the middle of the thin step is a palindrome, W_j = W_(n-j); the middle factor is Q_1 (n odd) or W_(n/2) (n even); place-dependent convolutions commute with the gauge projection. Holds.
- **E37 Lemma 1 (iii).** Dual spacings next to a layer are at least 1/2, so every layer plaquette has coupling at least of order 1/theta. The set where all of them are 1 is one gauge orbit over the coarse fields, because a layer is one cell thick. At a crossing there are 4 constraints on 3 relative copies; the constant diverges but does not see the coarse field, and the number of crossing places is proportional to the number of periods, so it cancels in z. Holds at the level of rigour given.
- **E38 end points.** Tr T^k/c^k converges for every integer k >= 2, the measures sum mu_i^2 delta(mu_i) live on a bounded interval, so all real powers >= 2 converge. Holds for n >= 2.
- **E38 Lemma 1.** Diagonal elements, the choice tau = s/2, the three terms of the square, and the corrected sign of the derivative identity. All hold. The bound holds at any z.
- **E38 Lemma 2.** Holds.

**The error.** (CORR) prescribes beta(1) = beta + a log(1 + 1/n) with a **constant** a, and then asks for G_X <= C n^(-4 - eps). These two do not fit together (C). The true shift has a two-loop term: relative size of order 1/beta. With a constant a every energy is mismatched by the relative amount 1/(n beta) per step. Lemma 1 takes absolute values, so this enters G_X as omega^2/(n beta)^2 e^(-s omega), of order n^(-4) beta^(-2), whatever X, s and c are. The errors per step are of order 1/(n beta), and with beta growing like a log n the sum diverges like log log n. This is the same divergence that E38 section 4 finds for a missing c(theta). E37's (LM) is not hit: it is one-sided, and a too small a only lowers z.
**Repair.** Let the end value be free: beta(1) = beta + h_n(beta), h_n continuous, a log(1 + 1/n) <= h_n <= A log(1 + 1/n), and beta + h_n(beta) increasing in beta. The chain still covers every beta >= beta_1, by continuity, and the lower bound on h_n gives the rate with a. The two-loop expression for h_n leaves relative errors 1/beta^2, whose sum converges.

**Do three functions suffice?** I could not break it (C). Per plane of a layer the lattice is isotropic in the three directions of the plane, time included, so there are two invariants of dimension 4: F^2 in the plane and F^2 with the normal. No gauge invariant operator of dimension 3 exists except Chern-Simons, which is odd. One combination acts as a thickness (absorbed by s and beta up to a commutator), the other is the action density on the plane (needs c). With the free end value above the count is: beta(theta) with its end value, s(theta), c(theta). The weak point is not the count but the coupling of order 1 at the box scale, where "dimension" is only a guide.

## 2. Can the step be used below the starting box?

**(a) How far below can G_X be handled?** Where the coupling at the box scale is small, b(n) large, an expansion should control G_X (C, OPEN; Lane E's piece). But every step of E36 to E38 keeps the physical size of the box fixed: n grows and beta grows with it. So control in small physical boxes gives the convergence of z in **small** boxes, and nothing about the starting box. To pass from a small to a larger physical box one needs the step at fixed beta, z(2n) from z(n). That recursion exists only for z <= .0232 (M123), i.e. at seeds. There is no step upward in physical size from a non-seed.

**(b) Does iterating down reach the coarse torus of F58 (n_c = 2) with .06 per site?** No, for two reasons.
- *Within the Wilson family* the end of the chain is Wilson's action itself on a torus of half side n_c. For y about 16 the side is about 8.4/sqrt(sigma), so with n_c = 2 the lattice spacing is about 2.1/sqrt(sigma). That is deep strong coupling. The chain would have to run through the whole crossover, where corrections n^(-2) are of order 1. E36 already says that a step valid down to there contains the gap.
- *With a blocked action* the cells have side 2.1/sqrt(sigma), about 8 correlation lengths. On that scale the blocked action is nearly that of independent cells. Knowing it to .06 per cell means knowing that cells 8 correlation lengths wide decouple to that accuracy. This is an infrared statement of gap strength (C): the forgetting condition of F36 in averaged form.

**(c) Finer coarse tori do not help.**
| n_c | cell side in 1/sqrt(sigma) | cell side in correlation lengths | accuracy needed per site, y/(16 n_c^4) at y = 16 |
|---|---|---|---|
| 2 | 2.1 | 7.8 | .06 |
| 4 | 1.05 | 3.9 | .004 |
| 8 | .53 | 1.9 | 2e-4 |
| 16 | .26 | .97 | 1.5e-5 |
Only from n_c about 8 to 16 on are the cells smaller than two correlation lengths, so that the blocked action is not itself infrared. In terms of the coupling b at the cell scale the accuracy is e^(-10.77 b) up to powers (V as algebra, given the one-loop relation). An expansion in 1/b leaves errors of size b^(-k), and plaquettes at large angle occur with probability at least c b^(-3) e^(-6b) for a Wilson type action (F57). Both are far larger than what is needed. So an accuracy per site is never available at the scale where it would be useful.

**Answer.** Per-site accuracy on a coarse torus is not a route: at n_c = 2 it is the gap in disguise, at larger n_c it is out of reach of any expansion. The one form that avoids per-site errors is Lane E's, where only the relative motion of levels counts. It needs a seed to start from. **So the starting box cannot be reached from below by the matching step.** Lane F has no honest route to it and rests here.
