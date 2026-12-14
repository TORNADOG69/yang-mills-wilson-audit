# Growing-block memory despite aligned Wilson-type fields and bounded local moments

14 December 2026. This tests the missing uniform-in-block-size step after [#108](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/108). It is a counterexample for the unrestricted class of smooth Wilson-type prior mixtures, not a realization of the actual Wilson Perron measure or a counterexample to the Yang–Mills gap. It strengthens [#105](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/105) by using maximally aligned spatial staples and bounded local scaled deficit moments.

## A weak coherent tilt on many links

Fix orthogonal unit quaternions e,v. Work on (S³)^m, m=ceil(120β), β≥1. For σ in {−1,+1} use vectors b_σ=√(1−1/β)e+σβ^(-1/2)v of norm one. Let

    H(x) = exp(4β Σ_i e·x_i) (1/2) Σ_σ exp(β Σ_i b_σ·x_i).

The factor 4e is the perfectly aligned four-spatial-staple field, possible for a plaquette-independent set with identity exterior. The second factor is a positive mixture of products of one-link temporal tilts at exactly Wilson strength; the sign is shared across links. We test the symmetric joint density proportional to H(x) H(y) exp(β Σ_i x_i·y_i) under product Haar. Its row operator T is reversible in the common marginal and nonnegative (the product kinetic kernel is positive by its tensor series and the weights preserve positivity by conjugation). The mixing law chosen here is not shown to be the actual one.

Conditioned on the signs σ,τ of the two priors, the pairs are iid with one-pair normalizer Z_(σ,τ) and exponent

    β[x·y + R_β(e·x+e·y)] + √β [σ v·x+τ v·y],     R_β=4+√(1−1/β).

Let ξ,η denote the transverse coordinates of x,y multiplied by √β. As β→∞ at fixed signs, the pair law converges to the six-dimensional Gaussian with density proportional to

    exp(−3(|ξ|²+|η|²)+ξ·η+σ ξ₁+τ η₁),

where axis 1 is v. This also holds for the normalizer after removing the common factor exp(β(1+2R_β))β⁻³, and for first-coordinate exponential moments. To justify domination, put D_x=1−e·x and D_y=1−e·y. Using x·y≤1 and |v·x|≤√(2D_x), the exponent minus β(1+2R_β) is bounded by C−cβ(D_x+D_y), also after adding any fixed linear tilt in √β v·y. In the northern charts x₀,y₀≥1/2, the rescaled Haar Jacobians are bounded and βD_x≥|ξ|²/2, similarly for η. The contribution outside those charts is exponentially small even after rescaling by β³. Taylor expansion inside the charts gives the stated Gaussian. The same domination, with polynomial factors, gives uniformly bounded moments of βD_x and βD_y in each normalized branch (of any fixed order).

## A slow observable even though each local scaled deficit is bounded

The Gaussian precision on each transverse pair is [[6,−1],[−1,6]], with inverse (1/35)[[6,1],[1,6]]. The ratio Z_(+,−)/Z_(+,+) tends to exp(−2/35). In the (+,+) branch η₁ tends to a normal with mean 1/5 and variance 6/35, so E exp(−(7/6)η₁) tends to exp(−7/60). Both follow by completing the square. Therefore for large β the ratio is ≤exp(−1/35) and this moment is ≤exp(−7/120).

Let f(x)=sign(Σ_i v·x_i). Reflection in the v axis shows mean zero; the sign boundary is Haar-null, so ||f||=1. The opposite-sign latent branches together have probability at most (Z_(+,−)/Z_(+,+))^m. In each equal-sign branch, the probability that f(x) and f(y) disagree is at most twice the probability that one sum has the wrong sign; the Chernoff bound and independence give ≤2 exp(−7m/120). Consequently

    <f,(I−T)f> = 2 Pr[f(X)≠f(Y)] ≤ 6 exp(−m/35) ≤ 6 exp(−24β/7).

The same conclusion, with factor two, holds for I−T² by positivity. Along β=(11/(3π²)+o(1))log(1/a), this is o(a): (24/7)·11/(3π²)>1. Meanwhile every spatial deficit equals D_x or D_y and every temporal deficit is 1−x·y≤2(D_x+D_y). The scaled deficits thus have uniformly bounded local second moments, in each latent branch and also against the trial-state weight |f|²=1. This example does not rely on a persistent O(1) local misalignment. It stores its slow observable in a common orientation bias of order β^(-1/2) spread over O(β) links.

## Consequence for the proof strategy

Maximal spatial pinning, smooth product-mixture structure and local quadratic deficit bounds are not sufficient inputs for a block-size-uniform physical-scale contraction. This does not imply the Wilson mixing law has the shared sign above. The next needed input must actually control connected latent orientation across separated links, or directly bound the normalized shear correlations without a uniform fiber contraction. The continuum mass gap remains open.
