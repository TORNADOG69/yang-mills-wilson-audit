# E13: can Dot's exact matrix comparison give a uniform spectral bound for the actual Wilson source without assuming the gap? (Dec 30)
Labels V / C / N. **Not a gap proof.** One fresh hostile referee (no broken proof, main conclusion stands, all fixes applied). Source: STATUS-DOT at 6b681d7. The Gram identity and the marked book-ratio term are inputs (Dot; audit Lane C, X93).
**Answer: NO by itself; CONDITIONAL on one named estimate, the EDGE below.** The comparison E_N <= (1 - kappa) D_N holds in free Maxwell theory too, so it cannot carry the gap. Given Dot's input E_N -> 0 it becomes automatic after the period limit, and what is left, D_N >= c M_N, is equivalent to the spectral gap of the source. New here: the edge is needed for ONE source only, not a growing family (by E1), and it can be cut into one inequality per scale, with the exact rate that SU(2) must beat.

## 1. Setup and directions (V)
B_i = the source moved by i delta in time, delta = 2s. Cuts I = (s,H), C0 = (0,H), C' = (s,H+s); G_X = Gram matrix of the projections P_X B_i. The source lies in the arm of I, which is inside the arms of C0 and C'. So D_N = G_I - G_C0 >= 0, E_N = G_I - G_C' >= 0.
C0 and C' are balanced, so reflection gives G_C(i,j) = E[B_i Theta_C B_j]. Moving the cut by s shortens the separation by 2s = delta. Hence G_C' = M_N, G_C0 = L_N, with L_N(i,j) = M_N(i,j+1), and
**M_N - L_N = D_N - E_N.** So M_N - L_N >= kappa D_N iff E_N <= (1 - kappa) D_N. The direction is right.
- **Missing second premise.** E_N <= (1 - kappa) D_N alone gives no spectral bound. One also needs D_N >= c M_N. Then L_N <= (1 - kappa c) M_N. (Dot's text says this; the short form of the claim drops it.)
- **All-N certificate.** In the limit M_N(i,j) = int x^{i+j} d rho, x = e^{-delta E}, rho on [0,1]. q M_N - L_N >= 0 for all N iff rho lives on [0,q]. Correct (polynomials are dense in L^2(rho)). The source must have its vacuum part removed.
- **Finite-N obstruction.** Correct. For the pair M_N, L_N the degree to match is 2N+1, so the construction uses 2N+2 atoms below q.
- **Determinant.** det(M-L)/det M = 1/binom(2N+2,N+1) for the uniform measure: correct (N = 0 to 5).
- At finite period the return path makes M_N - L_N not positive in general (x > 1 occurs), so the certificate is a statement after the period limit only.

## 2. The comparison is not the gap-bearing step (V, given Dot's input)
**Input (Dot).** For each fixed finite family, in the order mesh, then period: E_N -> 0, and G_C', G_C0 -> M_N, L_N (finite, M_N positive definite).
*Meaning.* I and C' share the near cut and differ only in the far one, so E_N measures what the far cut still knows. That is a zero-temperature statement.
**Proposition 1.** Under this input D_N -> M_N - L_N. If rho is not a finite set of atoms, then for every kappa < 1, N and t there is P_0(kappa, N, t) such that E_N <= (1 - kappa) D_N for P >= P_0 (mesh limit first), with or without a gap. P_0 is not uniform. And then
D_N >= c M_N for all N  <=>  L_N <= (1 - c) M_N for all N  <=>  the source has no spectrum below ln(1/(1 - c))/delta.
So the exact comparison turns the gap into a statement about D_N, a conditional variance. It is a change of variables: equivalent to the source gap, so not weaker, though a conditional variance may be easier to bound from below.
**Massless test (V for the formulas, N for the numbers; gauss_circle_20261230.py, check_matrix_comparison_edge_20261230.py).** Free Maxwell on a p^3 x P torus, P = p, source = smeared magnetic field; also a bilinear source X1 X2 of stress type (conditional expectations factorize, so Grams multiply entrywise). Everything is Gaussian and exact.
| source (tau = 4, N = 1) | P | largest E/D | smallest D/M |
|---|---|---|---|
| Maxwell, linear | 32 / 64 | .065 / 3e-4 | .26 / .26 |
| Maxwell, bilinear | 32 / 64 | .045 / 2e-4 | .49 / .49 |
| mass 1, linear | 32 / 64 | 6e-6 / 8e-21 | .69 / .69 |

E/D -> 0 like a power of 1/P with no gap. This is main's M228 test: the comparison survives it, so it does not carry the gap. The other half fails it, as it must: at fixed reading smallest D/M falls to 0 as N grows (density E^7, as for a massless stress tensor: .83, .66, .52, .34, .20 at N+1 = 1, 2, 3, 5, 8), and at fixed N as t grows.
**Order of limits matters.** At finite P with N or t growing the comparison itself breaks (Maxwell, tau = 4, N = 2, P = 32: E/D = 1.6; and a source midway between the cuts, N = 0, tau = 8, P = 32, mass 1: .31). So it must be used exactly as Dot orders it: fixed finite family, period first.

## 3. One source is enough, and all N equals late time
**Lemma 2 (V).** Let S(t) = int e^{-tE} d nu(E) be the limiting correlator of the source, and m(t) = -S'(t)/S(t). Then m(t) is nonincreasing and tends to m_src, the bottom of the spectrum of the source. Moreover sup_N lambda_max(M_N^{-1} L_N) = lim_t S(t + delta)/S(t) = e^{-delta m_src}. *(S is log-convex; both sides are the top of the support.)*
- So the all-N matrix at one reading and the plain two-point ratio at late times carry the same information about the edge. The matrix adds no strength for it.
- Any finite N or finite t bounds m_src from ABOVE only. Measurements at finite reading can rule out a gap larger than a given value. They can neither prove nor refute that some gap exists.
**One source (V given E1's H1 to H5; bridge C as in E1).** M228 asks for a bound uniform over sources of growing support. For the registered low-ball shear this is not needed: its edge is m_*, and E1 gives M >= .23 m_*. The uniformity needed is only in t (or N), for this one source, after mesh and period. **Condition:** c must hold for the shear itself, or be the same for a sequence of approximants B_k converging to it in L^2 at the reading. An edge for one fixed bounded B says nothing about m_*. Whether Dot's registered skew source is exactly E1's low-ball shear was not checked.

## 4. The full chain, with every hypothesis
Order: mesh -> 0 at fixed period; period -> infinity (space with time, P/p bounded); then N -> infinity or t -> infinity.
| step | statement | status | gap in disguise? |
|---|---|---|---|
| H-a | continuum limit exists along the sequence, OS positivity, registered shear in it, nonzero | accepted input | no; Maxwell passes |
| H-b | bounded local approximants B of the shear, uniform in the mesh at each fixed reading | Dot, conditional | no |
| H-c | E_N -> 0 at each fixed family (marked book ratio, or thermal curvature, or source compression). Needed, with H-b, only if the edge is proved through D_N; E_N <= (1 - kappa) D_N is then enough, with 1 - c replaced by 1 - kappa c | **needed from Dot** | no; Maxwell passes |
| **EDGE** | D_N >= c M_N for all N, c independent of N; given H-c, equivalently m(t) >= m_0 > 0 for all t | **open** | **yes: this is the source gap itself** |
| H-d | the shear edge is m_* (low ball sees every mass of the stress tensor) | C (ed425af, B74) | no |
| H-e | E1's H1 to H5: Ward identity, covariance, slab bounds in the limit | from accepted sources | no |
| Result | gap of the whole vacuum sector >= .23 ln(1/(1 - c))/delta, delta in physical units | V given H-a, EDGE, H-d, H-e. (.23 becomes 1/2 if #55's factor holds under the same hypotheses, as Lane F's F18 reports) | |

Finite volume: if space goes to infinity before time, thermal curvature fails even with a gap (it grows with the volume). The period limit must take both together.

## 5. The edge, cut into one inequality per scale
**Proposition 3 (V).** Fix a physical t_0 with m(t_0) > 0 and t_j = 2^j t_0. Write m(t_{j+1}) = (1 - eps_j) m(t_j), 0 <= eps_j < 1. Then m_src > 0 iff sum eps_j < oo. In that case m_src = m(t_0) prod (1 - eps_j).
**What a power tail does:** S = t^{-p} gives m(t) = p/t, so eps_j = 1/2 at every scale. *The rate SU(2) has to beat is halving.* Beating it by a fixed margin gives only Proposition 4; the gap needs sum eps_j < oo.
**Proposition 4 (V), a target strictly weaker than the gap.** If m(2t) >= (1/2 + eta) m(t) for all t = t_j, j >= j_0, with one eta in (0, 1/2), then S(t) <= C exp(-c t^theta), theta = log_2(1 + 2 eta) > 0.
*Proof.* m(t_j) >= m(t_0)(1/2 + eta)^j = m(t_0)(t_j/t_0)^{theta - 1}. m is monotone, so the bound holds between the t_j up to a constant. Integrate. []
Free Maxwell fails it, and so does every theory in which the shear has a power tail. It does not imply the gap: d nu = e^{-1/E} dE on (0,1) has none, S ~ exp(-2 sqrt t), and m(2t)/m(t) -> 2^{-1/2}. A gap does imply it for large j. With E1's Theorem 2 (bridge from the shear to all stress components: C) it would exclude a power tail in every local correlator. That would remove massless particles and scale-invariant infrared limits.
In Dot's terms: at late t the loss of one cut move, D_00/M_00 = 1 - S(t + delta)/S(t), must stay above c (edge), or above const delta/t^{1 - theta} for some theta > 0 (weaker target: this gives the stretched exponential directly). Maxwell gives p delta/t.

## 6. Which nonabelian fact could give it (C; none does today)
| SU(2) fact | false in Maxwell? | what it gives now |
|---|---|---|
| The coupling grows with scale (asymptotic freedom) | yes | Below 1/Lambda, m(t) = p/t up to small corrections: eps_j near 1/2. It says when halving should stop, not that it does. Needs control through beta ~ 1.5 to 10 (M221). |
| Only a discrete centre symmetry, no conserved flux two-form, so no photon as a Goldstone boson | yes | Removes the standard mechanism for free massless vectors. Does not exclude an interacting massless limit. |
| A finite-block influence bound at one physical size, uniform in the mesh (X91, F15) | yes, it fails in U(1) at weak coupling | Would give the edge outright. F16 finds soft wall modes that block the version uniform over all boundaries for beta >= 2.2. |
| Horn analyticity in beta (E7) | yes | Would give the edge; same strength as the gap. |
**Reading.** The first two say why the edge should hold. Only the third is a finite check that would prove it, and its known form is too strong. A version for the late forecast of this one source, instead of all boundaries, is the open door: the measure to use is the marked law of the source, not the worst boundary.

## 7. What is needed from Dot, and the next step
- From Dot: H-b and H-c for the registered shear at every fixed finite family, in the order mesh, then period. No uniformity in N, t or support is needed.
- Test for any candidate edge estimate: ask which hypothesis fails in free Maxwell. If all of them hold there, the estimate can give at most D_00/M_00 = p delta/t at late t: more means an error, and no more means it cannot reach the edge. A useful candidate must use a hypothesis that Maxwell violates.
- Lane E next: Proposition 4's inequality for the marked law of the shear.
