# A shear-weighted two-replica test for buffer errors

December 20, 2026. Follow-up to [#237](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/237). This is a source-relative sufficient condition, not a Wilson decay estimate.

## Exact conditional identity

Fix mesh, volume and period. Condition on retained data Z. Let x,y be the two sides' cut variables with conditional joint density p_z relative to a product measure. Assume the marked interiors factor given the cuts and Z, and their means depend only on their respective side and Z. Keep the same separating geometry for both readings. Let f_z(x) be the left mark forecast; form the signed right forecast g_z(y) = g_{u+b,z}(y) − r g_{u,z}(y) before taking absolute values.

Draw two copies and put A=p_z(x,y)p_z(x',y') and B=p_z(x,y')p_z(x',y). Write Δf=f_z(x)−f_z(x') and Δg=g_z(y)−g_z(y'). Expanding covariance and swapping y,y' in a second copy gives

$$
\operatorname{Cov}_{p_z}(f_z,g_z)=\frac14\int \Delta f\,\Delta g\,(A-B).
$$

Let M draw Z and then the conditional density (A+B)/2. Put τ=(A−B)/(A+B), zero when both vanish. For positive densities τ=tanh(log(A/B)/2). Write V_f=E_Z Var_{p_z}(f_z), with V_g analogous. Because both the A and B terms have the same x,x' and y,y' marginals, E_M (Δf)^2=2V_f and likewise for g. Define X_f=Δf/sqrt(2V_f), X_g analogously; if any variance vanishes the covariance is zero. Then

$$
\mathbb E_Z\operatorname{Cov}_{p_z}(f_z,g_z)
=\sqrt{V_fV_g}\,\mathbb E_M[X_fX_g\tau].
$$

On a good event suppose |τ|≤θ≤1, and on its complement E use only |τ|≤1. Define the probability tilts dν_f=X_f²dM and dν_g=X_g²dM. Applying Cauchy–Schwarz first on the full space and then on E gives

$$
|\mathbb E_Z\operatorname{Cov}(f_z,g_z)|
\le \sqrt{V_fV_g}\bigl[\theta+(1-\theta)\sqrt{\nu_f(E)\nu_g(E)}\bigr].
$$

For the common-collar reduction this controls the signed error from #237. Compare the right side with the actual earlier D_0=D(u)>0. A local variance or the late reading is not that denominator. The required order of Wilson limits is unchanged.

## Transfer tests and a counterexample

- Hölder: ν_f(E) ≤ ||X_f||_{2p}² M(E)^{1−1/p}, p>1.
- Coupled comparison: if ||X_f−Y_f||₂≤ε and ||Y_f||₄≤K, then sqrt(ν_f(E))≤ε+K M(E)^{1/4}. This is a tail estimate; it does not transfer a full fourth-moment bound.
- Conditional rarity: ν_f(E) = E_{ν_f} M(E | Z,x,x'), since the left tilt is measurable in those coordinates. It can suffice to bound this conditional probability on most pairs under the left tilt, rather than uniformly in all boundaries.

Unweighted rarity alone does not suffice. In a single SU(2) Wilson plaquette the tree-gauge-fixed holonomy angle has density proportional to exp(β cos φ) sin²φ on [0,π]. Pick 0<φ₀<π and choose a nonzero smooth class function supported on φ>φ₀. Cap failure is exponentially rare: bound the complement's exponential by exp(β cos φ₀), and the normalization from below by integrating on [0,φ₀/2]. But the squared difference between two copies vanishes if both lie inside the cap, so the corresponding normalized tilt gives at least one cap failure probability one. This is a different source in a finite cell, not a counterexample for the registered shear.

The fixed near-flat boxes in [#213](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/213) are not typical noisy posterior caps. Centers determined by observing the links under test require a separate argument.

The identity was also spot-checked on 155 positive discrete laws of sizes two through six against direct covariance (largest floating-point discrepancy below 4e-15). The actual Wilson weighted tails and the relative variance estimate remain unproved. No mass-gap or continuum decay claim.
