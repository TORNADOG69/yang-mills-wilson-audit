# Uniform one-link fiber estimate for the exact isotropic Wilson transfer

14 December 2026. Follow-up to [#102](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/102) and [#64](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/64). This bounds one eliminated link at a time in the interacting Wilson transfer, with no small-field restriction. It does not bound collective memory or prove a continuum gap.

## Statement

On a finite periodic spatial lattice, use temporal gauge and the transfer with kernel K(X,Y)=M(X)M(Y)∏_e exp(β X_e·Y_e), where quaternions represent SU(2), M is the spatial Wilson plaquette multiplier (half the spatial action per side), and the coupling is the same β in space and time. Normalizations independent of X,Y cancel. Its Perron pair is (κ,ψ) with ψ strictly positive and unit L² Haar norm. Positivity improvement gives simplicity and invariance under simultaneous residual gauge transformations, so on invariant functions the transfer agrees with the gauge-projected physical transfer. In the ground-state transform write T for the reversible Markov transfer on μ=ψ² dHaar.

For a nonempty set S of m spatial links let P be conditional expectation under μ onto all links outside S, Q=I−P. Then, on the full transformed space and in particular on gauge-invariant functions,

    I−T² ≥ sech²(mβ) Q,       ||TQ|| ≤ tanh(mβ).

There is no volume constant. For one omitted link this supplies a bound for the discarded compression of the *microscopic* transfer. It does not give the same bound for compression after taking a physical time power.

## Proof of the conditional channel bound

For one stationary step (X,Y), condition on Z=Y outside S, write U=Y_S. At fixed Z, the joint law of (X,U) has density proportional to exp(β Σ_(e∈S) X_e·U_e) with respect to a product of two finite positive reference measures. Indeed the joint density is κ⁻¹ψ(X)K(X,Y)ψ(Y), and all temporal factors outside S are X-only at fixed Z. No product structure of ψ is required.

For either conditional channel U|X,Z or X|U,Z, the likelihood ratio between any two rows has max/min at most exp(4mβ): the log cross ratio is β Σ_e (X_e−X'_e)·(U_e−U'_e), of absolute value at most 4mβ. A probability density ratio bounded between l≤1≤u has total variation at most (1−l)(u−1)/(u−l) by the secant bound for its positive part; maximizing subject to u/l≤R gives (√R−1)/(√R+1). Thus each channel contracts oscillation by at most t=tanh(mβ).

The composed U→X→U channel is self-adjoint and nonnegative on the conditional U marginal: its quadratic form is the squared conditional-expectation norm. It contracts oscillation by t². At fixed finite volume and Z its kernel relative to the conditional marginal is bounded (the two-sided tilt is bounded), hence it is Hilbert–Schmidt. Every eigenfunction with nonzero eigenvalue has a bounded representative by applying this kernel. On mean-zero functions the oscillation bound therefore bounds its operator norm by t². Consequently E[Var(f(Y)|X,Z)|Z] ≥ (1−t²) Var(f(Y)|Z), by total variance at fixed Z. The outer identity ||f||²−||Tf||²=E Var(f(Y)|X), followed by conditioning on Z, proves the result. Complex functions follow by real and imaginary parts. Gauge equivariance of P follows from invariance of μ and of the outside-link sigma-algebra. A single link choice need not preserve the signed shear symmetry; one should not silently restrict P to that sector.

## What survives in physical units

If f lies in the energy band [0,E] for H_a=−a⁻¹ log T on the gauge-invariant space, then

    ||Qf||² ≤ (1−exp(−2aE)) cosh²(mβ) ||f||².

For m=1 and a trajectory β=(11/(3π²)+o(1)) log(1/a), the factor is O_E(a^(1−22/(3π²)+o(1))) and tends to zero, uniformly in spatial volume and link choice. This scaling statement is conditional on that trajectory, while the finite estimate holds for all β≥0. The one-loop coefficient follows from β=4/g² and b₀=11/(24π²); see the [scale relation and Wilson convention](https://cds.cern.ch/record/158446/files/PhysRevLett.54.1765.pdf#page=1). At m≥2 the displayed worst-case bound no longer yields that scaling conclusion. It does not control the accumulation over many discarded links, the off-diagonal block QTP and returns, or the actual long-distance normalized shear moment. The next target is a block deletion estimate that respects the shear symmetries and preserves a form budget after elimination, rather than applying this one-link result repeatedly without controlling the dependence.

## Sharpness check for the channel constant only

With arbitrary reference measures supported equally on the two antipodal configurations (+1,…,+1) and (−1,…,−1), the conditional row kernel is the two-sign matrix with same/different probabilities exp(±mβ)/(2 cosh(mβ)). Its nonconstant eigenvalue is tanh(mβ), and the back-and-forth eigenvalue is tanh²(mβ). This is an exact two-point check of the channel constant, not a claim of saturation for the Wilson ground-state measure. With rational q=exp(2mβ), the nonconstant eigenvalue is (q−1)/(q+1) by subtracting the off-diagonal entry 1/(q+1) from q/(q+1).
