# Hostile review of E2 (fresh reviewer, Dec 28)
Read: E2, E1, REVIEW-E1, both e2 scripts. Constants recomputed with my own code. Literature: short search, mostly abstracts.

## Verdicts
| Claim | Verdict |
|---|---|
| Lemma L | HOLDS WITH FIXES (F1 positivity of T_1 must be a hypothesis; F2 the majorant argument is wrong as written, one-line repair) |
| Theorem E2 | HOLDS WITH FIXES (F3 torus wrap; F4 density and its mirror image; F5 (HB) uniform in the tori; F6 meaning of h_z insertions). No constant in s.0 changes |
| Constants .37, .37, .066 c0, .06 c0 | CONFIRMED, slightly conservative (true values .3814, .3712, product .0708 c0) |
| "(UV) is not gap-strength" | TRUE near the continuum, FALSE as a blanket statement (F7) |
| s.3 isotropic Wilson sketch | Plausible, stays C (F8) |
| Novelty | Nothing found that states it. Do not call it new (last section) |

I found no counterexample satisfying all hypotheses, and no circular step.

## Lemma L
**(a) Matrix element: correct.**
- G(t,x) = E[(Theta O)(shifted by -t) . O_(x,y)]. For x > 2R the two factors lie in disjoint half spaces, so this is <theta_1 A_t, T_1^{x-2R} B>. A and B are different vectors, so mu_t is a complex measure. Nothing needs O to be reflection symmetric.
- t-uniformity is right: ||A_t||_1 is t-independent because the direction-1 form is invariant under time translation. The total variation is <= ||A|| ||B|| ||f||_1.
- Continuous time: no singularity for functions of the link variables at fixed times. These are bounded random variables of the Feynman-Kac path measure, and their direction-1 norm is <= sup norm. Electric operators at a fixed time are NOT random variables (F6). For Lemma L take O among words in bounded gauge-invariant link functions at several times. That is the Euclidean definition of the state space, so density is by definition.
- Vacuum subtraction is not needed: a constant contributes only a delta at p = 0 mod 2 pi. A degenerate direction-1 vacuum is harmless for the same reason.
- Near terms: |G(t,x)| <= S(0) sum|f|, factor e^{2R|Im p|}. Correct.
- Kernel bound: with lam in [0,1], |1 - lam e^{-ip}| >= |sin Re p| (>= 1 if cos Re p <= 0). So the only singular lines are Re p = 0 mod 2 pi, and the continuation is right.
- f is unnecessary: take only y = 0. That integrates over transverse momenta with weight 1. Harmless as written if f^ >= 0.

**F1 (required).** The analyticity uses spec T_1 in [0,1]. Site reflection positivity alone gives a self-adjoint contraction on [-1,1]. A negative lam puts a pole on Re p = pi, in the middle of the slit, and both (b) and (c) fail.
- State the hypothesis: positive form for BOTH site and link planes, i.e. T_1 >= 0. The Wilson action and its Kogut-Susskind limit have both. For link planes only the positive character coefficients of the heat kernel and of exp(beta Re tr) are used. For site planes the weight only has to be pointwise nonnegative on the plane.
- If only T_1 self-adjoint is known, use the strip 0 < Re p < pi with the slit [pi/2, pi - eta], plus the mirror strip. This gives a worse constant.

**(b) Correct.** Add: by (a) G~(t,.) is continuous on (0, 2 pi), so the p_1 marginal of the damped measure has a continuous density there. The bound e^{-c0 t} G~(0,p) holds a.e., hence everywhere by continuity.

**F2 (required) (c).** "The majorant is integrable against harmonic measure" is false as stated. The strip's harmonic measure sits on Re p = 0 and 2 pi, and there the majorant 1/dist is identically infinite. Repair:
- Use the strip delta < Re p < 2 pi - delta. The majorant on its edges is C e^{2R|Im p|}/delta.
- 2R|Im p| is integrable, since harmonic measure decays like e^{-|Im p|/2}. The same rate makes Phragmen-Lindelof apply to exponential type 2R.
- So limsup t^{-1} log G~ <= -c0 w_delta(p), and w_delta -> w as delta -> 0. The delta-limit is taken after t -> oo. The conclusion is unchanged.

**Constant, closed form.** Map u = tan((p - pi)/4) to the disc minus the slit |u| <= tan(pi/8), then u = sqrt(k) sn, with k = tan^2(pi/8) = .17157.
- w'(0) = 1/((1-k) K(k')) = .38138, K the complete elliptic integral, k' = sqrt(1-k^2). w/p is smallest at p -> 0, on a grid of 2000 points; w is convex there. w(1) = .4206, w(1.5) = .7970, matching the random walk.
- So .37 is safe at both ends. At pi/2 w -> 1 with a square-root cusp, no problem. .38 may be used.

**(d) Correct, wavepackets included.** The support statement is for the joint spectral measure of every dense psi, for a.e. p_1. It says that the spectral projection of {E < c0 w(p_1)} vanishes, so pure states are not needed. The value p_1 = 0 gives only E >= 0. Unique vacuum is not used here.

