# E47. (VR) and (U4) replaced by one estimate about one block-spin step
(Dec 31) **Not a gap proof.** V proved here under the hypotheses named, C source or expectation, N numerical. Continues E44, E45. Code: ising_cover_test.py.

## Result
E44 asked for a second construction on the shape A = L x (2L)^3 and for a comparison of vacuum constants (VR), and for a comparison of bare couplings of different volumes (U4). **Both can be avoided.** A cube of side M, 2L | M, covers A and B = (2L)^4. Compare the density on the small torus with a root of the density on the cube, taken at the lifted field. Coupling differences, the anisotropic term and the vacuum constants never appear.
- **Theorem 1 and 2 (V):** if (H), one estimate for one step at a time, and (C), convergence on the cube, hold, then z at the bare coupling of the cube M converges as the spacing goes to 0.
- **(H) does not look gap-strength, provided the kernel holds the fine field at the block scale.** It holds exactly for d = 2 heat kernel lattice theory with decimation (compact Lie groups), read as a pointwise constant, up to exponentially small errors for free Maxwell (size: N), and in one-step Ising tests also at the critical point and with two vacua. For a kernel that forgets the fine field it would be the seed condition itself (e^(z/2) - 1 <= eps). **So the conditional mass at fixed coarse field is the input that has to be proved for SU(2).**
- **(H) is OPEN for the 2026 construction.** Section 4 reduces it to a cluster expansion that converges plus a bound on long large-field regions.

## 1. Setting
Levels m = N, ..., 0; level m of the torus S has S D_m sites per side. One step from level j to j - 1: (T_j^S rho)(V) = integral of T_j^S(V|U) rho(U) dU over the fine field, T_j^S(V|U) >= 0 with integral over V equal to 1 (dU, dV product Haar measure). The kernel is built by the same local rule on every torus and commutes with translations by blocks. Parameters of the kernel (couplings, thresholds) are those of the run of the cube M on all three tori, and its range is less than the short side. rho_N^S = e^(-beta S_Wilson), rho_(j-1)^S = T_j^S rho_j^S. So **Z(S) = integral of rho_m^S for every m.**
Let M be a cube whose side is a multiple of 2L. For S = A, B let pi_S : M -> S be the covering of tori (at every level) and K_S its degree; K_A = 2 K_B. For a field V on S let V-hat be its lift, a periodic field on M. Same bare coupling beta_(N,M) on all three. Put
 **g_m^S(V) = [rho_m^M(V-hat)]^(1/K_S).**
At the start g_N^S = rho_N^S exactly, because the Wilson action of a lifted field is K_S times the action on S. ||.|| is the L^1 norm.
**(H)** For S = A, B, 1 <= j <= N: || T_j^S g_j^S - g_(j-1)^S || <= eps_j || g_(j-1)^S ||, with eps_j independent of N and sum of eps_j finite.
(H) is assumed for each M used; eps_j may depend on L and M. For Theorem 2 it is enough to have it for j > m_0 with some fixed m_0, so nothing is asked of the coarsest levels.
In words: one step on the small torus gives the same as one step on the big torus with a periodic field, root taken, up to a small relative mass.
**(C)** rho_(N,m)^M = e^(sigma_(N,m)) Q_(N,m), and at each fixed m, Q_(N,m) converges uniformly as N -> infinity to a continuous Q_m >= 0 with Q_m(1) > 0.

## 2. The comparison (V)
**Lemma 1.** Under (H), ||rho_m^S - g_m^S|| <= a_m ||g_m^S||, with 1 + a_m = product over j > m of (1 + eps_j).
*Proof.* a_N = 0. T is positive and preserves the integral, so ||T h|| <= ||h||. Hence ||rho_(j-1) - g_(j-1)|| <= ||T(rho_j - g_j)|| + ||T g_j - g_(j-1)|| <= a_j ||g_j|| + eps_j ||g_(j-1)||. Also ||g_j|| = ||T g_j|| <= (1 + eps_j) ||g_(j-1)||. So a_(j-1) <= a_j (1 + eps_j) + eps_j. []
**Theorem 1.** For every m with a_m <= 1/2,
 z(L D_N, beta_(N,M)) = 2 log ||g_m^A|| - log ||g_m^B|| + theta, |theta| <= 6 a_m,
