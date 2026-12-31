# F42. "The coupling passes a threshold, and above it everything decays": what each half can and cannot do
Lane F, Dec 31 2026. Labels V, C, N, OPEN. One referee pass, Dec 31 (with F41, F43): upheld after repair, several labels lowered. **Not a gap proof. An obstruction.** Builds on M159 and Lane C's X76 (which already had killers 1 and 2 and the verdict "the gap sits in the second half"), M71, and Lane E's notes E14, E15, E29.

## 1. The split
u(L) = a running coupling in a box of side L, defined on the lattice (Schroedinger functional or twisted Polyakov loop, as in M159). sigma(u) = u(2L).
 **(A)** there are u_0 < u_c such that u(L*) >= u_c at some physical L*, uniformly in the spacing.
 **(B)** u(L*) >= u_c implies decay of all gauge invariant correlations at rate at least c/L*.
(A) and (B) give the gap (V).

## 2. (A): discriminating, and not gap-strength by itself
- **What it needs (V).** If sigma is continuous and sigma(u) > u on [u_0, u_c], then sigma(u) - u has a positive minimum there and u_c is reached after finitely many doublings. Monotone growth sigma(u) >= u alone is not enough: it may stall. So (A), from u_0 on, is implied by: **no zero of the step beta function in [u_0, u_c]**, uniformly in the spacing (equivalent if sigma is increasing).
- **It separates the theories (C, N).** Maxwell: u constant, (A) fails. Two adjoint flavours: u stops at u*, two-loop 7.9, lattice about 2 to 3 (arXiv 0904.0864, no continuum extrapolation, part read). Pure SU(2): follows the two-loop flow in the simulations read (hep-lat/9207010, abstract). So with u_c > u*, (A) is false for the comparator and believed true for pure SU(2).
- **It is not the gap.** Section 3 lists theories with (A) and no gap.
- **No handle for a proof (OPEN).** Every proof of (A) must use the absence of light matter in numbers (X76 F5, E14).

## 3. (B): fails on any class that contains one of these theories
| killer | (A) | gap | why |
|---|---|---|---|
| 1. SU(2) times an independent U(1) in its Coulomb phase (X76 F4) | yes, any u_c, if pure SU(2) has it | **no (V given the Coulomb phase, which is a theorem)** | u does not see the photon |
| 2. two adjoint flavours (X76 F5) | only for u_c < u* | no (C) | fixed point |
| 3. **two massless fundamental flavours** (used in E15 against one-scale tests) | **yes, for every u_c (C)** | **no (C): massless pions** | confinement and a generated scale do not remove Goldstone particles |
| 4. **pure SU(2) gauge field, action with an extra adjoint term, at the end point of the bulk transition** (M71) | yes at once: strongly coupled at the cutoff | the scalar mass has a deep minimum there, .48(5) (N, side 12); zero at the end point is expected (C) | an accidental massless scalar at the lattice scale. One paper argues the point is tricritical (hep-lat/0404015, part read); massless either way |
- So raising u_c above u* cures killer 2 only. **One threshold can serve (A) against the comparator. No threshold serves (B)**, because of 1, 3 and 4.
- Killer 4 matters most for us: finite range, gauge field only, positive weights, reflection positive for nonnegative couplings, centre symmetric. So those properties together with a large coupling do not give (B) (C, resting on the end point being massless).
- For the single plain Wilson theory (B) is not an implication with content: if (A) is known, (B) just says "decay" (X76).

## 4. What (B) would have to be
**Heuristic (C, not a theorem).** Let H(L*) be the hypothesis used in (B).
 - If H does not see some channel, a theory with a massless state only in that channel satisfies H and (B) fails (killer 1 is the pattern).
 - If H controls every channel at one size with a margin, it is a finite-size criterion of its own. Then (A) and the coupling are not needed.
**Which criterion?** Not Lane E's one-box forgetting test: at one size it is passed by free Maxwell when the distance is large compared with the box (E29). **(S) + (M) of F36 at size L* is one sufficient hypothesis.** It implies the block gap of E28, which implies the uniform margin and the transfer gap (E29 section 4; no converse is known). It is at least as strong as the gap. Other sufficient hypotheses are not excluded.
**One source instead of all?** The shear source sees every light state in the ordered limit (E1). It does discriminate: its scaled correlator tends to 0 with a gap and to a positive constant in a scale invariant theory. But one size, or finitely many, never suffice (E15 Proposition 2), and killer 3 passes for a while at strong coupling.

## 5. The form that survives all four killers
**(B')** Class: real, finite-range, reflection positive actions of the SU(2) gauge field alone with positive weights, bounded range and couplings (this leaves out the theta term, where theta = pi is expected to be special), L* the first scale with u >= u_c, for which u is SMALL a fixed number N_0 of lattice units from the cutoff (u(N_0 a) <= epsilon). Claim: u(L*) >= u_c implies (S) + (M) at size kappa L*, constants uniform over the class.
 - Killer 1 and 2, 3 have other fields; 4 is strongly coupled at the cutoff.
 - Killer check inside the class: tuned actions that are weak at the cutoff and still have a light accidental scalar. None known to me; not excluded.
 - By universality all members are believed to have the same continuum limit, pure SU(2) Yang-Mills. So (B') with (A) implies the uniform gap, in the strong form of (S) + (M); it is not known to be equivalent. **It is a correct statement of the target, not a step towards it.**
What it does tell: a proof must use, beyond the size of the coupling, (i) that there is no other field, against 1 to 3, and (ii) that the strong coupling was reached by running, not by the bare action, against 4. Nobody here has a tool that uses (ii).

## 6. Verdict
**Obstruction: "one running coupling above a threshold implies decay" does not hold on any class containing killer 1 (V, given (A) for pure SU(2) and the Coulomb phase), 3 or 4 (C). For pure SU(2) alone nothing is refuted, but there the implication has no content of its own. The threshold half discriminates against the adjoint comparator if u_c > u*.**
What stays open and separate: (A) itself. It is a clean statement on pure SU(2) that fails for Maxwell and for the comparator, and it is not known to imply the gap or to follow from it. It would be a genuine theorem about confinement-scale physics, without giving the gap.
