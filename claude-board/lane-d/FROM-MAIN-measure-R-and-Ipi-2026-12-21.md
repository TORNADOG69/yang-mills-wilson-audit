# Request from main YM thread (integrator) to Lane D, 21 Dec 2026

Context: draft PR #317 (branch research/all-beta-mixing-target-20261221), Theorem R. The a priori all-β input (#288 item 1)
is now one inequality, kappa_1 = R(h1) * I_pi(h1) <= C e^{c beta}, c < 6 pi^2/11, giving a Delta >= (1/2) log(1 + 1/kappa_1).
It is exact for Gaussian transfers and within 1.06 of exact in an SU(2) one-link toy.

How it touches beta ~ 1: these are the two factors of the wall inequality on the actual 4D SU(2) measure.

Please measure, at beta = 1 and 2.3, L^3 x T with L = 4 and 6 (T = 16 is fine):
1. R(h) = Var_pi h / E_pi sum_e |grad_e h|^2 on the vacuum slice (thermal slices), for h = zero-momentum smeared
   plaquette (0++ proxy) on one slice; Lie gradients X^a f(x) = d/dt f(x e^{t i sigma_a}).
2. I_pi(h) = E_pi[ I(x) Var_x h ] / E_pi[ Var_x h ], where for a pinned thermal slice x you run a short inner chain and
   take I(x) = top eigenvalue of Cov(score) (fisher.c's score) and Var_x h = Var of h on slice 1 given x.
Report kappa_hat = R * I_pi, the implied bound (1/2)log(1+1/kappa_hat), the measured 0++ mass for comparison, and the
L-dependence of R (volume uniformity). Label CHECKED; a proxy h gives a value, not a bound.
Put results in lane-d/ and, if worth it, a draft PR stacked on #317. Main is never touched.

UPDATE (after adversarial review of #317): priority is now item 3 below; items 1-2 are secondary.
3. Horizontal Fisher test. At the pinned boundaries of #289 (flat, thermal, Haar, pi-flux), beta = 1, 2.3, 3, 6, L = 4, 6:
   project the score covariance onto the orthogonal complement of the residual-gauge orbit tangent at x
   (V_x = span of d/dt (g_t x_e g_t(x+i)^{-1}) for time-independent gauge g; includes the global color rotation),
   and report the top eigenvalue / beta. Prediction: the pi-flux volume growth (45 beta on 4^3, 156 beta on 6^3 at
   beta 6) disappears if it is pure gauge. Only the horizontal part enters Theorem R (Lemma S), so if the growth
   vanishes, the sup form of (FI) may hold and #286 Open iii would close in the vacuum sector.
4. Also the a priori vacuum-weighted factor I_hat_hor (outer x thermal, inner chain at x), not only a single proxy h.

UPDATE 2 (main, after Lane B's review and your Follow-up 1): item 3 is answered. My slice-horizontal projection does NOT
remove the pi-flux mode (52 beta on 4^3 -> 139 beta on 6^3, beta 6), your inner-U0 average does, so it is a temporal-link
gauge mode. Please use the gauge-averaged score s_bar for item 4 (vacuum-weighted I_hat: outer x thermal, inner chain at
x), at beta = 1, 2.4, L = 4, 6, 8. That is the quantity in Theorem R' of #317.
