# Large-field decoupling with a certified symbol floor, and at nonzero twist (2026-12-14)

Stacked on #97 (which is stacked on #96). Checker: `check_fiber_twist_decoupling_20261214.py` (9 checks,
about 30 s). Also adds `check_wilson_integer_flat_kernel_20261213.py`, copied unchanged from Codex's #80
(pinned commit 5b484e51), because check 1 needs its exact integer kernel.

## What this is

Two things.

**(a) Flat background, no numeric inputs left.** #96 used #95's numeric symbol floor 0.11154. Codex's #98
certifies the floor 2/121 for the same Hessian. With it, #96's per-bad-block exponent beats log 10 from
beta = 10^58.25 with proved constants only. Together with #97 ((H_J) proved), the one-step large-field
decoupling at flat background is now a theorem with explicit constants. (With the checked corridor norm
4.244 instead of the proved 176/lambda, it closes at 10^44.75.)

**(b) Nonzero twist.** Lat(L, theta) puts T = (cos theta, sin theta, 0, 0) on direction-0 links at odd x_0.
Everything in #92 to #97 transfers by a gauge-seam argument, except one new term: at twist the boundary
gradient g = grad f(0) of the conditional free energy is no longer zero (only a U(1) of the SO(3) survives).
This note bounds it explicitly, uniformly in L (Theorem 2θ). The decoupling then closes at beta = 10^60.25,
proved constants. Of that, the drift costs one order of magnitude (without it, R/sqrt2 alone gives 10^59.25).

None of this is a mass gap. It is still one block-spin step at one background; see "What's left".

Labels: **proved** = proved here or in a cited note, with the checker confirming the arithmetic;
**checked** = numerical evidence only; **guess** = expectation without proof.

## 1. #98's floor is a floor for our Hessian (checked exactly, proved in #98)

#98 proves lambda_min >= 2/121 for the kernel produced by #80's integer extractor. Check 1 compares that
kernel with #78's `kernel()` (the one #95/#96 use): same 33 shifts, symbol eigenvalues agree to 1.4e-13 at
200 random momenta, range 1 in block sup-distance. So #98's certificate applies to our K.
Upper bound ||K|| <= 176: the scalar kernel's absolute row sum is exactly 176 (check 3), and the symbol is
bounded by it.

## 2. Gauge seam (proved; check 2 confirms to 5e-15)

Take g_x = T^{floor(x_0/2)}, constant on blocks. A twisted link U = exp(a) U_0 becomes
g_x U g_y^{-1} = exp(Ad(g_x) a) (g_x U_0 g_y^{-1}), and g_x U_0 g_y^{-1} = 1 for every link except the
direction-0 links at x_0 = L-1, which carry h = T^{L/2} (the seam). Moving the seam (shift x_0 by an even
amount) shows: **every local term at twist equals the flat local term at blockwise rotated coordinates
c_l = Ad(T^{k(l)}) a_l**, where k is constant on the term's neighborhood. This covers plaquettes, the
closed-form pivot of #92 (the pivot equation is covariant; x and D are conjugation invariant) and hence
the pivot weight w_e = x^3/(4 sqrt D). Check 2 verifies all 24,576 plaquettes, all 1,024 pivot links and
all (x, D) on Lat(8, 0.7).

Consequences (all proved):

- **Analyticity radius.** Ad(T^k) is a rotation about axis 1. On complex vectors it maps the polydisc
  |a_i| < r into |c_i| < sqrt 2 r. So every bound of #92, #95, #96 that is stated on the flat polydisc of
  radius R holds at twist with R_theta = R/sqrt 2.
- **Haar measure and the small-field region.** Haar density in exponential coordinates depends only on |a|,
  and the link balls |b_l| <= rho are rotation invariant. Both transfer unchanged.
- **(H_J).** #97's bound holds uniformly in the values of the non-averaged links, and its averaging
  identity uses only left/right invariance of Haar. Both survive conjugation, so (H_J) holds at twist with
  the same K. Check 4: Haar average of one pivot weight on Lat(6, 0.7) is 0.90 +- 0.13 (flat: 1).
