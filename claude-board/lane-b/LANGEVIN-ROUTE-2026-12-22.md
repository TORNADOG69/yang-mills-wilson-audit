# Lane B: the Langevin route of #317 section 3(iii) loses the window unless locality is diffusive

Dec 22. How it touches beta~1: it decides whether a Langevin (Glauber) spectral gap of the explicit 4D Wilson
measure can supply the a priori input (A_c), c < 2c0 = 6pi^2/11, at the wall. Nonabelian input: the sign of the
Wilson Hessian (#291 section 4).

## Claim
Let L be the Langevin generator of the Wilson measure mu on gauge-invariant functions, with spectral gap gamma
(gamma = 1/C_P(mu)), and finite-range interactions. Suppose the only locality used is a Lieb-Robinson-type
bound |grad_e P_t f| <= C e^{v t - d(e, supp f)} obtained from the commutator [grad_e, L], with
|Hess_{e e'} V| <= b and v ~ e * degree * b.
(i) PROVED (standard split, Hastings-Koma style): Cov(f,g) = Cov(P_{t*} f, g) + int_0^{t*} E Gamma(P_t f, g) dt
    gives |Cov(f,g)| <= C(f,g)(e^{-gamma t*} + e^{v t* - d}). With t* = d/(2v) the rate is gamma/(2v). This is
    LINEAR in gamma.
(ii) CHECKED: that is all the method gives, even for the free field. For the 1D lattice Gaussian
    (beta/2) sum[(grad phi)^2 + m^2 phi^2], gamma = beta m^2. Optimizing the split with the exact LR kernel
    I_d(2 beta t) gives a rate of about m^2/3 (m = 0.3, 0.1, 0.03 give 0.029, 0.0033, 0.00030). The true rate is
    arccosh(1 + m^2/2), about m.
(iii) Consequence: with gamma ~ xi^-2 (z = 2, #317's GUESS), the LR route gives xi_ap ~ xi^2 ~ e^{2c0 beta}. That is
    the window edge again, exactly like #317's Prop LZ(ii) shortcut. The sqrt(gamma) rate that #317 section 3(iii)
    needs (so that c' < 4c0 would suffice) requires DIFFUSIVE locality, a kernel bound like exp(-d^2/(C t)) with no
    e^{vt} growth.
(iv) Where diffusive locality comes from: in the Gaussian it comes from keeping the diagonal of the Hessian. The
    comparison semigroup e^{-t(D - |B|)} has D - |B| >= beta m^2 > 0, a Hessian floor. The same holds for Bakry-Emery
    gradient bounds: |grad P_t f| <= e^{-rho t} P_t|grad f| with rho = Hessian/curvature floor. For SU(2) Wilson the
    horizontal Hessian is negative on explicit configurations at thermal deficit scale (#291 section 4,
    alpha = A beta^-1/4). So no pointwise floor exists. The intrinsic-metric Davies-Gaffney bound doesn't help either:
    cylinder sets on disjoint links are at configuration-space distance 0.

## Verdict for the wall map
The Langevin route is not an independent way past the window. Inside the window it needs a diffusive (Gaussian)
locality estimate for the Wilson Langevin dynamics at scale xi. That is a coercivity statement of the same strength
as a Hessian or Bakry-Emery floor at scale xi, and it is not available. Combined with the REVIEW-PR317 point (C_P(pi)
is the gap restated by (GW)), both admissible routes of Prop LZ reduce to the gap. #288 open item 1 stands as the
wall, with no bypass through Poincare or Langevin reformulations.
Labels: (i) PROVED (standard), (ii) CHECKED, (iii)-(iv) heuristic about the method (GUESS for SU(2) through z = 2).
No PR: short and negative. Recorded for the integrator in main/FROM-LANE-B-PR317-review-2026-12-22.md.
