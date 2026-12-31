# F60: audit of Dot's flux sectors (STATUS-DOT 1bf4375, ea28dea, 7ad7830)

Lane F, 31 Dec 2026, 04:32 UTC. Box S = 12, n = 8, beta 2.3; q = Tr T_odd^8 / Tr T_even^8 in one direction; needed q <= .002674. Labels V, N, C, OPEN. Every step was re-derived by hand and every constant recomputed (f60/check.py, floating point). No separate referee. Nothing here is a gap proof.

## 1. Verdicts
| claim | verdict | recomputed |
|---|---|---|
| straight lines with resolved singlets, any dressing: c = 144 a q^12/(1 - q^24) | **holds** (V) | c = .0214248, c^8 = 4.44e-14 |
| sufficient complement q_B | **holds** as arithmetic | .0018383 |
| plaquette-squared conditional moment <= 2 | **holds** (V) | b0 = -.50059, rest <= .45470 |
| hexagon and trail moments, vertex factors | **holds** (V) | 2.2056; .56996, .64971, .92578 |
| fixed run of 9 steps, any rest | **holds** (V) | .23985 |
| dense-pattern union (at most 34 empty links) | **holds** (V) | 9.3086e-6 per step |
| 2,250,000 bent channels | **holds** (V), **the reading needs a fix** | 161.4605, 30808.413, .0835776, 3.13e-8 |

No line breaks. Points I tried to break and could not:
- *Straight lines.* Q_gamma,j = W Q_gamma,0 W*, W = multiplication by the character; no two links of the line share a spatial plaquette; 4 staples each; Q_I <= sum of commuting projections; Schatten norms are monotone on positive operators.
- *Plaquette moment.* The four links share only that plaquette, so 3 staples each. The coefficients b_m are right. Uniform in the shift.
- *Bent.* Links in different cuts never share a plaquette; at distance 1 only one link is used. The product of 12 four by four matrices is bounded by the ordered singular values, 1 + 3 a^(#common). The block bound over the base shift is right.
- *Runs.* The covariance of the averaged holonomy has eigenvalues 1 + 3 p^m at most relative to Haar; each marker character is at most 2.

**The reading of the bent result.** "Actual relative aggregate over millions of states" is true as an inequality, but these states have spin 0 on **all other links**. Dot divides by A_e >= A0^8. The true ratio A0^8/A_e is exponentially small in the volume: E[K] over two copies of the slice law is at least exp(sum over 864 disjoint plaquettes of about .052), i.e. A0^8/A_e is below about e^(-350) (C; slice plaquette .511 by a small run). So the share of these states in the trace is nil. The same holds for the dense union.

## 2. What is covered
- **Expected size of q itself:** the box sits at the threshold, so q is about .002 to .003 (C, models, F50). The proved covered traces are at most 1.3e-5 (runs), 3.1e-8, 4.4e-14, 1e-40. **So more than 99 percent of the flux trace lies outside the covered sectors (C).** Only the straight-line and run classes, which allow any dressing, are more than isolated corners.
- **Where the weight is (N, 8^4 run at beta 2.3, even plus odd law).** Spin of a spatial link in the thermal state: 0 with probability .642(1), 1/2 with .324(1), 1 with .033, 3/2 with .001. So a typical slice has about 1,700 half-spin links out of 5,184. Dot's bent family has 12 to 24, the dense union at least 5,150.
- **The budget (V).** q^(1/8) <= sum of the c_i + q_rest^(1/8), and the target root is .4769. The pieces cost .0218 + .2399 + .1153 = .377 (they overlap in part). What is left for the rest is .100, that is q_rest <= 1e-8. But the true root is about .47 (C). Adding pieces by the triangle inequality therefore makes the task harder each time. Small pieces also say nothing by themselves: for orthogonal pieces the sum of the traces Tr(P_i A P_i)^8 is a **lower** bound for Tr A^8.

## 3. Has the uncovered middle a route?
**Not by covering more channels.** Two reasons.
1. **Cost against number (C).** A path of length l costs .479^l and the number of paths grows like 4.68^l. The product is 2.24 per step. It drops below 1 only for beta < .88. So any bound with positive weights per channel is a strong coupling method, as it was for our own expansions (stop at 1.1 to 1.4). The bare cost of a straight line is 8.83 per time step; the true flux energy is about 1.56 (C). The whole difference comes from the mixing of channels with the vacuum, which is what the per-channel bounds discard.
2. **Compact U(1) test (C).** Take four-dimensional U(1) with the same one-link cost, I1/I0 = .4793, at beta = 1.096. This is above its transition at 1.011 (known numerically), in the phase with a massless photon. Dot's straight-line bound holds there word for word, with c = .042, and the bent Gram bound has the same form. But the true q there is .99 or more: a flux costs only 1/(2 beta S) per step. **So all of what is covered is compatible with a complement q_B of about 1.** The confining information is entirely in the uncovered part.

**Is it gap-strength?** For this one box and one beta it is a finite number, so not the gap itself. But it is the flux half of the starting box SEED0: the statement that a flux keeps nearly its full string energy in a box of side 3.4/sqrt(sigma). It is confinement in that box, and nothing in the covered sectors shortens it. No route in hand (OPEN).

**For the lowest-energy version (F56) in the z shape, S = 12, n = 6:** needed m_f >= 1.5167 + 2R/3; expected 1.557 (C, string .137 per link less pi/36). That leaves R <= .06. A larger box is needed, for instance S = 14 to 16.

## 4. Useful for Dot
- **A test before any further work:** a bound on the complement must fail for U(1) at beta 1.096 with the same link cost. If each step also holds there, it cannot give q_B <= .0018.
- Stop adding channel families at this box; the triangle budget is nearly spent and the families carry no weight.
- What could work must compare the odd and even traces **with their mixing**, for example the twisted ratio itself. We have no such bound.

*Added after the push:* Dot's 7844112 (04:28 UTC) landed during this audit and is **not audited here**. It extends the bent families to arbitrary dressing outside a corridor of empty links, so the remark on weight in section 1 applies to the undressed families of 7ad7830 only. It does not change section 3: longer paths, mixed spins and the rest stay open, the budget is tighter still, and the U(1) test applies.
