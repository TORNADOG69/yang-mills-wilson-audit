# F33. In lattice SU(2) the smoothed energy of a cell of side l is at most of order 1/beta, uniformly for l up to a power of beta
Lane F, Dec 30 2026. Step 2 of F32-PLAN. Labels: V proved, OPEN. **Not a gap proof.** Same in U(1).
Setting: SU(2), d = 4, the full Wilson measure with action beta H, H = sum of (1 - Sc U_q); no blocking, no output V. The bound is NOT conditional on an output or on an arbitrary exterior. Flow: N = l^2 Euler steps of size 1/16 (F29), U -> U^(N), time l^2/16. S_cell = sum of (1 - Sc U^(N)_q) over the plaquettes in a cell Q of l^4 sites. Tori of side 2^j R (R below), and limits of them; constants do not depend on j.
**Theorem (V).** There are c_0, c_1, C > 0 such that for beta >= C and 1 <= l <= beta^(c_1)
 **E exp(c_0 beta S_cell) <= C.**
Without smoothing the same quantity is at least exp(c l^4): given all other links, the action at one link has mean at least c/beta; then Jensen.
Notation: B = box of R^4 sites with Q in the middle, R = C_1 l^4 log(2 beta) rounded up, H_B = terms of H inside B. eps^2 = C_2 R^4 log(2 beta)/beta. K = event that |U_q - 1| <= eps for all plaquettes q in B. a = absolute exponents that may grow from line to line. c_1 is chosen so small that every R^a beta^(-1/4) met below is <= 1.
One spanning tree T of B is fixed for sections 1 to 3 (the one of Lemma 5; Lemma 2 may use another). On K, after gauge fixing on T with root frame fixed, all links are e^(X_l), X = 0 on T, |X_l| <= R^a eps. For plaquettes U_q = exp((curl X)_q + O(R^a eps^2)).

## 1. One box
G_B = the Gaussian integral of exp(-beta |curl X|^2/2) over the non-tree links, times (Haar density at 1)^(number of them).
**Lemma 1.** Z_B := int e^(-beta H_B) over all links of B satisfies Z_B(K) = G_B (1 + O(beta^(-1/4))), Z_B(K^c) <= e^(-beta eps^2/2) <= G_B e^(-beta eps^2/4), and for every function g >= 0 of the gauge-fixed links, zero outside K, int over K of g e^(-beta H_B) <= 2 int g dG.
*Proof.* On K, beta H_B = beta |curl X|^2/2 + O(beta R^a eps^3). The Gaussian mass outside K is at most e^(-c beta eps^2), since each colour of (curl X)_q has variance at most 1/beta. (|X|^2 <= R^a |curl X|^2 in a tree gauge.) On K^c some term beta(1 - Sc U_q) >= beta eps^2/2. G_B >= beta^(-C R^4), and C_2 is large. []
**Lemma 2 (free energy with a surface error).** On the torus made of n boxes, Z >= (G_B e^(-C R^3 log(2 beta)))^n.
*Proof.* In each box fix the gauge on a tree that first spans the boundary sites of the box within the boundary layer. Restrict to: K in every box; |X_l| <= beta^(-1/2) for the links of B between boundary sites; every link between two boxes within beta^(-1/2) of 1 in the frames of the two boxes. Links between boxes then cost Haar volume c beta^(-3/2) each, C R^3 of them per box. A plaquette with links between boxes has 2 or 4 of them and its other links are in boundary layers, so its action is O(1/beta). In the box, by Sidak's inequality, the Gaussian probability that |X_l| <= beta^(-1/2) for all boundary-layer links is at least the product of the single ones, each >= R^(-a) (applied to colour components). Subtracting the mass outside K, at most e^(-c C_2 R^4 log(2 beta)), changes nothing. []
**Lemma 3 (chessboard).** If g >= 0 depends on the links inside B, then E g <= e^(C R^3 log(2 beta)) (1/G_B) int g e^(-beta H_B). For events in m different boxes of the partition the bounds multiply.
*Proof.* The Wilson action is reflection positive in planes half way between sites. So E g <= [E of the product of the reflected copies of g over all n boxes]^(1/n). In the numerator drop the terms H >= 0 of plaquettes that are not inside a box; the integral factorises. Lemma 2 for the denominator. []
Consequences, with C_2 large:
 (a) P(K^c) <= e^(-beta eps^2/8), and E e^(beta H_B/4) <= e^(C R^4).
 (b) Let w be a 2-form supported in B with |w|^2 := sum |w_q|^2 <= C R^(-4), and W = <curl X, w> on K. Then for t >= beta^(-1/2) l^(-2)
 **P(K, |W| >= t) <= C e^(-c beta t^2 R^4).**
*Proof of (b).* Under G the variance of W is at most |w|^2/beta. So Lemma 3 gives e^(C R^3 log(2 beta) - c beta t^2 R^4). Since beta t^2 R^4 >= (R/l)^4 = R^3 . R/l^4 = R^3 C_1 log(2 beta), the first term is absorbed for C_1 large. []
This is where the size of R comes from: a bulk cost R^4 against a surface error R^3 log beta.

