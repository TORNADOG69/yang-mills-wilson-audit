# Hostile review of E4 (first review, Dec 28)

**Verdict: Theorem E4 HOLDS WITH FIXES (G1-G5). The Corollary stays C, and its proof sketch is incomplete (G6-G8). Worth keeping, as a short conditional lemma, not as progress on the gap.** The exponent .10 min(m,1) is right. I found no counterexample. The infinite-volume proof is simpler than E2's. The step from the theorem to <p|b|p> = 0 is missing from the note, but it is true; a proof is given below.

| Attack | Result |
|---|---|
| Spatial reflection positivity (used in Step 1) | Not in (S) as listed, but follows from it (G1) |
| b over several time layers, meaning of the subtraction | As written the operator formula is wrong (G2) |
| Boundedness of b in the transfer picture, infinite volume | True, needs the argument in G3 |
| Discrete time | Fine for t an even integer (G4) |
| O != O' in the near and far bounds | Fine |
| Absolute convergence, infinite volume directly | Fine, uniform in t; no tori needed |
| Rate .104 | Correct |
| <p\|b\|p> = 0 from the theorem | True, needs a proof (G5) |
| Energy condition | Sharper: (E_1 + E_2)/2 < mu |
| Feynman-Hellmann | Identity correct with the right normalisation; infinite volume not justified (G6) |
| 2D Ising, free field | Consistent; they show the constant cannot exceed 1/2 |

## Theorem, step by step
**G1 (hypothesis).** Step 1 reflects in planes x_i = a. (S) lists only time planes and diagonal planes. Diagonal positivity makes the state invariant under the swap of x_0 and x_i: the form E[Theta F G] is Hermitian, so G = 1 gives E[Theta F] = conj E[F] for F in the half space, and every local F can be shifted there. Time positivity then transfers to the planes x_i = n and n + 1/2. Add: "(S) contains invariance under the swaps x_0 <-> x_i, hence reflection positivity in all planes x_i = n, n + 1/2."

