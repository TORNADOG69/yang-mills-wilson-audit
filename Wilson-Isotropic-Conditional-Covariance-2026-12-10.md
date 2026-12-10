# Isotropic one-link covariance: longitudinal and transverse scales

10 December 2026. Analytic calculation in the exact finite Wilson law at isotropic coupling. This supplements [exact one-link elimination](Exact-SU2-Link-Elimination.md) and [the alignment estimates](Volume-Uniform-Staple-Alignment.md). It is a conditional fluctuation estimate, not a signed vacuum-centered transfer bound.

## 1. Exact conditional covariance

Use the convention that each plaquette contributes exp(β times its half-trace). On a four-dimensional lattice with periodic extents at least three, fix all links except one interior link u. Identify SU(2) with unit quaternions. Orient its six staples v_j so the incident half-traces are u·v_j. Set S = sum_j v_j, r = |S|, a = S/r when r > 0, and h = βr. The conditional law is Haar tilted by exp(h u·a). Write A(h) = E_h(u·a) = d log Z(h)/dh, where Z(h) = 2 I_1(h)/h and A(h) = I_2(h)/I_1(h).

For any vector v determined by the fixed links, let v_parallel = v·a and v_perp = v - v_parallel a. Then, exactly,

    Var_h(u·v) = A'(h) v_parallel² + [A(h)/h] |v_perp|².

Indeed, the parallel variance is the derivative of the mean. Axial symmetry kills all mixed entries and makes the transverse entries equal. To compute one such entry, take x_0 = u·a and one perpendicular coordinate x_1. Integrate the derivative of x_1 exp(h x_0) under the Haar-preserving rotation with D x_1 = x_0, D x_0 = -x_1. This gives E_h x_0 = h E_h x_1². As a separate check, the covariance and |u|² = 1 imply A'(h) = 1 - A(h)² - 3 A(h)/h, the same identity obtained by differentiating the Bessel ratio. For r = 0 the law is Haar and the variance is |v|²/4. The formula is also the quadratic form of the Hessian of log Z(|b|) at b = βS, for linear source variations b + t v.

## 2. An explicit cutoff-uniform criterion, away from cancellation

Put t = 1 - u·a. Its density on [0,2] is proportional to t^(1/2) (2-t)^(1/2) exp(-h t). Relative to a Gamma law of shape 3/2 and rate h, this is reweighted by the decreasing nonnegative function sqrt((2-t)_+). For any increasing nonnegative moment g(t), the independent-copy identity for covariance gives E_h g(t) at most its Gamma expectation. Thus E_h t ≤ 3/(2h) and E_h t² ≤ 15/(4h²). In particular A'(h) ≤ E_h t², A(h) ≤ 1, and A(h) ≥ 1/2 when h ≥ 3. Hence for h ≥ 3,

    (β/(2r)) |v_perp|² ≤ β² Var_h(u·v)
                         ≤ (β/r) |v_perp|² + (15/(4r²)) v_parallel².

Uniformly for r ≥ r_0 > 0 and bounded |v|, boundedness of the rescaled conditional variance is therefore equivalent to boundedness of β |v_perp|². Merely bounding the staple sum away from cancellation is insufficient. For one marked staple v = v_j this also gives a direct bound in the scalar alignment defect: |v_perp|² = (1-a·v)(1+a·v) ≤ 2(1-a·v) ≤ 2(6-r), since all six contributions to 6-r are nonnegative. In particular,

    β² Var_h(u·v_j) ≤ (2/r_0) β(6-r) + 15/(4r_0²),  r ≥ r_0, βr ≥ 3.

The same criterion applies to a sum of selected staples by linearity of its observable, without dropping their conditional covariance. All constants displayed are independent of volume and spin truncation; dependence on the explicit lower cutoff r_0 is retained.

## 3. Noncancelling exact Wilson witness

Choose the two temporal staples +i and -i and the four spatial staples 1, where i is any fixed unit imaginary quaternion. These are admissible local link assignments: each three-edge staple contains its own distinct shifted parallel link; set the crossing links to 1 and set the six shifted parallel links to the prescribed products (or their inverses, as required by orientation). Then r = 4 and a = 1, but a single marked temporal half-trace has v = i, purely transverse. Consequently β² Var_h(u·i) = β A(4β)/4, asymptotic to β/4 by the moment bound. In contrast, the sum of the two temporal half-traces vanishes identically in this same example. The obstruction at r = 4 persists in open sets of staple assignments by continuity; it is not a statement about their probability as β grows. It rules out a pointwise squared-fluctuation comparison for an individual temporal face based only on noncancellation of the staple sum. It does not rule out signed cancellations, nor a comparison averaged under the relevant low-energy states.

## 4. What remains

This is a calculation in the ordinary conditional Wilson measure, not in a measure additionally weighted by a transfer-state wavefunction depending on u. Applying it to low-energy physical states would require controlling the corresponding form-weighted transverse staple defect on the good-r region, treating the small-r region separately, and preserving cancellations in the actual signed insertion after vacuum subtraction. Even a vacuum-average bound for β(6-r) does not prove those steps. No cutoff-uniform low-energy comparison or positive physical continuum gap follows here.
