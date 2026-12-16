# An all-depth non-Gaussian twist bound under uniform convexity
Dec 16, 2026. Combines the two-seam identity from [#116](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/116), the one-step covariance approach of [#118](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/118), and the all-depth quadratic holonomy bounds of [#177](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/177).

**Result, for a specified interacting model.** On the flat tree-level fiber at any depth n, add even, finite-range, rotation-invariant interactions with a sufficiently small uniform bound on their total Hessian. The exact, non-Gaussian free energy satisfies |F_n''(θ)| ≤ C V exp(-c M) for a flat twist in a cycle of length M, where V is the number of coarse sites, and C,c do not depend on n, θ or the torus sides. No expansion in the interaction strength is taken. This shows that nonlocality of the later-scale *quadratic* fiber kernel is not itself an obstruction to the two-seam lemma. It does not prove that the true Wilson remainder satisfies the hypotheses; in particular odd terms, hard fiber boundaries and large fields are not controlled here.

## Model and uniform moments

Let H_n(u) be the infinite-volume quadratic fiber kernel of #176/#177 (multiple fiber coordinates and three colors per cell), with a uniform exp-weighted row/column bound and real floor a>0 on every flat twist. Fix a generator B of adjoint rotations and put two commuting seam rotations exp(sB), exp(tB) about the same axis at opposite cuts. In the quadratic form
```
S_0= (1/2) sum_(x,u) X_x^T H_n(u) R_{s,t}(x,u) X_[x+u],
```
R is the transport of the lifted segment from x to x+u; only its progression in the twisted coordinate matters (all transverse links in this seam frame carry identity). Reverse segments have inverse transport, and the color-independent kernel commutes with rotations. This is the twisted periodization, not a nearest-image truncation.

Add a sum of local C² potentials in uniformly bounded lifted patches, with uniformly bounded multiplicity and Hessians, invariant under simultaneous adjoint rotation of their arguments and under simultaneous sign reversal. Transport each argument to its patch anchor. Require the absolute operator norm of their combined Hessian to be ≤a/2 at all fields and seam angles (sufficient: the finite-overlap row/column estimate is ≤a/2). Then the full Hessian is ≥a/2 and has an exponentially summable off-diagonal envelope uniform in n,s,t and volume. Combined Hessian boundedness and evenness give quadratic growth, justify differentiating the finite partition function twice under the integral, and ensure E X_x=0. Brascamp–Lieb therefore gives E|X_x|² ≤ 2d_f/a, where d_f is the fixed number of real coordinates per cell. No maximum over the V sampled field values is used.

A rotation of variables on the slab between cuts moves angle from one seam to the other. Orthogonal Jacobians are one, and the anchor prescription and invariance transform each term, including winding quadratic terms. Hence -log Z(s,t)=F_n(s+t). Direct differentiation gives
```
F_n''(s+t) = E S_st - Cov(S_s,S_t).
```
Here subscripts indicate angle derivatives, not configuration derivatives.

## Long jumps, then separated score covariance

Let D=floor(M/2)-1 be the circle distance between the two seams up to a unit lattice convention. Bounded M can be covered by increasing C, so suppose the patch diameter is less than D/4. A local potential cannot cross both seams and contributes zero to S_st. A term of S_0 which contributes must cross both on its lifted segment, so |u|_1≥D. The number of crossings of either is at most 1+|u|_1. The mixed angle derivative of the transport therefore has norm ≤C(1+|u|_1)^2. Cauchy–Schwarz and the uniform site second moment bound give
```
|E S_st| ≤ C V sum_(|u|_1≥D) (1+|u|_1)^2 ||H_n(u)|| ≤ C V exp(-c D).
```
For each score, keep the local terms and only kernel jumps |u|_1<D/4. Its field gradient is supported within a D/4 neighborhood of its seam; the two retained gradients are separated by at least D/2 (up to fixed lattice offsets, absorbed in C). For any site, the L² norm of a quadratic score gradient is bounded by the uniform site L² moment times the absolute incident row and column sums weighted by the crossing count. A local score gradient uses the first and second field derivatives of a rotated potential; its L² norm per site is bounded by the same moment and the uniform local Hessian bound, since the field-gradient at zero vanishes by evenness. Thus each score has gradient norm ≤C sqrt(V); the discarded gradient has norm ≤C sqrt(V) exp(-c D) by the kernel tail. These bounds do not require 4-point moment estimates.

In the Helffer–Sjöstrand covariance identity the vector operator is A=(-Δ+∇S·∇)I+S'' on configuration gradients, with floor a/2. Conjugate by an exponential weight in the *lattice index*, measured using circle/torus distance to the support of one retained gradient. The scalar generator commutes with that weight. The conjugation changes S'' by a bounded operator with norm ≤Cγ via weighted Schur row/column bounds (use |exp(γr)-1|≤γr exp(γr)); choose γ fixed so this norm is ≤a/4. The inverse of the conjugated operator has norm ≤4/a by a Neumann series. Therefore the off-diagonal covariance of the retained scores is ≤(4/a) exp(-γD/2) times their gradient norms. For terms involving a discarded score use the same unweighted covariance identity and inverse floor. Thus |Cov(S_s,S_t)|≤C V exp(-cD), proving the claim. The same bound controls F_n(θ)-F_n(0) on the compact angle interval because F_n is smooth periodic, so F_n' vanishes somewhere and is bounded by the interval length times sup|F_n''|.

## Diagnostic and next obstacle
The checker evaluates the split-seam gauge identity and the mixed derivative on a non-Gaussian two-component ring with exponentially decaying long bonds and an even, interacting finite-range potential. It separately verifies that the nonlocal quadratic mixed derivative comes only from segments meeting both seams. This is geometry and action-level arithmetic, not a simulation of the actual Yang–Mills Gibbs law. The covariance argument uses standard Witten-operator tools, e.g. [Helffer 1998](https://doi.org/10.1006/jfan.1997.3239).

The next actual Wilson task is to prove a scale-uniform convex small-field remainder and control exceptions in the signed normalization, or to use a relative two-endpoint estimate that does not assume global convexity. The true pushed measure may have odd terms, hard support boundaries and interacting longer-range vertices; none is replaced here by this model. The physical shear estimate [#64 Eq. (6)](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/64) and mass gap remain open.

