# F28 (in progress): the SU(2) correction to the stiffness
Lane F, Dec 30 2026. Status: PLAN and code, no result yet. Two parts.
**(a) Sharpen F27's error at V = 1 from beta^(1/2) to o(1).** Repeat F27's integration by parts once more: insert the cubic and quartic terms of H and the quadratic terms of f into Cov(r, g) and E[grad g]. Terms of order beta^(1/2) are odd Gaussian moments and vanish at V = 1. Expected: S'' = beta K_1 + C_1(L, kappa) + O(beta^(-1/2)(L/kappa)^a log^a beta), C_1 a finite one-loop sum. Not written.
**(b) The number.** C_1 = second derivative of (1/2) log det of the second variation of H at the classical minimiser, for V = exp(eps (-1)^(x2) T3) on links in direction 1 (momentum pi). Minimiser abelian and odd in eps. In the tree gauge there is no ghost term; left-multiplied variations give a flat measure at this order.
Neutral modes = the U(1) answer; the two charged modes are the SU(2) part. Code f28/oneloop.py (L, kappa, eps), output f28/out.txt.
Expected if all is right: shift of beta for SU(2) = const - (11/(3 pi^2)) log L = const - .3715 log L; for U(1) no growth. Controls: eps-independence, U(1) constant, positivity.
**Exact next step:** run L = 2, 3, 4, 5 at kappa = 1, eps = .02 and .05; check the code by a finite-difference Hessian at L = 2; compare the differences between successive L with -.3715 log(L'/L).
