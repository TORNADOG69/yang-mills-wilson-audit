# Review of E23 (hostile referee, Dec 30)
**Verdict: keep, after corrections.** The arithmetic, the signs and the exact identity hold. The main sentence ("a shift bound ... contains the gap") is wrong as written and is contradicted by the note's own pion row. Proposition 3 is close to circular. So the no-go is a heuristic, not a theorem, and "closed" is too strong.

## A. What holds
1. Section 1 signs. c = t^8 S gives M = ln c(t) - ln c(2t) = -ln[256 S(2t)/S(t)]. beta falls with t and c1 < 0, so Phi rises with beta, R > 0 and M > 0. x = 1/(4 pi^2 beta). d beta/d ln t = -11/(3 pi^2), so .2575 per doubling. R = -c1/(4 pi^2 beta^2) = .1126/beta^2. The sum telescopes to .1126/beta1. All re-derived, given E19's c1.
2. Proposition 1, and the covariance split in Proposition 2.
3. Section 3: every b0, b1, c1, x*, beta* and margin recomputed and right (b0 = 22/3, 6, 2/3, 2; b1 = 45.3, 29, -36.3, -40). All response signs are right. In QED shift and response are both reversed, so M > 0: right.
4. Section 4: dM/db = A_b(n) - A_b(2n), so the identity and its sign are right. A factor Z(b) in the shear cancels in A_b(2n) - A_b(n).

## B. What is wrong, most serious first
**B1. The shift bound does not contain the gap; shift bound + CLASS + LOC does.** The shift bound only says that beta_s is reached after finitely many steps. Finitely many doublings give a finite margin (S > 0), so by itself it gives neither the gap nor DECAY. All decay comes from CLASS and LOC. The pion theory in section 3 is, as the note says, believed to satisfy the shift bound and has no gap. So "at least as strong as the gap" is false for the shift bound alone. "Stronger than DECAY" is also too much: E20 itself warns that DECAY may be equivalent to the gap in field theory.
Replace the paragraph after Proposition 2 by:
> "The shift bound down to beta_s **together with CLASS and LOC** implies a gap, and hence DECAY. The shift bound alone implies neither: it gives finitely many doublings and so a finite margin, and the theory with pions is believed to satisfy it without a gap. In this route the decay comes from CLASS and LOC; the shift bound only brings the flow to where CLASS applies. The three inputs together are at least as strong as the gap and as DECAY; whether they are strictly stronger is not shown."

**B2. Proposition 3 is nearly circular in one theory, so the no-go is heuristic.** If beta(t) is strictly monotone, (ONE) holds for any c(t) whatever: put Phi = c o beta^{-1}. Then "Phi has a positive lower bound on the values visited" is the same statement as "c(t) is bounded below along the flow", which is the failure of DECAY. The content is only in a further assumption: Phi is a function fixed in advance, continuous and positive at the limit point beta* too. That is assumed, not proved.
- Continuity and monotonicity are not needed for the stated implication, but then the sum need not have a limit. The partial sums are ln Phi(beta_0) - ln Phi(beta_J), bounded above, and that already excludes DECAY. The lower bound must hold on all values visited; a non-monotone flow can leave [beta_s, beta_0] at the top.
- Phi -> 0 at a finite beta* means a fixed point only if the flow is autonomous in one coupling. In the true flow the plaquette coefficient can converge while other couplings still run.
- Dropping (ONE) really matters. SU(2) with a doublet Higgs field at weak gauge coupling is expected to be gapped (C), so it has DECAY although the gauge coupling never becomes strong. A second parameter does the work. For pure SU(2) no second relevant parameter is expected, but nothing here proves that the other terms of the blocked action are harmless.
Replace Proposition 3 by:
> "**Proposition 3 (V under (ONE+)).** (ONE+): c(2^j t0) = Phi(beta_j) with Phi bounded below by a positive number on a set containing every beta_j. Then sum_{j<J} M_j = ln Phi(beta_0) - ln Phi(beta_J) is bounded above and DECAY fails. (For a monotone flow in a single theory this hypothesis is only a restatement of 'c does not tend to 0'. It says something if Phi is known independently, for example continuous and positive at the limit of the flow. We assume that; we do not prove it.)"