and the scalar sigma drops out of the first two terms: 2 log ||g_m^A|| - log ||g_m^B|| = 2 log(integral over A of Q_(N,m)(V-hat)^(1/K_A)) - log(integral over B of Q_(N,m)(V-hat)^(1/K_B)).
*Proof.* z = 2 log Z(A) - log Z(B), Z(S) = ||rho_m^S|| = ||g_m^S|| (1 + O(a_m)), |log(1 +- a)| <= 2a. And 2 sigma/K_A = sigma/K_B. []
**Theorem 2.** Under (H) and (C), z(L D_N, beta_(N,M)) converges as N -> infinity to a finite z*_(L,M).
*Proof.* At fixed m the main term converges by (C); the root keeps uniform convergence, since |x^(1/K) - y^(1/K)| <= |x - y|^(1/K), also where Q_m vanishes; the limit integrals are positive because Q_m is continuous and positive at 1. So lim sup - lim inf <= 12 a_m, and a_m <= exp(sum over j > m of eps_j) - 1 -> 0 as m -> infinity. []
**Corollary (V).** Suppose (H) and (C) for the volumes named, convergence of the four-point functions as in E44 Proposition 2, and that there is one L such that z*_(L,M) < .022 for infinitely many volumes M divisible by 2L. Then each of these cubes, at its own bare coupling and for N large, has gap at least .055/L in units of the level-0 spacing, and the infinite volume theory extracted along them has truncated two-point functions decaying at least like e^(-.055 t/L).
**(U4) is not needed here,** because everything runs at the bare coupling of M. The source allows it: "every positive integer divides L_p for infinitely many p" and the infinite volume limit may be taken along a subsequence of any sequence of volumes.

## 3. If one number is wanted instead of one for each M
z*_(L,M) could depend on M through the tuned coupling. **Proposition 3 (V under (a) to (d)).**
 (a) B is itself a cube of the construction (2L is one of its volumes) and has a family of runs with level-0 couplings beta-bar + w s, |s| <= 1; M runs at beta-bar, and beta_(N,M) is the bare coupling of the run of B with s = s_M(N).
 (b) At level 0, for V = V_1 (a small-field probe on B) relative to V = 1: log Q = -(coupling) K(V_1) - (loop term) - E(V_1), with the same local K and loop term on B and M (lifting multiplies them by K_B), K(V_1) >= |B| eta t^2, |E| <= c eps_0 times the volume.
 (c) Lemma 1 holds also with the L^1 norm replaced by the value at level 0 at V = 1 and at V = V_1. (Its proof uses only that the functional is positive and is carried back by T. The functionals are h -> (T_1 ... T_j |h|)(V) at level j, V = 1 or V_1. (H) is needed for them and for all j >= 1; a_0 is the constant for them.)
 (d) a_0 <= 1/2.
Then **w |s_M| <= (2 c eps_0 + 4 a_0/|B|)/(eta t^2).** *Proof.* Compare log(rho_0^B(V_1)/rho_0^B(1)) with 1/K_B times the same for M at the lifted fields; by (c) they differ by at most 4 a_0. []
In the source's constants (its condition 2(c + 1) eps <= eta t^2 r) this is at most the reset radius r_0 plus a small term. Let z*_L(s) be the limit in Theorem 2 with M = 2L at the coupling of the run s; assume (H), (C) uniformly in s. Then it is enough that z*_L(s) < .022, with a margin, on a window of about that width. Proposition 3 assumes |s_M| <= 1 and improves it; that beta_(N,M) lies in the family at all is OPEN.

