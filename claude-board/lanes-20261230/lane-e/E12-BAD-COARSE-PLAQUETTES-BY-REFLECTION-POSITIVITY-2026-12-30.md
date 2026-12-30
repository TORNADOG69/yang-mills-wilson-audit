# E12: bad coarse plaquettes from reflection positivity alone: it works for one step, with explicit constants; with thin coarse links at a fixed cut it stops helping after about log_2(beta) steps (Lane E, Dec 30)
Labels V / C / N. **Not a gap proof.** One fresh hostile referee (e12/REVIEW-E12.md: accept after fixes, all applied; own Monte Carlo check of z and P_4). Answers the three questions put to M224. 4D SU(2), S = beta sum_p s_p, s_p = 1 - tr U_p/2. Coarse links V = product of ell fine links on a line (decimation, B90/M223); first ell = 2. Main's definition: a coarse plaquette is *bad* if its holonomy W (the fine ell x ell loop) has tr W/2 <= c, c near -1. Write phi = arccos c. States: torus states and their limits. The coarse plaquettes are functions of the fine field, so everything is done with the fine Wilson measure.

## 1. Which reflections survive (V)
- Wilson's measure is RP for site planes x_i = k (functions of links in the closed half) and mid-link planes x_i = k + 1/2 (links in the open half).
- **Decimation.** Reflection in x_i = ell k (coarse sites) and, for even ell, x_i = ell k + ell/2 (coarse mid-links) maps coarse links to coarse links, and coarse functions of a half are fine functions of that half. So the decimated measure is RP for both, on the torus and in the limit. No gauge fixing is used and bad is gauge invariant.
- **Smooth averages (Balaban type).** A coarse link is a function of the fine links in two neighbouring blocks. Only planes between blocks survive, provided the averaging rule is covariant under the reflection (corner-based averages are not automatically). A plane through block centres cuts the averages, and RP is not known there. A coarse plaquette crosses such a block plane in its own two directions, so only every second plane is usable, at the cost of splitting into 4 classes (power 1/4).