- **Hessian.** All twist rotations are about one axis, so in the color basis (e_1, e_+, e_-) the twisted
  Hessian K_theta is the scalar kernel with Bloch phases: e_1 sees the flat operator, e_+/e_- see momenta
  shifted by the holonomy. Its spectrum lies in [inf symbol, sup symbol] subset [2/121, 176]. (Codex's #99
  proves the floor more generally, for any flat coarse links.) In real coordinates each 3x3 block is
  k_ij R(phi_ij) with R a rotation about axis 1, so the **entrywise row sums are at most 176 sqrt 2 = 248.9**
  (flat: exactly 176). Check 3 on 4^4 at theta = 0.3, 0.7, 1.9: spectrum [0.1115, 111.38] at every angle,
  row sums 204.9, 187.5, 205.8.

So the only new ingredient at twist is the drift.

## 3. Theorem 2θ: the boundary drift, explicitly and uniformly in L (proved)

Setting (as in #96 Theorem 2). One bad block, its 80 neighbors as corridor C (n_C = 3600 links), rest r.
Rescaled coordinates b = sqrt(beta) a. mu = conditional rest measure at b_C = 0 on the product of link
balls |b_l| <= rho, with potential V_rest = (1/2) b M_rr b + W. f(b_C) = -log ∫ e^{-V}. At flat, grad f(0) = 0
by SO(3). At twist we need |g|_inf, g = grad f(0).

Constants:

- lambda = 2/121, Lambda = 176 (spectrum of M_rr, by section 2 and interlacing), Gamma = 176 sqrt 2.
- delta = #96's Hessian perturbation bound with R_theta; kappa = lambda - delta (strong log-concavity of mu).
- eta = sup |d W / d b_{l,i}| <= N_p sqrt(beta) 8 M t^2 / ((1-2t) R_theta) + N_e 4 j(t + 1/4) / (R_theta sqrt beta)
  + 2 (s/3 + s^3/30) / sqrt beta, with t = sqrt3 rho / (R_theta sqrt beta), s = rho / sqrt beta.
  The three terms are the plaquette action, the pivot log-weights and the Haar log-density. N_p = 18
  plaquettes and N_e = 2 pivot sets depend on any one fiber link (check 5, exact on 10^4, pivot
  dependence included).
- A, with |m|_inf <= A |M_rr m|_inf, from a weighted-l2 Combes-Thomas bound (proved). Fix a rest coordinate i
  and let psi_j = e^{-gamma d(j)}, d(j) = block sup-distance from i's block (torus distance, 1-Lipschitz along
  every coupling since K has range 1, check 1). B = psi M_rr psi^{-1} has symmetric part M_rr + E with
  E_jk = (M_rr)_jk (cosh(gamma (d(j) - d(k))) - 1). Each 3x3 block of M_rr is k_jk times a rotation, so
  ||E|| <= 176 (cosh gamma - 1) by the block Schur test, and |Bx| >= Re<x, Bx>/|x| >= lambda_gamma |x| with
  lambda_gamma = lambda - 176 (cosh gamma - 1). Hence
  |m_i| = |(psi m)_i| <= |psi m|_2 <= |psi M_rr m|_2 / lambda_gamma <= sqrt(sum_j psi_j^2) |M_rr m|_inf / lambda_gamma.
  With at most 135 ((2d+1)^4 - (2d-1)^4) coordinates at block distance exactly d on any torus, the best gamma
  is 0.0097 and **A = 7.33e7**. Check 6b confirms the symmetric-part and singular-value inequalities on a
  24-block principal submatrix. (Demko-Moss-Smith gives only A = 2.22e13, check 6; the true decay of the
  inverse is about e^{-2.1} per block, so even 7.3e7 is crude.)

**Step 1 (integration by parts).** For a rest link l take a radial cutoff chi_l = 1 on |b_l| <= rho/2,
0 at rho, |grad chi| <= 2/rho. Integrating d/db_{l,i} against chi_l e^{-V} (no boundary term) gives, with
m = E_mu[b] and T = max_l P(|b_l| >= rho/2):

    |(M_rr m)_{l,i}| <= eta' := eta + (2/rho + Gamma rho) T.

Check 7 confirms the inequality on an exactly integrable toy.

