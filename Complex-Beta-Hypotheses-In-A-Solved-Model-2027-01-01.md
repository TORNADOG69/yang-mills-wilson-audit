# The complex-beta hypotheses in a solved asymptotically free model
(Jan 1) **Not a gap proof.** V = proved here, C = expected or cited, N = numerical, GUESS. (HN) and (HF) as in the note on small boxes at complex beta: (HN) asks that infinite-volume truncated time correlations continue from strong coupling to the full horn |arg psi(beta)| < pi/2, psi = Lambda_A/N_A, and stay bounded there beyond a physical distance.

**Result in short.**
1. **The analogue of (HN) for the spin correlation is true in the two-dimensional O(N) model at N = infinity (V; there it is a solved Gaussian form).** The spin is not an O(N)-invariant observable. For invariant ones, which (HN) is about, the truncated correlation starts at order 1/N; there we have only the numerical check in 1e. The full horn is the right region: in this model its edge is where the mass squared turns negative.
2. **Nothing in the published series for N = 3, 4, 6, 10 contradicts it (N).** The central values of the nearest singular points lie 1.5 to 1.8 half widths from the real axis. For N = 3 the published error is large: one error down the point is at the edge of the horn.
3. **(HN) together with (I) is not necessary for a gap.** At least one of them fails for SU(N), N >= 5, with the Wilson action, where a first-order bulk transition sits on the real axis (C). So a proof for SU(2) must use something that SU(5) does not have.
4. **What makes it true in the model is a one-to-one map from mass to coupling. We find no counterpart in SU(2) that is not the crossover problem itself.**

*Credit.* The singular points at N = infinity: Butera, Comi, Marchesini, Onofri, Nucl. Phys. B326 (1989) 758. The one-to-one map of the cut plane, no zeros of the partition function in its image, the strip of height 1/4: Meurice, arXiv:0907.2980. Zeros in finite volume: Denbleyker et al., arXiv:1005.1993, 1101.1319. Finite N: Butera and Comi, hep-lat/9710092; Campostrini et al., hep-lat/9602011. Sections 1a and 1b repeat their results; 1c, 1d and the comparison with (HN) are ours as far as we know, and elementary.

## 1. N = infinity, square lattice
**1a. The map (V, known).** Units: beta/N of the usual action, so that the mass is fixed by
 beta = I(w) = int d^2k/(2 pi)^2 1/(w - 2cos k_1 - 2cos k_2) = (2/(pi w)) K(4/w), w = 4 + m^2.
