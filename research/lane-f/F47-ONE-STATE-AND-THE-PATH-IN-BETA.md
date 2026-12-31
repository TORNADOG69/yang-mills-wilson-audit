# F47. The one state we care about: which inputs special to SU(2) could give its gap
Lane F, Dec 31 2026. Labels V, C, OPEN. Not a gap proof, no runs. State: periodic tori and their limits only.
Used and not repeated: M10, M68, M112 (no monotonicity closes the seed), M157 to M159, M227, E7 (analyticity in beta), the electric sum rule of Dec 10, F42, F45, F46, conditional Theorem B (B1).

**Verdict.** Two of the three inputs fail. **The path in beta from the proved strong-coupling region survives.** It leads to one precise lemma, a speed limit (section 3). If the lemma holds with any locally bounded constant, there is a lattice gap at every beta. If it holds with the asymptotic freedom rate, there is a gap in physical units. The lemma is OPEN and stronger than its conclusion (sufficient; necessity not known). What is new is its form: one state, one derivative in beta, only torus plaquette averages.

## 1. The rule for a useful input
F45's examples are (exact Wilson links) x (rare slow chain). So a property of the links alone cannot give a gap of that enlarged theory (V). It may still give the gap of the state of the links, which is what we want. A useful input must fail for the end point of the mixed action, which has SU(2) links only (C: that it is critical), and it must not rest on properties that the enlarged theory shares.

## 2. The three inputs
| input | what it gives for the torus state | Wilson x chain | end point | two massless flavours | adjoint comparator | verdict |
|---|---|---|---|---|---|---|
| **centre symmetry and its order parameter** (area law, flux free energy) | control of states with centre charge only | has it | has it (C) | broken by quarks | has it | fails: neutral states are not touched; closed before (Coulomb factor) |
| **chessboard, reflection positivity, correlation inequalities** | bounds on averages, not on truncated correlations (M10) | has it | has it: for beta, beta_A >= 0 the same positivity, the same positive character coefficients | - | - | fails alone: **an inequality that holds for all actions with beta, beta_A >= 0 cannot give a gap without a numerical input on the Wilson state** (V as logic, given the critical end point; Theorem B plus a seed is the example with such an input). GKS-II fails for SU(2) (M8) |
| **path in beta from strong coupling** | start: gap for small beta (V). Then the gap can close only if something moves fast | start fails: gapless at every beta | start holds, the speed limit fails at the end point | start or speed limit fails, depending on the lattice fermions (C) | start or speed limit fails, depending on the lattice fermions (C) | **survives** |
That gapless theories fail it is automatic from Theorem 1 and is no evidence for it. The speed limit alone does not exclude Wilson x chain (the chain leaves I_n unchanged and raises z); the start does. The path is the only one of the three in which the action enters as a family. This is where "strong gradually" can be said.

## 3. The speed limit
Seed quantity (M112, Theorem B): z(n, beta) = 2 log Z(n x (2n)^3) - log Z((2n)^4), Wilson weight e^(beta S). z > 0 for beta > 0. One n with z <= .022 gives a transfer gap at least .055/(n + 1), all larger volumes included (Theorem B (i)).
Exact derivative (M112): **dz/dbeta = I_n(beta) := 2 <S>_(n x (2n)^3) - <S>_((2n)^4),** the excess of the plaquette sum on the short torus.
Write w = log(1/z).
**Lemma to prove (SPEED).** There are n_0, C, theta in (0, 1] and a function kappa(beta) >= kappa_0 > 0 such that for some beta_0 in the cluster expansion region and all beta >= beta_0, n >= n_0 with z(n, beta) <= .022:
 **I_n(beta) <= [ kappa(beta) + C w^(-theta) ] z w.**
**Theorem 1 (V, given SPEED).** Put A(beta) = integral of kappa from beta_0 to beta. Then for every beta >= beta_0 the infinite-volume torus state has a gap m(beta) >= c e^(-A(beta)), in lattice units.
 (i) kappa only locally bounded: a gap at every beta.
 (ii) **A(beta) <= (3 pi^2/11) beta - (51/121) log beta + const: a gap m >= c' Lambda, uniform in the lattice spacing.**
*Proof.* w' = -I_n/z >= -kappa w - C w^(1 - theta). So u = w^theta has u' >= -theta kappa u - theta C, and
 u(beta) >= e^(-theta A(beta)) u(beta_0) - C/kappa_0, as long as z <= .022. At beta_0 small the cluster expansion gives w(n, beta_0) >= m_0 n/2 for large n. So n = C' e^(A(beta)) keeps w >= log(1/.022) on all of [beta_0, beta] (the lower bound is decreasing in beta, so the condition z <= .022 is never lost on the way). Theorem B (i). []