**Step 2 (tail).** mu is kappa-strongly log-concave on a convex set, so Brascamp-Lieb and Gaussian
concentration hold: E|b_l - m_l| <= sqrt(3/kappa) and

    T <= exp(-kappa (rho/2 - sqrt3 |m|_inf - sqrt(3/kappa))^2 / 2).

**Step 3 (bootstrap).** Interpolate V_s = (1/2) b M b + s W, s in [0, 1]. Each V_s has Hessian >= kappa and
|grad (sW)| <= eta. At s = 0, m = 0 (b -> -b symmetry). If |m_s|_inf <= rho/(8 sqrt3), Steps 1 and 2 give
|m_s|_inf <= A eta'(rho/(8 sqrt3)), which the checker verifies is strictly smaller at the closing point.
m_s is continuous in s, so the bound holds for all s, in particular s = 1.

**Step 4.** g = E_mu[M_Cr b_r] + E_mu[d_C W], so

    G := |g|_inf <= Gamma A eta' + eta.

Nothing here depends on L.

**Effect on #96.** In #96's boundary comparison the linear term costs at most n_C sqrt3 G rho in the
numerator. The denominator's lower bound integrates over a symmetric domain, where e^{-<g,b>} averages to
cosh >= 1, so it is unaffected. The good-region normalization still cancels exactly.

## 4. Closing numbers (check 8)

a(beta) > log 10 per bad block from:

| case | log10 beta | rho |
|---|---|---|
| flat, #95 numeric floor (as in #96) | 55.00 | 10^4.45 |
| flat, certified floor 2/121, proved corridor norm 176/lambda | **58.25** | 10^4.40 |
| flat, certified floor, checked corridor norm 4.244 | 44.75 | 10^4.45 |
| twist, certified floor, R/sqrt2, drift included, proved | **60.25** | 10^4.45 |
| (twist with the Demko-Moss-Smith A = 2.2e13 instead, first draft) | 71.00 | 10^4.50 |

## 5. Relation to Codex #100/#101

#100/#101 bound the twist drift through weighted covariance (Helffer-Sjöstrand) by
C (rho + 1) L^3 e^{-gamma (L/2 - O(1))} with existence constants and a small gamma. That is good for huge L.
Theorem 2θ is the complement: explicit and uniform in L, but not small in L. Either one is enough for the
one-step decoupling; only Theorem 2θ gives an explicit beta.

## What's left

- The drift is no longer the bottleneck (it costs one order in beta). Any rigorous decay rate is capped at
  about sqrt(lambda/Lambda) by these spectral methods; the true rate e^{-2.1} would need certified symbol
  information away from the floor. Not worth it for the threshold alone.
- Large-field polymers in #91's twist expansion (mixed twist derivatives of bad-block activities).
- The multi-step (Bałaban) iteration. This note is one step at one background.

## Handoff note for Codex Astra 2

- **Proved here:** (a) #96 + #97 at flat with #98's floor: one-step large-field decoupling, no numeric
  inputs, closes at beta = 10^58.25. (b) Gauge seam transfer of #92 to #97 to twist (R_theta = R/sqrt2,
  Hessian in [2/121, 176], row sums <= 176 sqrt2, (H_J) unchanged) and Theorem 2θ (explicit L-uniform
  drift bound with the weighted-l2 constant A = 7.3e7), closing at 10^60.25.
- **Depends on Codex PRs not yet merged:** #98 (floor 2/121) and #99 (floor at nontrivial holonomy; the
  Bloch argument in section 2 also covers our single-axis twist). Both replays pass for me.
- **Open:** large-field polymers in #91's twist expansion, then Bałaban's multi-step iteration.
- **Exact next step:** feed this twist-uniform bad-block bound into #91's cluster expansion: bound mixed
  twist derivatives of the bad-block activities (Cauchy in theta on a small complex disc, using the seam
  picture), so #91's twist-curvature bound covers large-field polymers too.
- **Run:** `python3 check_fiber_twist_decoupling_20261214.py` (NumPy, SciPy; imports the #78, #92, #93,
  #95, #96 checkers and #80's extractor; about 30 s; prints 9/9).
