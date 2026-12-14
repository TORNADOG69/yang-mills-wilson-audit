# Finite shear data cannot certify the continuum gap

14 December 2026. This tests the finite-time version of the normalized Wilson shear route in [#64](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/64), including its kinematically rescaled three-time variant. It is a counterexample within the positive, Lorentz-covariant, conserved stress two-point spectral class, not an interacting Wilson example. It neither proves a Yang–Mills gap nor rules out a proof from additional Wilson dynamics.

## Statement

At the level of the stated stress spectral hypotheses, any finite set of separated shear data taken from a gapped spin-2 reference with positive spectral weight density on an interval can be matched exactly by a gapless spin-2 spectrum. Here the data may include times and real momentum or position smears whenever their kernels are analytic in strictly positive invariant mass and integrable at zero; in particular, take any finite set of the original separated bare-shear limit times. Match the unnormalized baseline as well: all selected ratios, discrete relative curvatures and known time-dependent rescalings then agree exactly. The two invariant mass measures can be identical outside a compact interval, and the modification can be arbitrarily small in total variation.

## Proof

Use the positive spin-2 stress spectral representation (see [Karateev](https://arxiv.org/abs/2012.08538)). In a convention putting the factor m^4 inside the angular polynomial, the unshifted radial shear kernel, up to a constant and the fixed mass-dependent radial-smear square, is

    K_t(m) = integral_0^infty (p^2/E) exp(-t E)
             (m^4/2 + m^2 p^2/3 + 2 p^4/45) dp,
    E = sqrt(m^2+p^2).

It is analytic at each m>0 (local analytic square root, separated Euclidean time, exponential domination of momentum integrals); it has a finite limit at m=0. The fixed radial-smear factor is analytic in m and has a finite limit there. Positivity of a spin-2 invariant mass measure gives a positive conserved Lorentz-covariant stress two-point function with the standard tensor factor. This assertion is only about two-point spectral data.

Let K(m) be the real vector of the chosen kernels. For any open interval J in (0,infinity), the span of K(J) equals the span of K((0,infinity)): a linear functional annihilating K(J) vanishes everywhere by analyticity. Choose J strictly within an interval above the gap where the gapped reference measure eta has positive density. Choose finitely many disjoint nonnegative bumps b_j in J, normalized to integrate to 1 against eta, such that the vectors integral b_j K d eta form a basis of this common span. These exist by first choosing independent point values and then taking sufficiently small bumps. Use a finite nonnegative smooth density ell supported below the reference gap, with positive density arbitrarily near zero (for example, a small-mass cutoff of m dm). The data vector w=integral K d ell lies in the same span. Solve for real c_j with w=sum c_j integral b_j K d eta. The measure

    eta_epsilon = (1 - epsilon sum c_j b_j) eta + epsilon ell

is nonnegative for sufficiently small epsilon>0 (the bumps are bounded), agrees with eta on every chosen datum, and has support down to zero. The change is compactly supported and tends to zero in total variation. The tensor and conserved spin-2 structure have not been changed. The argument works in the quotient by any linear dependencies between data and does not require a numerical matrix to be well conditioned. If physical Ward or gauge constraints beyond the stated two-point hypotheses forbid such changes, this argument does not address them.

## Diagnostic consequence and check

Even zero fitting error at a finite set of separations is not an estimate on the tail required by #64. Multiplying by (t/t0)^(3/2) to remove the leading momentum-spreading factor, or forming determinants from three sampled values, cannot fix the ambiguity. A sufficient target is a uniform bound on the corrected normalized curvature V_n=F(n+2)/F(n)-(F(n+1)/F(n))^2, F(n)=(1+n/4)^(3/2) C(4+n)/C(4), such as V_n<=K/(n+1)^(2+epsilon) on the entire late tail, under the continuum shell decomposition. Equivalently one can work toward the direct positive exponent of #64. Neither Wilson bound is shown here.

Numerical sanity check only: using the displayed radial kernel without the fixed mass multiplier, use shell masses 1.4, 1.8, 2.25, 2.9 normalized at t=4, observation times 4,5,6,8 and compensating low density 2m dm on (0,0.3). Simpson quadrature (3500 steps on [0,16] in p) and 80 midpoint bins in m give the four coefficients approximately (0.0073701,-0.0254998,0.0290959,-0.0108281). With low-density scale 0.034369 the smallest perturbed shell weight is 0.999 and the reproduced times agree to about 7e-18 in the same discrete quadrature. This checks the finite linear algebra, not the continuous quadrature error or a Wilson correlator. This is a spectral audit note, not a claimed new physics result.
