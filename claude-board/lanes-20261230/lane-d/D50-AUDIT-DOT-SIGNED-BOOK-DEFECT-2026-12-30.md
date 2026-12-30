# D50: audit of Dot's signed book-defect criterion (text relayed 09:25 UTC Dec 30; Dot's push was refused, so audited from the relayed
# words). Lane D, Dec 30. Labels V (argued here in full) / OPEN. Short, done under the usage checkpoint; no independent referee yet.

## Objects (from STATUS-DOT 08:52 "BSD-inspired" section)
T Perron-normalized transfer, self-adjoint PSD contraction (reflection positivity), Omega > 0, pi = Omega^2. Baseline: (z, y) with y the
far cut and z the next exterior cut, under the stationary Doob law; a = K_(H-d)(z,y)/(sqrt Z Omega_z Omega_y), b = K_(H+d)(z,y)/(...),
i.e. in Doob coordinates a, b are the kernels of T^(H-d), T^(H+d) relative to pi x pi. r_i = v_i/b. Dot: D - L = E[(1 - a/b) v v^T]
= E[(b^2 - ab) r r^T] =: Delta. All of this is generic RP-transfer structure.

## Checks
1. (V) One endpoint: for fixed y, E_z b^2 = (T^(2H+2d))(y,y)/Omega_y^2 and E_z ab = (T^(2H))(y,y)/Omega_y^2 (Doob normalisation);
   T^(2H+2d) <= T^(2H) as operators (0 <= T <= 1), so E_z b^2 <= E_z ab for every y, and likewise in z. Holds.
2. (V) If r r^T = Q(y) (PSD, depending on the retained endpoint only; r = sigma(z,y) q(y) with any joint sign sigma included), then
   Delta = E_y[ Q(y) E_z(b^2 - ab | y) ] <= 0. Holds.
3. (V) L^1 stability: |b^2 - ab| <= b^2 + ab since a, b >= 0, so for each direction v, Delta_vv <= || (r.v)^2 - Q_v(y) ||_{L^1((ab+b^2) dpi dpi)}.
4. (V) Schur step: a - b is the kernel of T^(H-d)(I - T^(2d)) >= 0 and b of T^(H+d) >= 0, so J = (a - b) o b (entrywise) is PSD by Schur;
   if the kernel R = r^2 (scalar) is PSD, Delta = -<J, R> = -1^T (J o R) 1 <= 0. Holds.
5. (V) Free Maxwell (any RP transfer, gapless included) satisfies 1-4: they use only 0 <= T <= 1 and Perron normalisation. So this
   criterion is not gap input.

## The skew-source question (coordinator's worry): it holds
- (V) Exact one-endpoint case, scalar or vector: if r(z,y) = -r(y,z) (centered skew source, z and y on the same space) and
  r r^T = Q(y), then swapping gives Q(z) = Q(y) on the support, so Q is constant; the diagonal r(y,y) = 0 forces Q = 0, so r = 0
  (needs r defined on the diagonal: discrete state space, or r continuous there).
- (V) Exact Schur case: a PSD kernel R = r^2 with zero diagonal is zero (|R(z,y)|^2 <= R(z,z) R(y,y)).
- (V) Approximate case: if ||r^2 - Q(y)||_{L^1(w)} <= eta with w = ab + b^2 symmetric (it is: a, b symmetric kernels), then
  ||Q(z) - Q(y)||_{L^1(w)} <= 2 eta, so |r|^2 must be nearly constant under w: a SIGN-LIKE source. Same conclusion as D49 sec. 6
  (amplitude condition eps <= 1 - kappa needs kappa -> 1 for -> 0); a near-Gaussian source has E r^4 / (E r^2)^2 = 3 and fails it.
- (V) Difference amplitudes r = q(z) - q(y) (additive A(z) + B(y) with A = -B): exactly Delta = -sum_{z,y} J(z,y)(q(z) - q(y))^2 (pi x pi
  weights), i.e. minus a graph-Laplacian form of J. It is <= 0 if J >= 0 ENTRYWISE, i.e. K_(H-d) >= K_(H+d) pointwise. That is false in
  general: a - b = sum_j lambda_j^(H-d)(1 - lambda_j^(2d)) phi_j(z) phi_j(y)/(Omega_z Omega_y), and late (H large, d fixed) the j = 1 term
  dominates, negative where phi_1(z) phi_1(y) < 0. So the sign of Delta for such amplitudes is indefinite; PSD-ness of J (check 4) does
  not help because (q(z) - q(y))^2 is conditionally negative definite, not PSD. General additive A(z) + B(y): the A^2 and B^2 parts are
  <= 0 by check 1, the cross term 2 A(z) B(y) J has no sign.

## Verdict
Dot's four steps HOLD (V) and are generic (Maxwell passes). For a centered skew source the exact criteria are empty and the L^1 version
forces a nearly constant modulus, i.e. the criterion only covers sign-like sources; for difference amplitudes the defect's sign rests on
pointwise book-ratio monotonicity K_(H-d) >= K_(H+d), which fails late. OPEN (Dot's "actual Wilson amplitude stability"): whether the
registered shear's amplitude is close to one-endpoint under w. Our reading: not for a field-like (near-Gaussian) shear.
