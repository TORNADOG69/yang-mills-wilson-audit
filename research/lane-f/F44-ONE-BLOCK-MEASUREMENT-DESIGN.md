# F44. Design: measuring the response to ONE changed wall block
Lane F, Dec 31 2026. Written before any run except a 25 second pilot for the cost. Labels V, C, N, OPEN. Setting and (M) as in F43.

**Verdict: no run can decide (M), so none is started.** A run gives an upper bound for ONE pair of walls. It cannot show a violation, and (M) is a supremum over all good walls. At the depth that is cheap (half a fm) the pilot does not distinguish SU(2), massless U(1) and nearly classical SU(2). What came out instead is a cleaner target: **a decay of the one-block response with a power larger than 3, uniform over good walls, gives (M).**

## 1. The observable, and which side it bounds
Walls a, a' differ in one block Y. V_k = blocks of V at distance at least k from Y (maximum norm). P_k = total variation distance of the two laws on V_k (all blocks jointly, not block by block). N(k) = (k + 1)(2k + 1)^3 bounds the number of blocks at distance at most k: 1, 54, 375, 1372.
**Exact formula (V).** With W = exp(-(S_a - S_a')), which depends only on links next to Y, the density of law a against law a' on V_k is R_k = E_a'[W | field on V_k] / E_a'[W]. So P_k = (1/2) E_a' |R_k - 1| <= (1/2) chi_k, chi_k^2 = Var R_k. Two independent copies of the near field with the same far field give chi_k^2 = Cov(W_1, W_2)/E[W]^2 without bias in the covariance. R_k is invariant under gauge transformations that are 1 on dV, so P_k is also the distance modulo gauge.
**Proposition 1 (V).** Distance is measured from the block of V that touches Y. For the best coupling
 max_k P_k <= E #(disagreeing blocks) <= 1 + 2 sum over j >= 0 of N(2^(j+1) - 1) P_(2^j) <= 1 + 256 sum over j of 2^(4j) P_(2^j).
*Proof.* Lower: if the fields on V_k differ, one block disagrees. Upper: couple from the far end inwards, at the depths 2^j only. Given equal fields on V_(2^(j+1)), couple the conditional laws on V_(2^j) optimally; after the first failure do anything. The first failure is at step j with probability at most P_(2^j) + P_(2^(j+1)) <= 2 P_(2^j), and then only blocks at distance below 2^(j+1) can disagree. The block at distance 0 is always counted. []
**Consequence (V).** If P_k <= C k^(-3-e), 0 < e < 1, for every pair of good walls that differ in one block, with C and e independent of L, then E # <= C' L^(1-e). The budget is about L/8 per block, so the one-block part of (M) holds for L >= L_0(C, e, delta). When good is read block by block this is all of (M) (F43 section 5). Sufficient, not shown necessary. (M) gives a gap only with (S) and exact finite range: Lane E's field X has this decay for bounded changes and no gap (F45 section 4).
In Maxwell P_k is of order b^(1/2) k^(-2) (while that is below 1) for a bounded change: the power is too small, the bound is of order L^2, and (M) does fail there (F43 Proposition 4).

## 2. How it differs from the withdrawn influence of F38
LOW was a linear response to one link, summed over links: a lower bound for the wrong quantity. P_k is a distance of laws, joint over all far blocks, and an upper bound on it bounds the number in (M) from above. The lower bound max P_k <= 1 never reaches L/8. A whole block of side l is reached by changing its 3 l^3 wall links one after another: P_k(block) <= sum of the P_k(link) along the chain. The walls along the chain need not be good, so the bound for one link must cover them.

## 3. Sizes
Usual scale: a = .165 fm at beta 2.3 (F39). Block side l = 3a = .5 fm. Needed: depths k = 1 and 2 blocks, so .5 and 1 fm; box side at least 5 blocks (15 a, 2.5 fm).

## 4. Controls
 1. Compact U(1) at beta 1.2 (massless): must show the slow power.
 2. SU(2) at beta = 200 (nearly classical, the control that caught F39): must show the slow power too. Where SU(2) at 2.3 does not differ from it, nothing is learned.
 3. Settling: copy 1 starts hot, copy 2 cold; their means must agree within 3 errors, and doubling the burn-in must not move chi^2 by more than 2 errors.
 4. Code: with a near region of one link the conditional expectation is a Bessel function. Replica estimate against exact: .532(7) and .534 for SU(2), .0259(2) and .0259 for U(1) (N). `f44/test.sh`, 10 seconds.

## 5. Rules, and why they give no verdict
The borderline for the power 3 is chi^2(2k)/chi^2(k) = 2^(-6) = 1/64; massless: 1/16. A first version put it at 1/1000 and called anything above 1/100 trouble. That was wrong.
 - Depths of 1 and 2 blocks cannot test a power. Depth k against k + 1 is ambiguous at that size (massless gives between 1/16 and 1/5), and depth 1 can still touch the changed plaquettes at a block edge.
 - In a box 5 blocks wide the frozen side walls cut off the massless power.
 - So **no support and no trouble verdict is defined for this box: every outcome is "no verdict".** A larger box with depths 2 and 4 costs far more than section 6 says, and still tests single walls.

## 6. Pilot and cost
Pilot (N, `f44/pilot.txt`), one changed link, depth in lattice units, ratio chi^2(3)/chi^2(2): SU(2) 2.3: .08(6); U(1): .09(5); SU(2) at beta 200: .11(4). **At depths up to .5 fm the three are not distinguished** (errors 30 to 75 percent). The controls did not show the slow power here, which fits the cutoff by the side walls.
 - Direct method at depth 1 fm: expected chi^2 for SU(2) about 5e-7 (glueball mass about 1.6 GeV, 1.34/a at 2.3, C). Error 5e-7, which is only one sigma. Near region about 32000 links, .125 microseconds per link update: about 4e5 inner sweeps per outer sample, 100 outer samples, two copies, autocorrelation 2: **about 200 core-hours per changed link and wall** (25 times more for five sigma).
 - With one nested level (average over depth below 3a inside each sample of depth below 6a): rough estimate 5 to 15 core-hours for the same one sigma, not coded.

## 7. Why not even the cheap version
For a typical wall the decay at 1 fm is the known glueball mass in another form. Lattice studies have it, and it says nothing about the worst good wall.
**What is useful is section 1:** the target is one decay statement for good walls, P_k <= C k^(-3-e), at the block size where b(l) is of order 1.

*Status:* one referee pass, corrections applied; the dyadic bound is the referee's, checked by the author. Code read by the referee: near region, weight, direction of the ratio and far-field law are right.
