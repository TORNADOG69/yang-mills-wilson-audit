# Review of E15 (hostile, Dec 30). Verdict: section 1 holds; Props 2 to 5 are correct mathematics; **but Prop 4's hypothesis is FALSE near the continuum limit**, so section 3 is not a usable form of the edge as written. Three sets of printed numbers are wrong.
**R1 (fatal for the use of section 3, V).** Gauge invariance alone forces a large Hessian. For gauge-invariant g on SU(2)^links let xi_x^a be the gauge field at site x. X(xi g) = 0 gives Hess g(X, xi) = -<nabla_X xi, grad g>, and on each link at x this is +-(a x grad g_l). Hence sum_{x,a} |Hess g(xi_x^a)|^2 = 4|grad g|^2. The Gram matrix of the xi's is the covariant lattice Laplacian, norm <= 4d (d = 3 space dimensions). So pointwise **|Hess g|^2 >= |grad g|^2/d = |grad g|^2/3**. By Prop 3
  kappa(t) <= (1 + V)m - c/3 = S''/(-S') - 1/(6 beta a).
If S has a nonzero limit with -S' > 0 at fixed physical t (E13's H-a), the first term stays finite, so **kappa(t) -> -infinity as a -> 0, gap or no gap.** "kappa >= kappa_0" and "t kappa >= C" then both fail at every fixed t. Not the gap in disguise, not vacuous on a coarse lattice, but unusable in the continuum.
Numeric: 2^3 torus, 24 links, random nonlinear gauge-invariant g: identity 4.0000; tr(HPH)/|grad g|^2 = 10.7, 1.15, 1.12 (bound .333). One plaquette: kappa on 4 links = kappa on the class angle minus 6c exactly (.551 vs 2.051; 1.154 vs 1.304), so kappa also depends on which variables one uses.
| item | result |
|---|---|
| S is #209 of #64; weight 2(cosh bE - 1) | OK. D_b(t) IS the correlator of X = [T^b, A] (Tr S^{t-b} X S^{T-t-b} X*), not a second object; the vacuum vector gives (1 - e^{-bE})^2 = e^{-bE} 2(cosh bE - 1), only a time shift |
| zero atom, threshold, factor 1/2, low ball unneeded | OK, given #55/#64 (their hypotheses are not rechecked) |
| approximants | OK. Triangle plus contraction N_{t+delta} <= N_t; R_S monotone by log-convexity. Limits must be taken first at each t_k |
| phases | OK (S has mean zero in each phase) |
| Prop 1 | statement OK for this bump; **numbers wrong** |
| Prop 2 | proof OK; **example numbers wrong** |
| dichotomy | "no information" is too strong: m(t) bounds the source edge from above (E13) |
| (1/m)' = V; <H^2>/<H> = (1+V)m; Bochner; Ric = 2; c = g^2/(8a); c Ric = 1/(beta a) | OK; g_t smooth (elliptic, Omega > 0) |
| Prop 4 | proof OK, constant 1; hypothesis see R1 |
| Prop 5 | true, proof missing, and the o(1/t) is not needed |
| Maxwell (p + 1)/t | right only for a LINEAR source. Dot's shear is quadratic: two photons give p = 8, (1+V)m = 9/t but kappa = 5/t |
| section 4 cancellation | direction right, size wrong: by R1 the vacuum term must be <= -(7/6)/(beta a) + O(1), and nothing here bounds kappa below |
| d = 5 | fine as a lattice control (C); it does not show "must use d = 4" (d = 3 is expected to have a gap) |
## Fixes, exact wording
1. After Prop 4 add: "**This hypothesis fails in the continuum limit (V).** Gauge invariance gives |Hess g|^2 >= |grad g|^2/3 pointwise, so kappa(t) <= (1+V)m - 1/(6 beta a) -> -infinity at fixed physical t. The curvature must be taken modulo gauge: with P the projection on gauge directions put kappa_orb = kappa + c E_pi[2|(1-P) Hess g P|^2 + |P Hess g P|^2]/D. Then (1+V)m >= kappa_orb, and Propositions 4 and 5 hold for kappa_orb. Whether kappa_orb stays bounded below as a -> 0 is open; the remaining Hessian term may diverge too."
2. Title and section 5 item 2: replace "a curvature form of the edge that Maxwell fails" by "a curvature condition, sufficient on a fixed lattice, that fails in the continuum limit unless taken modulo gauge", and kappa by kappa_orb.
3. Prop 1 numbers: ".98, .80, .58, .507, .500" (as check_e15.py prints; the listed .96, .74, .61, .54, .51 are not its output).
4. Prop 2 numbers: "m = 1.0000 up to t = 32 and .163 at t = 64, then 8/t" (the listed .998, .500, .250, .125 are not from this S).
5. Prop 5: "then m(t) >= (C - 1)/t. *Proof.* w = 1/m - t/(C - 1) satisfies w' >= (C/t) w; if w > 0 once, 1/m grows like t^C, C > 1, so int m < oo, a contradiction."
6. Maxwell test: "for a linear source kappa = (p+1)/t; for the quadratic shear kappa = 5/t while (1+V)m = 9/t. The condition that excludes all power tails is t kappa -> oo." Drop "the exact rate to beat"; in section 5 replace "kappa > (p+1)/t with a growing margin" by "t kappa_orb -> oo".
7. One-link tests: "late-time kappa is .54 to .66 of the gap, and .24 of it at t = .2 in one case" (not .57 to .66).
8. Table cell: "only an upper bound on the gap". Section 4: "a proof must also use the dimension or the scaling regime".
9. Section 1: "c must hold for G_{B_k} after mesh and period limits at each fixed t_k."
## Not checked
#55's and #64's own proofs and hypotheses; B74; M228 to M230; the two-flavour and d = 5 claims against literature; any transfer to Wilson's isotropic law; whether kappa_orb is bounded.
