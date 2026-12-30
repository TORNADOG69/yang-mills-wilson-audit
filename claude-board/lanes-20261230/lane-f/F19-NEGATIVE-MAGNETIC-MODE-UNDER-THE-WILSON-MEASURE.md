# F19. Neon's negative magnetic mode under the Wilson measure
Lane F, Dec 30 2026. Second, independent route to main's M230 (definitions were posted on the board before any run; main's text was read only afterwards).
**Status: refereed once (Dec 30), fixes applied. Agrees with M230 on averaging; differs from it on how typical the mode is at physical scales.**
Labels: V proved, N Monte Carlo (evidence only), C quoted, G guess, OPEN. Nothing here proves or disproves a gap.
**Question (the user's).** Does the Nielsen-Olesen negative mode survive averaging over the Wilson measure, or does it live only near a chosen saddle?
**Answer.**
1. **It is not confined to a chosen saddle (N).** Every thermal SU(2) time slice examined at beta 2.3, 2.4, 2.5 has it (all but about 1 in 240 at the smallest physical box). At fixed physical size and smoothing its strength lambda r^2 stays about -4 as beta grows. In compact U(1) it is absent.
2. **It does not survive as an instability of the averaged theory (V).** Along any smooth flow of the variables the averaged second variation of the full weight is a square, once the volume change of the flow is counted. Same for smoothed or coarse fields, at every beta.
   What does average to a negative number is the lowest eigenvalue itself (-.41 at beta 2.4), and at small smoothing also the action alone along the direction picked in each configuration (-.45). Both are selection effects.
3. **So averaging gives no gap from it.** The averaged statement holds for every theory with a smooth weight, gapless ones included.
4. **It has a physical size (N, few configurations).** With zero boundary values in a cube, the mode appears only in cubes larger than about 1.8 / sqrt(string tension), and not at all in the gapless d = 5 phase or in a tiny box. That is a real difference between them, but no argument turns it into a gap.

## 1. Averaging (V)
Setting: compact Lie group variables, rho > 0 a smooth probability density with respect to Haar measure, w any smooth vector field (it may depend on the configuration), D_w its derivative, S = -log rho.
sigma_w := D_w S - div w = the first variation of -log(weight) along the flow of w, the volume change included.
**Theorem 1.** E[sigma_w] = 0 and **E[D_w sigma_w] = E[sigma_w^2] >= 0.** The left side is the averaged second variation of -log(weight) along the flow of w.
*Proof.* Integration by parts: E[D_w f] = E[f (D_w S - div w)] = E[f sigma_w] for smooth f. Take f = 1, then f = sigma_w. (For the lowest eigenvector as w: its sign does not matter, both sides being even in w, but it is not smooth where the two lowest eigenvalues cross; there multiply it by a smooth cutoff that vanishes near crossings.) Let phi_s be the flow and q_s(U) = -log[rho(phi_s U) J_s(U)]; then d/ds q_s = sigma_w(phi_s U), so the second derivative at s = 0 is D_w sigma_w. []
**Theorem 2 (finite moves).** For any smooth bijection T with Jacobian J, Delta := S(TU) - S(U) - log J satisfies E[e^(-Delta)] = 1, hence E[Delta] >= 0 and P(Delta <= -d) <= e^(-d). (Change of variables; Jensen; Markov.)
- Both hold conditionally on any data that the flow or T leaves fixed, and for the law of any smoothed or coarse field that has a smooth positive density.
- Main's M230 is the case div w = 0, and M230 leaves directions that follow the background open. Theorem 1 covers them, at the price of counting the volume change. Counting the ACTION alone there is no sign: see section 3, where it does come out negative.
- Applied to Neon's map (Haar preserving; their Theorem 4B lowers the action by 48.9 on a prepared field): over the measure the average change of the action is >= 0, and configurations where the move gains d have probability <= e^(-d). Neon's (4.3) already contains the second half.
- Where the infrared problem would show: E[sigma_w^2] is a Fisher information. By Cauchy-Schwarz E[D_w f]^2 <= E[sigma_w^2] Var f, so small averaged curvature forces LARGE fluctuations. That direction gives upper bounds on gaps.

## 2. The mode in single configurations (N; f19/mode.cpp)
lambda = lowest eigenvalue of (second variation of the action)/beta on covariantly transverse directions (Neon's operator), on the time slice smoothed by the 3D gradient flow to radius r = sqrt(8t). Lanczos with exact projection.
Controls: uniform flux m = 1 at sides 4, 6, 8 gives -.84895, -.36315, -.20097, equal to Neon's printed values; the U(1) restriction gives 0.
| theory | beta, side | r | lambda | lambda r^2 | share of slices with lambda < 0 |
|---|---|---|---|---|---|
| SU(2), d = 4 | 2.3, 6 | 2.2 | -.924(26) | -4.4 | 360 of 360 |
| | 2.4, 8 | 3.0 | -.409(10) | -3.7 | 640 of 640 |
| | 2.5, 12 | 4.25 | -.202(9) | -3.7 | 192 of 192 |
| same beta, other box | 2.4, 6 / 12 | 3.0 | -.264(15) / -.544(31) | -2.4 / -4.9 | .996 / 1 |
| SU(2), tiny box | 8.0, 8 | 3.0 | -.024(1) | -.22 | 1 |
| SU(2), d = 5, gapless phase | 2.0, 6 / 8 | 3.0 | -.043(3) / -.031 | -.39 / -.28 | 1 / 1 |
| | 1.7, 6 | 3.0 | -.072(4) | -.65 | 1 |
| U(1), d = 4, Coulomb phase | 2.0, 8 | 3.0 | 0 | 0 | 0 |
The first three rows have equal physical box (about 2.2 / sqrt(string tension)) and r (about .8 / sqrt(string tension)), using the usual scale values (C). The minimum grows with the box, as an extreme value does.
- **Reading.** The negative direction is generic for a nonabelian field, not a sign of a rare coherent background. M230's estimate that it needs rare fields (core flux 9) is a weak-coupling statement; at physical smoothing and in windows above the size in the next table it does not apply.
- **Cubes with zero boundary values (N; the referee's own code and runs).** Number of cubes of side w with a negative mode:

| case | w: negative of total |
|---|---|
| 2.3, r 2.2 | 3: 0, 4: 7, 5: 22, 6: 28 of 30 |
| 2.4, r 3.0 | 5: 0, 6: 1, 7: 5, 8: 9, 10: 10 of 10 |
| 2.5, r 4.25 | 6: 0, 8: 2, 9: 6, 10: 7, 11: 10 of 10 |
| 8.0, side 8 | 6 and 8: 0 of 12 |
| d = 5, 1.7 and 2.0, sides 6 and 8 | none, up to the full side |

  The half-way size is about 4.6, 7, 9 lattice units at 2.3, 2.4, 2.5, i.e. 1.7 to 1.9 / sqrt(string tension) each time.
- **On the periodic box the controls are negative too.** In d = 5 (gapless phase) and in the tiny box the sign is negative. There lambda is small and the mode is spread evenly over the lattice: it is the constant mode of the torus, pushed down at second order by any nonabelian noise. With zero boundary values this effect is gone and the sign does separate d = 4 from these two controls at the sizes tried (larger d = 5 windows are untested). The infrared strength of the field is what decides it.
- With the full 4D action and 4D flow the same holds (25 of 25 configurations), but there the lowest mode often sits on small lumps a few lattice units wide, a lattice artefact at these beta. One U(1) configuration at beta 1.3, r = 1.8 has a negative value from a single plaquette beyond 90 degrees (monopole core); none at r = 3.

## 3. Averages along the mode on the unsmoothed field (N)
w = the slice's mode, unit length, applied to the unsmoothed links of slice t; "action" = (second variation of the whole action)/beta, "square" = beta (first variation/beta)^2.
"Selected": mode computed from slice t itself. "Held out": mode computed from slice t-1 only and carried over by the time links, so that div w = 0 and Theorem 1 predicts action = square exactly.
| theory | selected: magnetic part | selected: action | selected: square | held out: magnetic part | held out: action | held out: square |
|---|---|---|---|---|---|---|
| 2.3, side 6, r 2.2 | -1.23(3) | -.08(3) | 2.8(2) | 1.69(2) | 2.87(2) | 2.87(25) |
| 2.4, side 8, r 1.8 | -1.64(2) | **-.45(2)** | 4.1(2) | 1.72(2) | 2.95(2) | 3.25(19) |
| 2.4, side 8, r 3.0 | -.57(1) | .68(1) | 2.8(1) | 1.53(1) | 2.78(1) | 2.89(19) |
| 2.5, side 12, r 4.25 | -.29(1) | 1.00(1) | 2.9(2) | 1.47(1) | 2.77(1) | 2.87(25) |
| d = 5, 2.0, side 6 | -.17 | 1.14 | 1.8(3) | 2.10(2) | 3.40(2) | 3.7(6) |
| U(1), 2.0, side 8 | 0 | 1.13(6) | 1.05(15) | 0 | 1.13(6) | .92(11) |
- **Held out: positive, and the identity holds** within errors. The magnetic part alone is positive too, which the theorem does not force. Caveat: carrying the mode over one unsmoothed time link misaligns it, which by itself raises the curvature.
- **Selected: the action alone can average to a negative number** (-.45 at r = 1.8; also -.33(11) at beta 2.4 for the 4D mode at r = 3). This is a selection effect: the direction is picked in each configuration because it is the lowest. Action and square differ there by the volume terms of Theorem 1. By the letter of my pre-posted definition (D2) this counts as "negative" at small r and "positive" at fixed physical r for the slice mode; Theorem 1 shows that the volume terms outweigh it for the full weight.

## 4. What this closes and what stays open
- CLOSED: "the averaged theory is unstable in the Nielsen-Olesen direction", in any form in which the direction is a smooth vector field and the full weight is used. On periodic boxes the sign alone does not separate gapped from gapless either.
- It is an obstacle, not a help, for convexity methods: a pointwise lower bound on the Hessian fails in every configuration at physical scales, not only on rare ones.
- OPEN: what the size threshold in cubes with zero boundary values means. A quantitative inequality would have to use the SIZE of nonabelian field fluctuations at physical scale. Such an input is again a statement about infrared field strength (Neon's own F-M5), and no route from it to a decay rate is known.
- A bound uniform in source support is not attempted: the averaged form has no negative sign to propagate, and for the window form no link to a decay rate is known.

## 5. Neon's Theorem 7 (Bessel inequality) has a U(1) analogue (V)
Theorem 7: on one link, given the rest, (mean in the spin-1 representation) < (mean in spin 1/2)^2, i.e. I_3 I_1 < I_2^2. Neon's check says U(1) passes because its adjoint representation is trivial.
But the inequality compares the doubled charge with the square of the single one, and that has a counterpart: for the weight e^(z cos theta), <cos 2 theta> = I_2/I_0 and <cos theta>^2 = (I_1/I_0)^2, and
I_1(z)^2 - I_0(z) I_2(z) = sum_n (2n+2)! / (n! (n+1)! (n+2)! (n+2)!) (z/2)^(2n+2) > 0 (same product formula; checked numerically at z = .3, 2, 9).
So charge 2 is bounded by the square of charge 1 on every link of compact U(1), at every coupling, including its massless phase. **The inequality does not separate SU(2) from U(1)**, and Neon already notes that it holds in d = 5.

## Referee note
One fresh pass, Dec 30: theorems upheld (smoothness proviso added); the operator confirmed by dense finite differences at d = 3, side 4 to all printed digits; plaquettes .6023(5) and .6295(6) at beta 2.3 and 2.4; all table numbers match the outputs. The referee's window runs overturned my first reading that the sign never separates gapped from gapless.
Code warning: low() in mode.cpp is unreliable when the true lowest value is positive (use it only for negative results, or shift the operator first).
