# F30. For the smoothed step the one-loop stiffness falls like -(11/(3 pi^2)) log L, uniformly in the block side
Lane F, Dec 30 2026. For F29's step. Labels: V proved, V|I proved given the quoted input I, N numerical, C conditional, OPEN. **Not a gap proof.** This is the first statement in F20 to F30 that is false for U(1).
Setting: SU(2), d = 4, infinite lattice, L odd, kappa in (0,1] fixed (constants C, c depend on kappa, never on L). Lengths of order L are "cell size".

## 1. Statement
Gamma_L(V) = the one-loop function: (1/2) log det of the second variation of H (the action divided by beta) at the minimiser U_V, on fine fields modulo gauge transformations that vanish at the centres; constants dropped. V near 1. C_1 = second derivative of Gamma_L at V = 1; it is diagonal in colour and translation invariant. For a coarse wave v of momentum k let X_v be the classical minimiser to first order.
**Input I (quoted).** Let Gamma^m(theta) = (1/2) log det(M_theta + m^2) - log det(Lap_theta + m^2), M_theta = H_theta + d_theta d_theta^* the Feynman operator of the Wilson action in a background theta, Lap_theta = d_theta^* d_theta. Its second derivative at theta = 0 is, for 0 < m <= 1, the integral over fine momenta p of |curl theta(p)|^2 times (a quadratic form near the edge of the Brillouin zone)
 -(11/(3 pi^2)) log(1/m) + O(1 + log(1 + p^2/m^2)), its m^2-derivative is O(m^(-2)(1 + p^2/m^2)) times |curl theta|^2, and its kernel decays like e^(-c m |x - y|) apart from local terms.
This is the standard lattice background-field calculation (Dashen and Gross 1981, Luescher and Weisz 1995), known to me in massless form; the version with a mass, which respects the background gauge symmetry, and the uniform remainder are standard lattice power counting, but I have NOT found them stated and did not write the proof. F28 checks the coefficient without mass: .3714 fitted, .3715 expected.
**Theorem (V|I).** There is C(kappa) with, for all odd L >= 3 and all k,
 **| C_1^(k) + (11/(3 pi^2)) log L . |curl X_v|^2 | <= C |k|^2 |v|^2** on transverse v, and |curl X_v|^2 = |k|^2 |v|^2 (1 + O(|k|^2)).
So the shift of beta at long waves is -(11/(3 pi^2)) log L + O(1), uniformly in L. For U(1) the charged part is absent and the shift is O(1).
**Not proved:** that S_eff'' - beta K_1 equals C_1 up to o(1); F27 has only O(beta^(1/2+)).

## 2. Every piece made smooth (V)
Centres are single points, so in F28's split some pieces are singular. They disappear as follows.
**Lemma 1.** Add a variable g_x in su(2) at each centre. Let W be the first variation of the averages for the flow WITH a gauge-smoothing term (at every step, add the gauge transformation by -(1/16) d^* a, d^* in the flowed background before the step, the gauge transformation in the one after it), D the coarse covariant derivative (D g)_e = g_x - Q_e g_y Q_e^* with Q_e = Q_e(U_V) (it differs from V_e by the force), and E^* = evaluation at the centres after smoothing, E^* omega = ((1 - (1/16) Lap)^N omega)(x), as an ordered product with Lap in the successive flowed backgrounds. Then
 W d omega = D E^* omega,
and Gamma_L(V) is the one-loop function of the pair (a, g) with the averages W a + D g, modulo the FULL fine gauge group omega: (a, g) -> (a + d omega, g - E^* omega).
*Proof.* The added terms change U^(N) by a gauge transformation, so the true average is W a + D l(a) with a linear l, and gauge covariance gives l(d omega) = omega(centre) - E^* omega. In each orbit of the full group take the point with g = l(a); the transformations that keep it are those with omega = 0 at the centres. The Jacobian is constant (omega(centre) enters with coefficient 1). []
(Second order in the fields: the same argument for the full action, whose second variation at a critical point is invariant.)
(N, f28/pin4.py: at V = 1 both forms agree to 1e-13 at three Bloch momenta. For V not 1 the code leaves out the force terms; the averaged results differ by .0044, .0018, .0011 at wavelength 4, 8, 16 cells.)
**Gauge fixing.** F(a, g) = d^* a - L^2 E g. On gauge directions F is the operator B = Lap + L^2 E E^*. So with q the second variation,
 Gamma_L = (1/2) log det A - log det B, A = q + F^* F. (as F28 section 2)
