# State-weighted temporal-pair curvature from local Wilson pressure

2026-12-10. This closes the averaged ordinary and state-tilted one-link curvature estimates left open by the [pointwise obstruction](Wilson-Temporal-Pair-Conditional-Obstruction-2026-12-10.md), in the regime of the existing [quadratic-pressure bound](Wilson-Quadratic-Pressure.md). It does not estimate the signed, vacuum-subtracted transfer insertion.

## Statement and hypotheses

Use the two-sided stationary Wilson path law P at finite spatial volume, with isotropic coupling beta >= 1, time spacing a, and the box and scaling hypotheses of the quadratic-pressure note: L = 4 * 2^k >= 1 + log(beta) and a beta^2 bounded. Fix a spatial link e in the central slice X_0. Let f be a unit vector of physical energy at most Lambda for the ground-state-transformed transfer, and set dQ = |f(X_0)|^2 dP. Let Y be all links except e, let mu_Y be the ordinary Wilson conditional law of U_e = u, and let nu_Y be its conditional law under Q. When m(Y) = E_P[|f(X_0)|^2 | Y] > 0, the latter is exactly d nu_Y = |f(X_0)|^2 d mu_Y / m(Y); its value on m = 0 is immaterial. No assumption that f is independent of e is used. The midpoint pressure bound applies to the six-plaquette star S_e at e: it fits the two adjacent time slabs and its sum of scaled deficits is invariant under reflection exchanging the two slabs.

Write V for the two temporal staple sum, S for all six staples summed, r = |S|, D = 6-r, and F(u,Y) = u · V. For either conditional law, holding its original density fixed when introducing the source exp(t beta F), the second derivative of the log conditional moment generating function at t=0 is beta^2 Var(F). All the following are O_Lambda(1), uniformly in beta and eligible volume, with constants also allowed to depend on the bound on a beta^2:

    E_{Q_Y}[beta^2 Var_{mu_Y}(F)],
    E_{Q_Y}[beta^2 Var_{nu_Y}(F)],
    E_{Q_Y}[beta^2 (E_{nu_Y} F - E_{mu_Y} F)^2].

The first controls the ordinary source curvature evaluated in the low-energy state's exterior marginal; the second is the source curvature after tilting the link law itself; the third controls the accompanying shift in the first derivative in squared mean. These are averages, not pointwise bounds.

## Proof

At every configuration, q_p = beta(1 - ReTr(U_p)/2) is nonnegative. Define G = beta(2-F) and B = sum_{p in S_e} q_p, so G is the sum over the two temporal plaquettes, 0 <= G <= B and beta D <= B. The pressure result bounds E_Q sum_{p in S_e}(q_p+q_p^2) by a constant. Since B^2 <= 6 sum_{p in S_e} q_p^2, this bounds E_Q B and E_Q B^2.

For r > 0 set h = beta r and T = 1 - u·S/r. Under mu_Y the density of T is proportional to t^(1/2) (2-t)^(1/2) exp(-h t) on [0,2]. The ratio to the Gamma(3/2, rate h) density on [0,infinity) is nonincreasing (including its zero extension). An increasing test function and this decreasing density ratio have nonpositive covariance under the Gamma law, by the two-independent-copy covariance identity. Thus E_mu h T <= 3/2 and E_mu (h T)^2 <= 15/4. Exactly B = beta D + h T. If r=0, B=6 beta deterministically, so the following bound holds there too:

    E_mu G^2 <= E_mu B^2 <= (beta D)^2 + 3 beta D + 15/4.

The right-hand side is a function of Y. Averaging it against Q_Y and using beta D <= B under Q gives E_{Q_Y} E_mu G^2 <= E_Q[B^2 + 3B] + 15/4. This avoids a separate small-r lemma. For the genuinely tilted law the tower property gives E_{Q_Y} E_nu G^2 = E_Q G^2 <= E_Q B^2. Each scaled conditional variance is Var(G) and is bounded by that conditional second moment. Also (E_nu G - E_mu G)^2 <= 2 E_nu G^2 + 2 E_mu G^2 by Jensen and the square inequality. This proves all three assertions.

## Check and remaining gap

For all six staples aligned, r=6 and G=(h T)/3. At large h the h T law tends in first and second moments to unit-rate Gamma(3/2), by dominated convergence after rescaling the density. Hence the ordinary scaled curvature tends to 1/6, while the second moment tends to 5/12. A numerical quadrature of y^(k+1/2) sqrt(2-y/h) exp(-y) for k=0,1,2 (integrated to min(2h,140), then divided by the k=0 integral) gave 0.16666528 and 0.41666319 at beta=10000 for that aligned case. This check is not used in the proof. The earlier pointwise example growing linearly in beta is not contradicted by a bound on an average.

The remaining estimate is on the actual signed, vacuum-subtracted temporal insertion between physical transfer states at the required cutoff scaling, not on its one-link conditional variance. A second derivative after averaging over the exterior can also contain variation of the conditional mean across exteriors. The bound here does not furnish the needed signed cancellation, repeated blocking control, or a positive four-dimensional continuum gap.
