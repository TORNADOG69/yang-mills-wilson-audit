# Small-field normalization of the one-step fiber, two-sided, explicit (2026-12-13)

Stacked on #93. Checker: `check_fiber_normalization_20261213.py` (about 22 s, five PASS lines).

## Why

#93 showed a bad block costs e^{-beta eta^2/576} in Boltzmann weight. To turn that into a polymer
activity, the bad weight has to be compared with the small-field integral, which needs a lower bound on
the small-field normalization. #93's handoff named this as the next step. This note proves it, two-sided,
with explicit constants.

## 1. The integral

Fiber coordinates as in #92: U_l = exp(a_l) U0_l on each fiber link, b = sqrt(beta) a. The fiber measure
is Haar on every link times delta(V - V0) on every coarse edge. In exponential coordinates Haar is
(sin s / s)^2 d^3a / (2 pi^2), s = |a|_2 (line 4). Integrating each pivot against the delta gives the
weight 1/J = x^3 / (4 sqrt D) on the + root (#92, Lemma 3), 512 at flat. The small-field region SF is
{|b_l|_2 <= rho for every fiber link, every pivot on the + root}. Write

    Z_SF = C_0 Z_G E_mu[ 1_SF e^{-W} ],   Z_G = (2 pi)^{3N/2} det(H)^{-1/2},

where mu is the centered Gaussian with covariance H^-1 (#78's fiber Hessian, beta S = b.Hb/2 + ...),
C_0 = (2 pi^2)^{-N} beta^{-3N/2} 512^{-E} collects the constants, N fiber links, E coarse edges, and

    W = [beta S(b/sqrt beta) - b.Hb/2] + sum_l (-2 log(sin s_l / s_l)) + sum_e log(J_e/J_0).

## 2. Theorem (two-sided normalization)

Let sigma^2 bound the top eigenvalue of every 3x3 link block of H^-1, and let t = sqrt(3) rho / (R sqrt beta)
with R = 0.0345 from #92. If t < 1, then

    | log Z_SF - log(C_0 Z_G) | <= N_b delta(beta, rho),

with N_b the number of blocks and, per block (45 fiber links, 96 plaquettes, 4 coarse edges),

    delta = -45 log(1 - p) + 96 * 3 sqrt(3) M rho^3 / (R^3 sqrt(beta) (1 - t))
            + 4 [ (t^2/8)/(1 - t^2/4) + 3u/(1 - u) ] + 45 rho^2 / (2 beta),

p = P(sigma^2 chi^2_3 > rho^2), u = 1.5 t / 16, M = 4.42 from #92.

Proof.
- Lower bound: E[1_SF e^{-W}] >= mu(SF) exp(-sup_SF |W|) (Jensen on the conditioned measure, or just
  the sup). The region is an intersection of symmetric convex cylinders {|b_l| <= rho}, so by the
  Gaussian correlation inequality (Royen 2014) mu(SF) >= prod_l mu(|b_l| <= rho) >= (1 - p)^N.
- Upper bound: E[1_SF e^{-W}] <= exp(sup_SF |W|).
- sup_SF |W|: on SF every |a_l|_1 <= sqrt(3) rho / sqrt(beta) = t R, inside #92's polydisc. The action
  part is the sum over plaquettes of beta times #92's cubic remainder, beta M t^3/(1 - t) each (degrees
  0 and 1 vanish plaquette by plaquette). For log J, #92's Lemma 4 gives d <= t (convexity of
  (1 + eta)^2 - 1 in the exponent), |D - 4| <= d^2 and |x - 16| <= 1.5 d, so
  |log(sqrt D / 2)| <= (t^2/8)/(1 - t^2/4) and 3 |log(x/16)| <= 3u/(1 - u). For Haar,
  0 <= -2 log(sin s/s) <= s^2/2 for s <= 1.

## 3. Numbers

- sigma^2: #78's symbol is color-diagonal; the infinite-volume per-component variance is 1.0318 and the
  symbol floor is 0.11154 (same on 8^4 and 16^4 k-grids). The finite 4^4 torus gives 1.0407. (Lines 1-2.)
  The floor is a numerical value here, not a proof. A proved floor would also give sigma^2 <= 1/floor ~ 9.
- On the 4^4 torus at rho = 4 the product bound for mu(SF) is 0.962 against Monte Carlo 0.963 +- 0.009, so
  the correlation inequality is nearly tight here. (Line 2.)
- At beta = 1e10, rho = 4, Gaussian samples in SF have |W_act| ~ 2e-3 against the bound 5e5, |W_Haar|
  ~ 5e-8 against 6e-7, |W_J| ~ 2e-8 against 4e-2. The action bound is very crude (it comes from #92's
  sup M = 4.42 where the true sup is about 0.01). It is still a bound. (Line 3.)
- delta -> 0 for rho = beta^{1/7}, like beta^{-1/14}. Combined with #93 (a bad block costs about
  (C beta)^{67.5} e^{-rho^2/1422} relative to this normalization, taking C ~ 1, which is a guess), both
  conditions hold from about beta ~ 10^38.5 with rho ~ 2900. That number is crude and unoptimized. It
  says the window exists, not that it is physical. (Line 5.)

## 4. What this does and does not give

Does: the small-field part of the one-step fiber integral equals its Gaussian value up to e^{+-delta}
per block, with explicit delta -> 0. With #91 (cluster expansion), #92 (analyticity) and #93
(large-field locality and cost), every single-step ingredient now has explicit constants.

Does not: (1) It does not factorize. The bad-block activity needs Z restricted to the complement of a
bad set compared with Z_SF over the whole volume. The Boltzmann factor e^{-beta S'} of #93 still couples
good and bad regions through boundary plaquettes, and the conditional Gaussian on a subregion has a
shifted mean, so the correlation inequality does not apply directly. That decoupling (Balaban's
corridors, or a conditional version of this theorem with a boundary term) is the next step. (2) It is one
RG step at a flat block spin. Running coupling, general block spins and many steps remain Balaban's
program. Nothing here touches the mass gap directly.

## 5. Labels

- Proved: the two-sided normalization theorem with the stated delta, given sigma^2.
- Checked numerically: sigma^2 = 1.0318 and the symbol floor (not proved), the near-tightness of the
  correlation product, the W parts on samples.
- Guess: the constant C ~ 1 in the bad-block activity and hence the 10^38.5 threshold; that the
  decoupling step works with similar constants.

## Running the checker

    python3 check_fiber_normalization_20261213.py

Needs NumPy and SciPy, plus #92's and #78's checkers in the same folder. Five PASS lines, ends with
"All checks passed.".