**Why the form z log(1/z).** z is about the total weight of the excited states, sum of e^(-n E). Its derivative is n times the thermal sum of dE/dbeta. If every state obeys |dE/dbeta| <= kappa E, then I_n/z is at most kappa times (n <E>), and n <E> = w + log 2 + entropy of the thermal excited state + O(z). The entropy is of order log w for a dilute gas of particles. So SPEED says: **no light state carries a larger plaquette excess, measured against the vacuum, than kappa times its energy.** (Michael's sum rule. The Dec 10 note has the first version of this speed limit, for single levels of the Hamiltonian; it also shows, given asymptotic scaling, that a rate uniform in log beta is impossible, which is why kappa here is per unit of beta.)
**Not concluded:** existence of a continuum limit. "Physical units" means units of the two-loop Lambda(beta) (F48 section 3).
**Expected true for SU(2) (C):** in the scaling region w = n m(beta) + logs and -d log m/dbeta -> 3 pi^2/11.

## 4. What SPEED excludes, and the comparators
Suppose z(n, beta) -> 0 as n -> infinity for beta < beta_c but z(n, beta_c) > .022 for all n. Then for every constant K the inequality I_n <= K z w fails for some n and beta < beta_c (V: otherwise Theorem 1's argument gives z(n, beta_c) <= .022 for large n). Two ways are:
 - **a state with a large plaquette excess and little energy:** another vacuum, first order. Excess of order n^3 per time step. Example: Z2 theory at its transition.
 - **a light state whose ratio excess/energy is unbounded:** second order. Example: a scalar with mass^2 falling linearly in beta: -dm/dbeta = 1/(2m).
 Compact U(1) passes the start and has a Coulomb phase (known). Let beta* be the first beta at which no n has z < .022. It is finite, and SPEED fails as beta rises to beta*, for arbitrarily large n (V). The end point: write SPEED as -dw/dt <= K w along a path of actions, so that the adjoint term is included; it fails along any path that runs into the end point (V, given criticality). Asymptotic freedom is the third behaviour, dm/dbeta proportional to m: **the gap goes to zero but never reaches it. That is "strong gradually" as an inequality.**
 At a first order transition each pure phase may have a gap, but the torus state does not (z -> log 2). Whether SPEED is necessary for a gap at all beta is not known.
**Weaker versions for (i):** I_n <= K z G(w) is enough whenever the integral of dw/G(w) diverges at infinity. Example G = w log w: w(beta) >= w_0^(e^(-A)). For single levels m log(1/m) in place of m would do (Osgood; in z and w this reads z w log(n/w)). With an arbitrary kappa, (i) says little more than "a gap and no hidden vacuum" along the path. **The content is in the rate (ii).**

## 5. What is known about SPEED, honestly
 - Trivial bound: |I_n| <= C n^4. It gives nothing.
 - Strong coupling: true (C; the lightest state is a single plaquette excitation, m = -4 log beta + ..., so -d log m/dbeta is about 1/(beta log(1/beta))).
 - No bound of the excess by a function of the gap alone can hold for all theories: near a first order transition the excess of a light state is of order the volume.
 - Monotonicity in beta does not help (M112). A change of beta at fixed n is not a change of scale at fixed physics; kappa(beta) is the exchange rate between the two, and (ii) says it is the perturbative one with an integrable error.
 - It is stated in quantities that are measured in lattice thermodynamics (interaction measure against pressure below T_c). That can refute given kappa, C, theta, not prove them.
 - E7 needs analyticity of all correlations in a complex region. SPEED needs one real inequality on the axis.

## 6. Where a proof would have to start
SPEED would follow from four statements, **all OPEN**, uniformly in n:
 **(a) no hidden vacuum:** states with energy at most 1 (lattice units) have a plaquette excess at most C(beta), not growing with the volume;
 **(b) excess at most kappa E** for the light states; for (ii) with the exact rate and an integrable error;
 **(c)** states with E > 1 contribute at most C w^(-theta) z w, or also obey (b) (at strong coupling all excited states are of this kind);
 **(d)** the entropy of the thermal excited state is at most C w^(1 - theta).
(a) excludes first order, (b) second order; (b) is where masslessness would show. In the continuum (b) is the statement that the trace of the stress tensor, whose expectation in a particle at rest is its mass, is carried by the action density alone with the coefficient beta(g)/2g (C). So (b) uses that **pure Yang-Mills has one coupling and no other operator that can make mass.** At the end point there is a second one.
**Proposed next piece:** find an exact lattice identity for scale changes on the torus (derivative of log Z with respect to one side length against derivative in beta) and see what remains after the action term. The remainder should be the error in (b) (C).

*Status:* one referee pass: Theorem 1 upheld given SPEED; ten corrections in the other sections applied.
