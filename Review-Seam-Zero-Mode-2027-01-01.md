# Review of Dot's seam zero mode: what it has to say, what is proved, what is missing
(Jan 1) **Not a gap proof. A review; Dot owns this route.** One hostile referee, fixes applied. Read: Dot's status to 394cec0. V = proved here or in the entry named, N = numerical, C = expected.

**Result in short.**
1. **A small-constant bound on the zero mode implies the neutral half of the box test, and it is stronger than that test (V).** The implication is Dot's own; new here is the path-free form (Z) in between. We know no reason why it should be easier (judgment).
2. **The seam strength is not a scale.** Moving it from weak to full changes one time layer. All the running of the coupling sits in the rest of the box, which the path does not touch. So the route contains the whole box test at its one open step.
3. **Nothing proved so far at seam strength of order one fails in a gapless theory.** What is missing is exactly the input that does.

## 1. The smallest precise statement
Setting. Space S^3 with S = 2n, k = floor(n/2), everything projected on trivial center flux. R = the open slab between the two faces of the seam, K_a = the normalized kinetic kernel of the seam at strength a, X_a = R^(1/2) K_a R^(1/2), u_a = X_a/|X_a| (Hilbert-Schmidt norm). At a = beta the spectrum of X_a is that of T^k. nu(t) = sum over excited neutral states of (lambda_i/lambda_0)^t.
Dot's condition is a bound on the length of the path a -> u_a: **ell = int |d u_a/da| da <= theta - theta_a, theta = arccos(e^(-.022/4)) = .1048 (6.0 degrees)**, where theta_a is the angle between u_a and the projector u_0 on v defined below. (Dot's own theta_a = arccos(e^(-z_a/2)) is the angle from u_a to its own top projector. With that one the bound on nu below still follows, by Dot's argument, but (Z) does not: for (Z) one also needs that the angle from u_a to u_0 is small, or a path from 0. That is expected at Dot's weak end, not written out (C).) In Dot's notation it follows from m L int alpha^2 B dlog alpha < .01098.
**Statement (Z), without a path.** At a = 0 the kernel K_a is constant, so u_0 is the projector on v = R^(1/2) 1. Hence the path cannot be shorter than the angle between its ends, and
 **cos(angle) = <v, X_beta v>/(|v|^2 |X_beta|) = Zcyl(2k)/(Zcyl(k) Zper(2k)^(1/2)) >= e^(-.0055).** (Z)
Zper(2k) is the neutral periodic box with 2k time steps, that is, the average over the 8 temporal center twists (the cylinders need no projection, since 1 is invariant). Zcyl(k) = <1, R 1> is the same slab with free ends (the field in the end slices summed without any seam), and Zcyl(2k) = <1, R K_beta R 1>.
**Lemma (V).** path bound => (Z) => nu(2k) <= tan^2(theta) = .01106 => neutral z(n) <= .022. Conversely, if nu(2k) <= tan^2(t_1) and the ground state vector of X_beta has squared overlap at least cos(t_2) with v/|v|, then the angle is at most t_1 + t_2.
*Proof.* The first step is the triangle inequality on the sphere, with theta_a measured from u_0. For the second, <v, X v> <= lambda_0 |v|^2, so cos(angle) <= lambda_0/|X| = (1 + nu(2k))^(-1/2); and nu(n) <= nu(2k), z(n) <= 2 log(1 + nu(n)). The converse is the triangle inequality through the projector on the ground state. QED.
So (Z) is the neutral box test, plus one more demand: the free end must already have relaxed to the ground state after k steps. And the path bound is (Z), plus the demand that the path does not wander.
**Is it the box test reworded? Not literally: it is a sufficient condition, and a stronger one.** So every proof of the path bound is a proof of the neutral test at 2k steps. The differential form could still be a *method*, if somebody finds a bound on the derivative at order one that does not pass through the spectrum of T^k. None is known.

