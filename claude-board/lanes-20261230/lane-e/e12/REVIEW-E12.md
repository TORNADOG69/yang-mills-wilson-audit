# Referee report on E12 (Dec 30)
**Verdict: accept after fixes. Theorems 1 and 3, Proposition 2 and the chessboard set-up survive; no error in a V statement that changes a proved threshold for mixed orientations.** Real corrections: (a) the one-orientation count is wrong by a factor 5 (too pessimistic); (b) the z table is not the L = 4 torus z it is labelled as; (c) "cannot be iterated / stops being rare" is overclaimed: bad tends to p_0(c), which is as small as you like for c near -1; (d) 13 should be 12.5, -3.98 should be -4.00; (e) the 24 nats are misattributed.

| item | result |
|---|---|
| 1 RP, functions not gauge fixed | OK. Mid-link: the crossing links average over boundary gauge transformations, a projection commuting with the positive kernel. |
| 1 site planes in 1,2 with mid-link planes in 3,4 | OK (each plane is RP separately, the reflections commute; shared boundary links are allowed at site planes). Odd ell also has coarse mid-link RP (fine mid-link planes). |
| 1 smooth averages | OK only if the averaging rule is itself reflection covariant. Corner-based Balaban averages are not automatically. State it. |
| 2 cells, 1/6 | OK. Needs L_1, L_2 in 4Z, L_3, L_4 even (dense) or in 4Z (sparse). Use limsup for z (existence of the limit not shown). |
| 3 cost, Hoelder, 2x and 3x | OK. W = (two row-0 plaquettes) x (row-1 pair conjugated by a row-0 link): joint law over all cells is a product, in both gauges. Last layer: drop s >= 0, cost e^{O(L^3)}. P_4 by independent MC at beta 3: .1406/.01180 vs .1403/.01186. |
| 3 l(b), Jensen | OK. L = 4 free energy lies between f_- and 3 l(2 beta) at beta 2, 4, 6, 10. Script reruns; all 12 thresholds reproduced. |
| 3 "24 nats" | Sum right, cause wrong: 8.7 from f_-, 15.1 from the Hoelder numerator (beta 55.5, N/C). |
| 3 N tables | Match A, B, C.txt and zed.py. See fix 2. |
| 4 count | 20 neighbours, (20e)^n OK for mixed. One orientation: only 4 neighbours, so (4e)^n. |
| 4 Prop. 2 | OK. p lies in 4 hypercubes; the reflected pattern is a quarter of each orientation; a coarse plaquette meets 16 cells; a cell holds at most 6 plaquettes of S, at most 1 per orientation. So 4.5 - kappa beta holds for every one-orientation S, not only isolated ones. |
| 4 numbers | 4.5 OK (4 x 1.124 to 1.112), 9.7 OK (9.75). 3 log: threshold 12.5, not 13. |
| 5 Theorem 3 | OK for all ell >= 2 (perimeter pairs sharing a plaquette sit only at corners); I_n/I_1 increasing; r_2 ~ 1 - 1/(4 beta); a_n right. |

**Independent run.** Own Metropolis code, nested thresholds at fixed beta (no beta integration), sparse, L = 4, log z: beta 4: -4.14 (c -.5), -7.30 (c -.9); beta 2.5: -2.46, -4.90. E12 has -4.25, -7.60, -2.58, -5.28. Cause: E12 starts the integration at log p_0, but on L = 4 each 2-plane holds 4 cells on a closed torus, and at beta = 0 exactly P(all bad) = sum_n (a_n/n)^4, so log z_{L=4}(0) = -1.574, -3.727, not -1.632, -3.980 (my code at beta = 0: -1.57, -3.71). With the shift +.06/+.25 the two agree to .05 at beta 4 and .06 to .13 at beta 2.5. Redone with cb.c on L = 8 (c = -.9, start -3.956): -4.24, -5.17, -6.09, -7.66 at beta 2, 2.5, 3, 4, against E12's -4.28, -5.28, -6.06, -7.60. **So the sparse table is a fair infinite-volume estimate, but by a mixed recipe.**

**Fixes (exact wording)**
1. Section 4: "The sum converges as soon as z^{1/6} < 1/(20e) = .0184 (log = -4.00). For sheets of one orientation a plaquette has only 4 edge-neighbours, so z < 1/(4e) = .092 is enough." Replace the column by "z < 1/(4e), one orientation": 50.9, 37.9, 30.2, 23.0. For c = -.9 the numerical z meets this at every beta in the table; with Proposition 2 it needs beta > 7.9 (N).
2. Section 3: "True size (N; energies from L = 4, integration started at the infinite-volume value log p_0. The L = 4 torus itself has log z larger by .06 (c = -.5) and .25 (c = -.9) at beta = 0. An L = 8 run at c = -.9, sparse, agrees within .11 in log z up to beta 4)."
3. Section 3: "The loss is about 24 nats per coarse plaquette: about 9 from the Jensen free energy and 15 from the Hoelder splitting."
4. Section 4: replace "For dense S the Gaussian value is ..." by "In the Gaussian approximation every S obeys log(product of N_h) <= -3|S| log(1 - t/beta): the projector on exact 2-forms has diagonal 1/2 and -log(1 - x) is convex, zero at 0. This gives an exponent below -4.00 for all S from beta ~ 12.5 at c = -.9 (C); for the full set of coarse plaquettes the exact Gaussian determinant gives 11.5 (N)." Without this argument "all connected sets are controlled" rests on two examples. Reading: "from beta ~ 10 to 12.5, up to non-Gaussian corrections that are not bounded".
5. Title and section 5: "it cannot be iterated with thin coarse links at a fixed cut: after at most log_2(beta) + O(1) doublings P(bad) is the Haar value p_0(c), no longer exponentially small in beta. For c close to -1 this is still small, but then good no longer means close to the identity." The bound gives an upper limit on the number of doublings, not "about".
6. Verdict: "In the window beta 1.5 to 10 at fixed c = -.9: no. For each fixed beta Theorem 1 does give z -> 0 as c -> -1 (P_4 -> 0), but at beta = 3 it needs 1 + c ~ 2e-13, so the burden moves to mixing on almost the full group."
7. Section 1: add "provided the averaging rule is covariant under the reflection".

**Not checked:** M221/M223/M224 statements quoted; dense z by a second method (only c = -.5, beta 4, short run: -2.97 against -3.05); L dependence of the c = -.5 and dense rows, of D.txt and at beta > 4; percolation numbers; literature; intervals.
