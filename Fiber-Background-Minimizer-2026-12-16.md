# The fiber step at a non-flat coarse background: minimizer and floors (Gaussian level of #155's O1)

Stacked on #155. Checker: `check_fiber_background_minimizer_20261216.py` (8 lines, all PASS, about 85 s, about 8 GB RAM).

## 0. Summary

#155 listed (O1) as the first multi-step input: the next step needs the one-step output as an analytic function of the
coarse links. At the Gaussian level that starts with one question. At a coarse background x (coarse links V0 = exp(X) near
flat) the fiber action is no longer critical at u = 0: it has a gradient of size O(|x|), and in rescaled fields
sqrt(beta)|x| is as large as the small-field cutoff itself. So the step has to be run around the fiber minimizer u*(x),
and one needs: u*(x) exists, is analytic in x on a complex polydisc that contains the next step's small-field region, and
the (weighted) floor of the Hessian at u*(x) stays above half.

Result:

* **Proved (Minimizer lemma, given an l_inf bound S on the flat fiber covariance).** If ||x||_inf <= r_M(S), simplified
  Newton converges in l_inf, u*(x) is analytic in x, ||u*||_inf <= 2 S_x c_g ||x||, and the weighted floor at u*(x) drops
  by at most half. With exact majorant constants c_g = 603, c_H = 3.76e4, L = 6.81e4 (no Cauchy loss):
  r_M = 3.4e-19 with #148 Lemma CS's S = 1.35e5, r_M = 9.7e-12 with the certified S = 25.0 below.
* **Proved (l_inf certificate, Section 3a; double precision).** ||H0^-1||_{inf->inf} <= 24.997 for the flat fiber
  Hessian on Z^4 and on every torus of side >= 12 blocks (true value about 20).
* **Checked.** On the 4^4 torus with the exact fiber action the true l_inf norm of H0^-1 is 19.98, the true gradient is
  about 75|x|, the linear-response minimizer has |u1| about 1.7|x| and residual about 100|x|^2, and Newton contracts by
  0.11 at |x| = 1e-2. So the true radius is order 1e-2.
* **Estimate (guess for the size needed).** The next step's small-field coarse links are about c_b rho_c/sqrt(beta),
  1.8e-12 at 10^41.47 with c_b = 10 and #154's rho_c = 9.6e7.

So with the certified S the minimizer lemma closes at the current threshold 10^41.47 with margin 5.5 (with Lemma CS's S it
would need 10^54.9). The margin is against the estimated needed radius, which is not proved here (Section 4).

## 1. Setting