**Sizes.** Write a in units 1/L on lengths L. Then A = (M_theta on links, 1 on centres) + P, B = Lap_theta + P'. The kernels of P are bounded by C L^(-6) (link, link), C L^(-3) (link, centre), C (centre, centre), those of P' by C L^(-6), with support within C L cells and Gaussian decay exp(-c r^2/L^2). They are smooth on the scale L: each lattice difference gains 1/L. Hence |P| <= C in these units, i.e. C L^(-2) on links. (W averages a heat kernel at time L^2/16 along a line of L links: entries L^(-3). E: entries L^(-4).) The force terms in q are treated in section 4.

## 3. A and B have a gap c/L^2, uniformly (V)
**Lemma 2.** At V = 1, A >= c (L^(-2) on links, 1 on centres), B >= c L^(-2), c = c(kappa) > 0 for all odd L.
*Proof.* Decompose in coarse Bloch momenta k in the torus. In units of L, M and Lap have symbol |p|^2 (lattice), bounded below by c|p|^2 for all fine p. P and P' are bounded and, being smooth, uniformly compact: their norm on modes |p| > r (unit 1/L) tends to 0 as r grows, uniformly in L and k. As L -> infinity the kernels converge to those of the continuum (heat flow for time 1/16, straight line of length 1). So the lowest eigenvalue of A and of B is a continuous function of (k, 1/L) on a compact set, 1/L = 0 included (approximate null vectors have bounded |p|^2 moment, so they converge strongly). It is enough that no null vector exists at any point.
A null vector of A has curl a = 0, W a + D g = 0, F = 0. If k is not 0, a = d omega. Then D(E^* omega + g) = 0, so g = -E^* omega, (a, g) is a gauge direction and F = 0 reads B omega = 0. If k = 0, a = d omega + constant c. W maps c to the constant L c, while W d omega + D g has zero mean, so c = 0, g = -E^* omega + constant, and since E^* 1 = 1 the constant is absorbed in omega. Again B omega = 0.
B omega = 0 gives d omega = 0 and E^* omega = 0: omega is constant and equal to 0. []
(N, referee, kappa = 1, L = 3 to 11: lowest eigenvalue of L^2 A is .9926 to .9983 at k = 0 and 4.28 to 4.24 at k = (pi,0,0,0); for B .99 and 9.0 to 9.8. At kappa = .1 it is .1 at k = 0, so c is of order kappa.)
Consequence (Combes-Thomas): kernels of A^(-1), B^(-1) decay like e^(-c|x - y|/L), uniformly in L. The same for V near 1 and for the interpolation below, whose operators are averages of two positive ones.

