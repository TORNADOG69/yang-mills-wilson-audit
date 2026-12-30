# F15. Boundary influence of one block, measured modulo gauge: a criterion with constant 1, and the block sizes it would need
Lane F, Dec 30 2026. Item M214 / coordinator 04:19. 4D SU(2), weight exp(beta sum_p 1/2 tr U_p). V = argued, N = Monte Carlo, G = guess, OPEN.
**Read F16 first for the sides: a soft wall mode raises them a lot at beta >= 2 (more than 48 at 2.4).**
**Outcome. (V) A block criterion with constant 1 holds for gauge theory once distances are taken modulo gauge. (N) If the worst-case influence stays near the values found at sides 1 and 2, the block side must be about 5 at beta = 1.2, 7 at 1.5 and 9 to 11 at 2.0, instead of ~150 under Olivieri-Picco's constants.
Side 3, as proposed in M214, is NOT enough at beta = 1.2 to 1.5. Nothing is certified; the worst-case values are lower bounds on the true supremum.**

## 1. Which criterion (V)
Olivieri-Picco's condition (Lane C's X87) needs influence below 1e-12, hence cubes of side ~150. Dobrushin-Shlosman's older box criterion needs only
"sum of influences of the boundary links < number of links in the box", with constant 1. Its weakness for gauge theory is the metric: raw link distances see pure gauge rotations, and it fails (D42 review2, X87).
Cure: measure distances modulo gauge.

**Block.** V = all links with at least one end in a cube of L^4 vertices; |V| = 4L^3(L+1). The gauge group G_V acts at those L^4 vertices, all of whose links are in V.
Boundary links dV: links with both ends outside the cube that share a plaquette with V; there are 24L^2(L+1) of them. No boundary link is a gauge rotation of V.
**Distance.** d(U,U') = min over gauge transformations g of sum_l dist(U^g_l, U'_l), dist = angle on SU(2) = S^3.
**Influence.** D_V(b) = sup over boundary data of the Lipschitz constant, in the link b, of the law of V given the boundary, for the transport cost built from d with g in G_V.

**Theorem (V).** If Gamma := (1/|V|) sum over b in dV of D_V(b) < 1 (summed over all four directions; the cube is symmetric), then
(i) the gauge-invariant part of the infinite-volume state is unique, (ii) correlations of local gauge-invariant observables decay exponentially. With reflection positivity (ii) gives a transfer-matrix gap for the torus-limit state, on the closure of the local gauge-invariant functions.
Proof. Run the block heat bath: at rate 1, each translate of V is resampled given its boundary. Take two configurations and the optimal g. The heat bath commutes with (global) gauge transformations, so assume g = 1.
Join them by a path that moves one link at a time and couple along the path. The intermediate configurations are arbitrary, which is why each b needs its own supremum over the boundary. A discrepancy at b is erased when b is in the block, and it produces at most D_V(b) times its size when b is in the boundary of the block; the new minimum over gauge transformations is no larger, since G_V is available.
Counting translates, d(expected distance)/dt <= -(1 - Gamma)(number of blocks containing a given link)(distance). In infinite volume use weights e^{-eps|l|}, which change Gamma by a factor e^{O(eps L)}. This gives (i).
For (ii), P_tF converges to its mean uniformly at an exponential rate for F local, gauge-invariant and Lipschitz, and up to time c * distance the block dynamics carries information between two supports only with exponentially small probability; the standard combination gives decay.
Since |dV|/|V| = 6/L, the condition reads **L > 6 * (mean of D_V(b))**. One needs D_V(b) bounded, not small.
(Path coupling with a quotient metric is a standard idea; two literature searches found no gauge-theory version, which is not a novelty claim.)

