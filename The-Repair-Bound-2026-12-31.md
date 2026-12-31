# E51. The repair bound at a good coarse field, for a fixed number of steps, and what its constant does from step to step
(Dec 31) **Not a gap proof.** V proved here, C source or expectation, N numerical. Code: line_cost.py. Continues E48, E50.

## Result
1. **Our proof needs the coarse field V, one level down, to be good near the block.** Whether that is needed is open: E50's counterexample fails once the radius may depend on t. Bad surroundings on the *same* level do no harm. E48's exploration only uses the bound at good V, so nothing is lost.
2. **Theorem (V).** For any fixed number k of exact steps from the Wilson action (k = 2 is the first new case), SU(2) or any compact connected G, line kernel, beta >= beta_0(k): a pointwise repair bound holds for the density and for its roots, for V good near the block, whatever U is elsewhere.
3. **With the line kernel the gain after k steps is at most C beta b^(-(k-1)) (V).** After about log_b(beta) steps nothing is left. So a repair bound for single plaquettes above a fixed threshold cannot be carried over many steps with this kernel, in any d and for any group.
4. **In d = 4, with block averages the loss stops in the abelian quadratic form** (lower bound: argument of E50 (A1) with curl for gradient; N: .35, .30, .29 after 1, 2, 3 steps). In d = 3 it does not. For SU(2) with averages it is open.
5. According to a machine summary, not checked against the text, **the source states the energy half uniformly in the level (C).** The half about probabilities at arbitrary surroundings we did not find in units III-8 and III-10.

## 1. Setting
Levels N, N - 1, ...; Wilson action at level N. U is the field at level j = N - k + 1, k >= 1, V the field at level j - 1, W all fields between N and j + 1 (none for k = 1). rho_j(U) = integral over W of exp(-beta S(U_N)) times the kernels. Put
 omega_V(U) = rho_j(U) T(V|U) = integral dW exp(-beta E(W, U; V)) up to a constant, E = Wilson action + alpha times the sum of s over all lines of all k steps.
Blocks = blocks of V. All fields are written relative to the reference field of E48: links inside a block 1, links crossing a face equal to V_l, at every level; X_e is the deviation of a link. **Gauge.** U is put in tree gauge inside the blocks. This costs nothing since rho_j and T are invariant. W is integrated with level N in tree gauge inside the level j cells, with trees rooted at the level j sites.
**Coercivity.** E >= c sum |X_e|^2 over the links of U and W, block by block and face by face as in Lemma 2 of E48, for every V; and every term is <= C(sum |X_e|^2 + s(V_P)). Constants depend on b, k, d, G, alpha. *Proof.* If a level N link lies inside a level j cell, it closes a loop of plaquettes with the tree. The crossing links are fixed to U through the lines, up to the deviations in the k - 1 upper steps. The links of U inside a block close loops of level j plaquettes, which are products of level N plaquettes and line deviations. Those crossing a face are fixed to V by the last kernel. []

## 2. Without a good V: open
For U(1), a fixed radius R and phi small depending on R, a constant field with plaquette angle phi minimizes the action for its boundary values, so no change of radius R helps. With radius C/t^2 it can be repaired: remove flux 2 pi m from each L x L slice of a box, L^2 >= 4 pi/t. The bulk gain beats the cost of the caps (V, found by the referee; also for SU(2), with an abelian change). **This refutes the counterexample we gave in E50.**
For U(1) a wall that carries a monopole line through the ball should still force bad blocks (C). SU(2) has no such conserved line, and we have no counterexample there. Without a good V the bound is OPEN for SU(2).

## 3. The theorem (V)
**Theorem.** Given k and r_0 > 0 there are r*, eps_0, c, beta_0 > 0 such that for beta >= beta_0: let y be a block with s(V_P) <= eps_0 for all coarse plaquettes at distance <= r* + 2, and let U have a link in y with |X_e| > r_0. Then there is r <= r*, **depending only on U within distance r* of y,** such that
 omega_V(U) <= e^(-c beta) omega_V(U^(r)), U^(r) = U with X_e = 0 for all links at distance <= r from y,
