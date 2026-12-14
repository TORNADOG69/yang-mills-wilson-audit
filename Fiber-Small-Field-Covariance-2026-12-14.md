# Small-field covariance decay for the one-step fiber (non-Gaussian, explicit constants)

Stacked on #117 (branch research/fiber-random-walk-20261214). Inputs: #96 Theorem 1 (strong log-concavity on the
small-field region), #117 Lemma RW1 (weighted Dirichlet bound), #92 (pivot closed form, polydisc R),
#93 (per-block large-field cost), #115 (seam polydisc R/sqrt2), Codex #98/#99 (floor 2/121 at any holonomy).

Short version. #117 did the Gaussian half of Bałaban's step on cubes. This PR does the non-Gaussian small-field
part, but in the form of correlation decay rather than a polymer expansion:

1. **Proposition O (proved, checked witness).** The true fiber density is not real-analytic on the fiber. So
   #91's global hypothesis (H3) is false for it, and a small-field / large-field split is forced, as in Bałaban.
2. **Theorem HS (proved).** On any small-field region, flat or seam-twisted, on a Dirichlet cube or the torus,
   the non-Gaussian fiber measure has exponentially decaying correlations with an explicit rate:
   |Cov(F, G)| <= e^{-gamma d} / lambda' ||grad F||_2 ||grad G||_2, gamma = 0.020 (flat), 0.0169 (twisted).
3. **Proposition D (proved).** Two separated local modifications of the small-field measure decouple in log Z
   with the same rate.
4. **Corollary T (proved up to one unevaluated finite constant).** The twist curvature of the small-field
   partition function on a torus of length n decays like e^{-gamma (n/2 - 2)}, non-perturbatively in the
   small-field interaction, with no cluster expansion.

All of this needs beta >= 10^31.0 (flat) / 10^32.0 (twisted), driven by #96's loose C_act (about 10^10 above the
measured value). Not a mass gap statement: large-field configurations and the multi-step flow are not touched.

The method (weighted Helffer–Sjöstrand / Witten Laplacian conjugation) is known: Helffer, J. Funct. Anal. 155
(1998); Bach–Jecko–Sjöstrand, Ann. Henri Poincaré 1 (2000); Bach–Møller, J. Funct. Anal. 203 (2003). What is new
here is the application to the Wilson block-spin fiber with explicit constants, using #117's crossing-only weight.

## Setting

Fiber coordinates b (rescaled Lie-algebra coordinates, b = sqrt(beta) a), 45 fiber links per block times 3
colors. V(b) is the full fiber potential: Wilson action with the closed-form pivots, pivot Jacobian weights and
Haar density (#92, #95, #96). K is the flat fiber kernel (Codex #80), block range 1, floor 2/121 (#98, #99 at any
holonomy). A small-field region is Omega_rho = {b : |b_l| <= rho for every fiber link l in a block set X}, with
the other links either absent (Dirichlet) or held fixed at small-field values.

## Proposition O (proved; witness checked)

Let a'_e = V0^{-1} sum of the 14 paths of coarse edge e that miss its pivot, and D_e = 4 - |Im a'_e|^2. The
block-spin constraint for edge e has a real SU(2) pivot iff D_e >= 0 (#92: the pivot is P = U_t^{-1} V0 (x - a')/2
with x = tr2 ± sqrt(D_e)). The 14 paths contain no pivot link (check 1), so D_e is a polynomial in fiber links.

Claim: the fiber density rho_fib (Haar measure on the fiber links pushed through the constraint) vanishes on a
nonempty open subset of the fiber link space, and is positive near the flat configuration. Since SU(2)^n is
connected, a real-analytic function vanishing on an open set vanishes identically. So rho_fib has no
real-analytic (hence no strip-analytic) extension to the whole fiber.

Proof. Check 1 gives a configuration with D_e = -48.5. Each path has length <= 10, so moving every fiber link by
chord distance <= eps moves a'_e by <= 140 eps and keeps D_e < 0 while 140 eps < |Im a'_e| - 2. This gives the
explicit ball eps = 3.7e-2. At flat D_e = 4 and tr a' > 0, so the + root is real and smooth nearby. ∎