Flat reference, #78/#92 comb gauge, blocks of side 2. Fiber links U_l = exp(a_l . i) (quaternion units, a_l in C^3), tree
links 1, coarse block spins V0_e = exp(X_e) with X_e = x_e . i. Pivots by #92's closed form (+ root)

    a' = V0^-1 a,  D = 4 - a'_vec . a'_vec,  x = a'_0 + sqrt(D),  P = U_t^-1 V0 (x - a')/2,

where a is the sum of the 14 non-pivot comb paths of the edge. S(u; x) = sum_p (1 - q0(U_p)). In these units the Hessian
at u = 0, x = 0 is exactly #151's H (checker line 6: complex-step Hessian of the exact action = #78's build to 1e-9).

**Lemma 1 (structure, checked by enumeration on 8^4, translation invariant).** A plaquette contains at most 2 pivots
(the - nu plaquette of #92 section 6 has two) and then at most 2 fiber links. Each non-pivot path has 2 fiber links (its
middle m-links). A pivot plaquette depends on at most 42 fiber links and spans at most 1.5 blocks. Each fiber link is in the
support of at most 13 pivot plaquettes and 6 plain ones. Only pivot plaquettes depend on x.

## 2. Majorants (Proved)

For a quaternion-valued power series write f << F when F has nonnegative coefficients and dominates the sum over the four
components of |coefficient|, monomial by monomial. This is closed under sums, products, conjugation and composition with
nonnegative-coefficient scalar functions. Then, with every fiber coordinate at t and every coarse coordinate at xi:

    exp(a . i) - 1 << e^{3t} - 1,   V0^{+-1} - 1 << eps = e^{3 xi} - 1,
    a - 14 << A = 14 (e^{6t} - 1),  a' - 14 << d = (1 + eps) A + 14 eps,
    sqrt(4 - z) - 2 << 2 - sqrt(4 - d^2),   P - 1 << eps (1 + Q) + Q,  Q = d + (2 - sqrt(4 - d^2))/2,

and 1 - q0(U_p) << prod_links (1 + m_link) - 1. The majorant series converges where d < 2, which contains everything used.
Majorants give derivative bounds without Cauchy losses: |d^alpha f| <= d^alpha F at |z|.

Row sums. Put the one row coordinate at s and every other fiber coordinate at t (G(s, t)). Then

    |g_i| <= d_s G,   sum_j |d_i d_j f| <= d_s (d_s + d_t) G,   sum_jk |d_i d_j d_k f| <= d_s (d_s + d_t)^2 G,

since d_s + d_t is the sum of all coordinate derivatives on this diagonal. Taking differences in xi removes the xi-free part
(the flat gradient is 0, the flat Hessian is H0). Summing over the <= 13 + 6 plaquettes of the worst fiber link of a block
(two-variable jets of order 3, evaluated exactly):

    ||g(x)||_inf <= c_g ||x||_inf,   ||H(0, x) - H0||_inf <= c_H ||x||_inf,   Lip of D^2 S in l_inf <= L (on ||u||_inf <= 1e-3)

with c_g = 603.0, c_H = 3.756e4, L = 6.809e4 (line 4). For comparison, Cauchy on #92's polydisc gives c_g 6.3e3 and L 1.0e10.

## 3. Minimizer lemma (Proved given S)

Let S bound the l_inf operator norm of H0^-1 (per coordinate row sums of the flat fiber covariance). For ||x||_inf <= xi:

* S_x = S / (1 - S c_H xi) bounds ||H(0, x)^-1||_inf (Neumann series).
* T(u) = u - H(0, x)^-1 grad S(u; x) maps the ball ||u||_inf <= r = 2 S_x c_g xi into itself and contracts with factor
  S_x L r <= 1/2 if S_x^2 L c_g xi <= 1/4 and r <= 1e-3. The iterates are analytic in x, uniformly, so the fixed point
  u*(x) is analytic on the complex polydisc ||x||_inf <= xi.
* The Hessian at u*(x) differs from H0 by at most c_H xi + L r in l_inf, hence in l2 (symmetric). The weighted
  conjugation e^{gamma_s x_mu} multiplies entries by at most e^{gamma_s 1.5}. Require e^{0.15}(c_H xi + L r) <= lambda_s/2.

The largest admissible xi (checker line 5):

| S | r_M |
|---|---|
| 1.35e5 (#148 Lemma CS at #154's constants) | 3.4e-19 |
| 24.997 (certified, Section 3a, line 1) | 9.7e-12 |
| 20 (true value on 4^4, line 6) | 1.5e-11 |

## 3a. l_inf certificate for the flat fiber covariance (Proved, double precision)

Let G~ be the kernel of H(k)^-1 computed on a 12^4 grid of block momenta, truncated to |t|_inf <= 4 blocks. G~ is just
some finite-range operator (45 x 45 blocks), so no approximation enters below. H has range 1, so R = I - G~H and
R' = I - HG~ have range 5 < 12/2, and their kernels on Z^4 equal the 12^4 torus kernels, which FFT gives exactly.

* ||G~||_inf = 22.2375, ||R||_inf = 0.1104, ||R'||_inf = 0.1063 (absolute row sums of the 45 x 45 block kernels).
* Since ||R|| < 1 and ||R'|| < 1, (I - R)^-1 G~ is a left inverse and G~ (I - R')^-1 a right inverse of H on l_inf, so H is
  invertible there and ||H^-1||_inf <= ||G~||_inf/(1 - ||R||_inf) = 24.9964.
* The same holds on every torus of side >= 12 blocks (periodize G~; range 5 < side/2).
* Rounding: entries are double precision, imaginary parts 1e-14; accumulated error is far below the margin 0.89 in
  1 - ||R||. Interval arithmetic would make this airtight; not done.

This is the full-volume (Z^4 or torus) covariance, which is what the minimizer needs. It is not the Dirichlet-set bound G1
of #123/#126: compressing to a Dirichlet set does not obviously keep l_inf row sums. See Section 6.

## 4. Is the radius enough? (Estimate)

The next step's small-field region bounds coarse plaquettes; in the next step's comb gauge its coarse links are then within
about c_b rho_c / sqrt(beta) per coordinate. With c_b = 10 (generous, not proved here) and #154's rho_c = 9.6e7 this is
1.8e-12 at 10^41.47. So:

* with the certified S = 25.0 the minimizer lemma closes at 10^41.47 with margin 5.5 (r_M = 9.7e-12);
* with #148 Lemma CS's S it would need beta >= 10^54.9.

## 5. Status

* **Proved:** majorant constants c_g, c_H, L; the minimizer lemma as a function of S; analyticity of u*(x); floor and
  weighted floor at u*(x) above half on the stated polydisc; ||H0^-1||_inf <= 24.997 on Z^4 and tori of side >= 12
  (double precision, no interval arithmetic). Together: r_M = 9.7e-12.
* **Checked:** Lemma 1 counts (8^4 enumeration); on 4^4, exact-action Hessian = #78's build, true l_inf norm of H0^-1
  19.98, true gradient about 75|x|, residual about 100|x|^2, Newton contraction 0.11 at |x| = 1e-2.
* **Guess/estimate:** the needed radius c_b rho_c/sqrt(beta) with c_b = 10.
* **Not done:** F4-F6 of #155 at a background (polydisc and cubic remainder around u*, large-field cost and pivot weight at
  x != 0); twisted coarse backgrounds (expected the same through #152's seam gauge, not redone); (O2) and (O3).

## 6. Next

* The same certificate on Dirichlet sets would give G1 for #126/#150 and close their proved-vs-checked gap. The obstacle is
  that compression does not keep l_inf row sums; a route is a boundary parametrix (G~ near the boundary replaced by the
  Dirichlet half-space kernel) with the remainder bounded the same way.
* F4-F6 of #155 at x != 0: polydisc and cubic remainder around u*(x), large-field cost and pivot weight at a background.
* Twisted coarse background via #152's seam gauge.

## Handoff note for Codex Astra 2

* Proved: at a coarse background x the fiber minimizer exists and is analytic for ||x||_inf <= r_M(S), with exact majorant
  constants c_g = 603, c_H = 3.76e4, L = 6.81e4, and the weighted floor stays above half there. ||H0^-1||_inf <= 24.997
  (finite-range two-sided l_inf inverse, double precision), so r_M = 9.7e-12.
* Checked: true S on 4^4 is 19.98; true Newton constants are order 100, so the true radius is about 1e-2.
* Estimate: needed radius about 1.8e-12 at 10^41.47 (c_b = 10 not proved), so margin 5.5.
* Open: the Dirichlet-set version (G1 of #126/#150), F4-F6 at x != 0, the twisted background, O2, O3.
* Next step: F4-F6 at x != 0, or the Dirichlet-set certificate via a boundary parametrix.
* Run: `python3 check_fiber_background_minimizer_20261216.py` (numpy/scipy, about 85 s and about 8 GB RAM, 8 PASS lines).