## Theorem E2
**Step 1.**
- -S_L'(t) = sum F_L(z) on a torus: correct (ground state energy subtracted, psi orthogonal to the vacuum).
- Uniformity in t: E[X theta X] = <Y, e^{-tH}Y>, Y = O theta O, nonincreasing. Uniform in the torus and the plane, since ||Y|| <= sup|O|^2.
- **F3 (required, wrap).** A torus reflection fixes TWO planes, a and a + L/2. For z_1 near L/2 the plane at R+1 leaves z next to the other plane, and the bound does not decay. Repair: with s = |z_1| = |z|_max <= L/2, take a = R+1 if s <= L/4 + R + 1, otherwise a = s - L/4. The distance from z to its image is then >= min(2(s-R-1), L/2).
  - So |F_L(z)| <= C1 e^{-m(|z| - R - 1)} for |z| <= L/4 and <= C1 e^{-mL/4} beyond.
  - The outer part contributes O(L^3 e^{-mL/4}) -> 0. The claimed infinite-volume bound holds with the full rate m, but not "on each torus". (EE) must be stated with the periodic distance.
- **F4 (required, density).** Cauchy-Schwarz gives <theta_i h_z ; h_z>, not <h_0;h_z>. A density attached to a corner (the d links and plaquettes leaving z) reflects into a DIFFERENT density. Either choose h_z invariant under the site-centred reflections (1/2 of each adjacent link, 1/4 of each adjacent plaquette) and use site planes, with half-integer shifts absorbed in C, or state (EE) for the pairs (theta_i h, h). These correlators are automatically >= 0.
- **F6 (required, meaning).** h contains E^2, which is not an L^2 functional of the paths. Either define it through the discrete-time approximation (temporal plaquette) and pass to the limit in the inequality, or use operator reflection positivity: vacuum expectations of W theta(W) for W in the half-space operator algebra, theta antiunitary, from the Trotter formula with a pointwise positive heat kernel. Both work. One sentence is needed.

**Infinite-volume limit, F5 (required).** Later steps need F(z) = <phi, h_z phi> with ||e^{-sH} h_0 e^{-sH}|| < oo in infinite volume. h_0 is unbounded, so convergence of bounded correlators does not give this. State (HB) uniformly in the tori. The limit of F_L then exists along a subsequence and is given by a bounded translation-covariant form K = lim e^{-sH}h_0e^{-sH}, which is all Step 3 uses.
- **(HB) is provable for Kogut-Susskind, so it can be dropped as a hypothesis.** Let H' = H - (g^2/4)E_l^2 for one link l (half its electric term), with ground state Omega' of the unconstrained H'. By Perron-Frobenius it is unique, so gauge invariant.
  - In Omega', replace the state of link l by the constant function, tensored with the reduced state of the rest. The electric energy of l becomes 0, and only the plaquettes containing l change.
  - Hence (g^2/4)<E_l^2>' <= 2||V_l||, V_l = the plaquette terms containing l. So E_0 - E_0' <= 2||V_l||, and (g^2/4)E_l^2 = H - H' <= (H - E_0) + 2||V_l||.
  - So h_0 is form bounded by C(H - E_0 + 1), C independent of the volume, and (HB) follows for every s > 0.

**Step 2.** Correct, and better than stated: |A| <= C(Im w) for |Im w| < m, uniformly in t and z0. The t^3 is not needed.

**Step 3, umklapp: correct.** |p|_max on (-pi,pi]^3 is the distance to (2 pi Z)^3, so |p'-p| mod 2 pi <= |p| + |p'|. If p and p' are both near +-pi with a small difference, E(p) + E(p') is of order 2 c pi while the bound asks for little. The inequality is far from saturated and is never violated. B_q moves momentum by -q or +q depending on convention, up to eps, mod 2 pi. The number of cubes is finite, O(eps^-6). The 4 eps loss is enough.

**Step 4.** Correct.
- A is 2 pi-periodic in Re w and the slit bound uses the distance mod 2 pi, so paths that leave through a gap near 2 pi k do no harm.
- Transverse components: |q|_max >= |w| mod 2 pi, so q_perp only helps. If q_1 is on a slit, Step 3 gives the bound directly.
- "Take slightly less" must stay (|Im w| < (1-eta) m1).
- Constant: finite differences on the periodic slit domain at m1 = 1, r = .56, meshes 1/25, 1/50, 1/100: X(0) = .37115, .37120, .37119. X is increasing on the gap, so the minimum is at w0 = 0. The infinite-strip formula (E1 review, h = 1) gives .37123. So the wrap costs 4e-5 and only helps for smaller m1. The .37 is right, but its margin is .3%; the script's Monte Carlo error (.0017) does not resolve it. Quote these values.

**Step 5, accounting.** The rate is (c/2)(.37 m1), c = .37 c0: .0685 c0 m1 with their numbers, .0708 c0 m1 with exact ones. Printed .066 and .06 are both safe. The poly(t) factor and C_eps do not affect rates. -S_O' = int E e^{-tE} dnu gives no spectrum in (0, M). Uniqueness of the vacuum is used only to say that nothing else sits at E = 0.