**B3. The dichotomy is not exhaustive.** Missing case: the flow gets below beta_s but CLASS or LOC is not available (pions, or simply not proved). Then neither the gap nor DECAY follows. "There is no shift bound that gives DECAY and is weaker than the gap" is not shown.
Replace the Conclusion by:
> "**Conclusion (heuristic, C).** In a one-coupling picture with Phi continuous and positive at every coupling above beta_s: if the flow stays above beta_s, DECAY fails. If it goes below beta_s and CLASS and LOC hold, there is a gap. If it goes below beta_s without them, nothing follows. So in this picture I see no way for a shift bound to give DECAY without an input that already gives the gap. This is not a proof that no such way exists: the true flow has infinitely many couplings, and (ONE) is not known to hold even approximately at middle couplings."

**B4. Proposition 2: quantifiers missing.**
- LOC must say for which block fields V and with which uniformity. If it is asked for every V, it is the condition that fails in the known pathologies of block-spin maps (van Enter, Fernandez, Sokal; from memory), and it can fail although the original theory has a gap. "For almost every V with integrable constants" is enough for the first term of the proof.
- LOC for the J-fold map from weak bare coupling covers all the middle couplings. That is a large part of the problem, not a side input. The hypotheses can be met at J = 0 (strong bare coupling); no example from weak bare coupling is known. Say so.
- For a gap in physical units c, m_s and m_LOC must not depend on the bare coupling or on J.
- J <= log_2(1/(a Lambda)) + C does **not** follow from s_j >= b with b < .2575. Then J may exceed it by an amount proportional to beta_0, and only a gap at fixed mesh follows. It needs s_j >= the two-loop value minus a summable error.
Add after Proposition 2:
> "c, m_s and m_LOC must be uniform in J and in the bare coupling. The bound on J needs the shift to two-loop accuracy up to a summable error; a constant b below .2575 gives a lattice gap only. No example of LOC from weak bare coupling is known."

**B5. Section 4, the DECAY line is wrong.** M_{beta_s}(n) is not m n up to a harmless error. For S ~ n^{-3/2} e^{-mn} it is m n - 4.5. So "integral <= m(beta_s) n - 1/j" allows M = -4.5 + 1/j at every doubling and does not give DECAY. Replace by:
> "DECAY along n = 2^j at that mesh asks for less, for example that the integral is at most M_{beta_s}(n) - 1/j, with the full M_{beta_s}(n) and not only its leading term m(beta_s) n."

**B6. Section 4, "exactly" and "the lattice gap".**
- The derivative formula is exact on a finite torus. In infinite volume, exchanging d/db with the volume limit needs summable covariances for every b in [beta_s, beta], which is not known in the middle. On a fixed torus the large-n statements make no sense. Order needed: identity on the torus, then volume to infinity for the integrated form.
- M_{beta_s}(n) = m n + o(n) is automatic (positive measure). O(ln n) needs a statement about the one-particle state. Write o(n), or cite one.
- -n dm/db assumes that m is differentiable and that limits can be exchanged. It is not needed: the integral equals (m(beta_s) - m(beta)) n + o(n).
- m is the lowest energy seen by the shear, not the gap of the theory. The full gap needs E1.
- The shear's smearing must be fixed in lattice units. If it is fixed in physical units, S_b depends on b through the source as well.
- The DECAY of E21 takes the mesh limit first. A fixed-mesh DECAY is another statement.
- "d ln xi/d beta <= asymptotic + summable" is sufficient for delta ~ a(beta). Only its integrated form is equivalent.
Replacement:
> "On a finite torus, exactly, M_beta(n) = M_{beta_s}(n) - int [A_b(2n) - A_b(n)] db. The integrated identity passes to infinite volume where the correlators converge. There the integral is (m(beta_s) - m(beta)) n + o(n), m = the lowest energy in the shear channel. So a bound by (m(beta_s) - delta) n for all large n gives m(beta) >= delta, and m(beta) >= delta gives the bound up to o(n): this is the lattice gap of the shear channel again (full gap: add E1)."