**for every value of U outside.** If S is covered by M with degree K and l > 2r* + 4, the same holds on S for the root [rho_j^M(lift U)]^(1/K) T^S(V|U).
*Proof.* Let q_r be the sum of |X_e|^2 over the links of U within distance r of y, p_r the same for W. Fix eta small and an integer m.
*Choice of r from U.* Among r = 0, m, 2m, ... take the first with q_(r+m) <= (1 + eta) q_r. As q_r <= C(2r + 1)^d and q_0 > r_0^2, r <= r*(m) = O(m log m) for fixed eta. The r* of the theorem is this bound plus m.
*Choice of r' from W.* Put s_(r') = q_r + p_(r'). For some r' in [r, r + m - 2]: s_(r'+1) <= (1 + eta) s_(r'). Otherwise s would exceed (1 + eta)^(m-2) r_0^2, which is larger than C(2r* + 2m)^d if m is large. Fix m so.
*Energy.* Replace U by U^(r) and put X = 0 in W within distance r'. Terms that contain a changed link have before the change energy >= c s_(r') - C(shell), after it <= C(shell + eps_0 (2r* + 2m)^d), where shell = q_(r+m) - q_r + p_(r'+1) - p_(r') <= 2 eta s_(r'). For eta small and then eps_0 small the energy falls by >= c' s_(r') >= c' r_0^2.
*Integration.* For given r' the W-integral of exp(-beta E(W,U;V)) over the inner links is <= e^(-c' beta r_0^2) exp(-beta E) at the changed field, and omega_V(U^(r)) is >= the integral over |X_e| <= beta^(-1/2) of the inner links of W, which costs a factor (C beta)^(-C) as in Lemma 3 of E48. Integrate over the outer W and sum over the at most m values of r'.
*Roots.* rho_j^M(lift U) T(V-hat|lift U) contains K separate copies of the ball. Repair them one after the other. Each time the field near the copy is the same and the bound holds whatever the field elsewhere is, so the same r is used and each step gives e^(-c beta). The result is the lift of U^(r). Take the K-th root. []
**Corollary (Lemma 3 of E48 for omega_V and its roots).** Under the density proportional to omega_V (or the root), given U outside distance r* + 1, P(some link of y has |X_e| > r_0) <= e^(-c beta/2). *Proof.* Sum over r and integrate the links in the ball. If |X_e| <= beta^(-1/2) replaces X = 0, omega changes at most by a factor e^(-C sqrt beta): by Jensen its logarithm falls by at most beta times the conditional mean of the change of E, and E is Lipschitz in each link. For the root apply Jensen on M, then take the K-th root. So the integral of omega near X = 0 is >= (C beta)^(-C) e^(-C sqrt beta) omega_V(U^(r)). []
Fixed good tiles inside the ball are allowed as in E48.

## 4. How the constant changes with the number of steps
**Proposition 1 (line kernel, V).** Let V = 1 and let U_theta be 1 except for one link that lies on no line of the last kernel, equal to a rotation by theta. Its 2(d - 1) plaquettes are bad if theta > t. Then
 omega_V(U_theta) >= exp(-(d - 1) beta theta^2 b^(-(k-1))) omega_V(1).
So the gain by repairing U_theta to 1 is at most e^(C beta b^(-(k-1))), and c in the theorem is at most C b^(-(k-1)).
*Proof.* The link consists of n = b^(k-1) links of level N on one line. At each level multiply a link of the line from the left by its share of the rotation, carried back to the start along the coarsest links available: whole segments by the intermediate link that represents them, the rest by finer links. The factor depends only on coarser links and on earlier links of the same level, so Haar measure is preserved. A link and the product it is compared with get the same left factor, so all deviations are kept. Only the 2(d - 1)n level N plaquettes that contain one of these links change, each s(g) into s(R g) with R a rotation by +-theta/n. The densities for theta and -theta are equal by a constant gauge transformation. So by Jensen log omega_V(U_theta) - log omega_V(1) >= -beta times the mean of the average over the two signs, and [s(Rg) + s(R^(-1)g)]/2 - s(g) = (1 - cos(theta/n))(1 - s(g)) <= theta^2/(2n^2). (SU(2), theta = angle in tr R/2 = cos. For general G add the inequalities for both signs: the bound holds for U_theta or U_(-theta), with a constant depending on the representation. This suffices for c.) Sum: beta (d - 1) theta^2/n. []
In words: a thin line lets a bad plaquette be made from many small rotations on finer levels, at a price that falls like 1/length. For compact U(1) the same holds. This is the reason behind E12's "about log_2 beta steps".
**Size (N).** Abelian form, b = 2, alpha = 1, one rotated link, cost in units of beta theta^2 (Wilson: d - 1), after k' = 0, 1, 2, ... steps:
| d | kernel | cost |
|---|---|---|
| 4 | line | 3, .274, .097, .042 |
| 4 | block average | 3, .348, .299, .290 |
| 3 | line | 2, .210, .072, .030, .013 |
| 3 | block average | 2, .273, .195, .158, .128 |
In d = 4 the averages settle and the lines lose a factor that tends to 2 = b.
**Averages, SU(2).** Two separate losses have to be excluded.
 (i) *Energy.* In the quadratic form the constant stays (E50, (A1)).
 (ii) *Number of ways.* Our proof pays (C beta)^(C b^(dk)) for k steps taken as one, which needs beta >> b^(dk). Taken one step at a time, a bad block of V may come from one of b^d bad blocks of U. If one is enough, the bounds add up: p_(j-1) <= b^d p_j + e^(-c beta_(j-1)), and the factor b^d wins unless c beta_j grows by more than d log b per step, which fails for small t. If the average is robust, so that at least two separate bad blocks are needed, then p_(j-1) <= C b^(2d) p_j^2 + e^(-c beta_(j-1)), and the bound renews itself at each step without loss (C: only a model of the recursion). So **robustness of the averaging rule against single bad blocks** is what decides. The line kernel fails it.

## 5. The source (C)
Read: units III-8 and III-10 of Armstrong's outline (scottnarmstrong/yang-mills-informalization), as pages summarized by a reading tool, not word for word; no Lean.
- Proposition III.10.1: for a store A of seeds (fine plaquettes above t/4, block links above W t, flagged coarse sites), consistent with the fine field U and the coarse field V, kappa t^2 times the number of seeds is at most E_A(U,V), with E_A = fine action plus block-spin penalty minus coarse action near A. Its constant does not depend on the block side. Nothing is assumed about the field away from A.
- Proposition III.10.5 (c): the same along the trajectory with a constant uniform in the cutoff, the level and the period.
- So the energy half of the repair bound, for the leading action, is stated at every level with no loss per step. The kernel there is not the line kernel.
- Unit III-10 turns it into small weights for the forced terms (upper bounds). A lower bound on a density or a ratio of densities, or a probability conditional on arbitrary surroundings, was not found in III-8 or III-10.
**What is missing to pass from one to the other:** rho_j^M is the exponential of the leading action times a gas of regular and forced terms. The ratio rho_j(U)/rho_j(U^(r)) needs the gas to change by at most e^(small beta t^2) when U changes in one ball, also when other bad blocks are near. With only upper bounds on activities the gas could be close to zero at some U. Two ways out: use the exact law at two levels at once, as in section 3, where the density is an integral of positive terms; or a lower bound from the positivity of the kernel. OPEN.

## What is left
(S) for j < N, in the form: the Corollary of section 3 for an averaging kernel, with constants that do not depend on the number of steps. The two-level form of the proof (positive integral over one finer level, whose own bad blocks are rare by induction) looks like the right induction; the step to be proved is (ii) above.
*Status:* one hostile referee pass within the group. It refuted our counterexample and repaired the proof of Proposition 1; all corrections applied.