**Constants depending on the mesh:** legitimate (L -> oo, then t -> oo, at fixed a). Only m and c0 have to be uniform.

## Counterexample attempts
- **Frustration-free Hamiltonians (Rokhsar-Kivelson, Glauber, "uncle" Hamiltonians, deformed toric code).** This is the serious class. h_z Omega = 0, so (EE) holds with m = oo, while many are gapless (arXiv 1210.6613, 2503.01977). They fail SPATIAL reflection positivity: with it, <theta h ; h> = 0 forces F(z) = 0 for all z away from O. They also have E ~ p^2, against Lemma L. So spatial reflection positivity is what carries the theorem. Say so in s.3 with this example. It also shows that the statement cannot hold for general lattice Hamiltonians.
- **Decoupled sectors:** <theta h ; h> adds with nonnegative terms, so a gapless factor is seen. If a factor's h has zero norm in direction 1, it does not move local operators.
- **Accidentally local or flat H** (sum of one-site Hamiltonians, one-site spectrum down to 0): reflection positive, (EE) with m = oo, gapless. Excluded only by (UV), so (UV) cannot be dropped. Same for glassy models with E(p) = 0 at all p.
- **Topological order:** gapped, or degenerate vacua / non-local sectors, which the vacuum sector of local operators does not see. The claim "whole vacuum sector" is right and must not be shortened to "full gap".
- **Goldstone modes:** antiferromagnet type (E ~ |p|, reflection positive) has a power law in <hh>, so (EE) fails. Ferromagnet (E ~ p^2) is not reflection positive.
- **Staggered order, soft modes at p = pi:** (UV) fails and T_1 >= 0 fails.
- **Ambiguity of h_z:** h_z + div J with J local and form bounded, reflection-compatible as in F4, is allowed. The theorem holds for each choice. (EE) for one choice gives M > 0, and then decay for every other, at a possibly different rate. So positivity does not depend on the choice, the value of m does. State that one good density is enough.

## (UV)
- By Lemma L, (UV) is equivalent, up to the constant, to a lattice light cone E >= c|p|_max. It is consistent with masslessness (free scalar; Maxwell, multi-photon states included since 2 sin(p/2) is subadditive).
- **F7 (required, wording).** It is not always weaker than a gap. At zero plaquette coupling (EE) holds with m = oo and the gap equals c0, so all the content is in (UV). Write: "not gap-strength where the gap is small in lattice units".
- Plausible for SU(2) near the continuum: glueball or multi-gluon states with total momentum >= pi/2 should cost order 1 in lattice units. It is nonperturbative and unproved. "Short-distance statement" is a fair description, not a reason why it is easy.
- Kogut-Susskind: E is in lattice time units, so "c0 uniform" includes the normalisation (speed of light) of H_g. Say it. It is a statement in infinite volume; torelons on a finite torus are not controlled and not needed.
- Optional strengthening, same proof: a bound E >= c1 for p_i in ANY fixed interval around pi implies (UV), with a constant depending on the interval. At fixed mesh this is a dichotomy: either the lowest energy is bounded below on every compact set of p_1 in (0, 2 pi), or it has infimum 0 on every momentum interval. This is a cleaner form of the hypothesis.

## F8, isotropic Wilson (s.3)
The sketch can be made to work: normalise by <T(u)>, note that T(u) is translation invariant, so momentum transfer and Lemma L for the undeformed T still apply, and that the subtraction <X>_u <l_z>_u only affects |q| <= eps. Still to prove: reflection positivity of T(u) for every u in (0,1). Link planes need nonnegative character coefficients c_j^u, which is clear. Site planes also need the fractional kernel to be pointwise positive; not checked. Link planes suffice for Step 1. (EE) for the defect family remains an extra hypothesis. Label C is right.

## Literature (short)
- Nachtergaele-Sims math-ph/0506030 and Hastings-Koma math-ph/0507008 prove gap => clustering. Nachtergaele-Sims state in the introduction that the converse fails in general (exponential decay, unique ground state, no gap). Cite this: E2 is a converse under spatial reflection positivity plus (UV), for one operator.
- Gosset-Huang 1509.06360: gap => decay for frustration-free models, not the converse.
- Closest to Lemma L in spirit: Borchers-Buchholz (1985) and Bros-Epstein hep-th/0204118 (shape of the energy-momentum spectrum from locality, continuum). No lattice version from a second transfer matrix was found.
- Not read in full, check before any novelty statement: Landau-Perez-Wreszinski, J. Stat. Phys. 26 (1981), "Energy gap, clustering, and the Goldstone theorem in statistical mechanics" (no abstract available).
- Status: "not found stated in a limited search".

## Required edits, in order
F1 (T_1 >= 0), F2 (shrink the strip), F3 (two reflection planes on the torus), F4 (reflection-symmetric density), F5 ((HB) uniform, or the proof above for Kogut-Susskind), F6 (meaning of h insertions), F7 (wording of (UV)). Then the label V, conditional on the listed hypotheses, is justified for both statements, with .38138 and .3712 as numerically evaluated constants.
