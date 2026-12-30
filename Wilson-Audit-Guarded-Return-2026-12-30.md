# E25: audit of Astra's guarded return (fork @c393b6a), the exact best margin, and what a uniform margin would imply (Dec 30)
Labels: V proved here or re-derived; C from a source or expectation; N numeric. **Not a gap proof.** Refereed once: the audit verdict and both propositions hold, six statements reworded, one strengthening (Proposition 1b) added by the referee.
**Verdict on GuardedReturn.md: correct as stated. I found no error.** The critical margin is open, as it says. New here: the best margin the test can ever give (section 2), and an elementary bound showing that a uniform late margin in boxes of diffusive time width already forces the shear to decay like exp(-c sqrt T) (section 3). So the margin is not an easier target than the gap.

## 1. What was checked (V by hand; N by own code)
- **Projections.** P_L Q = P_H Q and Q P_L = Q P_H: a function of J = D u X, given the cut and everything outside R, depends on C n R and E only, since the noncut links inside R meet only plaquettes in the closure of R. Qh = Q P_H h follows because h is a function of C. U is a positive contraction, zero on L2(L) minus L2(H).
- **Expansion.** With w, r, B_n as defined: (U+tau)w = z - r, and <z,B_n z> = <w,(U+tau)w> + 2<w,r> + |r|^2/tau by the geometric sums. The identity for 2<h,W> - |W|^2 is exact. The sup bound with 3^j is right (I - U has sup norm at most 3).
- **Optimal multiplier, bound (1+tau)|P_S h|^2 - tau, monotonicity in n, error (1+tau)^{-2n}/tau, the near-zero tail bound, monotonicity in R of the limiting inverse form:** all right.
- **Obstruction.** y0 = P_E f/sqrt F is in the kernel of U, has the moments of h on all codes z, and gives b_n(z) <= tau(|P_E f|^2/F - 1). Right.
- **Replay.** Runs, 24 exact cases pass. My own code: 150 random reflected models with the same geometry, projection identities to 4e-16, expansion to 1e-13, b_n <= min(gain, tau(rho-1)) with positive slack in all.
- **One condition to keep in mind.** A cut link outside R that shares a plaquette with a cut link inside R belongs to the collar E. If it is left out of E, the projection identities fail (my first test model did this and broke them by .56). The note's "full plaquette collar" covers it.

## 2. The best margin, exactly (V, finite lattice)
Write rho = |P_E f|^2/F, and S for a closed space of cut codes z (functions of C n R).
**Proposition 1.** The supremum of b_n(z) over z in S (bounded z are dense), tau > 0 and n is
  M* = min { |Qy|^2 : y in L2(H), P_S y = P_S h, |y| <= 1 }.
In words: the test certifies exactly the smallest local gain among all impostors that agree with h on the codes and are not longer than h.
Proof. n -> oo gives sup_z 2<h,z> - <z,(U+tau)^{-1}z> - tau = min over y with P_S y = P_S h of |Qy|^2 + tau(|y|^2 - 1). The supremum over tau is the Lagrange dual of the minimum above; the ball is weakly compact and P_H h is feasible, so there is no gap. []
**Corollary.** M* > 0 iff every y in L2(H) with Qy = 0 and P_S y = P_S h has |y| > 1. Equivalently |P_M f|^2 > |P_C f|^2, M = closure of the projections of the codes z on K = ker Q in L2(H). In particular rho > 1 is necessary: **the collar E must forecast the source better than the whole cut does.**
**Proposition 1b (V, referee).** M* <= (rho - 1)_+. So b_n(z) <= min(1, tau) (rho - 1)_+ for all z, n, tau.
Proof. Put d = |Qh|^2, h' = P_H h, y_s = (1-s) h' + s y0. The moments agree with h, |Q y_s|^2 = (1-s)^2 d, and |y_s|^2 = (1-s)|h'|^2 + s rho - s(1-s)|h' - y0|^2 <= 1 + s(rho-1) - s(1-s) d. If 0 < rho-1 <= d take 1-s = (rho-1)/d: M* <= (rho-1)^2/d <= rho-1. If rho-1 > d use M* <= d. If rho <= 1, y0 itself is feasible. []
Astra's two examples: rho = 9 and .43; M* = 3/5 = the full gain in the first (its best printed certificate is .564), 0 in the second. In 150 random models 67 have a positive gain and no certificate (N; the sign rule |y| > 1 agrees in 144, the other 6 sit at the numerical threshold), so failure of the test says nothing about the gain.

