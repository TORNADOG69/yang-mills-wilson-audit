# Smooth SU(2) mixture obstruction to a physical-scale two-link estimate

14 December 2026. Targets the posterior term in [#104](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/104) and the block projection in [#103](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/103). The model below uses the exact two-link kinetic factor on the full continuous SU(2) state space. The mixture law is a test law, not an observed Wilson vacuum or a counterexample to its mass gap.

## Why this class is relevant

The Wilson Perron equation for K=M C M expresses M(Y)ψ(Y) as M(Y)² times an integral of the temporal product exp(β Σ Y_e·V_e) against a positive measure. Fix the outside links of Y and take a set S meeting each spatial plaquette at most once. The restricted spatial factor M(Y)² is a product of fixed one-link tilts. The rest is a positive mixture of products of one-link temporal tilts, of strength β per link, with no a priori factorization of the mixing measure. Temporal factors outside S are absorbed in that measure. This is an exact structural statement, not an assertion that every such mixture can arise from the Wilson Perron equation.

It is natural to ask whether smoothness, full Haar support and this product-mixture representation by themselves give a block spectral budget of order a. They do not, even for two links and with no additional spatial tilt.

## Construction and exact exponential rate

Use unit quaternions x₁,x₂,y₁,y₂ and set s(x)=x₁·e+x₂·e for a fixed unit e. Take the symmetric joint density with respect to four Haar measures proportional to

    exp(β Σ_i x_i·y_i) cosh(β s(x)) cosh(β s(y)).

Each cosh is exactly the equal mixture of independent unit-strength tilts whose field vectors are either (e,e) or (−e,−e). The density is positive and analytic. Its Markov transfer T is self-adjoint on the common marginal and nonnegative: the kernel exp(β x·y) on a sphere is positive by its tensor-power series, and the product, multiplication by the marginal weights, and ground-state transform preserve positivity. Set f(x)=sign(s(x)); the boundary is Haar null. By simultaneous sign symmetry this is mean zero with norm one. Its Dirichlet form is 1−<f,Tf>=2 Pr[s(X)s(Y)<0].

Expand the two coshes and maximize F=Σ_i(x_i·y_i+σ x_i·e+τ y_i·e) for σ,τ∈{−1,+1}. Without a sign restriction the maximum is 6, attained at all four quaternions e with σ=τ=+1.

For opposite branch signs, at each link put d=x−y. Then x·y±d·e ≤1−|d|²/2+|d| ≤3/2. The total maximum 3 is attained strictly inside the sign-change region by x_i=(e+√3 v)/2 and y_i=(−e+√3 v)/2 for any unit v orthogonal to e, with σ=+1, τ=−1. For equal branch signs one side has aggregate component opposite the branch sign on the sign-change region. By swapping and global inversion take σ=τ=+1 and s(y)≤0. Maximize each x term first to get Σ_i [√(2+2u_i)+u_i], u_i=y_i·e. By concavity and monotonicity this is ≤2√2<3. Thus the maximum over the sign-change region is exactly 3.

Upper bounds on the integrals come from the displayed suprema. Matching exponential lower bounds follow by integrating over any fixed Haar-positive neighborhood where F is within ε of its maximizing value, inside the strict sign-change region for the numerator. Thus

    lim_(β→∞) β⁻¹ log(1−<f,T f>) = −3.

This is an exact exponential rate for the trial vector, not a claim of a matching lower bound for the operator gap. Since T is a positive contraction, <f,(I−T²)f>≤2<f,(I−T)f>. The same trial vector therefore rules out a two-link lower form bound of order a, uniformly over the mixture class, along β=(11/(3π²)+o(1))log(1/a): the form is at most a^(11/π²+o(1))=o(a). The exponent comparison is strict since π²<11.

## What this actually eliminates

Replacing the discrete priors in #104 by smooth, strictly positive mixtures with just the one-step Wilson tilt strength does not save a block estimate. To continue the Wilson argument, use information about its actual mixing law or the spatial-staple field to bound weight on competing collective orientations, and propagate that estimate to the shear sector. This sign trial vector is not identified with an excitation of the gauge-invariant Wilson Hilbert space. No inference against the Wilson gap itself follows.
