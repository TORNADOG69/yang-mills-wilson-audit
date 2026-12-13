# Large-field decoupling for the one-step fiber: bad blocks cost e^{-a(beta)} each, uniformly in volume (2026-12-13)

Stacked on #95 (two-sided small-field normalization), #93 (large fields are local), #92 (fiber pivot,
analyticity) and #78 (flat Hessian). Checker: `check_fiber_decoupling_20261213.py` (7 checks, about 50 s).

## What this is

#95 bounded log Z_SF, the fiber integral with every block small-field, against the Gaussian. #93 showed a
bad block is witnessed by a big plaquette nearby. What was missing is the step between them: comparing the
full integral Z (every block either good or bad) with Z_SF, with errors that are local, so that they do not
grow with the volume. That is the "decoupling of good and bad regions" from #95's handoff.

Two naive routes fail, and the checker shows why (section 1). The route that works uses one structural
fact, proved here: **on the small-field region the fiber measure is strongly log-concave** (section 2).
That gives Brascamp-Lieb, and with the color-rotation symmetry it gives a clean comparison of the good
region's integral under different boundary data (section 3). The good region's normalization then cancels
exactly between Z_B and Z_SF, and what is left is local (section 4).

Result (section 5), at flat block spins and zero twist, assuming one hypothesis (H_J) about the pivot
weights and #95's numeric symbol floor:

    log Z_SF <= log Z <= log Z_SF + N_b log(1 + e^{-a(beta)}),

with a(beta) explicit, a > log 10 from beta = 10^55 (proved constants) or 10^44.75 (with one checked
constant). Combined with #95, the one-step fiber free energy per block is Gaussian up to delta + e^{-a}.

## 0. Setting and notation

As in #92 to #95: L^4 torus, blocks of side 2, comb gauge with tree links fixed at 1 (flat, theta = 0),
block spins fixed at 1, pivots solved by #92's closed form. Fiber links in rescaled exponential
coordinates b_l = sqrt(beta) a_l in R^3, 45 per block. The potential is

    V(b) = beta S(U(b)) - sum_e log w_e(b) - sum_l log h(|a_l|),

