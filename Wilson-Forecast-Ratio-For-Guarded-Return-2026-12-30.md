# E26: the number rho does not rule out Astra's guarded-return test for SU(2) at the size measured, and says nothing yet about late T (Dec 30)
Labels: V proved here from listed inputs; C expectation or source; N numeric. **Not a gap proof.** Refereed once: section 1 and both codes hold; the referee found that my first runs froze a larger surface than Astra's collar. All numbers below are redone with the right collar.
E25: a margin delta needs rho = |P_E f|^2/|P_C f|^2 >= 1 + delta. Here f = source on one arm at time distance i from the near cut C; E = Astra's collar of a box with time half-width w and spatial half-width s, that is the links lying in exactly ONE facet of the box surface (links on its edges and corners do not belong to it). T ~ 2i.

**Verdict.**
- **SU(2), beta 2.2 and 2.4: not ruled out at i = 2, w = 1, s = 2.** rho = 31(6) and 19(3), against 6.9 in free Maxwell with the same source and collar (N). No information about late T. Beta 2.0 and s = 1: not measured.
- **Late T, fixed mesh, infinite volume (V): if the shear has a gap m, then ln rho = 2mw + o(i)** for w = kappa i and a face that contains the footprint of f. So rho cannot exclude such a box in a gapped shear channel. With the mesh limit first this needs a source filtered at a fixed physical radius (not proved here).
- **Free Maxwell (N, C for the limit):** rho -> 0 for a fixed or diffusive box. For a fixed fraction w = s = i/4 it is below 1 (.09 at i = 12); for w = s = i/2 it is far above 1 at the sizes computed.
- **rho >= 1 + delta at late T is only necessary for the margin.** By E25 it forces exp(-c sqrt T) decay for a diffusive box, and only a power law for a fixed fraction. It is not of gap strength by itself: Maxwell has rho > 1 at w = i/2.
- What can still kill the guarded return in SU(2) is M* (E25: the least local gain of an impostor). It is not estimated here.

## 1. Bounds from the shear's own correlator (V, exact at fixed mesh)
Let f be a gauge-invariant function of the spatial links of one time slice, A(t) = <f(0) f(t)> its connected correlator at the same spatial position. With the two antipodal cuts |P_C f|^2 = A(2i) on any period. If the box face at time w contains the footprint of f in its interior, the copy of f on that face is a function of E, so by Cauchy-Schwarz and E25
  **A(i-w)^2 / (A(0) A(2i)) <= rho <= A(2i-2w)/A(2i).**
**Corollary 1.** Infinite volume, A(t) = int e^{-Et} dmu(E), lowest energy m > 0, w = kappa i, 0 < kappa < 1. Then ln rho = 2mw + o(i). For w ~ sqrt i the same holds if A(t) = e^{-mt} up to a power of t (C).
**Corollary 2 (strong coupling, fixed geometry on a finite torus, given the leading order of the expansion).** A(t) ~ c beta^{4t}, so rho is of exact order beta^{-8w}.
A(0) is a short-distance quantity: with the mesh limit first the lower bound is empty unless f is filtered at a fixed physical radius. For the source with a temporal contrast use a copy of one term and thicker faces (C).

## 2. Free Maxwell (N, exact linear algebra on a 64^4 torus; maxwell_forecast_ratio_20261230.py)
f = average of F13^2 - F23^2 over a 2^3 cube. All closed loops of the collar are used. My values and the referee's separate code agree in every row.
| box | (i,w,s): rho | with edge and corner links added |
|---|---|---|
| fixed w = s = 2 | i = 4: 92; 6: 1.05; 8: .058; 10: .0072 | 182; 5.3; .37; .044 |
| w = s = i/4 | (4,1,1): .0043; (8,2,2): .058; (12,3,3): .092 | .73; .37; .27 |
| w = s = i/2 | (2,1,1): 1.5; (4,2,2): 92; (6,3,3): 131 | 115; 182; 191 |
| w = i/2, s = i/4 | (4,2,1): .51; (8,4,2): 10.7 | 73; 53 |
rho depends strongly on the collar at these sizes. For w = s = i/4 the two columns approach each other from both sides, which supports a limit between .09 and .27 (N).
Expected law (C): a box of size R at distance D captures rho ~ (R/D)^8 (lowest multipole of the exterior forecast), so T^{-4} for R ~ sqrt T. The fixed-box column falls somewhat faster than that at i = 6 to 10; not yet asymptotic.

## 3. SU(2) (N; su2_forecast_ratio_20261230.c)
8^3 x 12, 400 double sweeps of thermalisation. f: lattice-E shear of spatial plaquettes, links smeared twice within their slice, averaged over a 2^3 cube. |P_C f|^2 and |P_E f|^2 are measured directly: freeze the two antipodal cut slices (or the collar), run two chains outside, multiply their averages.
| i = 2, w = 1, s = 2 | beta 2.2 | beta 2.4 | Maxwell, same smearing |
|---|---|---|---|
| |P_C f|^2/A(0) (cut run) | 6.5(1.0)e-5 | 1.51(11)e-4 | |
| **rho** | **31(6)** | **19(3)** | 6.9 |
| upper bound A(2)/|P_C f|^2 | 62(10) | 40(3) | 25 |
- Longer discard (60 sweeps in place of 25) at beta 2.4: 17(4). First and second halves of the chains agree.
- **Limits.** One size, i = 2 in lattice units. The s = 2 box leaves 3 free sites to its periodic image. The smeared source reaches beyond the box face, so this does not test the lower bound of section 1.
- Lying above Maxwell restates that the measured correlator already falls faster than a massless one between t = 2 and 4. It is not evidence about large T.
- **Withdrawn:** the first runs ("15 to 80") used the larger surface with edge and corner links. They answered a different question.
- **Why not later T.** Maxwell's rho falls below 1 at i of about 6 to 8 for w = s = 2. Extrapolating the measured fall gives A(16)/A(0) of 1e-15 to 4e-14 for SU(2) (by log-convexity the true value is at least that). Out of reach for this method.

## 4. Consequences for the test
1. rho at i = 2 does not decide anything about late T, and it depends strongly on the collar (Maxwell, smeared: .02 at s = 1, 6.9 at s = 2). No more effort on it at such sizes.
2. If rho is used at all, take a fixed fraction near w = s = i/4: there Maxwell stays below 1 and a gap gives rho -> oo at fixed mesh.
3. The open quantity is M*. rho > 1 does not give M* > 0.
Not verified: the (R/D)^8 law beyond i = 10; the strong-coupling coefficient for the smeared source; the registered source's filter radius.