## 2. What Dot has proved towards it
| piece | status | what it gives |
|---|---|---|
| budget .01098 at half period | V (Dot), rechecked here | the right small constant; o(1) is not demanded |
| weak end: z_a = o(1) up to a^4 = beta^2/(m log beta) | V (Dot, audited) | the path may start at a of order n^(-3/4) up to logs (m is of order S^3) instead of 0, so L is about (3/4) log n in the budget. Real non-Abelian gain: in U(1) the same expansion loses one power of beta |
| order one: seam pressure = flat O(4) spin pressure up to m beta^(-1/10) to beta^(-1/3) | V (Dot) | a scalar. Dot's own example shows that exact scalar matching leaves B of order one |
| exact split of the speed into level slopes and rotation; the rotation is never zero | V (Dot) | no upper bound, and no uniform lower bound; an argument by levels alone must still show that the rotation is small |
| high counts removed on a positive-density family of disjoint plaquette stars, uniformly and pointwise | V (Dot) | fewer features; the constant and low counts remain |
| high energy band | V (Dot), *if* z is already bounded | absolute tail o(1) |
| matched projections, covariance b - a | V for the identities | normalization only (our audit) |
| fixed S, n and beta -> infinity: the defect at order-one seam stays positive, with all curvature zero | V (Dot) | no proof that z -> 0 there; the size may be below .022, so not yet a proof that the small box fails |
**Missing:** any upper bound on int alpha^2 B over seam strengths of order one that is small, or even bounded by a constant of the right size, at beta = beta(n). In particular no estimate there uses an upper bound on beta(n) in an essential way (the high-count removal does assume beta of order log S).

## 3. Held against the traps
- **Free Maxwell (N, exact Gaussian sums).** The angle between the ends, all transverse modes of nonzero momentum (zero modes left out), full seam beta, S = 2n:
| S, steps k | 32, 8 (the reading needed: k = n/2) | 64, 32 (k = S/2) | 32, 32 (k = S) |
|---|---|---|---|
| angle, allowed 6.0 degrees | 68.4 | 13.1 | .54 |
| lowest mode alone | 16.8 | 3.5 | .15 |
 (Z) is false there, as it should be. The lowest mode at k = S/2 tends to Dot's arc .0612 (3.5 degrees), so there the path is nearly the shortest one. At k = S a gapless theory passes: a long box proves nothing, and the shape k = n/2, S = 2n has to be kept.
- **Compact U(1).** False by the photon (C for the interacting theory). Every piece in section 2 except the weak end in its sharper form holds there too or has an analogue: by Dot's own remarks for most, by our reading for the order-one pressure (C). **So at order one the route has at present no input that sees the difference.**
- **Box too small for its beta (C).** Expected false. Proved by Dot: at fixed S, n and fixed seam strength the flat torons leave a positive defect as beta -> infinity. Dot notes that it may be far below .022, and the full seam a = beta is not covered, so this alone does not refute (Z). The bound must fail when beta is raised at fixed n.
- **Slope test.** (Z) at (n, beta + 1) is (Z) for a box 15 times smaller, where it is expected to be false (C). The seam strength a does not enter this. So an argument that treats R through "beta of order log n", or through estimates that hold for all larger beta, would prove too much. Dot's unconditional estimates at order one are of this kind: they improve with growing beta or do not depend on it (the high band is the exception, it assumes z bounded). **If (Z) is false at beta + 1, as expected, they cannot be completed into a proof without a step that fails when beta grows at fixed n, that is, one that uses an upper bound on beta in terms of n.** (The factor 14.76 per unit of beta is in Dot's status.) This is the most useful test for the next attempt.
- **Large adjoint coupling (C).** R is then nearly blind to beta_f and the neutral trace diverges, so (Z) is false. An argument must use the fundamental coupling inside R.

## 4. Advice to Dot
1. Work on (Z), or on nu(2k) directly, and drop the path unless the derivative bound comes from a new source. (Z) has only positive partition functions in it (one of them averaged over 8 twists), no derivative, no operator square roots, no covariance.
2. For each new estimate at order one ask first: does it get *worse* when beta grows at fixed n? If not, it cannot carry the gap alone, though it may serve as one piece.
3. Both cylinders in (Z) are ordinary Wilson boxes. Their logarithms can be compared by the real running of the coupling, the other half of Dot's program. That is where the two halves meet: the running has to reach a box of fixed physical size, and there the number in (Z) has still to be found small.