with w_e = x^3 / (4 sqrt D) the pivot weight (512 at flat) and h(s) = (sin s / s)^2 the Haar density.
K is the flat Hessian of beta S in b (#78), K >= lambda := 0.11154 (#95's symbol floor, numeric).

A block is **good** if all its fiber links have |b_l| <= rho and its pivots are on the + root of #92;
otherwise it is **bad**. For a set B of blocks, Z_B is the integral with exactly the blocks of B bad, so
Z = sum_B Z_B and Z_SF = Z_{empty}.

## 1. Two naive routes fail (checked)

**Conditioning on boundary data.** For a region Lambda' with boundary data b outside, the conditional
Gaussian mean is m = -K_{Lambda'Lambda'}^{-1} K_{Lambda' out} b. Its sup-norm amplification
kappa = max_l sum |(K^{-1}K)_{l l'}| is 12.84 (one block) and 15.62 (2^4 cube); check 2. So boundary data
at the small-field radius can push the conditional mean to 15 rho, outside the small-field region. A
conditional version of #95 with the same rho on both sides is false in the worst case.

**Dropping the coupling.** Removing the plaquettes that touch both Lambda' and its complement leaves a
quadratic form with exact zero modes, 9 s^3 of them for an s^4 cube of blocks (9 and 72 for s = 1, 2;
check 2). So the "free boundary" good region is not strongly confined and Jensen against it gives nothing
local.

## 2. Strong log-concavity on the small-field region (proved, given the symbol floor)

**Theorem 1.** Let t = sqrt(3) rho / (R sqrt(beta)) with R = 0.0345 (#92's polydisc) and 3t < 1. On the
region where every fiber link has |b_l| <= rho, for any set of fiber links held fixed at small-field
values,

    Hess V >= K - delta,    delta = C_act t/(1-3t) + C_J / beta,

with C_act = 3 * 379 * 54 M / R^2 (M = 4.424 from #92) and C_J = 3 * 42 * 2 j(t + 1/2) (R/4)^{-2}, where
j(tau) = (tau^2/8)/(1 - tau^2/4) + 3u/(1-u), u = 1.5 tau/16 is #95's bound on |log(w_e/512)|.

Proof. Haar: -2 log(sin s/s) is increasing and convex on (0, pi), so the Haar term is a convex radial
function of each a_l, and its Hessian is >= 0. Action: write beta S_p = Q_p + r_p with Q_p the quadratic
part. #92 gives |r_p| <= M tau^3/(1 - tau) on the complex polydisc |a_l|_1 <= tau R. In b-coordinates,
Hess_b(beta r_p) = Hess_a(r_p). At a real point with |a_l|_1 <= tR, Cauchy on discs of radius tR in two
coordinates (so tau = 3t) gives every second derivative <= 2 * 27 M t / (R^2 (1 - 3t)). By Gershgorin,
the sum over plaquettes has operator norm <= 3 * max_l sum_{p ni l} |D_p| * that, with D_p the set of fiber
links p depends on (through pivots). Exact enumeration gives max sum |D_p| = 379 (check 3). Jacobian:
same argument with radius R/4 and #95's sup bound j, divided by beta; pivot sets have size 21 and
max_l sum |D_e| = 42 (check 3). The constraint |b_l| <= rho is convex. ∎

Since any principal block of K is >= lambda (interlacing), every conditional small-field measure is
(lambda - delta)-strongly log-concave. Check 4 measures |D^2 V - v.Kv| on random small-field points:
4.1e-3 at t = 0.25 and 1.4e-3 at t = 0.10, against the proved bound 2.3e8 and 3.3e7. So the proved C_act
is loose by about 10^10. Nothing below needs it to be good, only finite.

## 3. Boundary-data comparison (proved, given the symbol floor)

Split the good fiber links into a corridor C and the rest r. Let V_rest be the sum of all terms (plaquettes,
pivot weights, Haar) that depend on at least one rest link, and

    f(b_C) = log ∫_{|b_l| <= rho, l in r} e^{-V_rest(b_r, b_C)} db_r.

**Theorem 2.** For b_C in the small-field region,

    -1/2 (||M_CC|| + delta + 1/beta) |b_C|^2  <=  f(b_C) - f(0)  <=  1/2 eps |b_C|^2,

    eps = delta + lambda delta ||E||^2 / (lambda - delta),   E = M_rr^{-1} M_rC,

where M is the flat quadratic form of the rest terms. ||E|| <= ||M_rC|| / lambda <= 176 / lambda
(Gershgorin row sum of K is 176, check 3).

Proof. (a) Gradient at 0: rotating every fiber link by the same Q in SO(3) leaves V, the Haar density and
the small-field region unchanged (flat background, tree links and block spins at 1; check 4 confirms
V(Qb) = V(b) to 1e-11). So f is invariant under the diagonal SO(3) action on b_C, and grad f(0), being
fixed by it, is 0. (b) Upper Hessian bound: Hess f = -E[Hess_CC V] + Cov(grad_C V). By Brascamp-Lieb for
the (lambda - delta)-strongly log-concave conditional measure on the convex region,
Cov(grad_C V) <= E[Hess_Cr V (Hess_rr V)^{-1} Hess_rC V]. So Hess f <= -E[Schur complement of Hess V].
Pointwise Hess V >= M - delta with M >= 0 and M_rr >= lambda. Minimizing the form over the rest variables
gives Schur(Hess V) >= -eps (the x* = -E y estimate). (c) Lower bound: Cov >= 0, so
-Hess f <= E[Hess_CC V] <= ||M_CC|| + delta + 1/beta (Haar Hessian in b is <= 1/beta). Integrate twice
along the segment from 0, which stays in the convex small-field region. ∎

In the Gaussian case this is the exact identity f(b) - f(0) = -1/2 b.S b with S the Schur complement,
S >= 0. Check 5 computes the corridor numbers for one bad block on 8^4 (80 corridor blocks, 3600 corridor
links): rest form >= 0.1187 >= lambda, S >= 0, ||E||_2 = 4.244 (proved bound 1578), ||M_CC|| = 66.0
(proved bound 176).

## 4. Decoupling (proved, given (H_J) and the symbol floor)

Fix a set B of bad blocks and let C be the good blocks at block sup-distance 1 from B, so |C| <= 80|B|.
Every term of V has range 1 in block distance (check 3), so the rest terms never touch B. Write
V_{B cup C} for the terms that depend only on links of B and C. Then exactly

    Z_B = ∫_{B bad} ∫_{C good} e^{-V_{B cup C}} e^{f(b_C)},    Z_SF = ∫_{B good} ∫_{C good} e^{-V_{B cup C}} e^{f(b_C)},

with the same f, so e^{f(0)} cancels in the ratio. That cancellation is the whole point: nothing of the
good region's size survives.

**Numerator.** #93's witness plaquettes lie in N(Y), whose dependence stays within distance 1 of Y
(check 3: |N(Y)| = 62, distance 1), so they are terms of V_{B cup C}. With overlap 2 they give
e^{-|B| rho^2/1422} pointwise on the bad event (a second-root pivot also forces a plaquette >= 1/3, which
is larger). Drop the other plaquettes (S_p >= 0). Theorem 2 bounds e^{f(b_C) - f(0)} <= e^{eps rho^2 |C|_links / 2}.
The Haar integral over each corridor link of the small-field ball is <= (2/(3 pi)) rho^3 beta^{-3/2}.
Corridor-only pivots have weight <= 512 e^{j(t)}. For the 7|B| pivots that depend on B links (check 3:
7 per block) we need

**(H_J)** For every small-field configuration outside B, ∫ prod_{B fiber links} dHaar prod_{e touches B} w_e
<= c_J^{#e}, with c_J a constant.

**Denominator.** Restrict all B and C links to |b_l| <= s with s^2 = 3/(2 * 176). Then V_{B cup C} <=
1/2 * 176 |b|^2 + (cubic remainders), pivot weights >= 512 e^{-j}, and Theorem 2 gives
f(b_C) - f(0) >= -1/2 (176 + delta + 1/beta) |b_C|^2. The Haar volume of each small ball is about
(2/(3 pi)) s^3 beta^{-3/2}.

Putting these together gives Z_B / Z_SF <= e^{-a |B|}, with

    a = rho^2/1422 - 3600 (3 log(rho/s) + eps rho^2/2 + ...) - 45 (1.5 log beta + ...) - 7 log(c_J e^j/512) - ...

written out term by term in the checker's `a_block`. Summing over B, Z/Z_SF <= (1 + e^{-a})^{N_b}. ∎

## 5. Numbers (check 7)

The binding constraint is eps rho^2 * 1800 <= rho^2/2844, i.e. eps < 2e-7. With the proved constants
(||E|| <= 1578) that needs delta < 1e-13, so t < 4e-22. Then a > log 10 from beta = 10^55, with
rho = 10^4.45 (about 28,000 in rescaled units). With the checked ||E|| = 4.244 it closes from 10^44.75.
With the checked Hessian shift (about 0.016 t instead of 2.3e8 t) the threshold would drop by many more
orders. None of this is optimized. It only shows the bound is finite and explicit.

## 6. Labels

**Proved:** Theorem 1 (strong log-concavity, explicit delta), Theorem 2 (boundary-data comparison), and the
decoupling inequality of section 4, all given #95's symbol floor lambda = 0.11154 (numeric) and (H_J). The
exact cancellation of the good region's normalization. The counts used (379, 42, 21, 7, 62, range 1,
Gershgorin 176) are exact enumerations.

**Checked (numeric):** the two obstructions of section 1; ||E||_2 = 4.244 and ||M_CC|| = 66 for one bad
block on 8^4; the true Hessian shift is about 1e-3 to 4e-3 on random small-field points; the Haar
average of a single pivot weight is 0.98 +- 0.20 (check 6), which is what (H_J) predicts for one edge.

**Guess / open:**
- (H_J). The single-edge Haar average is about 1, but the weight w_e = x^3/(4 sqrt D) is unbounded as
  D -> 0, so (H_J) needs a real argument. The natural one: each edge (Y, m) has 7 private crossing fiber
  links (each in exactly two of its 16 paths and in no other edge), and integrating them one at a time
  should smooth the 1/sqrt(D) singularity into a bounded density. I have not done this. A naive Monte
  Carlo of the 7-pivot product is useless (all 7 roots real has probability about 1e-6).
- Flat block spins and theta = 0 only. The vanishing gradient in Theorem 2 uses the full SO(3) symmetry.
  At theta != 0 only the U(1) around the twist axis survives, so grad f(0) can have a component along it;
  general small-field block spins break it further. Both need a background-field shift.
- This bounds the free energy. For #91's twist curvature one needs the large-field polymers inside the
  cluster expansion with their dependence on the twist, not only a free-energy bound.
- The symbol floor lambda is still numeric (#95).
- Multi-step RG with a running coupling (Bałaban's program) is untouched. Nothing here touches the mass gap
  directly.

## Running the checker

    python3 check_fiber_decoupling_20261213.py

Needs NumPy and SciPy, and the #78, #92, #93 and #95 checkers in the same folder (they are on the base
branches). About 50 s on 4 CPUs. Prints one PASS/FAIL line per check and a count at the end.