For large beta, m^2 = 32 e^(-4 pi beta) (1 + small). On the two sides of the cut 0 < w < 4, I = (K(w/4) -+ i K'(w/4))/(2 pi) (modulus notation). As w goes from 0 to 4 the real part grows from 1/4 to infinity and |Im I| falls from infinity to 1/4. On the imaginary axis I is imaginary and monotone. So I maps {Re w > 0} minus the cut (0,4] one to one onto the region Omega between the imaginary axis and that curve (boundary correspondence), and
 **Omega contains the strip Re beta > 0, |Im beta| < 1/4.**
With Lambda_A = e^(-2 pi beta + A/beta), A >= 0, the full horn |arg Lambda_A| < pi/2 lies inside the strip. The mass is analytic there, and arg m^2 stays below pi: the edge of the strip at large beta is m^2 < 0.

**1b. Singular points (N, agrees with the 1989 result).** They are on the other sheets, beta = (p K + i q K')/(2 pi), p and q odd and without common factor. Nearest: .3216(1 +- i), then .846 +- .384 i, .384 +- .846 i, 1.354 +- .418 i. None is in Omega.

**1c. The bound (V).** Let G_t(beta) = int d^2k/(2 pi)^2 e^(i k_1 t)/(w - 2cos k_1 - 2cos k_2), which is beta times the spin correlation per component at distance t.
**For every b_1 > 0 and X_0 > 0 there is C with |G_t(beta)| <= C for all t >= 1 and all beta in the strip with Re beta >= b_1 and |t m(beta)| >= X_0.** So the bound asked in (HN) holds for the spin correlation with K = 0. For invariant observables see 1e.
*Proof.* Doing one integral, G_t = int dk/(2 pi) e^(-t mu(k))/(2 sinh mu(k)), cosh mu(k) = 1 + (m^2 + khat^2)/2, khat = 2 sin(k/2), Re mu > 0. On the region, w stays away from 0 (there |Im I| is infinite) and from infinity.
 (i) |w - 4| >= d. |e^(-t mu)| <= 1, and int dk |cosh^2 mu - 1|^(-1/2) is bounded: on the closed cut the zeros are simple in k, because double ones need w = 0 or w = 4.
 (ii) |m| small. For khat >= 2|m| the number m^2 + khat^2 has argument at most asin(1/4), so Re mu >= c khat and |sinh mu| >= c khat; this part is at most int_{2|m|} dk e^(-c t k)/(c k) <= C(X_0). For khat < 2|m| the integral of |m^2 + khat^2|^(-1/2) does not change when k and m are scaled together, so it is at most a constant. QED.
Numbers (up to arg m = 89.9 degrees): sup |G_t| = .23 for X_0 = 1, .16 for X_0 = 2. The physical size in (HN) is psi = Lambda_A/N_A, and |m| >= const |psi| on the horn, so the change of variable costs only a constant.

**1d. Finite boxes (V for the formula, N for the roots).** In the scaling limit on a box n x 2n, with X = n m, the finite-box gap equation has d beta/d m^2 = 0 exactly where
 1 + sum over windings v != 0 of X|v| K_1(X|v|) = 0, v = (a, 2b).
The roots are X = 1.21 + 2.06 i, 1.78 + 4.19 i, 2.17 + 10.25 i, and so on without end. They all obey Re X <= (1/2) log|X| + 1.1 (N; the leading term gives (1/2) log|X| + .92). Here X contains the box mass; in terms of the infinite-volume mass the constant is larger by about 1 and K is the same. Two lessons:
 - The cut Re X - K log|X| > L_0 in our hypotheses has the right form, with K = 1/2 here. K = 0 is not enough in a box, since the roots go to infinity along this curve inside the horn.
 - The first roots are at Im beta = .16, inside the strip, while infinite volume has nothing there. So singular points seen in small boxes need not be there in infinite volume.
Twisted minus periodic boundary conditions cost a length here and not an area. The model has no half horn and **does not test (HF)**; it tests only the form of its cut. (SU(2) gauge theory in d = 2 is solved and has a twist, but it has no crossover and no running coupling, so it would test only the form too.)

**1e. First correction in 1/N (N, one step).** It needs 1/Pi(p;w), with the bubble Pi(p;w) = int 1/((w - a_k)(w - a_(k+p))), a_k = 2cos k_1 + 2cos k_2. In the continuum Pi is a Stieltjes function of p^2/m^2 with positive weight, so it has no zero for |arg m^2| < pi (V). On the lattice the winding number of Pi around the right half plane, kept at a distance .12 from the cut, is 0 for 28 momenta p on a grid; the referee finds 0 also at distance .01 for 8 momenta. At p = 0 it is exact: Pi = -I'(w), and I is one to one (V). So no new singular point was seen at this order, for correlations at real momentum. The corrections at this order change the power of beta in front of the exponential, which has to be put into Lambda_A, as in SU(2). We did not show a uniform bound at this order.

## 2. Finite N (published series, N)
Nearest singular pair, from hep-lat/9710092, rescaled to the action beta S.S with |S| = 1. The half width of the full horn is (N-2)/4 at large beta. The last column uses arg(beta^(1/(N-2)) e^(-2 pi beta/(N-2))) in units of pi/2.
| N | nearest pair | half width | Im beta / half width | angle / (pi/2) |
|---|---|---|---|---|
| 3 | 1.74(15) +- .42(15) i | .25 | 1.7(6) | 1.5(6) |
| 4 | 2.20(16) +- .88(20) i | .5 | 1.8(4) | 1.6(4) |
| 6 | 3.00(12) +- 1.68(12) i | 1 | 1.7(1) | 1.6(1) |
| 10 | 4.40(20) +- 3.10(10) i | 2 | 1.6(1) | 1.5(1) |
| infinity (beta/N) | .3216 +- .3216 i | .25 | 1.3 | |
Inside the circle through these points the infinite-volume series converge, so there is no singular point there. Outside it, other ones in the horn are not excluded. These are series estimates, not proofs.

## 3. What it means for SU(2) in d = 4
- **(HN) does not fail for a general reason (C).** Asymptotic freedom alone does not put singular points into the horn. It does not keep them out either: the chiral model at N = infinity, a matrix model and so closer to gauge theory, has one on the real axis. The region of (HN), its width and the form of its cut are the ones the solved model has.
- **It is no evidence that (HN) holds in SU(2).** The model has no crossover problem: one equation gives the mass at every beta.
- **(HN) with (I) and (D) is sufficient, not necessary.** SU(N) with N >= 5 and the Wilson action has a first-order bulk transition at a real beta (Creutz 1981 for SU(5), cited from memory). Strong coupling then does not continue along the real axis to the weak-coupling state, so (HN) or (I) fails, while the gap is expected to stay. The two-dimensional chiral model at N = infinity has a transition on the real axis too (beta_c = .306, hep-lat/9412102), with finite correlation length. For (HF): near the transition Z is the sum of two phase terms, and its zeros pinch the real axis. In Z_tw each term carries its own small flux correction, so the zeros should be shifted and not cancel, and the ratio has poles (C). **New test for the screening table: an argument for (HN) with (I), or for (HF), that would also apply to SU(5) with the Wilson action is wrong (C).** So the constants of SU(2), or a different action, must enter.
- **Moderate beta.** A zero of SU(2) near 2.23 + .155 i on 4^4 was reported in 1981 and later doubted (arXiv:0708.0438); ours on 2 x 4^3 is at 1.927 + .192 i. In angle that is only .2 to .3, against pi/2. By 1d such box zeros need not be singular points in infinite volume. If they are, (HN) survives only through the constant A, which narrows the horn at finite beta. Two things would kill it: a singular point on the real axis, as in SU(5), which no A removes, or a sequence going to infinity that stays inside the horn for every A.

## 4. Which property makes it hold, and is there a counterpart?
**In the model:** beta = sum over positive weights of 1/(m^2 + khat^2). The coupling is a Stieltjes function of the mass squared. Its imaginary part has a fixed sign on each half plane. That alone is not enough: the finite boxes of 1d have the same form with positive weights, and there the inverse has branch points inside the strip. What is needed in addition is that the map is one to one. In infinite volume this follows from the boundary curve in 1a. Then the inverse is analytic up to m^2 < 0, and m^2 < 0 is the edge of the full horn. All this is possible because N = infinity turns the model into one Gaussian field with one self-consistent mass. All scales are in one integral.
**In SU(2):** a counterpart would be a function beta(m^2), analytic and one to one on the plane cut along m^2 < 0, with an image that contains the horn. That contains the gap at every beta > b_1, crossover included. It would be the answer and not a tool. We looked for an independent source of it and found none:
 - a saddle point with one mass needs a vector field with many components; plaquettes are products of matrices, and large N there gives a real transition, not a gap equation;
 - positivity of the transfer matrix gives a Stieltjes function in the energy at fixed beta, not in the mass at varying beta;
 - monotone masses in beta are unproved, and monotone on the real axis says nothing about the complex plane.
**So we stop here (the search is not a proof that none exists).** Route 13 of the screening table stays "not excluded, no method", with the new SU(5) test added.

## 5. Dot's question: the signed difference b - a
a = Tr(QC)/Tr C, b = Tr(QC^2)/Tr C^2, C positive trace class with eigenvalues c_0 >= c_1 >= ..., 0 <= Q <= 1, z = 2 log Tr C - log Tr C^2. Put r_i = c_i/Tr C, s_i = c_i^2/Tr C^2, q_i = <i|Q|i>.
**Lemma (V).** b - a = sum_i (s_i - r_i) q_i, and |b - a| <= (1 - r_0)(sup q - inf q) <= 1 - e^(-z).
*Proof.* Both r and s are probability weights, and s_i/r_i is proportional to c_i, hence decreasing. So their distance in total variation is at most 1 - r_0. And e^(-z) = sum r_i^2 <= r_0. QED.
So no sum of absolute losses over the count coordinates is needed: only the *differences* of q_i between states count, weighted by what is not in the ground state. But the bound uses z itself. It shows that the projection is harmless once z is small. It cannot make z small.
**Can the zero-mode reduction control it? Not at the size that is needed (C).** The reduction describes the low states when the box is small in physical units. At the physical size of the box test it has no small parameter, and free Maxwell has z >= .364 from its twelve lowest modes (12 log coth(2 pi/3), Dot, Jan 1) while the differences q_i - q_0 can still be small.
**What to expect (GUESS).** For a sum of local marks, q_i - q_0 for a low state compares local expectations in an excited state and in the vacuum. For the sum of spatial plaquettes in one time slice, q_i is the derivative of log c_i with respect to the spatial coupling alone, at fixed time-like coupling (V). So q_i - q_0 is the derivative of one level spacing, and should be of the size of one physical level and not of the volume (C). If the count marks behave the same way, N drops out of b - a for the low states. High states need a separate bound. That would be a useful lemma for the normalization, and it is neutral on the gap.