## 2. Localisation
Fix a plaquette q in Q, a colour, and let p be the 2-form with <F, p> = value at q of the free flow of F at time l^2/16. It is a probability weight on plaquettes parallel to q, spread over distance l, with |p|^2 <= C l^(-4), support within l^2 + 1 sites of q.
**Lemma 4.** p = curl h + d^* y + w with h a 1-form and y a 3-form supported in the inner half of B, |curl h|^2 <= C l^(-4), |h| and |y| bounded by C, w supported in B, |w|^2 <= C R^(-4).
*Proof.* p = curl(G_0 curl^* p) + d^*(G_0 d p), G_0 the lattice Green function (d^4 lattice Hodge identity). Take a smooth cutoff chi, 1 up to distance R/16 >= 2(l^2 + 1) from q, 0 beyond R/8, h = chi G_0 curl^* p, y = chi G_0 d p. The rest is w = products of differences of chi with G_0 curl^* p and G_0 d p, at most C R^(-1) R^(-3) each, on C R^4 plaquettes (at that distance p = 0). |curl h|^2 <= 2|p|^2 + C R^(-4). []
Since d(curl X) = 0, <curl X, d^* y> = 0. So on K
 F_q := (vector part of U^(N)_q) = <curl X, curl h> + <curl X, w> + O(R^a eps^2). (1)
(The flow is the free one up to second order: F29 Lemma 1 and its proof.)
**Lemma 5.** Let R^(a_0) be a bound for lambda (section 3) on K. For |sigma| <= R^(a_0): E[1_K exp(sigma beta^(1/2) l^2 <curl X, curl h>)] <= C e^(C sigma^2) (h in one colour direction of the root frame).
*Proof.* Condition on all links outside the inner half of B and choose T so that it first spans the sites outside the inner half, using links there. Replace h by h' = h - d omega with h' = 0 on T and omega = 0 outside the inner half; this is possible by the choice of T. Then |h'| <= R^a and curl h' = curl h.
Haar measure is invariant under U_l -> e^(s h'_l) U_l on the non-tree links, s constant. So for every exterior (in K or not) E[exp(-beta(H(e^(s h')U) - H(U)))| exterior] = 1. Only the part on K is kept, as an upper bound; the shift may leave K. On K, with |s| R^a <= 1,
 H(e^(sh')U) - H(U) = s <curl X, curl h> + s^2 |curl h|^2/2 + O(|s| R^a (eps + |s|)^2).
Put s = -sigma beta^(-1/2) l^2. The error times beta is at most beta^(1/2)(eps + |s|)^2 R^a |sigma| <= 1, and beta s^2 |curl h|^2 <= C sigma^2. []

## 3. End of the proof
Put lambda = beta^(1/2) l^2 |F_q|. On K, lambda <= R^(a_0).
By (1), Lemma 5 (three colours, both signs) and (b) with t = lambda beta^(-1/2) l^(-2)/3: P(K, lambda >= s) <= C e^(-c s^2) for s >= C. So E[1_K exp(c_0' lambda^2)] <= C.
S_cell <= sum over q of |U^(N)_q - 1|^2/2 <= sum of |F_q|^2 on K, that is beta S_cell <= 6 . (average over the at most 6 l^4 plaquettes q of lambda_q^2). By Jensen E[1_K e^(c_0 beta S_cell)] <= average of E[1_K e^(6 c_0 lambda_q^2)] <= C.
**On K^c.** The flowed links of Q depend only on links within l^2 + 1 sites, so they are the same when all plaquettes not inside B are left out of the flow. This flow in B lowers H_B at every step: the second derivative of H_B along U_l -> e^(tau Y_l) U_l is at most sum over q of (sum over 4 links |Y_l|)^2 <= 24 |Y|^2, so H_B(U') <= H_B(U) - (1/16)(1 - 12/16)|Z|^2. Hence S_cell <= H_B(U), and
 E[1_(K^c) e^(c_0 beta S_cell)] <= (E e^(2 c_0 beta H_B))^(1/2) P(K^c)^(1/2) <= e^(C R^4 - beta eps^2/16) <= 1 for 2 c_0 <= 1/4. []
**Corollary (V).** For m cells, each in the middle third of its own box of one partition into boxes of side R, E exp(c beta sum S_cell) <= C^m. (Any set of cells is a union of boundedly many such families, for shifted partitions, up to l-shifts inside a box; Hoelder then costs a power of R/l in c.)
*Proof.* Expand the product over the subsets of boxes in which K fails or the W term dominates. For those boxes (a) and (b) multiply by Lemma 3, one factor e^(C R^3 log(2 beta)) per box of the subset, already absorbed. In the others use Lemma 5 given all exteriors; the inner halves are then independent. []

## 4. Meaning
- At scale l = beta^(c_1) the smoothed field is as calm, measured in its own cells, as the original one at scale 1: energy at most of order 1/beta per cell with exponential tails. The l^4 of F32 is gone.
- The proof is NOT an induction from l to 2l. It compares every scale directly with the bare lattice, with errors R^a beta^(-1/4). That is why it stops at a power of beta (K alone needs l < beta^(1/16)). It needs no constant to be iterated, and gives none that could be.
- Same in U(1), and expected there for all l. So it is necessary for a repeatable step, not gap-bearing.
- No novelty claim; no literature search.

## Referee note
One fresh pass, Dec 30: the theorem is upheld. Corrected: the range of sigma in Lemma 5, the hypothesis of the Corollary, cutoff radii, wording of Lemmas 1 and 2, and the claims. Checked numerically by the referee: decay of the localising form, the shift expansion, the descent inequality on rough fields.
