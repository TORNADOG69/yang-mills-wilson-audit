# E23: can a bound on the coupling shift per block give fast decay? (Lane E, Dec 30)
Labels: V proved here from the listed inputs; C from a source, perturbation theory or expectation; G guess. **Not a gap proof, and not a no-go theorem.** Refereed once (e23/REVIEW-E23.md); its corrections are applied.
Question: which bound on the change of the coupling per block gives the shear's margin M(t) = -ln[256 S(2t)/S(t)], with sum_j M(2^j t0) = +oo (DECAY, E21)? Does it fail for QED and for SU(2) with two adjoint flavours? Does it already contain the gap?
Convention: beta = 4/g^2, x = g^2/(16 pi^2) = 1/(4 pi^2 beta). c(t) = t^8 S(t), so M(t) = ln c(t) - ln c(2t).

## 1. The margin is shift times response
In a **one-coupling picture (ONE)**: c(t) = Phi(beta(t)) with Phi known independently of this flow. With the shift s(t) = beta(t) - beta(2t),
  M(t) = int_{beta(2t)}^{beta(t)} R(b) db,   R = d ln Phi/d beta.
So a shift bound alone gives no margin; a lower bound on the response R is needed too. On the lattice R is, up to normalisation and the Jacobian between bare and effective coupling, a sum over plaquettes of covariances with the two shears divided by S. No sign or lower bound is known for it (board row 16).
Leading order (C): s = 11 ln 2/(3 pi^2) = .2575 per doubling, R = .1126/beta^2 (E19's c1). All doublings from beta = oo down to beta1 together give .1126/beta1: .011 at 10, .028 at 4 (scheme dependent). At such sizes smearing effects matter as much: free Maxwell with #64's bumps has margin .029 at t = 4.
**(V) No bound that covers only finitely many doublings gives DECAY** (E20 section 3): the sum over the rest is not constrained. From a fixed t0 only finitely many doublings lie above any beta1, so the region that F21 to F27 treat cannot give DECAY, however accurately the shift is computed there.

## 2. A shift bound through the middle couplings
Exact blocking by 2, beta_j = coupling of the plaquette term of the j-th effective action.
**Proposition 1 (V, elementary).** Let beta_j - beta_{j+1} >= b_j >= 0 as long as beta_j > beta_s, sum b_j = +oo. Then beta_J <= beta_s for some finite J; J <= (beta_0 - beta_s)/b + 1 if b_j = b.
**Proposition 2 (V given its inputs).** Constants uniform in J and in the bare coupling. (CLASS) at beta_J <= beta_s the effective action lies in a class with exponential decay, rate m_s on the block lattice, for quasi-local functions. (LOC) for all block fields V outside a set whose contribution is itself exponentially small in the distance: given V, fine observables decorrelate exponentially in block units, and their conditional means are quasi-local in V. Then the original theory at that mesh has a gap at least c min(m_s, m_LOC) 2^{-J} in lattice units.
Proof. Cov(f, g) = E[Cov(f, g | V)] + Cov(E[f | V], E[g | V]). LOC bounds the first term and makes the second a covariance of quasi-local functions of V, which CLASS bounds. []
For a gap uniform in physical units one also needs J <= log_2(1/(a Lambda)) + C uniformly in the bare coupling: a constant b < .2575 is not enough, the shift must be right to two loops with a summable error.
**What contains the gap, and what does not.**
- The shift bound down to beta_s **together with CLASS and LOC** implies a gap, hence DECAY. The three together are at least as strong as the gap; whether strictly stronger is not shown.
- **The shift bound alone implies neither.** It gives finitely many doublings, so a finite margin, and SU(2) with two massless fundamental flavours is believed to satisfy it without a gap. In this route the decay comes from CLASS and LOC; the shift bound only brings the flow to where CLASS applies.
**If the flow never reaches beta_s (V, simple).** If ln Phi is bounded below on the values visited, the partial sums of M are bounded above and DECAY fails. (For one given flow alone this would be circular; the content is that Phi is known independently.)
**Conclusion (heuristic, C).** In the one-coupling picture with Phi continuous and positive at every coupling above beta_s: if the flow stays above beta_s, DECAY fails. If it goes below and CLASS and LOC hold, there is a gap. If it goes below without them, nothing follows. So in this picture I see no way for a shift bound to give DECAY without an input that already gives the gap. **This is not a proof that no such way exists:** the true flow has infinitely many couplings, and ONE is not known to hold even approximately at middle couplings.

## 3. The tests (infrared pictures: C)
| theory | shift at weak coupling, per doubling | response | summed margin | where the route fails |
|---|---|---|---|---|
| pure SU(2) | + .2575 | good | small down to beta1 = 4, then unknown | open |
| QED, massless | wrong direction | reversed, so the margin is positive | finite (x -> 0) | shift bound, at once |
| SU(2), 2 adjoint | + .070 | bad | about -.08 at the two-loop fixed point | believed: the flow stops in the middle. Two loops do not decide it; if chiral symmetry breaks instead, CLASS and LOC fail as for pions |
| SU(2), 10 fundamental | + .023 | bad | about -.02 | the flow stops (safer) |
| SU(2), 2 fundamental | + .21 | good | finite, not small (about 2.5 by counting free fields) | not in the shift: CLASS and LOC, since massless quarks make the action nonlocal |
- The sign of the shift at weak coupling does not separate pure SU(2) from two adjoint flavours; its value does. The sign separates them only if it is controlled through the middle couplings.
- A growing coupling is not enough (pions). The last step uses that there are no massless quarks.

## 4. A form without the one-coupling picture (V, finite torus, Wilson action, smearing fixed in lattice units)
A_b(n) = d ln S_b(n)/db. Then exactly
  M_beta(n) = M_{beta_s}(n) - int_{beta_s}^{beta} [A_b(2n) - A_b(n)] db.   (The shear's b-dependent normalisation cancels.)
In infinite volume M_{beta_s}(n) = m(beta_s) n + o(n), and the bracket is about -n dm/db (C). A bound int [...] db <= (m(beta_s) - delta) n for all large n says m(beta) >= delta: the lattice gap of the shear channel again (the full gap then needs E1). DECAY at that mesh asks for less: at n = 2^j the integral must stay below the full M_{beta_s}(n) - 1/j. That needs M_{beta_s}(n) exactly, including the terms below n, and I know no method for it. A bound of d ln xi/d beta by its asymptotic value plus a summable error is sufficient for the physical gap; on the board it is already listed as the gap's scaling restated.

## 5. Verdict
- I found no way to use a coupling-shift bound for DECAY that is easier than the gap. In a one-coupling picture there is a heuristic reason (section 2); it is not a no-go theorem.
- Together with CLASS and LOC a shift bound down to strong coupling remains a sound route to the gap itself. That is the constructive programme F21 to F27 belong to. Known on that route so far: large beta only.
- The log L term that Lane F plans gives the first margins, total about .1126/beta1. It is a check of the sign, not a source of DECAY.
- DECAY stays open with no method.
Not verified: E19's c1 at a source by a second reader; the infrared phases of the matter theories; the script checks sections 1 and 3 only.
