# F45. Can (M) be averaged over good walls?
Lane F, Dec 31 2026. Labels V, C, N, OPEN. Not a gap proof. Setting: F36 (Theorem 2, (S), (M)), F44 (P_k), Lane E's E30 (field X).

**Verdict: no, for general finite-range theories. Averaging (A) is closed at every size and every rate slower than exponential; at exponential rate it is the gap itself. Keeping the worst case for the changed block (H_m) does not help at any fixed m and finitely many sizes; all sizes at once is not proved.** The proofs below can discard walls only if they are rare GIVEN EVERY far exterior. That is a worst-case statement about rarity, and it is F36's Theorem 2 with more walls called bad.

## 1. What could differ from the averaged conditions F36 ruled out
F36 Proposition 1: a condition in one box of fixed size, stable under small changes in total variation, gives no gap. Three ways to differ:
 (a) average only inside the good class, with (S) for the rest;
 (b) ask for decay of the average with distance, at all sizes;
 (c) use the exact Yang-Mills action.
**Averaged (A):** the wall a has law mu, and a' is a with block b drawn again from its conditional law given the other wall blocks.
**Half averaged (H_m):** average over the wall, but supremum over all values of up to m changed blocks. m fixed.

## 2. (a) falls at once (V)
"Good" is ours to choose. In F36's example call every block good, slow ones included. (S) is then trivial. The average over walls of the number of upset blocks is at most (value of the gapped factor) + C L^7 eta, for any eta > 0. There is no gap. The same holds for any finite number of sizes. This is for (A). (With a worst-case change of one block the example of F36 fails (M), as it should: a block set to a slow state upsets about L/2 blocks. Referee. Section 3a deals with that.) So **(S) for the good class does not protect an average inside it.**

## 3. (b) falls too, at every rate slower than exponential (V)
**Proposition 1.** Let phi(k) be decreasing with -log phi(k) = o(k). For every eta in (0, eta_1) there is a theory of independent chains s_x(t), one per spatial site, nearest neighbour in time, reflection positive, positive transfer operator, with
 E || law of the chain at distance >= k from a site, given the chain at the site - its average ||_TV <= C eta phi(k) for EVERY k >= 1,
and no gap. The product with any gauge theory of links has the same properties up to that theory's own numbers.
*Proof.* Enlarge -log phi to a concave function that is still o(k) and add 2 log(1 + k); so phi(k) phi(m) <= C phi(k + m) and convolutions of phi with itself are at most C phi. Take F36's chain with r_j = 2^(-j) and weights p_j = eta 2^(-j) inf_k min(1, phi(k) e^(k 2^(-j))), which are positive; p_0 is the rest.
 No gap: T is (1 - r_j) on the diagonal plus a positive rank one operator, all p_j > 0, so there is an eigenvalue between any two neighbouring values 1 - 2^(-j), and they accumulate at 1.
 Forgetting: the stationary probability of a slow stretch that lasts k steps is at most sum_j p_j e^(-k 2^(-j)) <= eta phi(k). Run two copies, one from the given state, one stationary. They can be joined when both redraw at the same time, and a copy in state 0 redraws at every step. So up to time k they fail to join only if slow stretches of the two copies, overlapping or one right after another, fill the time up to k. With m stretches this has probability at most (C eta)^m phi(k). After a redraw the law stays below p/R, which gives the power of C eta; past and future together cost at most three such terms (Markov property); drawing b again given an averaged wall costs a factor 4. Sum over m. []
 Taking phi(k) = k^(-q) with q as large as we like, the averaged P_k of F44 decays faster than the power 3 (for any constant in front), the averaged number of upset blocks is as small as we like in every box, and there is no gap. (N, f45/chain.py, 60 digits, q = 6: averaged distance times k^6 / eta grows at first and levels off near 2.2e4.)
**3a. Half averaging falls as well (V).**
**Proposition 2.** For every m, L and eta there is a finite-range, reflection positive (in time) theory without a gap for which every change of up to m wall blocks, averaged over the rest of the wall, upsets at most m^2 + C(m) L^7 eta blocks.
*Proof for m = 1.* Give each pair of neighbouring blocks x, x + e, in each space direction, one common chain. Its state is (a, b), a shown in the first block, b in the second. Rate r(j, j) = 2^(-j), r = 1 for all a not equal to b and for (0, 0). T = (keep with probability 1 - r) or redraw as in F36, weights p(j, j) of order eta 2^(-6j) for j >= 1, all others positive with total below eta except p(0, 0). As before T is positive and reversible, and its spectrum reaches 1. If the partner is a wall block showing 0, the state (a, 0) has rate 1 for every a, and before and after decouple. If the partner is in V, use the changed block's own time neighbours: they are wall blocks showing 0, so the states there have rate 1 whatever the partner shows. In both cases at most the partner at the same time is affected. Partner, or any other relevant block, not at 0: probability at most C L^3 eta, cost at most L^4. For general m let a slow state need m + 1 consecutive blocks on a spatial line; the wall is every exterior block within range. Each cluster keeps an unchanged block. If that is a wall block at 0, the rate is 1. Otherwise the run of at most m changed times ends at wall blocks showing 0. Only partners at changed times are affected, at most m^2. []
 (N, f45/chain.txt: gap 2^(-j) for the top state j, change of the next-step law 0.)
