# The Gaussian control fails the normalized physical shear test
17 December 2026 · Scope: continuum free Gaussian control only; not the interacting Wilson measure.

[PR #64, §4, Eq. (6)](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/64/files) asks for exponential physical-time decay of a normalized two-endpoint smear. The flat Hessian control and quadratic source summation of [#181–#184](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/184) by themselves cannot imply such decay. Even the exact unperturbed Maxwell Gaussian control, with no injected errors, gives a positive, polynomially decaying ratio for the same tensor polynomial and smear geometry. This is an application of the known free-vector stress correlator (see [Osborn–Petkou](https://arxiv.org/abs/hep-th/9307010)), not a new Maxwell result or a counterexample to the interacting theory.

## Compute the control with the actual test geometry

Take three independent Maxwell colors in Euclidean 4-space with Feynman-gauge potential covariance `delta_ij/(4 pi^2 |x|^2)` per color. Set `q = sum_c (F_10^c F_20^c + F_13^c F_23^c)`, the continuum tensor polynomial of #64 (an overall curvature-jet convention cancels). Its mean is zero by spatial reflection. For `r=|x|>0`, write `I_ij=delta_ij-2 x_i x_j/r^2`. Differentiating the scalar Green's function gives the field-strength covariance
`(I_ik I_jl - I_il I_jk)/(pi^2 r^4)` for a single color. Wick's two cross-contractions give
```
C(x) = E[q(0)q(x)]
     = 6/(pi^4 r^8) * [1 - 2(x_1^2+x_2^2)/r^2 + 8 x_1^2 x_2^2/r^4].
```
One can sum the two contractions over the common index in all four directions: the terms with common index 1 or 2 vanish, and using orthogonality of I gives `I_11 I_22 + I_12^2` per contraction pair collectively with prefactor 2. The checker verifies this by direct rational Wick contraction independently of the polynomial formula.

For the radial mass-one nonnegative bump b of radius 1/4 in #55/#64, let X,Y be independent with distribution b; the time-reflected left smear has center -2 e_0 and the right one has center (n+2)e_0. Their separation is `t e_0+Z` where `t=n+4`, `Z=Y-X` is radial, and `|Z|<=1/2`. The denominator `D=E C(4 e_0+Z)` is strictly positive: on the support `|x|>=7/2` and `x_1^2+x_2^2<=1/4`, so the displayed bracket is at least `47/49`. Time reflection has no extra sign for this shear.

The axial term is `C(t e_0)=6/(pi^4 t^8)`. With `m2=E|X|^2`, isotropy gives `E Z_i Z_j=(m2/2)delta_ij` and odd Taylor terms average to zero. At the axis the Laplacian of the displayed rational function without its factor `6/pi^4` is `(48-8)t^-10=40 t^-10`: the quartic numerator has zero Laplacian on the axis. Homogeneity and the bounded support give a uniform fourth-order Taylor remainder `O(t^-12)`. Thus the exact continuum Gaussian ratio satisfies
```
E C((n+4)e_0+Z)/D = [6/(pi^4 D)] * [(n+4)^-8 + 10*m2*(n+4)^-10 + O((n+4)^-12)].
```
In particular its logarithmic exponential rate is zero. Contact terms play no role; all pairs of support points are separated.

## What this rules out

It rules out deducing the decisive relative #64 bound merely from locality and uniform comparison of the flat quadratic action plus contraction of irrelevant quadratic remainders. The exactly quadratic control already has these properties but fails the physical criterion for the aligned two-endpoint smear. The conclusion is specifically about the infinite-volume continuum Gaussian reference; it claims neither an interchange of interacting Wilson limits nor an asymptotic for the Wilson observable. A remaining estimate must exploit information absent from the Gaussian reference, such as control of the signed connected interacting shear or a physical-scale nonperturbative input. This is complementary to the first interacting correction assignment; no value of kappa is computed here.

Run `python3 check_gaussian_shear_physical_tail_20261217.py`. Exact rational contractions provide an algebra diagnostic; the proof of the smear expansion is above.