**B7. Section 1.**
- "can never give DECAY" is right, but for a simpler reason that needs neither (ONE) nor c1: from a fixed physical t0 only finitely many doublings lie above beta1, and finitely many doublings give a finite sum. DECAY is a statement about the tail. Use that argument; the number .1126/beta1 is then only an illustration. The one possible exception, a flow that stays above beta1 for ever, is Proposition 3's case.
> "From a fixed t0 only finitely many doublings lie above beta1 if the flow passes beta1, and each has a finite margin. So no accuracy in that region can give DECAY. In perturbation theory the total is .1126/beta1."
- The numbers depend on the scheme. The Wilson bare coupling and the MS-bar coupling at scale 1/a differ by about 1.1 in beta (Lambda ratio 19.8, from memory), so "2.4" read as a Wilson coupling gives about .09, not .047. Say "in a continuum scheme; a factor 2 uncertain at 2.4".
- (ONE) already fails for the registered smeared shear in free Maxwell: E21's 256 rho = .971, .993 at t = 4, 8 is a margin of .029, .007 from smearing alone, as large as the whole .028 above beta1 = 4. State (ONE) for t much larger than the smearing radius.
- "R is, up to the normalisation of the shear, the sum over plaquettes" also misses a Jacobian: A_b(n) = d ln Z/db + R(beta_eff(n)) d beta_eff(n)/db. The last factor is 1 at one loop only, and the relation assumes scaling (E20 section 1 says so).

**B8. Section 3 table.**
- Two adjoint flavours. "in the middle: the flow stops" is an expectation. At two loops alpha* = .63, above the usual ladder estimate pi/6 = .52 for chiral symmetry breaking, so perturbation theory does not decide. Lattice studies favour a fixed point (from memory; I would say about 90 percent, not proved). If chiral symmetry breaks instead, there are massless Goldstone bosons, DECAY still fails, but the failure moves to CLASS/LOC as in the pion row. Replace the cell by:
> "believed: in the middle, the flow stops (favoured by lattice studies, not proved; if chiral symmetry breaks instead, it fails in CLASS and LOC as for pions)"
- Ten fundamental flavours: alpha* = .23 against a ladder threshold of 1.4. The fixed point is much safer; "believed" is still the right word.
- Pion row: "finite" is right given chiral symmetry breaking, but not small. Counting free fields (SU(2) with 2 flavours has 5 Goldstone bosons, taken with the conformal stress) gives about ln 12 = 2.5. Worth adding: a finite margin can be large, so its size is no evidence.
- "A shift bound for weak coupling only does not even separate pure SU(2) from two adjoint flavours" is true of the sign, not of the value (.2575 against .070), and the response has the opposite sign. Write: "The **sign** of the weak-coupling shift does not separate ...; its value does, but says nothing about the infrared."
- "massless quarks make the action nonlocal" holds after the quarks are integrated out. With the quarks kept, the action can be local and what fails is decay.

**B9. Section 5.** "closed" is not earned. Replace the first bullet by:
> "I found no way to use a coupling-shift bound for DECAY that is easier than the gap. In a one-coupling picture there is a heuristic reason (section 2); it is not a no-go theorem. Together with CLASS and LOC a shift bound down to strong coupling remains a sound route to the gap itself."
In the second bullet add "(perturbative estimate under (ONE))" after ".1126/beta1". The last bullet is fine.

## C. Not verified
- E19's c1 and its two sources; I took -40/9 and the matter term as given.
- Phase structure of the theories with matter, the ratio 19.8, the ladder estimate and the Higgs example: from memory, no source opened.
- Whether LOC holds for Lane F's map beyond good block fields. F27's opening claims one step near good fields only. I read about the first half of F27 and did not check its proof.
- check_e23.py runs and reproduces the printed numbers. It checks sections 1 and 3 only; nothing in it tests Propositions 1 to 3 or section 4.
