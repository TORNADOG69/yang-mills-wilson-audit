# Exponentially weighted contraction of the flat quadratic irrelevant kernel
Dec 16, 2026. Strengthens [#182](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/182) with analyticity of the fine perturbation. Uses the exact comb normalization and alias bounds of [#176](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/176).

**Claim.** Let D be Hermitian and gauge-null on real fine momenta, with exponentially weighted kernel norm ≤ε at some fixed rate η>0, and let its Taylor jet through order three vanish at zero. At sufficiently small ε depending on η, the all-depth four-dimensional flat quadratic comb maps W+D and W to actions differing by a coarse kernel whose exponentially weighted row/column norm is ≤C ε L^-2, L=2^n, at a fixed coarse rate ρ>0. The constants do not grow in depth or periodic volume. No nonlinear iteration is asserted. This supplies the weighted estimate absent from #182, with the additional initial kernel hypothesis.

## Eliminate the high aliases before inverting anything at the principal alias

Use real base-point link phases and, for complex momentum, replace all stars with holomorphic duals (conjugate coefficients, reverse Fourier exponents). Rescale a fine alias variable by z_m=L y_m, so the blocking symbol on y_m is b_m=diag(G_m g_mj), and the quadratic matrix is L² times the fine matrix. Write q for coarse links. Label the principal alias m=0 and other aliases m≠0 as in #176. In a uniform strip about the real cube, b_0 and its dual are invertible with uniform bounds. The high-alias block row B=(b_m)_(m≠0) and its holomorphic dual have uniform operator norms by the square-summable filter bound in #176.

For real momenta put no gauge penalty on the principal alias. On high aliases add the longitudinal gradient penalty L² d_m d_m*, so the modified high block is T_m=t_m I+L²D(p_m), with t_m=L²λ(p_m); when D=0 use the same rule. This penalty does not change the constrained physical infimum, even with the exact representative q as constraint. Delete each high fine longitudinal component; its effect on the blocked field is a coarse gradient by exact comb telescoping. Compensate that gradient using a principal fine gradient, since b_0 d_0 is a nonzero scalar multiple of the coarse d for k≠0. The physical principal energy is unchanged, and the extra high penalty then vanishes. At k=0 the high gradients map to zero and need no compensation. Conversely every penalized energy is ≥ its physical energy. Finally the exact-representative physical minimum equals the quotient minimum: any coarse gradient is attained by a principal fine gradient, with no energy penalty. This is the structural reason to avoid inverting the principal high-frequency-style gauge-fixed matrix.

With y_0=b_0^-1(q−B y_H), write P=(b_0^*)^-1 L²(W(p_0)+D(p_0)) b_0^-1 and T=⊕_(m≠0) T_m. The new energy is the minimum over y_H of
```
(1/2)(q−B y_H)*P(q−B y_H)+(1/2)y_H*T y_H.
```
On real momenta, P≥0 and T>0. The Schur complement, computed also at k=0, is
```
Q = P (I+C P)^-1,      C = B T^-1 B*.
```
Indeed B(T+B* P B)^-1 B*=(I+C P)^-1 C; substitution gives the formula. The equality extends holomorphically wherever these inverses exist. There is no division by the principal λ, including on a complex light cone.

## Common strip and quantitative stability

An exponentially weighted bound on D implies a uniform analytic strip bound and Cauchy bounds on a smaller strip. With its cubic jet zero, ||D(p)||≤C ε |p|⁴ for p near zero there, and the same upper bound on the whole compact set |Re p_i|≤3π/2, |Im p_i|≤δ (enlarge C away from zero). This also follows for a uniform family of kernels without extra differentiability assumptions. On the coarse complex strip around the real momentum cube, #176 gives |t_m|≥c(1+|m|)^2 for all high aliases. Hence
```
||L² D(p_m)|| ≤ C ε (1+|m|)^4/L²,
||t_m^-1 L² D(p_m)|| ≤ C' ε,
||T_m^-1 − t_m^-1 I|| ≤ C ε/L².
```
For the middle inequality use |m|≤C L; for the last use the resolvent identity and two inverse factors of order (1+|m|)^-2. Choose ε small enough to make the middle bound at most 1/2. By the effective filter norm for B and its dual, ||C_D−C_0||≤C ε/L². The principal bound gives ||P_D−P_0||≤C ε/L² independently, since p_0=k/L. Also P and C themselves are uniformly bounded in the complex strip.

For real k, the matrices P and C are positive semidefinite (fine transversality positivity follows from the same ε smallness). Although I+C P need not be Hermitian, its inverse has norm at most 1+||C||||P||: use
```
(I+C P)^-1=I−C^(1/2)(I+C^(1/2) P C^(1/2))^-1 C^(1/2) P.
```
Uniform analytic bounds and Cauchy's estimate on a smaller strip then bound the change in C P from its real value by a common constant times the imaginary displacement. Shrink the strip once more to preserve uniform invertibility by a Neumann series. The resolvent identity now gives ||Q_D−Q_0||≤C ε/L² on that common strip. For L=1 use C=0, so there is no high block.

Alias coordinates on adjacent cubes are relabeled modulo L; on real overlaps both formulas are the same constrained minimum, and holomorphic uniqueness glues them across faces. Contour shifting in the resulting periodic strip gives exponential individual kernel bounds C ε L^-2 exp(-ρ₀ |u|_1); taking any smaller positive weight gives the row/column bound. Absolute periodization preserves it for compatible periodic volumes, also in a shifted Bloch sector whenever the fine symbols are the corresponding flat translation-invariant ones. This is an analytic quadratic estimate, not a statement that the full nonlinear measure has an analytic density.

**Diagnostics.** Companion checker uses a direction-dependent quartic tensor of #181. It compares the principal/high formula to an independently computed compressed covariance on real slices and checks scaled differences and gauge null directions at complex momenta. Numerical checks do not establish the uniform strip. The next Wilson task is still to evaluate and subtract the generated nonlinear quadratic coefficient and control the remaining genuine nonlinear terms (and large fields) in compatible norms. No physical shear or mass-gap claim.

