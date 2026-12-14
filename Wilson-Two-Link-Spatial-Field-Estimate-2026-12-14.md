# A two-link Wilson fiber estimate at fixed physical energies

14 December 2026. Resolves the two-omitted-link test from [#103](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/103) for a plaquette-independent pair in the actual isotropic Wilson transfer, under the existing quadratic pressure hypotheses. The smooth arbitrary-mixture obstruction in [#105](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/105) does not include the strong spatial field used here. This is not a bound for large blocks or a mass-gap proof.

## Result

Use the finite spatial SU(2) Wilson Hilbert space in temporal gauge, Perron-transformed Markov transfer T and stationary marginal μ as in #103. Fix two spatial links S with no common spatial plaquette; put Z=Y outside S, P_S=E_μ(·|Z), and Q_S=I−P_S. For f in the [0,E] spectral subspace of H_a=−log(T)/a, with β≥1, L=4·2^k≥1+log β and bounded aβ² as in [quadratic pressure](Wilson-Quadratic-Pressure.md),

    ||Q_S f||² ≤ [C a E exp(12β/5) + C_E β⁻²] ||f||².

Constants are uniform in spatial volume and pair location under those hypotheses. Along β=(11/(3π²)+o(1)) log(1/a) both terms vanish because 1−44/(5π²)>0. This is a conditional conclusion about the given scaling, not a derivation of that trajectory.

## 1. Spatial pinning improves the two-link channel

Let s_e(Z) be the sum of the four spatial staples oriented so their plaquette half-traces are u_e·v_j. Call Z good when both |s_e(Z)|≥7/2. Use X,Y,W in consecutive slices. Conditional on X,Z,W, the law of Y_S is a product with fields h_e=s_e(Z)+X_e+W_e by [#104](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/104). Thus for good Z the direction of h_e deviates by at most arcsin(4/7) from s_e, and |h_e| is between 3/2 and 6. The angle assertion follows from the cone tangent to the radius-two ball about s_e. Choose fixed caps about s_e with angle θ=arcsin(3/5), strictly larger. Every such tilted one-link Haar law has cap probability ≥p₀>0 uniformly for β≥1: about the h_e direction, a neighborhood of fixed angular radius half the margin θ−arcsin(4/7) lies inside the cap. Its minimum density exponential dominates the maximum outside-cap density by a factor exp(cβ), with c>0, uniformly in the allowed field magnitudes. Comparing those integrals yields the bound. Consequently every forward channel row Y_S|X,Z gives the product cap mass ≥p=p₀² by mixing over W.

At fixed Z, the only factor coupling X to U=Y_S is exp(β Σ_e X_e·U_e) as in #103. Compare any two forward rows after restricting and normalizing on the same product cap. For each link the input diameter is 2 and the cap diameter is 2 sin θ=6/5. Their log likelihood-ratio oscillation on the cap is at most 2·2·(6/5)β=24β/5. The elementary likelihood-ratio bound in #103 therefore gives total variation ≤tanh(6β/5). Both original rows contain at least p mass from the restricted rows, so the unrestricted channel has Dobrushin coefficient at most 1−p(1−tanh(6β/5)) ≤1−p exp(−12β/5). No cap cut is made in the actual Wilson measure. The reverse channel has coefficient at most one. Their positive self-adjoint composition on the conditional U marginal then has mean-zero norm at most 1−p exp(−12β/5) by the same bounded-kernel argument as #103. This proof needs only Y-side localization, not localization of X or independence of the vacuum weight.

Total variance at fixed Z and then over Z gives

    p exp(−12β/5) E[1_good Var(f(Y)|Z)] ≤ E Var(f(Y)|X,Z) ≤ <f,(I−T²)f>.

Use <f,(I−T²)f>≤2aE ||f||² on the spectral window.

## 2. Bad exteriors are paid by the state, not by a hard restriction

If |s_e|<7/2, the sum of the four spatial deficits is ≥4−|s_e|>1/2 for every value of the tested link. Hence Σ_(four p) (β E_p)²≥β²/16 there by Cauchy–Schwarz. Invoke the midpoint form estimate in §2 of Wilson-Quadratic-Pressure.md for the full six-plaquette star at each tested link. For unit low-energy f it bounds E[|f(Y)|² Σ_(star p)(β E_p)²] by C_E. By the union bound for the two links,

    E[1_bad Var(f(Y)|Z)] ≤ E[1_bad |f(Y)|²] ≤ C_E β⁻².

Summing good and bad yields the statement. All event definitions use only the outside links, and gauge equivariance follows from invariant staple lengths and the outside-link sigma-algebra. The arithmetic margins are strict: 4/7<3/5 and 44/5<9<π².

## Limit of this result

The same product-cap argument for m links pays an exponential exp(6mβ/5), which does not pass the physical limit at m≥3 as written. Repeating two-link projections after marginalization is not justified: the effective action and posterior correlations change. A bounded two-link deletion error neither supplies the full return term in #102 nor proves the ordered normalized shear decay in [#64](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/64/files). The next target is connected block control that avoids multiplying the cap diameters over every link.
