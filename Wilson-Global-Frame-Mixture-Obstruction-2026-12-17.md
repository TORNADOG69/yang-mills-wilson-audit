# A single global random comb frame can hide quadratic anisotropy, not remove it locally

Dec 17, 2026. A conditional obstruction to a particular repair of [draft #187](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/187), not a result about the Yang–Mills gap. The arguments are exact; the historical #187 anisotropy coefficients are numerical, not certified.

## Setup and claim

Let a frame h come from a finite set with positive weights. Let S_h be the dimensionless reduced action for the same coarse field in frame h. Compare **(i)** averaging the actions with **(ii)** drawing one frame for the entire lattice, then integrating it out. In (ii) the effective action is minus the log of the weighted sum of exp(-S_h), not the average of S_h. Normalize at zero field and let p_h be the frame probabilities at zero field, proportional to the original weight times exp(-S_h(0)). For rotated copies on an invariant torus with uniform weights these probabilities are equal.

Assume S_h has zero first variation at zero in the directions being tested. This holds for a color-invariant zero background and Lie-algebra link perturbations: any first derivative is an invariant linear functional on copies of the adjoint representation, which is zero for SU(2). For two local profiles U,V translated far apart, set

  A_h = D²S_h(0)[U,U], B_h = D²S_h(0)[V,V], C_h = D²S_h(0)[U,V],
  T_h = D⁴S_h(0)[U,U,V,V].

Brackets below average over p. For the annealed action the exact fourth derivative is

  T_ann = <T_h> - Cov(A_h,B_h) - 2 Var(C_h).

To see the factors, write X_h=S_h(xU+yV)-S_h(0)= (A_h x²+2 C_h xy+B_h y²)/2 + O((|x|+|y|)³). The log-sum action through degree four is <X_h> - Var(X_h)/2. The coefficient of x²y² in Var(X_h) is Cov(A_h,B_h)/2 + Var(C_h). Multiply by 2!2! to recover the derivative. No independence of the component gauge fields is assumed. The variance is purely over the global frame.

Choose V to be the same copy of U translated by a symmetry of every frame (coarse cell translations). Then B_h=A_h. If the individual actions have vanishing mixed quadratic and connected fourth derivatives for translates at large distance, T_ann tends to -Var(A_h). Thus any frame dependence detectable by one compact profile creates a nondecaying mixed quartic vertex in the globally annealed action. A uniform finite-volume series of the same statement only requires the mixed terms to vanish along the separation/volume sequence and Var(A_h) to stay positive along it. The result uses profiles held fixed rather than a plane-wave coefficient substituted at finite volume. A nonzero translation-invariant difference of symmetric Hessians that has a nonzero matrix entry on finitely supported fields is detected by some such U by polarization. The bounded-range or exponentially local Hessian situation is an example.

## Application to #187 and scope

The projected quadratic force can be equivariant even when the individual forces are not. But averaging the *weight* at one globally random orientation cannot yield an exponentially local action through fourth order if those different quadratic jets persist in the infinite-volume control. If the tree jets are common and the first orientation differences are at order g² in the same normalization, this mechanism first appears at order g⁴: a nonzero leading Hessian variance persists at that order. If the chain already breaks symmetry at tree level, it can appear earlier. No proof or certification of either expansion for the actual infinite-volume Wilson kernel is claimed here. In particular, #187's non-interval numerical plane differences are a reason to test the premise, not an established infinite-volume inequality.

Deleting the covariance term by averaging log partition functions instead amounts to a new weight; it is not the pushforward obtained by drawing a global frame. Independent frame draws at each block are a different construction: if the conditional response variables are functions of disjoint independent frame sets, the covariance term for those two endpoints is exactly zero. Overlapping dependencies or correlations in the frame law after integrating fields are not controlled by that observation. A deterministic equivariant blocking with a localized fiber, or a genuinely local frame mixture with bounds after integrating out the fields, is not ruled out.

This is an obstruction to using global frame averaging to enter a uniformly local renormalization induction. It does not establish the conditional premises for the full Wilson action, settle locality for the proposed per-block randomization, or prove failure of exponential decay of any physical shear observable. The open estimate is still [#64, Eq. (6)](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/64) for the unrestricted, normalized signed Wilson shear. A viable next check for the local-frame route is an exact symmetry proof for the chosen averaging geometry and a connected frame-response bound uniform in the volume for the resulting pushforward, with no globally shared frame variable.

The companion exact arithmetic check uses truncated two-variable partition series and nonuniform frame probabilities, tests the fourth cumulant formula including nonzero mixed quadratic jets, and separates the global two-orientation counterexample from its independent local counterpart. These checks are algebraic, not Wilson simulation.
