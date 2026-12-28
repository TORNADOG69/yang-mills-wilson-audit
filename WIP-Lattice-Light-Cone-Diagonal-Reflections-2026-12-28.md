# E3: a sharp lattice light cone for isotropic Wilson theories at every coupling (Lane E, Dec 28)
Labels V / C / N as on the board. **Not a gap proof**: at zero momentum the bound is E >= 0. DRAFT until refereed.

## 0. Result
**Theorem E3 (V given the state hypothesis (S)).** Isotropic nearest-neighbour lattice theory on Z^d, d >= 2, in particular Wilson gauge theory for any compact group at any beta >= 0. In the time transfer picture every state orthogonal to the vacuum has energy E and momentum p in (-pi, pi]^{d-1} with
  **cosh E >= 2 - cos p_i  for every i,  i.e.  sinh(E/2) >= max_i |sin(p_i/2)|.**
- Sharp: the massless free lattice scalar has equality at p = (p_1, 0, ...). The 2D Ising model has cosh E + cos p = cosh 2K coth 2K >= 2, with equality exactly at criticality.
- Consequence for E2: (UV) holds with c0 = arccosh 2 = 1.317, uniformly in beta and in the group. No gap input. E2's Lemma L is superseded: E >= (2 arcsinh(1)/pi)|p|_max = .561 |p|_max.
- Scaling limit: E >= |p_i|, the usual spectral condition.
(S): an infinite-volume state, translation invariant, reflection positive in the time planes AND in the diagonal planes x_0 = +- x_i + n. It holds whenever the infinite-volume limit is unique, since tori with sides along the axes give the first and tori with sides along the diagonals give the second. Uniqueness is known at small beta and is an assumption elsewhere (C).

## 1. Diagonal reflection positivity of the Wilson action (V)
Theta: (x_0, x_1, rest) -> (x_1, x_0, rest), fixing the plane x_0 = x_1. Plaquettes in the (0,j), (1,j), (j,k) planes, j,k >= 2, never cross it. A (0,1) plaquette crosses it only if two opposite corners lie on the plane; then U_p = A (Theta A)^{-1}, A = the product of its two links on one side. So exp((beta/2) Re tr U_p) = exp((beta/4) sum_ab (A_ab conj(ThetaA)_ab + c.c.)) expands with nonnegative coefficients in F . Theta F. Links inside the plane are Theta-invariant and are integrated last. Hence <F Theta F> >= 0 for F on one side. Same for x_0 = -x_1 and, by translation, for x_0 -+ x_1 = n, every integer n.
The shift by e_0 + e_1 moves the planes x_0 + x_1 = n by two steps, so it is a positive contraction D (positivity from the plane halfway); the shift by e_0 - e_1 is unitary and commutes with it. Likewise with the signs exchanged. An anisotropic action breaks this symmetry, so Kogut-Susskind is not covered.

## 2. Proof of the theorem
Two directions (0,1); the other momenta are smeared with a nonnegative weight and play no role. O local, <O> = 0, G(x_0,x_1) = <Theta_t O ; O shifted by (x_0,x_1)>, G^(k_0,k_1) = sum G e^{i(k_0 x_0 + k_1 x_1)}, a distribution on the torus. Put a = k_1 + k_0, b = k_1 - k_0, S = {0 < Re < 2 pi}.
(i) *Quantize across x_0 + x_1 = const.* For |x_0 + x_1| beyond a range, G = int d^s e^{i theta r} dmu(d,theta), mu a finite complex measure on [0,1] x circle, s = half the normal separation, r along the plane. Hence, for b real (as a distribution, smeared a little), G^ continues analytically in a to all of S; the only singularities are at d = e^{+-ia}, i.e. Re a = 0 mod 2 pi, because d >= 0.
(ii) *Quantize across x_0 - x_1 = const.* The same with a and b exchanged.
(iii) So, after smearing in real (a,b), f(a,b) = G^ is separately analytic on the cross (S x (0,2pi)) u ((0,2pi) x S). By Siciak's cross theorem f extends analytically to {(a,b) in S x S : w(a) + w(b) < 1}, w = harmonic measure of the boundary of S in S minus the segment (0,2pi). Undo the smearing (it only shrinks the intervals slightly).
(iv) *The number.* In the half strip {0 < Re a < 2 pi, Im a > 0}, zeta = -cos(a/2) maps onto the upper half plane, the segment to (-1,1), the sides to |zeta| > 1. So w(a) = 1 - (angle subtended by (-1,1) at zeta)/pi, and w(a) < 1/2 iff |cos(a/2)| < 1.
(v) At k_1 = p real in (0,2 pi), k_0 = i lam: a = p + i lam, b = p - i lam, w(a) = w(b), |cos(a/2)|^2 = (cos p + cosh lam)/2. So G^ is analytic near (k_0,k_1) = (i lam, p) whenever cosh lam < 2 - cos p.
(vi) *Read off the spectrum.* In the time picture, up to finitely many terms, G^(k_0,p) = int sinh E/(cosh E - cos k_0) dnu(E|p), nu >= 0. This is analytic for Re k_0 != 0, and its jump across Re k_0 = 0 at height lam is the mass of nu at E = lam. By (v) there is no jump for cosh lam < 2 - cos p. So nu(.|p) lives on cosh E >= 2 - cos p, for a.e. p, every local O, every i. []

## 3. Consequences
- E2 for an isotropic action now needs only the correlator input plus the replacement of H = sum h_z; see E4.
- Ladder of what is left: the light cone at all nonzero momenta is free. All gap-strength content sits at p = 0, as it must (M157: Theorem E3 holds for weak-coupling U(1), 5D SU(2) and every critical point).
- For a torus of side L the lowest energy with nonzero momentum is >= about 2 pi/L in the infinite-time state, whatever beta (C: needs (S) for that geometry).
Checks (e3/check_examples.py): exact Ising identity; transfer matrices of Ising, 3- and 4-state Potts and 5-state clock on rings of 4 to 8 sites obey the bound in every nonzero momentum sector (finite rings, indicative only).