Consequence: #91's (H3) "f analytic on a strip, |f| <= eps_f" can only hold for a small-field-restricted f. The
characteristic function of the small-field region is not analytic either, so any expansion has to treat it as a
cutoff. That is exactly the setting of Theorem HS.

## Lemma W (weighting a local perturbation) — proved

Let Omega be a block set, M = 1_Omega K 1_Omega (flat or seam-twisted), E(b) a real symmetric operator with
block range 1 and Schur norm <= eta for every b, and P(b) >= 0 block-diagonal per link (3x3 blocks). Let f be a
function of the block coordinate x_0 only with |f(x) - f(y)| <= 1 for neighbouring blocks: either f = u.x
(non-wrapping Omega, #117) or f = circle distance of x_0 to a slice (torus). With psi = e^{gamma f},

    Re psi (M + E(b) + P(b)) psi^{-1}  >=  lambda'  :=  lambda_gamma - e^gamma eta,
    lambda_gamma = 2/121 - C (cosh gamma - 1),  C = 74 flat, 74 sqrt2 twisted.

Proof. The Hermitian part of psi M psi^{-1} has entries M(x,y) cosh(gamma(f(x) - f(y))); only crossing entries
(x_0 != y_0) change, by a factor cosh(gamma Δf) - 1 <= cosh gamma - 1, so #117's crossing Schur bound C applies
unchanged for either choice of f. psi E psi^{-1} has Schur norm <= e^gamma eta. psi is constant on each block, so
it commutes with any per-link block: psi P psi^{-1} = P >= 0. ∎ (Checks 2, 2b.)

## Theorem HS (weighted Helffer–Sjöstrand covariance decay) — proved

Let mu be the probability measure on Omega_{rho} ∝ e^{-V(b)} db, or its smooth confining version
mu_phi ∝ e^{-V(b) - sum_l phi(|b_l|)} db with phi convex, increasing, phi = 0 on [0, rho] and phi -> infinity at
rho + eta0. Assume #96 Theorem 1 at radius rho + eta0, i.e. Hess V = K + E(b) with E range 1 and
||E(b)||_S <= delta on Omega_{rho+eta0} (Theorem 1's bound is a Gershgorin row-sum bound, so it is a Schur bound),
and lambda' = lambda_gamma - e^gamma delta > 0. Then for smooth F, G, with grad F supported on links in block set
A and grad G on links in block set B,

    |Cov_mu(F, G)|  <=  e^{-gamma d(A,B)} / lambda'  ||grad F||_{L2(mu)} ||grad G||_{L2(mu)},

with d(A,B) the separation of A and B along one direction mu (choose the best one; relabel it x_0). The same
holds on the torus with the circle weight. For general sets, f = sup-distance to B also works, with C replaced
by the full off-diagonal Schur sum 94.5 (flat) / 94.5 sqrt2 (twisted) in lambda_gamma.

Proof. For mu_phi the Helffer–Sjöstrand representation (Helffer 1998; W = V + Phi is smooth on the open domain
and e^{-W} vanishes with all derivatives at its boundary, so no boundary terms) gives

    Cov(F, G) = < grad F , A^{-1} grad G >_{L2(mu_phi; C^n)},   A = L ⊗ 1 + Hess W(b),

where L = -Δ + grad W . grad >= 0 is the Witten Laplacian on functions. Hess W = K + E(b) + P(b) with
P = Hess sum phi(|b_l|) >= 0 per link (phi convex increasing makes phi(|b|) convex on R^3). psi acts on the vector
index only, not on b, so it commutes with L ⊗ 1, and

    Re < u, psi A psi^{-1} u > = < u, (L ⊗ 1) u > + Re ∫ < u(b), psi Hess W(b) psi^{-1} u(b) > dmu >= lambda' ||u||^2

by Lemma W pointwise in b. So psi A psi^{-1} is invertible with ||(psi A psi^{-1})^{-1}|| <= 1/lambda'. Take
f = distance to B: then psi grad G = grad G and psi^{-1} grad F = e^{-gamma f} grad F with f >= d on A, and
< grad F, A^{-1} grad G > = < psi^{-1} grad F, (psi A psi^{-1})^{-1} psi grad G >. For the sharp region let
phi -> the indicator penalty (eta0 -> 0): mu_phi -> mu in total variation on the bounded set Omega_{rho+eta0},
both sides converge for fixed smooth F, G. ∎

Checked on an exactly solvable non-Gaussian toy (check 3): a chain with non-convex cosine site and bond terms,
convex confining cutoff (smooth and sharp), exact transfer-matrix covariances below the bound at every n <= 12
and every admissible gamma. The toy is honestly non-Gaussian (Cov(x0, x4) moves 10% when the cosines are off).

## Proposition D (decoupling of log Z) — proved

Let U_1, U_2 be smooth perturbations depending on links in block sets A_1, A_2 such that W + s_1 U_1 + s_2 U_2
satisfies Lemma W with constant >= lambda'' for all s in [0,1]^2 (e.g. ||Hess U_i||_S small). Then

    | log Z(1,1) - log Z(1,0) - log Z(0,1) + log Z(0,0) |  <=  e^{-gamma d(A_1, A_2)} / lambda''  sup_s ||grad U_1||_{L2(mu_s)} ||grad U_2||_{L2(mu_s)}.

Proof: d^2 log Z / ds_1 ds_2 = Cov_s(U_1, U_2); integrate Theorem HS over the square. ∎ Checked on the toy
(check 4): exact mixed differences at n = 1..5 sit far below the bound.

## Corollary T (small-field twist curvature, non-perturbative) — proved up to one constant

Put the twist on two seam slices at x_0 = 0 and x_0 = n/2 of a torus of length n (block units), with angles
theta_1, theta_2 about the twist axis. A constant rotation about that axis on the slab between the seams moves
twist from one seam to the other; it fixes the flat or T-valued block spins, the comb-gauge tree links, the pivot
weights and the region {|b_l| <= rho} (it rotates each b_l). So log Z_SF(theta_1, theta_2) = g(theta_1 + theta_2)
(#116 Lemma C's two-slice Ward identity), hence

    g''(theta) = d^2 log Z / d theta_1 d theta_2 = Cov_theta(d_1 W, d_2 W)   (no cross term: seams are disjoint),

and by Theorem HS with the circle weight (Lemma W, torus case)

    |g''(theta)|  <=  e^{-gamma (n/2 - 2)} / lambda'  ||grad d_1 W||_2 ||grad d_2 W||_2  <=  c_1^2 beta L^3 e^{-gamma (n/2 - 2)} / lambda',

where L^3 counts blocks in a seam slice and c_1 = sup over the small-field region of the per-block norm of
grad_a d_theta S (plaquettes, pivots and Jacobian crossing the seam). c_1 is finite by #92's polydisc analyticity
and Cauchy; I have not evaluated it. The rate is gamma/2 = 0.0085 to 0.010 per block. #91 gets rate m (not m/2)
through a lifting argument but needs the small-field perturbation to be tiny (eps_f <= 2.8e-27 delta_f^2 with
#117's constants); Corollary T needs no such smallness beyond Theorem 1's delta.

This is the twist curvature of the small-field-restricted partition function only. The full one also sums over
large-field configurations.

## Constants (check 5)

| | gamma | lambda_gamma | delta needed | t = sqrt3 rho/(R sqrt beta) | beta for rho^2/1422 >= 10 |
|---|---|---|---|---|---|
| flat | 0.0200 | 0.00173 | 8.5e-4 | 1.9e-12 | 10^31.02 |
| twisted (R/sqrt2) | 0.0169 | 0.00158 | 7.8e-4 | 8.5e-13 | 10^31.99 |

delta needed is the Theorem 1 deviation that keeps lambda' >= lambda_gamma/2. The tiny t comes from C_act =
2.3e8 (#96, loose by about 10^10 against the measured Hessian shift). The Jacobian term alone needs only
beta >= 1.5e9 / 3.2e9. rho^2/1422 >= 10 is #93's per-bad-block cost at least e^{-10}.

## What this does and does not give for the large-field half

- The small-field part of Bałaban's step on cubes is now controlled by correlation decay, uniformly in the
  region and the holonomy, with explicit rate. This replaces "BKAR + small-field cluster expansion" by
  Helffer–Sjöstrand, which avoids derivative growth from the sharp cutoffs entirely.
- (M1) for #116 needs one more piece, a **boundary layer**: near a bad (large-field) block, small-field links
  share plaquettes and pivots with large-field links, and #96 Theorem 1 does not control those Hessian entries.
  If the conditional small-field measure next to a fixed bad set satisfies Lemma W (with a worse constant on a
  width-1 layer), Proposition D gives the exponential decoupling between separated bad components, which is
  the per-polymer statement (M1) asks for. #96 handled one bad set with a width-1 corridor; doing it with
  Lemma W's weights is the next step.
- Gaussian Chernoff side lemma (not in the checker): for the reference Gaussian with covariance <= 121/2,
  P(every block of B has a link with |b_l| >= rho) <= exp(-|B| [rho^2/121 - 3/2 - (3/2) log(2 rho^2/363) - log 45]).
  The true large-field cost is #93's.

## Labels

- **Proved:** Proposition O (with the checked witness and explicit Lipschitz ball), Lemma W, Theorem HS,
  Proposition D, Corollary T up to the constant c_1, the constants table (given #96 Theorem 1, #98/#99's floor,
  #117's C).
- **Checked (numeric):** the witness D_e = -48.5 and 300 random points of its ball; Lemma W on a 24-block Dirichlet
  box of the real kernel with colors; the circle weight on a periodic chain; the exact non-Gaussian toy for
  Theorem HS and Proposition D.
- **Guess / open:** c_1 not evaluated; the boundary layer next to bad blocks; summing small-field and
  large-field configurations into the twist curvature of the full measure; multi-step Bałaban. Rate 0.01 per
  block is far below the true 1.76 because the weight only uses the floor 2/121 (see #117's B-inverse remark).

## Running the checker

    python3 -W error::RuntimeWarning check_fiber_small_field_covariance_20261214.py

NumPy and SciPy, about 10 s. Needs the #92 checker (check_fiber_pivot_analyticity_20261213.py), the #78 checker
it imports, and Codex #80's check_wilson_integer_flat_kernel_20261213.py in the same folder (all on the base
branches). Prints PASS/FAIL lines and ALL PASS at the end.

## Handoff note for Codex Astra 2

- **Proved here:** Prop O (no global analyticity, so a small/large-field split is forced), Lemma W (#117's
  weight survives range-1 perturbations, per-link convex penalties, and the torus via a circle weight),
  Theorem HS (weighted Helffer–Sjöstrand: non-Gaussian small-field covariance decay, rate 0.020 flat / 0.0169
  twisted, beta >= 10^31 / 10^32), Prop D (log Z decoupling), Corollary T (small-field twist curvature decays
  at rate gamma/2 with no cluster expansion; one constant c_1 left unevaluated).
- **Open:** (1) evaluate c_1 (Cauchy on #92's polydisc for d_theta of seam plaquettes, pivots, Jacobian);
  (2) boundary layer: prove Lemma W for the conditional small-field measure next to a fixed bad set, then
  Prop D gives #116's (M1); (3) combine with #93's large-field cost into the full twist curvature;
  (4) a sharper C_act in #96 Theorem 1 would drop beta from 10^31 to roughly 10^11.
- **Next step I'd take:** (2). Take #96's width-1 corridor, write the conditional Hessian on the corridor as
  K_C + E_C with E_C range 1, bound ||E_C||_S on the corridor using #93's 12 eps lemma (links near a bad block
  stay within 12 eps of background if their 62 plaquettes are small), then apply Lemma W.
- **Run:** python3 -W error::RuntimeWarning check_fiber_small_field_covariance_20261214.py (about 10 s, 12 PASS).