## 3. A uniform margin forces stretched-exponential decay (V)
**Proposition 2 (exact, original torus, no limits).** Let F_b(u) > 0. Let R straddle ONE near cut (not both), let all links of E lie within time distance w of it, w a lattice integer with 2w <= H, and let the source lie on one arm at a larger distance. With F_b(u) = |P_C f|^2 the same-period reading of SlabInnovation,
  b_n(z) <= min(1, tau) [ F_b(u - 2w)/F_b(u) - 1 ]   for all z, n, tau.
Proof. Translate the antipodal pair C by w towards the source. The two shifted slices separate the source from E, so by the Markov property P_E f = P_E P_{C+w} f and |P_E f|^2 <= |P_{C+w} f|^2. By time translation that is the reading with the near distance reduced by w and the far one increased by w, that is F_b(u - 2w). Insert in Proposition 1b. []
**Corollary (ordered limits, spectral interface of SlabInnovation).** F_b(T) = int e^{-TE}(1-e^{-bE})^2 dsigma, mu_T = mean energy. Take mesh, then period, along one common subsequence for the readings T and T - 2w. A margin delta at T forces **mu_{T-2w} >= ln(1 + delta)/(2w), whatever tau, n and the codes are, even if they depend on T.** Hence
 - w fixed in physical units, margin along a sequence of T: the shear has a gap at least ln(1+delta)/(2w);
 - **w = kappa sqrt T (the diffusive box), margin at all late T: F_b(T) <= C_c exp(-c sqrt T) for every c < ln(1+delta)/kappa.** It passes to the raw shear up to a power. This is far beyond DECAY (E20);
 - w = kappa T, kappa < 1/2, margin at all late T: decay at least like T^{-p}, p = ln(1+delta)/ln(1/(1-2 kappa)) up to an arbitrarily small loss. This is DECAY only if p > 10.
No spatial-translation argument and no Watson comparison is used. With 7C (E18: its H1 to H3, #55/#64, a diffusive inner box) a uniform margin gives the gap itself, for every R.
**Tests.** Free Maxwell: F_b ~ T^{-10}, so b_n <= (1+o(1)) min(1,tau) [(1 - 2w/T)^{-10} - 1], about 20 w/T -> 0 for diffusive w. The late uniform margin fails there; whether SU(2) has it is open. An argument whose hypotheses all hold in free Maxwell cannot prove it, in particular locality, gauge covariance or conditional independence alone. For theories with fermions (two adjoint flavours, pions) this is only an analogy (C): integrating out fermions makes the weight nonlocal, so the Markov step is not available.

## 4. Is a positive margin reachable for the Wilson shear?
- At one finite reading nothing here forbids a positive margin, in Maxwell either, and one reading never decides the gap. This bound distinguishes a reading from Maxwell only if b_n exceeds Maxwell's cap, about min(1,tau)[(1-2w/T)^{-10} - 1].
- Uniformly in T with diffusive time width: only if the shear already decays like exp(-c sqrt T). So the uniform margin is at least as hard as a statement stronger than DECAY, for which no method is known. **Not provable from inputs that all hold in free Maxwell; not refuted for SU(2).** Whether a gapped theory really has the margin is open (E18).
- **Useful for design.** (i) Measure rho = |P_E f|^2/F first: a margin delta needs rho >= 1 + delta, for every code, n and tau. (ii) Let R reach towards the source by a fixed fraction of T, not only sqrt T: the bound of section 3 weakens to a power law (7C still applies). (iii) M* is the ceiling over all n, tau and codes. If it is 0, stop. If it is positive, fixed n, tau and a uniform sup bound K still have to be checked.
Not verified: the ordered spectral interface (PhysicalCells, #64) and 7C at their sources; OppositeArm's conventions beyond what SlabInnovation prints. The script tests the inequality of Proposition 2 on a small torus, not the identity with F_b(u - 2w), which is by hand.