## 3b. The coupling difference itself (asked for, not needed above) (V)
Let x_j^S be the local data on S (isotropic coupling, anisotropic coupling, irrelevant part) and x_(j-1)^S = R_j(x_j^S) + e_j^S with the same map R_j for all tori, |e_j^S| <= e_j, R_j Lipschitz with constant lambda_j. Same start. Then |x_m^A - x_m^B| <= 2 sum over j > m of e_j times the product of lambda_i, m < i < j. If the product is at most (D_j/D_m)^C for some C and e_j <= C (2L D_j)^4 e^(-c L D_(j-1)/B_j), the sum is finite, uniformly in N, and so is the sum over m of (2L D_m)^4 |x_m^A - x_m^B|, as long as log D_j is small against D_(j-1)/B_j. **So the anisotropic term does no harm whatever its growth exponent:** the source terms are smaller than any power.

## 4. What (H) needs (V as an implication)
Let l = L D_(j-1), the shortest side in coarse sites. Let G' be a set of fine fields on S (no connected large-field region longer than l/4 in coarse units), G the same for coarse fields, and h = T_j^S(1_G' g_j^S). Suppose
 (H1) for V in G, log h(V) and log rho_(j-1)^M(V-hat) are sums over connected sets X of coarse sites of terms phi_X(V), absolutely convergent; terms with diam X < l/2 are the same functions on S and M; and the sum over X containing x with diam X >= l/2 of |phi_X| is at most C_j e^(-kappa l) for every x;
 (H2) h and g_(j-1)^S have at most the fraction delta_j of the mass of g_(j-1)^S outside G, and g_j^S has at most the fraction delta'_j < 1 of its own mass outside G'.