**Exponential rate.** If E |E[f | outside distance k] - E f| <= C_f e^(-ck) for all local f with one c, reflection positivity gives a gap at least c at once. That is the statement to be proved, not a criterion for it.

## 4. Lane E's field X (fourth and higher derivatives of a massless field plus noise)
X passes the averaged conditions as well: its forgetting numbers are at most C d^(2 - 2n) for all sets (E30). It passes more: X is Gaussian, so the response to a bounded change of one block does not depend on the wall, and **even the worst-case target of F44 holds for bounded changes: P_k <= C k^(-2n), n >= 2, with no gap.** The reason: the mean shift falls like k^(-2n-2), the conditional covariance is at least lambda. **So F44's target alone gives no gap.** X lacks finite range, and it lacks (S) when good means bounded, so this does not say which of the two is to blame. Wilson's action has finite range. For an effective action after blocking the tails need their own, exponentially weighted control.

## 5. (c) The exact action
In section 3 the coupling is unbounded (rates 2^(-j) for all j). With interactions bounded by K per block a single chain keeps a state for at most about e^K steps. But long times up to there are allowed with averaged influence eta k^(-q) for any small eta: the example for (A) then has gap at most e^(-c K/(q + 1)) once K >= C log(1/eta) (V). For blocks of fixed physical size K grows without bound as the lattice spacing goes to 0. **So bounded interactions alone do not rescue a gap uniform in the lattice spacing.** An average below the probability of the rarest wall, about exp(-C (K + log(KL/delta)) L^3), is a worst-case statement again.
**No averaged statement of the kinds in section 1 is enough without further use of the Wilson weight.** Nothing here shows that the Wilson weight has rare slow states.

## 6. The least worst-case control that still works
**Theorem 2' (V, F36's proof read again with a wider notion of bad).** Let "bad at y" be a gauge invariant property of the field in the R_0-neighbourhood of block y. Suppose
 (S') for EVERY exterior of V and every y whose neighbourhood meets V and which is not within r of a place that is bad in the exterior: P(y bad | exterior) <= eps;
 (M') the inequality of (M), for all pairs of walls without a bad place.
A place is bad in the exterior if its whole neighbourhood lies there and it is bad. (S') and (M') are needed only for exteriors that extend into V to a configuration with no bad place within r (for (M'): none near V); the state before the update is such an extension.
Then for L >= C (r + R_0)^5 and eps <= eps_0(L, r, R_0, delta), a power of delta/L, there is a gap as in F36.
*Proof.* In step (a) of F36 a place y changes only in updates whose box meets its neighbourhood; those in which it straddles the wall number at most C (r + R_0) L^3 per unit time and are covered by (S'). In step (c) stop within R + 2L + R_0. The rest is unchanged, for both copies. []
So a slow or strongly responding wall pattern may be thrown out of (M) when (sufficient, not shown necessary)
 1. it can be recognised in a neighbourhood of bounded size, (r + R_0)^5 small against L, and
 2. it is rare from EVERY exterior that has no such pattern within r, not only on average.
**Averaging is allowed over the last layer only; the far exterior stays worst case.** F36's chain fails 2: given a slow state on both sides, the middle is slow. So does the pair chain. X is outside the theorem (no finite range).
One price: with neighbourhoods the gluing of F43 section 5 is lost, so (M') must be asked for all A.

## 7. The precise statement to prove for SU(2)
For blocks with b(l) of order 1, with constants independent of the lattice spacing: there are R_0, r, L and a set of bad patterns with (S'), such that walls without bad patterns satisfy (M'); P_k <= C k^(-3-e) for one-block changes is enough if any two admissible walls that differ on A are joined by |A| one-block steps each satisfying this bound (the walls between may be bad); otherwise (M') is needed for all A. OPEN. F40 proves a form of (S') only for strong flux and only up to block sides of a small power of beta.
**What has changed:** (M) may ignore any locally visible family of walls that is screened. What it may not do is trust an average.
**A reading of the power 3 (C):** it is the dimension of the wall. In a critical theory P_k decays with the dimension of the leading boundary operator. A power above 3 says every perturbation of the wall is irrelevant. A gapless theory with (S) must have a good wall with a relevant or marginal one, or constants that are not uniform over good walls; in Maxwell it is the normal electric field, dimension 2.

*Status:* one referee pass on the whole note and a second, by another reader, on section 3a. Both: right after repair; corrections applied.