**G2 (meaning).** If b occupies s > 0 time steps, its transfer-picture operator b^ already contains T^s, and the subtraction is <b> T^s, not <b> 1. With <b> 1 the sum over z diverges, since each z contributes <b><psi,(T^s - 1)psi'>. So define everything in the state: F(z) = E[Theta_t O(-t/2) ; b_z ; O'(t/2)] := E[Theta_t O(-t/2) (b_z - <b>) O'(t/2)]. "<p|b|p>_connected" means <p|b^|p> - <b> e^{-s E(p)}. Test on Ising rings (L = 6, 8; K = .35): -4.1006 and -4.3517 against a numerical derivative of the same value; the other subtraction gives -1.27 and -.84.

**G3 (b^ is bounded; replaces "b is bounded").** On the reflection-positive Hilbert space of an infinite-volume state, sup|b| < oo does not by itself bound b^, because no global Markov property is available. It holds by repeated Schwarz. Let b live in layers [-s,s] and G in x_0 >= s. By reflection in x_0 = -s,
  |E[Theta F b G]| <= ||F|| ||bG||_{-s},  ||bG||_{-s}^2 = E[(Theta G)(Theta b . b) G],
which is a form of the same type with the observable Theta b . b, supported in 4s layers and with sup <= |b|^2. Iterating n times: ||bG||_{-s} <= ||G||^{1 - 2^{-n}} (sup|G|)^{2^{-n}} sup|b| -> sup|b| ||G||. So |<F, b^ G>| <= sup|b| ||F|| ||G||, using only (S). Then ||B_q|| <= sup|b| sum|g^|, which is all Step 3 needs.

**G4 (t).** State the theorem for even integers t. T^{t/2} O Omega is not a local vector otherwise. More generally, for integers n_1, n_2 >= 0 the bound is C min(n_1,n_2)^3 e^{-2 mu' min(n_1,n_2)} (constant added for small n), because the constants depend only on the spatial support and the sup norms of O, O', and time shifts change neither.

**Step 1.** X = Theta_t O(-t/2) O'(t/2) has spatial range R for all t, and |E[X (b_z - <b>)]| <= E[theta X . X]^{1/2} <theta b_z ; b_z>^{1/2} <= sup|O| sup|O'| C e^{-m(|z| - R - R_b)}. Polarization costs nothing and the bound is trivially uniform in t. The torus discussion (E2, F3, F5) is not needed: there is no identity -S' = sum F here, F is defined in infinite volume, and the sum over z converges absolutely and uniformly in t. Only on-axis values of the b correlator enter, for the axis on which |z_i| = |z|_max.
**Step 2.** |A(q)| <= C on |Im w| <= (1 - eta) m, uniform in t and z0.
**Step 3.** b^_z = U_z* b^ U_z, so B_q moves momentum by q up to eps. The removed <b> term lives at |q| <= eps, inside the gap of the slits. The light cone E >= .561 |p|_max of E3 enters twice, for psi and psi'; nothing asks O = O'. T may have a kernel (E = oo); harmless. For b with s > 0, replace t by t - 2s.
**Steps 4-5.** Unchanged. (.56110/2)(.3712) = .10414, so .10 is safe. Summing over |z0| <= Lt gives t^{d-1} = t^3.
"Vacuum unique" is not used.
Optional: with the full cone sinh(E/2) >= sin(|p|/2), whose inverse function is subadditive, the slits at |Re w| of order m1 have c -> 1 as m -> 0. The rate should then tend to about .18 m (not checked).

## From the theorem to matrix elements (G5, required)
The theorem bounds sums of e^{-(E_1+E_2)t/2} over pairs of states with equal momentum. Q = sum_z b^_z is not a bounded operator (Q O Omega is not even a vector, because sum_z b_z Omega is not), so "vanishes between low-energy states" needs an argument. This one works.
1. For polynomials g_1(T), g_2(T) and trigonometric f(U), set L(g_1 g_2 f) = sum_z <g_1(T) psi, b^_z g_2(T) f(U) psi'>.
2. L extends to a distribution on [0,1]^2 x torus, in x_1 = e^{-E_1}, x_2 = e^{-E_2}, p. Test on shifted Chebyshev polynomials T*_j, T*_k and e^{ipy}. For |z| <= R use ||b^||, giving C R^3; for |z| > R use Step 1 with the l1 norm of the coefficients, at most e^{1.77(j+k)}. With R = const (1 + j + k + |y|) this gives |L| <= C (1 + j + k + |y|)^3. Polynomial growth of coefficients means a distribution of finite order.
3. For every polynomial weight w, L(w (x_1 x_2)^n) = O(n^3 e^{-2 mu' n}) by the theorem, with constants depending on w. The generating function sum_n zeta^n L(w (x_1x_2)^n) is therefore analytic in |zeta| < e^{2 mu'}, so the image of wL under x_1 x_2 has no mass above e^{-2 mu'}. Weights are dense, so
  **L = 0 on {E_1 + E_2 < 2 mu}, at every total momentum.**
4. For an isolated shell near p_0 with E(p_0) < mu, test L on a smooth bump equal to 1 on the shell. This gives <p|b|p>_connected = 0 as a distribution in p near p_0, hence at each point if the matrix element is continuous.
So the right energy condition is **E_1 + E_2 < 2 mu**. For a diagonal element it reduces to E(p) < mu, as claimed. It also kills transitions between a state above mu and one far enough below.
Replacement for the sentence after the theorem: "Hence (e4/REVIEW-E4.md, G5) the zero-momentum charge sum_z (b_z - <b>), as a distribution in (E_1, E_2, p), vanishes on E_1 + E_2 < 2 mu. In particular an isolated particle with E(p) < mu has <p|b|p>_connected = 0."

## Corollary
**G6 (what the derivative is).** With weight exp((beta/2) sum Re tr U_p) and Haar measure independent of beta:
- dT/dbeta inserts sum_z b_z, b_z = (1/2) Re tr of the temporal plaquettes of the layer plus half of the spatial plaquettes on each of its two faces, assigned to site z. It is a bounded, gauge-invariant, one-step layer sum (s = 1). There is no separate link term: replace "the plaquettes and links of one time layer" by this. Links occur only in Kogut-Susskind.
- d ln lambda_0/dbeta = sum_z <b_z>, so d(T/lambda_0)/dbeta = sum_z (b^_z - <b> T/lambda_0), exactly the object in G2, and dE/dbeta = -e^{E} <p| sum_z (b^_z - <b> T) |p>. Verified on Ising rings to 9 digits.
- (EE_b) is needed for this b and its mirror image theta_i b. Center b_z on the site so that theta_i b = b.
- In infinite volume the Hilbert spaces at different beta are different, so Feynman-Hellmann is only heuristic. A proof should differentiate S_O(t) and read off the term proportional to t e^{-Et}. By G5 the bulk layers contribute no such term: with one leg on the shell, E_1 = E < mu, the other leg has E_2 >= 2 mu - E > E and its sum over layers converges. This needs (EE_b) uniformly on a beta interval, state(beta) differentiable there, and an isolated shell with differentiable E and residue. Keep label C and list these.

**G7 (scaling sentence, overclaim).** "so no such particle exists in the scaling region: the lightest particle would have M >= .10 m" assumes an isolated particle whose mass itself scales. It says nothing about continuous spectrum near 0 or a massless phase. Replace by: "So an isolated particle branch with M < .10 min(m,1) has constant mass in lattice units, which contradicts asymptotic scaling of that mass. Gapless continuous spectrum is not excluded."

**G8 (a cleaner consequence, same label C).** No scaling is needed. On a continuous, isolated branch M(beta) on [beta_0, beta_1] that starts at strong coupling with M >= mu(beta_0), mu = .10 min(m,1): wherever M < mu, M is constant, so M equals its value at the last entry point. Hence
  **M(beta) >= .10 min over beta' in [beta_0, beta] of min(m(beta'), 1).**
What remains open is exactly that the bottom of the spectrum is such a branch (it could emerge from a continuum, or the spectrum near 0 could be continuous). This says more clearly than the last paragraph of E4 what is missing. The "(N!)^3" sentence is unsupported in the folder; label it N.

## Sanity tests
- **2D Ising, K < K_c.** M = -ln tanh K - 2K, b = energy density, m = 2M, dM/dK = -2/sinh 2K - 2, not 0. The theorem would only forbid this for M < .10 min(2M,1) <= .2M, never true. Consistent. K = .35: M = .390, m = .779, mu = .078.
- **Free massive field, b ~ :phi^2: (bounded version).** m = 2M, <p|b|p> != 0, E = M > .2M. Consistent.
- **Free field, :phi^{2k}: (unbounded, so indicative only).** m = 2kM. Elements between j- and j'-particle states vanish for j + j' < 2k and not for j = j' = k, where E_1 + E_2 = 2kM = m. For k > 5 and small M the particle lies below mu, and indeed <p|:phi^{2k}:|p> = 0: a non-vacuous true case.
- So the constant .10 can never be raised above 1/2, and E_1 + E_2 < m is the natural sharp form. It is what crossing suggests (<p|b|p'> against <Omega|b|p p'>).
- **Decoupled product A x B, b in B:** light particles of A carry no b-charge. True and non-vacuous.
- **Vacuous cases:** m = 0 (free Maxwell, critical points); strong coupling, where mu = .10 is far below the spectrum; b constant. If SU(2) behaves as expected (m comparable to the lightest mass), nothing lies below mu and the theorem only excludes a scenario.
- **Not circular:** (EE_b) is gap-strength information on one correlator, stated openly. No gap is derived.

## Worth keeping?
Yes. Unlike E2 it is a complete statement for isotropic Wilson with one correlator in the undeformed state, no defect family, and it needs neither (UV) nor (HB). Its value is structural: a light state must be decoupled from the coupling itself. It does not advance the gap: (EE_b) uniform in physical units is open, (S) is an assumption for SU(2) at general beta, and gapless continuous spectrum with zero b-charge survives. No PR on its own. No literature search was made in this pass, so do not call it new.
Label after G1-G5: Theorem V given (S) and (EE_b); matrix-element form V with the argument in G5; Corollary and G8 C.