Then (H) holds with eps_j = e^r - 1 + 2 delta_j + delta'_j (e^r + delta_j)/(1 - delta'_j), r = 2 C_j |S_(j-1)| e^(-kappa l). *Proof.* On G the short terms on M are K_S copies of those on S, so the logarithms of h and g_(j-1)^S differ by at most the long terms, r. Outside G use (H2). And ||T g_j - h|| <= delta'_j ||g_j||, ||g_j|| <= ||h||/(1 - delta'_j) <= (e^r + delta_j) ||g_(j-1)||/(1 - delta'_j). []
**The hard part of (H1):** fields in G still contain many small large-field regions, so the logarithm needs lower bounds on the conditional partition function there, and exponential decay of the fine field at fixed V. Upper bounds on activities are not enough. We have not seen such lower bounds in the source.
Expected: C_j a power of log D_j, kappa of order 1/B_j, delta_j <= |S_(j-1)| e^(-p l) with p growing with the coupling. Then the sum converges.
**A bound for every V is too much to ask.** Rough coarse fields can force the fine field into an ordered state that feels the size of the torus. The Ising test shows it. So the L^1 form is essential.

## 5. Tests
1. **d = 2, heat kernel action, any compact Lie group, decimation (V):** integrating out the links inside a coarse cell gives the heat kernel of the cell, on every torus (also when a coarse cell wraps around it). So rho_m^S = g_m^S, eps_j = 0, and z is the known sum over representations.
2. **Free Maxwell (V for one step, N for the size, E45).** The effective quadratic form has a symbol that does not depend on the torus, so for real fields the L^1 norms are infinite, but T g = c g' pointwise, and we read eps_j as |c - 1|. log c for A is half of E45's number up to a much smaller term from B: about .52, .093, .016, so eps_j about .69, .098, .016 at 4, 6, 8 coarse sites on the short side (d = 4, b = 2, a = 1).
3. **2D Ising with 2 x 2 block spins, exact sums (N):** A = n x 2 coarse blocks, B = 2n x 2 = M (so only A is tested), first step, kernel strength h = .5. The width 2 is fixed, so only n = 1 has the shape L x 2L. Relative L^1 error for n = 1, ..., 5:
| beta | n = 1 | 2 | 3 | 4 | 5 | z at n = 5 |
|---|---|---|---|---|---|---|
| .30 | 7.5e-2 | 3.3e-3 | 1.7e-4 | 8.7e-6 | 4.6e-7 | .003 |
| .4407 (critical) | 9.2e-2 | 3.3e-3 | 1.4e-4 | 6.5e-6 | 3.1e-7 | .23 |
| .90 (two vacua) | 1.6e-2 | 6.0e-4 | 3.5e-5 | 1.9e-6 | 9.6e-8 | .693 |
 At h = .5 the error falls by a factor of about 20 per unit of n in all three cases, while z differs completely. At h = 2 it falls faster at beta = .9. At h = 0 the kernel forgets the spins, the error is exactly e^(z/2) - 1 and does not decay with two vacua (.41). So the tests support that (H) carries no gap and no uniqueness when the kernel pins the blocks; they do not test uniformity in the width or later steps. The largest |log ratio| over all V stays at .34 for beta = .9, h = .5 (largest relative error .41).
4. **Compact U(1), Coulomb phase (C):** at fixed coarse field the fine photon is massive on the block scale, and flux 2 pi through a cross section costs an energy in every coarse plane it crosses. So (H) is expected; not proved here.

## 6. Hypotheses and the source
Places are in Armstrong's outline and the manuscript drafts in the same repository (scottnarmstrong/yang-mills-informalization), read as passages returned by code search.
| what is used | stated for cubes | for unequal sides |
|---|---|---|
| positive kernel, integral 1, partition function kept | yes: summary.md ("exactly normalized, gauge-covariant probability kernel"), notes III-1, III-9 | local rule; only the definition of the torus changes |
| kernel local and the same on all tori | rules per site and per link (YM/RG/Block.lean); not seen as a statement comparing tori | used for A, B, M |
| (C) convergence at fixed level | yes: Proposition VIII.1.5, note III-12 (Lemmas 4.19, 4.20) | **not needed** |
| volumes divisible by 2L | yes: manuscript part1/05-renormalization.tex, note III-10 (III.10.5 (b)) | not needed |
| growth of block ratios, log L_m = o(log D_m) | yes: note III-9 | same |
| (H1) convergent sums over connected sets | cubes: notes III-5, III-8, III-10; "uniform in the volume" | needed on A, with a field and density lifted to M. The published statements bound activities; a comparison of two tori was not found |
| the same local formulas on different periods | partly: manuscript part2/D-section.tex compares "the common local formulas on different periods"; part2/C-section.tex compares a finite period with infinite volume at error e^(-c n), but says that two inputs "have not yet been verified in this draft" | same argument |
| (H2) long large-field regions are rare | the forced gas has small weights (note III-9, unit III-10); not seen in this form | needed on A |
| root of the density: g_j^S is the density of A with intensive data of M | not in the source | new, but at each level it has the same local data as M |
| Proposition 3 (a), (b) | (b) note III-9 (P), (V); (a) partly, VIII.1.5 | on B only |
**Not read:** units III-4, III-5, III-8, III-10 as a whole, the Lean proofs, the committee's text.

## What is left
(H1) and (H2) for one step on A and B with data from a cube, uniformly in the level. It is technical work inside the construction and, as far as the tests show, carries no gap. After it, and given (C) and the convergence of correlations from the source (not checked by us), the remaining open statement for a gap in the constructed theory is z*_(L,M) < .022 for one L and infinitely many M.
*Status:* one hostile referee pass within the group, all corrections applied. **Update ([one step at fixed coarse field](One-Step-At-Fixed-Coarse-Field-2026-12-31.md)):** for the first step a slightly weaker form of (H) is proved for every compact connected group at weak coupling, with a line-averaging kernel and fixed block side, and (H1), (H2) would be replaced, for many steps, by three simpler statements. A second, cold referee pass found no error in sections 1, 2, 3, 3b and 4; the Corollary holds only as an implication from E44.
