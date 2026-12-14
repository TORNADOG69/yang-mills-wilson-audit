# Exact Wilson link decimation: energy bounds do not give uniform force bounds

**Scope.** An exact local calculation on the finite four-dimensional isotropic SU(2) Wilson lattice, not a continuum mass-gap proof. This extends the energy comparison viewpoint in [Exact SU(2) link elimination](Exact-SU2-Link-Elimination.md) and is separate from the finite shear-data obstruction in [#113](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/113).

## Statement

Use the convention in which β multiplies half the plaquette trace. The m = 6 staples of one link can be represented by unit quaternions s_i with the same orientation. Write

    r = |Σ_i s_i|,    D = Σ_{i<j}|s_i − s_j|² = m² − r².

D is gauge invariant. Let Z(s) = 2 I₁(s)/s with Z(0) = 1, and A(s) = (log Z)'(s). Integrating the link against normalized Haar measure yields the standard SU(2) heat-bath factor Z(βr). Relative to aligned staples the induced energy is

    F(D) = log Z(βm) − log Z(β sqrt(m² − D)).

For β > 0 and 0 ≤ D ≤ m² the sharp constants are

    c_flat D ≤ F(D) ≤ c_cancel D,
    c_flat = β A(βm)/(2m),    c_cancel = log Z(βm)/m².

The ratio c_cancel/c_flat is at most 2 and tends to 2 as β tends to infinity. But the ratio of endpoint slopes is

    F'(m²)/F'(0) = βm/[4 A(βm)] ~ (m/4)β.

Thus the flat-field quadratic energy gives a global comparison of energy values but cannot control the relative force with a coupling-independent constant.

## Proof

Under the link law tilted by exp(sx), the first quaternion coordinate x has density proportional to exp(sx)sqrt(1−x²) on [−1,1]. Differentiating (1−x²)^(3/2) exp(sx) and integrating gives A(s)/s = (1−E_s[x²])/3 for s > 0, with limit 1/4 at zero. The tilt of |x| is proportional to cosh(s|x|); the logarithmic derivative |x| tanh(s|x|) increases with |x|. Its covariance with |x|² is positive for s > 0. Thus A(s)/s is decreasing and F'(D) = β A(βr)/(2r) is increasing, with F'(m²) = β²/8. Since F(0) = 0, the secant F(D)/D increases from F'(0) to F(m²)/m². These are the sharp constants. Also A is increasing because its derivative is the tilted variance of x, so log Z(s) ≤ s A(s); this yields the factor of two. Concentration at x = 1 gives A(s) → 1 and log Z(s)/s → 1, giving the stated limits.

The slope obstruction occurs on actual link configurations. Keep the transverse links at identity and choose the distinct outer parallel links to realize three +1 staples, two −1 staples, and one −exp(it) in a U(1) subgroup of SU(2). Then r = 2 sin(t/2) for small positive t and D'(t) ≠ 0. The ratio of derivatives of F(D(t)) and c_flat D(t) tends to the stated endpoint slope ratio as t decreases to zero. This does not say such configurations are typical. When r ≥ ρm > 0 the relative derivative is at most 1/ρ by monotonicity of A.

The same link integral may be applied simultaneously to all links of a fixed direction with even transverse parity on an even periodic lattice with transverse lengths at least four. No plaquette includes two such links, and the resulting energies add exactly. This does not give closure under successive decimation.

## Numerical check and next step

As a cross-check, midpoint quadrature after x = cos(t) tested 100 radii at each of 12 couplings (0.001 to 128), using 16,384 points per integral and the stable weight sin²(t) exp(s(cos(t)−1)). At β = 128 the secant constant ratio was 1.977319 and the endpoint slope ratio 192.375611. The analytic argument, not the quadrature, proves the bounds.

To use this estimate for the long-distance shear channel, one would still need to control nearly cancelling staples on physical blocks under the relevant insertion-weighted measure, or avoid the derivative comparison. No bound excluding low-energy spectral weight, and no continuum mass gap, follows here.

Standard link integral background: [Kennedy and Pendleton, SU(2) heat bath](https://www.sciencedirect.com/science/article/pii/0370269385916326).
