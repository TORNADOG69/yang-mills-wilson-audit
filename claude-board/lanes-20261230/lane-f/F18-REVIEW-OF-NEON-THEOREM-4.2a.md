# F18. Hostile pass on Neon's Theorem 4.2a (magnetic shear edge forces the gap)
Lane F, Dec 30 2026. Reviewed: gemini-continuum/track4-shear-spectral/PHASE2-BIJECTION-BRIDGE-AND-MAGNETIC-SHEAR-REDUCTION.md and reviews-alpha/REVIEW-track4-phase2.md at fork commit 2e1352e; sources #55 (25277d9), #64 (2ae57a9); our E1. The accepted continuum specification is taken as given and is not audited here.
**Verdict: the statement is right as a CONDITIONAL theorem. One step of the proof uses a hypothesis that #55/#64 do not supply; a shorter proof avoids it. It does not lower the target: the magnetic edge is positive exactly when the full gap is, and it is never larger than the shear edge of #64.**

## 1. What it says
q_mag = B13.B23, q_el = B10.B20, q = q_mag + q_el; [.] = class in the continuum degree-4 quotient. G_M(A) = "the vector made by A at height 1 has no energy in (0, M)". Claim: G_M([q_mag]) implies G_M(J_12), hence m >= m_12/2 >= m_mag/2.

## 2. The step that needs more than its sources give
The theorem assumes a "continuous SO(4)-equivariant degree-4 quotient map". Read as equivariance on raw labels, step 1 follows, but #55 and #64 do not provide that. Step 1 uses that [q_mag] = c_T J_12 + c_W W_12 with W_12 in the (2,0)+(0,2) multiplet, "exact 21-dimensional SO(4) representation". But the 21-dimensional representation acts on RAW lattice labels. The quotient map is covariant only under the signed permutation group; #64 says so explicitly ("This argument uses only the signed group on raw representatives. Continuous rotations act on the physical quotient").
So the raw SO(4) type of q_mag does not determine the SO(4) type of [q_mag]. The numerical checks (2.9e-14) verify the raw representation, not this point. The review marks the step as verified from #55/#64; that part is not.
**Repair (V, given #64 section 1).**
(a) #64's lemma: G_M(A) implies G_M(X A) for every generator X of SO(4) acting on quotient labels. With linearity, {A : G_M(A)} is a linear subspace invariant under so(4), and in a finite-dimensional multiplet space hence under all of SO(4). (#64 states the lemma for the stress multiplet; its proof works for any finite-dimensional rotation multiplet of quotient labels, theta_0-odd ones included. The signed and the continuous rotations must agree on the quotient, as #64 also assumes.)
(b) Let R be the rotation by 90 degrees in the (0,3) plane. It is a signed permutation (in #64's group D), so R[q_mag] = [R q_mag] = [q_el] (both terms are quadratic in index 0 or 3, so no sign appears).
(c) Therefore G_M([q_mag]) implies G_M([q_mag] + [q_el]) = G_M([q]), and [q] is a non-zero multiple of J_12 by #64. []
This needs no Weyl multiplet, no c_W, no anomalous dimensions and no second derivative.
**More (V).** The same argument works for any degree-4 label A whose signed-permutation translates have a combination equal to a non-zero multiple of a component of J: the electric part alone, or a single squared curvature component B_ab.B_ab (use determinant +1 signed permutations): (B13^2 + B10^2) - (B23^2 + B20^2) is a combination of translates and has the symmetry of J_11 - J_22, and the six squares contain that 3-dimensional representation of the axis permutations exactly once (C, referee), so its class is proportional to J_11 - J_22. That the factor is not zero has to be argued as #64 does for q; not written out here.

## 3. Weaker than the gap, or equivalent?
**Equivalent for positivity (V, same hypotheses):** m <= m_mag trivially, and m >= m_mag/2. So m_mag > 0 if and only if m > 0.
**Not easier than #64's shear:** G_M([q_mag]) implies G_M([q]), so **m_mag <= m_12**: a lower bound for the magnetic edge is at least as strong as the same bound for the shear edge. If [q_mag] has a second component w, m_mag is the minimum of the edges of the two parts (V: the invariant subspace contains both).
**"No electric correlator is needed"** is true and gives no saving. #64 already needs a single correlator. The time-0 edge is a statement about decay in Euclidean time, i.e. about the full Hamiltonian with its electric part; it is not a statement about the magnetic field on one time slice.
**On the lattice it is worse**, as their Theorem 4.2b says: q is multiplicity one, so its normalisation cancels in ratios; q_mag is not, so bare ratios of q_mag mix with q_el. So #64's q stays the better target.

## 4. Other statements checked
- Theorem 4.1 (bijection bridge): identities (4.3) to (4.7) re-derived by hand; correct for a smooth bijection of the interior with positive Jacobian. It is a lower bound on the innovation in terms of how much the forecast h itself moves under T, and no such bound is offered. Prop. 4.1b says this correctly.
- Theorem 4.2c: correct (parallelogram inequality plus the 0-3 swap). It bounds the numerator of the needed ratio only.
- Theorem 4.2b: the algebra is correct; the label PROVED covers only "if the two eigenvalues differ".
- Side remark in 4.1: "kappa_phi in [2,4]" is false (half of Barker is admissible with kappa = 1; the range is (0,4]). Nothing uses it.

## 5. Comparison with Lane E's E1
| | #55 / #64 | E1 | Neon 4.2a |
|---|---|---|---|
| input | edge of one component of J (or of q) | edge of the whole tensor T | edge of [q_mag] |
| output | m >= edge / 2 | M >= .23 edge | m >= edge / 2 |
| method | Ward identity + holomorphic bound with sqrt | Ward identity + harmonic measure | #64 plus one rotation |
| extra | ordered lattice test | version for power decay; null-atom test | none |
The factor 1/2 of #55 is better than E1's .23 and is sharp for the massive free field. I re-derived #55's estimate (its function sqrt(a^2 + z^2) on the strip-plus-half-planes region) and it holds. (One misprint there: the identity should read |a^2+z^2|^2 - (x^2+y^2-a^2)^2 = 4a^2x^2; the conclusion is unaffected.) So E1's constant is superseded by #55; E1's Theorem 2 and Proposition 3 are not.
All three reduce the gap to a statement of the same strength. None supplies a positive edge.

## Referee note
One fresh pass, Dec 30: verdict upheld; the wording of the objection, the squares example and the footnotes were corrected as above.