## 2. The influence at beta 1 to 2.4 (N, f15/orb.cpp)
D_V(b) is estimated from the linear response: rotating b changes the density by -beta P_a (P the plaquette at b). A transport field v = grad phi is found by a Galerkin solve in the plaquettes at and next to b; the cost E sum |v_l| estimates an upper bound for the response at that boundary
(noise pushes it up). It is an estimate, NOT an upper bound: the truncated field does not solve the equation exactly. The referee's independent code at side 1 finds that truncation costs 15 to 20 percent (.43 against .50 at beta = 1.2, .53 against .63 at 1.5, Haar), while a better transport than the gradient field gains about as much back (.41, .53).
A rigorous-type bracket at side 1, Haar: .34 to .80 at beta = 1.2, .42 to .91 at 1.5 (test function below, explicit coupling above). The code's own lower bounds at side 3 are about half of D (.24 at 1.2, .31 at 1.5). It also maximises over three axes, not all directions. So read the table to about 20 percent. Small beta: D = .283 beta exactly.
Side 3, mean D (Gamma = 2D):
| beta | Haar | flux pi | random +-1 | vortex | cold |
|---|---|---|---|---|---|
| 1.0 | .34 | | | | |
| 1.2 | .43 | .44 | .43 | .40 | .38 |
| 1.5 | .59 | .55 | .58 | .47 | .42 |
| 2.0 | .80 | .78 | .83 | .45 | .47 |
| 2.4 | .92 | | | | |
Side 3 gives Gamma = .87, .88, .86, .79, .76 at beta = 1.2 (all below 1), but 1.17, 1.10, 1.17 for Haar, flux and random at 1.5, i.e. above 1. Side 4 with a Haar boundary: Gamma = .86 at beta = 1.5 and 1.16 at 2.0. D hardly depends on L (1.5, Haar: side 2 .56 to .58, side 3 .59; side 4 in f15/grid_extra.out).
Adding a second ring of plaquettes does not raise D once the statistical bias is extrapolated away (side 2, beta 1.5: .94, .75, .70 at 5k, 16k, 24k samples, limit about .51).
**Ordered boundaries have the smallest influence**; disordered and frustrated ones the largest. At side 3 and beta = 1.2 none of the listed boundaries breaks the criterion; at 1.5 the disordered ones do.

## 3. Adversarial boundaries (N; corrected after the referee's pass)
My hill climbing (side 1: .52, .77, 1.13 at beta = 1.2, 1.5, 2.0; side 2: .47, .64 at 1.2, 1.5) did NOT find the worst case. The referee's design does better at side 1:
split the 8 links into clusters {0,3,4,6} and {1,2,5,7} (link = 2 * direction, plus 1 for backward), +1 couplings inside, six +1 and six -1 between them, b between the clusters (f15/adversary_two_cluster_sign.txt).
| beta | orb.cpp | 112-function field | optimised transport | lower bound | side needed, 6 D |
|---|---|---|---|---|---|
| 1.2 | .63 | .73 | .63 | .51 | 4 to 5 |
| 1.5 | .87 | 1.09 | .93 | .76 | 6 to 7 |
| 2.0 | 1.38 | 1.74 | 1.50 | 1.23 | 9 to 11 |
At side 2 sign-flip climbing gives .67 at 1.5 and about 1.05 at 2.0, so part of this is a side-1 effect. Sides 3 and 4 have had no adversarial search, and nothing here shows how the supremum depends on the side.

## 4. What a certificate would need, and where it stands
- At beta = 1.2: sup over boundaries of D_V(b) < 2/3 for L = 4 (1,280 links) or < 5/6 for L = 5 (3,000 links). Against .63 to .73 found at side 1, L = 4 has no margin. L = 3 would need < 1/2, and the lower bound at side 1 is already .51.
- This is a bound on ONE quantity, uniform in the boundary, and not an exponentially small number. That is the gain over M206/X87. The margin is unknown until the supremum at that side is known.
- OPEN, and the real obstacle: the supremum over the boundary (3,600 boundary links at L = 5) together with integrals over 3,000 links. Exact small-box methods (Lane D's D46, D47: 3^3 cubes with periodic boundary) do not cover it.
 An inductive bound of D_V from smaller blocks works only when the smaller blocks already satisfy the criterion, so it does not help.
- M214's decay rate (3 per unit) is not what matters here; the total influence D is.

## Referee note
One fresh pass, Dec 30: the theorem holds (three clarifications added); the numbers of §2 are good to about 20 percent; §3 and the needed sides were too optimistic and are replaced.