## 4. Comparison with the massive determinants (V)
Let m = 1/L. X_v and its j-th differences are bounded by C L^(-1-j)|v| and decay exponentially in coarse units, since X_v = kappa A^(-1) W^* v up to gauge. So theta-derivatives of M and Lap are first order operators with coefficients C/L, plus C/L^2 terms; those of P, P' obey the bounds of P, P' (covariant heat flow in a background smooth on the scale L).
**Lemma 3.** C_1 - (Gamma^m)''(X_v, X_v) = R, a translation invariant kernel with |R(e, e')| <= C e^(-c|e - e'|), uniformly in L.
*Proof.* First derivatives of all these functions vanish at V = 1 by colour symmetry, so only first-order changes of the background matter. Let A_t = (M_theta + (1 - t) m^2) + t P, on centres 1 plus t times that block of P, B_t likewise. Then d/dt of the one-loop function is (1/2) Tr A_t^(-1)(P - m^2) - Tr B_t^(-1)(P' - m^2). Expand A_t^(-1) = G + G t(m^2 - P) A_t^(-1), G = (M_theta + m^2)^(-1). Take two theta-derivatives.
- m^2 Tr G - 2 m^2 Tr (Lap + m^2)^(-1) (halved): this is the m^2-derivative of Gamma^m, bounded by input I. Power counting alone would leave a logarithm here; background gauge invariance removes it. The same happens once more, in the force terms.
- m^4 Tr G A_t^(-1): power counting. With two theta-derivatives the fine momentum integrals converge at large p like the integral of d^4p p^(-6), and the gap cuts them off at small p. So the bound is C per pair of coarse links.
- Terms with P or P': the smooth kernel makes the trace converge at short distance; sizes from section 2 give C.
- **Force terms.** q contains f_e times the second variation Q2_e(a, a) of the logarithm of the average; f_e = O(|v|) is the force. Q2_e is antisymmetric in colour at V = 1, so its mean vanishes there. Two kinds of terms are left.
 (i) One f_e and one derivative of the mean of Q2_e. Write A_t^(-1) = G + G(m^2 - P)A_t^(-1). The second part gives convergent integrals. In the first, let T(p) be the linear response of the mean of a flowed product (a_s d a_s) at time s to a background theta(p), with the covariant G. The mean is covariant and vanishes at theta = 0, so T(p) annihilates theta = d omega, i.e. T_(mn)(p) p_n = 0. T is smooth in p (mass m), so T(0) = 0; reflections exclude odd orders. Two p-derivatives lower the degree to 0, so |T(p)| <= C p^2 (1 + log(L^2/s)). Sum over L^2 flow times and L links with |theta| about 1/L, p about 1/L: L^3 . L^(-3) = C. The ordered product of links on the line gives L^2 pairs of size L^(-2): C.
 (ii) Two f_e: Tr A^(-1)(f Q2)A^(-1)(f Q2) is an integral like d^4p p^(-6) cut off at 1/L: C.
Decay: all kernels decay on the scale L. []

## 5. End of the proof
R is even (lattice symmetry, F29 A1). It annihilates coarse gauge directions: Gamma_L is invariant under coarse gauge transformations of V, and so is Gamma^m(U_V), because U_V moves by a fine gauge transformation. By the argument of F27 section 3 (exponential decay, evenness, gauge annihilation; here with the uniform decay of Lemma 3) |R^(k)| <= C|k|^2 on transverse v, uniformly in L.
By input I, (Gamma^m)'' = -(11/(3 pi^2)) log L |curl X_v|^2 + O(sum over p of |curl X_v(p)|^2 (1 + log(1 + p^2 L^2))). The last sum is at most C|k|^2|v|^2: X_v solves curl^* curl X_v = W^* K_1 v, and K_1 v = O(|k|^2)|v|, K_1 having a uniformly decaying kernel. So with p_n = (k + 2 pi n)/L the mode n = 0 gives |k|^2|v|^2 (1 + O(|k|^2)), and for n not 0 |curl X_v(p_n)| <= C|k|^2 |v| e^(-c|n|^2)/|n|; these add up to O(|k|^4), logarithm included. This also gives the size of |curl X_v|^2 in the Theorem.
(N, referee: (|curl X_v|^2/|k|^2 - 1)/|k|^2 is -1.82 to -1.81 at kappa = 1 and -19.0 at kappa = .1 for L = 3 to 11.) []

## 6. Meaning
- F28's defect is gone for this step, now with a proof given input I: at one loop and fixed kappa the coarse stiffness is a faithful running coupling. (C(kappa) is not controlled as kappa -> 0.)
- The result is the textbook one. What is new here is only that it holds for a step for which F22 to F25 and F27 are theorems. (No novelty claim; no literature search done for this step.)
- It is perturbation theory at fixed order for one step. It says nothing about scales where beta_eff is of order 1, which is where the gap is.
- NEXT: F27 with error o(1) at V = 1, so that this number becomes a statement about S_eff itself.

## Referee note
One fresh pass, Dec 30: nothing broken. Lemmas 1 and 2 upheld (checked numerically for L = 3 to 11). In Lemma 3 the treatment of the force terms was incomplete and one claim false; in section 5 the uniformity was cited from notes that do not have it. Both are replaced by the referee's arguments, which I rechecked. Input I was judged true in the stated form by argument only.