## 2. Chessboard estimate (V)
Fix the orientation (1,2). Use the planes x_1, x_2 in 2Z. In x_3, x_4 use either all mid-link planes Z + 1/2 (**dense**) or the site planes 2Z + 1 (**sparse**). Every (1,2) coarse plaquette then sits in a cell of its own, and for any set S of (1,2) coarse plaquettes
P(all of S bad) <= z^{|S|}, z = limsup P(all cells bad)^{1/#cells} (torus sides in 4Z). No decay of correlations is used.
(Coarse-site planes in x_3, x_4 are the wrong choice: the plaquette lies in the plane, is shared by cells, and the exponent drops to |S|/4.)
**Mixed orientations.** By pigeonhole P(S) <= z^{|S|/6}. The loss of 6 can be avoided, see section 4.

## 3. Explicit bound on z (V)
**Cost.** If a 2x2 loop has angle >= phi, its four plaquette angles sum to >= phi, so sum s_p >= 4(1 - cos(phi/4)) =: kappa(phi). kappa = 1.17 at c = -1, .87 at c = -.9, .54 at c = -.5. *(Sum of convex functions if all angles <= pi/2; if one is larger, lowering it to pi/2 and raising the others lowers the sum.)* So main's 1.17 beta is the cost of exactly -1; a neighbourhood costs less.
**Theorem 1 (dense z).** z <= P_4(beta) * exp{4 [l(beta) + 2 l(2 beta) - f_-(beta)]}, where l(b) = log int e^{-b(1 - tr U/2)} dU, P_4 = the probability that a product of four independent plaquettes with weight e^{-beta s} is bad, and f_- is any lower bound for the free energy per site.
*Proof.* Numerator: Hoelder with weight 1/2 each over two families: plaquettes containing direction 1, and those containing direction 2. Drop the (3,4) plaquettes (s >= 0). In axial gauge along direction a the plaquettes containing a are independent up to O(L^3) boundary terms. Both families contain all (1,2) plaquettes, which keep power beta and carry the bad events (four plaquettes per coarse one, disjoint); the other four orientations appear in one family each, with 2 beta. Denominator: f_-. []
Lower bound (Jensen, axial gauge, independent links with density ~ e^{lambda tr U/2}): f_- = max over lambda of -beta[3(1 - m^4) + 3(1 - m^2)] - 3[lambda(m - 1) - l(lambda)], m = I_2(lambda)/I_1(lambda).

| c | z < 1 | z < 1/(4e), sheets of one orientation | z^{1/6} < 1/(20e), all orientations |
|---|---|---|---|
| -.5 | beta 46.4 | 51.0 | 91.9 |
| -.75 | 34.5 | 37.9 | 68.9 |
| -.9 | 27.4 | 30.2 | **55.5** |
| -.99 | 20.6 | 23.0 | 43.8 |

(e12/check_e12.py; floating point, no interval arithmetic.) **So rarity is proved from beta = 55.5 for c = -.9.** The loss is about 24 nats per coarse plaquette: about 9 from the Jensen free energy and 15 from the Hoelder splitting.

**True size (N; heat bath. P: L = 8. z: energies from L = 4, integration started at the infinite-volume value log p_0; the L = 4 torus itself has log z larger by .06 (c = -.5) and .25 (c = -.9) at beta = 0. An L = 8 run at c = -.9, sparse, agrees within .11 in log z up to beta 4).**
| beta | 2 | 2.5 | 3 | 4 | 5 | 6 | 8 | 10 |
|---|---|---|---|---|---|---|---|---|
| c = -.9: actual P(bad) | .0139 | .0044 | .0013 | .00013 | 1e-5 | - | - | - |
| z sparse | .014 | .0051 | .0023 | 5.0e-4 | 1.1e-4 | 2.2e-5 | 1e-6 | 4e-8 |
| z dense | .015 | .012 | .0088 | .0043 | .0019 | 8e-4 | 1.4e-4 | 2.4e-5 |
| c = -.5: actual P(bad) | .156 | .070 | .033 | .0071 | .0016 | 4e-4 | - | - |
| z sparse | .16 | .075 | .042 | .014 | .0051 | .0018 | 2.5e-4 | 3.6e-5 |

- At c = -.9 rarity comes from entropy: the Haar probability is already .0187, about 1/(20e). Shrinking the bad set makes it rare at every beta; the price is a larger good set on which mixing must hold. The definition and the rarity threshold cannot be chosen separately.
- At c = -.5 the bad plaquettes percolate (edge-connected) up to beta ~ 2.3 and stop near 2.5 (N, L = 8).

## 4. Summing over connected bad regions
**(V) Area growth is harmless.** The bound and the count are both exponential in the number of plaquettes. A coarse plaquette has 20 edge-neighbours, so there are at most (20e)^n connected sets of n plaquettes containing a given one. The sum converges as soon as z^{1/6} < 1/(20e) = .0184 (log = -4.00), the last column above. In sheets of one orientation a plaquette has only 4 edge-neighbours, so z < 1/(4e) = .092 is enough; at c = -.9 the numerical z meets this at every beta in the table.
**Proposition 2 (V): no loss of 6.** For any S of mixed orientation and 0 <= t <= beta,
P(S) <= e^{-t kappa |S|} prod_h N_h, N_h = lim [Z(weights beta - t on the reflected copies of S in h) / Z]^{1/L^4}, over unit fine cells h.
*Proof.* On S, 1 <= exp(t sum_S s_p - t kappa |S|), the fine plaquettes of different coarse plaquettes being different. Write e^{t s_p} as a product of four factors e^{t s_p/4}, one for each unit hypercube containing p, and use the chessboard estimate with all site planes. Reflection makes four copies of each factor meet on each plaquette of the reflected pattern, which restores e^{t s_p}. []
For S of one orientation every cell meets at most one plaquette of S, and log N summed over cells is 4 int_0^t <s_p> dt' per coarse plaquette, with the pattern plaquettes weakened. N: 4 x 1.12 = 4.5 at t = beta, for beta from 6 to 10. So the exponent is 4.5 - kappa beta: below -4.00 from beta ~ 9.8 at c = -.9 (N).
For mixed S, in the Gaussian approximation log(prod N_h) <= -3|S| log(1 - t/beta) for every S: the projector on exact 2-forms has diagonal 1/2, and -log(1 - x) is convex and zero at 0. This gives an exponent below -4.00 for all S from beta ~ 12.5 at c = -.9 (C).
**Reading.** With true free energies all connected sets would be controlled from beta ~ 10 to 12.5 at c = -.9, up to non-Gaussian corrections that are not bounded. That is not 3.5 to 5. Uniform mixing over all coarse data is guessed to end near 3 (M223). **At this cut the two regimes do not meet.**

## 5. With thin coarse links at a fixed cut it stops helping (V)
**Theorem 3.** For decimation with side ell >= 2, in every Gibbs state and for every n >= 2,
|E chi_n(W)/n| <= r_n^{4 ell - 4}, r_n = I_n(6 beta)/I_1(6 beta) < 1, with r_2 ~ 1 - 1/(4 beta).
So |P(bad) - p_0(c)| <= sum_{n >= 2} n |a_n(c)| r_n^{4 ell - 4}, p_0 = Haar probability, a_n = int_{bad} chi_n dU. For ell >> beta the coarse plaquette is Haar distributed.
*Proof.* Leave out the first link on each side of the loop. No two of the other 4 ell - 4 perimeter links share a plaquette, so given all other links they are independent, each with density ~ exp(beta Re U A), |A| <= 6. In the representation of dimension n the conditional mean of U is a unitary matrix times I_n(beta|A|)/I_1(beta|A|), increasing in |A|. Multiply along the loop. []
**Consequence.** After at most log_2(beta) + O(1) doublings P(bad) is the Haar value p_0(c), no longer exponentially small in beta. For c close to -1 this is still small, but then good no longer means close to the identity: the typical coarse plaquette is random. Meanwhile the scale where the coupling is of order one takes a number of doublings proportional to beta (about 380 from beta = 100, M221). This is the perimeter law of thin loops; it is a property of decimation, not of the proof. A repeated small-field argument therefore needs smeared coarse links, where section 1 leaves only the block planes.
**For smeared links (C).** The cost can stay of order beta_eff at every scale, but z is then a ratio of partition functions per cell of ell^4 fine sites, needed to precision O(1). The bound of Theorem 1 loses O(ell^4). So chessboard estimates turn rarity into a sharp vacuum-energy comparison, which is the ultraviolet stability problem, not an easier one.

## 6. Verdict
- One step: yes. Rarity follows from reflection positivity alone, proved from beta = 55.5 (c = -.9), and sums over connected sheets converge.
- As a repair of M223 in the window beta 1.5 to 10, at fixed c = -.9: no.
- For each fixed beta, z -> 0 as c -> -1 (Theorem 1), but at beta = 3 the proof needs 1 + c ~ 2e-13. The burden then moves to mixing over almost the full group.
- Decimation is the wrong coarse variable for a small-field argument beyond about log_2(beta) steps.
