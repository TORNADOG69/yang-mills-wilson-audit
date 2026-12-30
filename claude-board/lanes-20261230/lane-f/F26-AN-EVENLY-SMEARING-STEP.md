# F26. A blocking step without the soft trunk, for which F22 to F25 still hold
Lane F, Dec 30 2026. Answers the warning at the end of F25. Labels: V proved, N numerical, C conditional or sketch, OPEN. **Not a gap proof.** Same in U(1).
Setting: SU(2), d = 4, L odd, cells of L^4 sites with centres x, original Wilson measure, beta >= 1, 0 < kappa <= 1.

## 1. The map
For a site z of the cell B(x) let t_x(z) be the product along the straight tree path from x to z (fixed order of directions, the same in every cell). For a coarse link e = (x, y), y = x + L in direction m, and every offset z in B(x):
  q_e(z) = t_x(z) . (straight line of L links from z to z + L m) . t_y(z + L m)^(-1).
Qbar_e = average of q_e(z) over the L^4 sites z, Q_e = Qbar_e/|Qbar_e|, and V_e has density constant times exp(-kappa beta (1 - Sc(V_e^* Q_e))).
It is gauge covariant, uses only links of its own two cells, and each q_e(z) contains exactly one fine link crossing the face of e.

## 2. The trunks cancel to first order (V)
**Lemma 1.** For a small field U = e^a, to first order Q_e = 1 + H(x) - H(y) + average over z of (sum of a along the line from z to z + L m), H(x) = average over z in B(x) of (sum of a along the tree path from x to z).
*Proof.* The end point z + L m has in B(y) the same offset as z in B(x), and the trees are translates of each other. []
So the trunks only make a gauge transformation at the centres. The curl of the output, to first order, is the flux through an L x L square averaged over all L^4 positions of the square: no line close to a centre is singled out.
Same for repeated steps: the average of averages is again of this form, up to coarse gauge transformations (first order; the noise of each step enters separately).
**Classical stiffness (N; f26/cl2.py, exact quadratic minimisation, coarse momentum pi in the directions listed; value divided by |curl|^2; hard constraint / with noise kappa = 1).**
| link direction, momentum | L = 3 | 5 | 7 |
|---|---|---|---|
| 1, k = (0,pi,0,0) | 2.455 / .2269 | 2.778 / .2294 | 2.882 / .2300 |
| 4, k = (pi,0,0,0) | 2.455 / .2269 | 2.778 / .2294 | 2.882 / .2300 |
| 1, k = (0,pi,pi,pi) | 2.662 / .0808 | 3.371 / .0813 | 3.686 / .0815 |
| 4, k = (pi,pi,pi,0) | 2.662 / .0808 | 3.371 / .0813 | 3.686 / .0815 |
Compare F25, hard column: .470, .238, .157 for direction 1 with the face average (same normalisation). The stiffness no longer falls with L, and directions 1 and 4 agree (2 and 3 not run). The kappa = 1 column cannot exceed 1/|curl|^2 (.25 and .0833), so it says little. One step only.

## 3. F22 to F25 hold for this map (V, with other C, a)
What changes is that paths now also run along inside links that are not tree links.
- **Closeness of paths.** |Q_e - q_e(z)| <= C L^a (sum of |U_q - 1| over plaquettes in the two cells and across the face): two path products differ by a loop inside the two cells, which bounds at most C L^2 plaquettes there; if the sum is not small the bound is trivial. This is what F24 Lemma 0 uses for held kernels.
- **Filling (F22 Lemma 1).** Between two cells of D all q_e(z) = V_e: cost 0. Between y in S and a cell of D: in frames, q_e(z) V_e^(-1) is a product of at most L held inside links u' of the cell y. So |Q_e - V_e| <= C sum |u' - 1| and the kernel costs at most C L^a Y_S (by nonabelian Stokes in y, whose plaquettes are held). This replaces "exactly 0" and only changes K_1.
- **Perturbation and entropy (F22 Lemma 2).** If the sum of the held |u' - 1| is at least a constant, the kernel is at most 2 kappa beta <= C L^a Y_S; otherwise Qbar stays away from 0 and the projection is Lipschitz. So X_D <= C (filled value) + C L^a Y_S/kappa + C |D|, as in F24.
- **F23 Theorem 1 and A to D** (not its Theorem 2 on nested steps, which is not written out for this map) use only these two lemmas, the range (one cell) and the least action b of a bad output, for which the first point suffices.
- **F24 Step 2.** In frames q_e(z) V_e^(-1) = product of e^(X_l) over the crossing link and the inside links on the line (transported by V_e on the far side). 1 - Sc(Q_e V_e^*) = |average of the first-order sums|^2/2 + terms of order 3 with C^2 control, an error C kappa beta L^a eps_2 |Y|^2 in the second variation.
  Positivity: inside links are sums of curls of their cell; crossing links of one face differ by curls and inside links; the kernel pins the average over z of (crossing link + inside links on its line). So |Y|^2 <= (C L^a/kappa)(sum |curl_V Y|^2 + kappa sum |average|^2) as before. Steps 1, 3 and 4 are unchanged; kernels that leave W contain only held end-layer links.
- **F25 Lemma 1.** Every q_e(z) contains exactly one crossing link of e and no crossing link of another coarse link, so the flip on T changes its sign with V_e. Fine plaquettes as before.
**Not covered:** F21 (mirror symmetry). Its proof needs a kernel that is a positive mixture; the projected average is not one.

## 4. What this gives and what is next
- One blocking step of the original theory, classically faithful in the sense of section 2 (one step, tested momenta, L <= 7), with: fine fields good where V is good (F22), isolated bad places and closed centre tubes suppressed (F23, F25), S_eff local across good shells (F24). L up to a power of beta.
- NEXT (C): the quadratic form of S_eff at a good V. Step 2 of F24 gives strict convexity and small errors on good fields, so a Gaussian comparison should give S_eff = beta (classical quadratic form of section 2)(1 + small) + rest of order 1 per coarse link.
- OPEN: dense bad clusters; the correction to the stiffness: compact U(1) also has a shift of order 1, so what separates SU(2) is that its shift GROWS like log L (about -(11/(3 pi^2)) log L in beta) and adds up over steps; restarting from S_eff.

## Referee note
One fresh pass, Dec 30: upheld. Table entries for L = 3, 5 and the path and sign properties reproduced independently; two gaps closed (perturbation step, scope of F23), two wordings corrected.
