# F48. What the speed limit is as an identity, and how solvable models do on it
Lane F, Dec 31 2026. Labels V, N, C, OPEN. Not a gap proof. Speed limit = SPEED of F47. Sum rules: Michael (Nucl. Phys. B280, 1987), Rothe (hep-lat/9508005), as cited in our Dec 10 note `Wilson-Electric-Sum-Rule-Ladder`; the first is not re-read at source.

**Verdict.**
1. **The identity exists and is exact, but it does not weaken anything.** For the lowest level it turns the speed limit into a bound on ONE matrix element: the plaquette excess of the lightest state. Integrated along the path that is the gap bound itself; point by point it is stronger. **The useful outcome is a simpler form without derivatives (section 5): each doubling of the box must buy a fixed step in beta.**
2. **A healthy asymptotically free model passes (V in infinite volume, N on tori):** the O(N) sigma model in two dimensions with N = infinity taken first, with the right rate and an integrable error. Critical models fail it, as they should.
3. **Warning (C): it depends on the lattice action, not only on the continuum theory.** For SU(N) with N >= 5 the Wilson action is known to have a first order bulk transition, so the speed limit fails there although the continuum theory should be fine. For SU(2) the Wilson path has only a crossover, near the end point of the mixed action.

## 1. The exact identities (V, finite spatial torus)
Transfer matrix with separate couplings beta_s, beta_t for space-space and space-time plaquettes. m = lowest excitation energy per time step, an isolated level; one-sided derivatives at crossings. Feynman-Hellmann:
 dm/dbeta_s = -A_s, dm/dbeta_t = -A_t, with A = (plaquette sum per time step in the state) - (in the vacuum).
 **-dm/dbeta = A_s + A_t.** (action sum rule)
So for the lightest state the speed limit is **A_s + A_t <= kappa m** (call it the single-level speed limit; SPEED itself is about the thermal sum z, and F47 section 6 lists what connects the two). In Hamiltonian form (Dec 10): H = D - tau V, <D>_ex = m - tau dm/dtau, so it is a bound on the electric energy excess alone.
**The second relation is not exact on the lattice.** Michael's energy sum rule expresses m itself through beta (A_t - A_s). It comes from changing the lattice spacing in one direction at fixed physics, so it assumes that such a line exists and that rotations are restored. We found no exact lattice identity between a change of box size and a change of beta: n is an integer, and the n-derivative of log Z gives energies, not plaquettes. That the remainder is the violation of scaling is C.
**Sizes (C for SU(2); N in the large-N model, f48/steps.txt).** A_s and A_t are both positive, each about half of m |dlog a/dbeta|. Their difference is only of order m/beta. The cancellation is in the energy, not in the action sum. (The first version of this note had it the wrong way round.) So **separate bounds A_s <= const m and A_t <= const m would be enough for a rate of the right order; only the sharp rate needs the constants.**

## 2. Weaker, equal or stronger than the gap?
For the lowest level m_N(beta) on a finite torus, m_N is positive and locally Lipschitz in beta, so
 **integral of (A_s + A_t)/m_N over [beta_0, beta] = log( m_N(beta_0)/m_N(beta) ). (V)**
 - **Integrated single-level speed limit, uniformly in N = the lower bound on the gap. Equal,** given that m_N(beta_0) is bounded above and below uniformly in N.
 - **Pointwise speed limit: stronger.** It adds that the gap never drops suddenly.
 - It is not weaker in any form. What it buys is locality in beta: at each beta one matrix element in one state, given that the gap was fine just before.
 - Reading: an e-fold of the correlation length costs at least 1/kappa in beta. This is M159's step scaling condition in other variables, with the bare coupling in place of a renormalised one. The difference: no renormalised coupling has to be defined, and the start is proved.

## 3. What the theorem of F47 does and does not conclude
With the rate (ii) it gives m(beta) >= c Lambda(beta), where Lambda(beta) is the two-loop lattice scale: **a lower bound uniform in the lattice spacing, in units fixed by the formula for Lambda.** It does not give existence or uniqueness of a continuum limit, nor that Lambda is the scale of that limit. So "physical units" in F47 means units of Lambda. It gives no upper bound on m: if m/Lambda goes to infinity, the limit taken in units of Lambda has infinite mass; units of m could still give a limit if m -> 0. A continuum Yang-Mills theory with a gap needs those as separate statements.

## 4. Solvable tests
**Large-N O(N) sigma model, d = 2 (asymptotically free).** The mass solves beta = integral of 1/(k^2 + mu^2) over the Brillouin zone, k^2 the lattice Laplacian, mu = 2 sinh(m/2). So
 -dlog mu/dbeta = 1/(2 mu^2 B(mu)), B = integral of 1/(k^2 + mu^2)^2.
As mu -> 0, mu^2 B -> 1/(4 pi) with error O(mu^2 log(1/mu)): the rate tends to 2 pi, and the error is integrable from any beta_0 > 0. **SPEED (ii) holds (V, for the infinite volume mass).** N (f48/largeN.txt): rate 5.12, 5.68, 6.12, 6.27, 6.280 at m = 1, .5, .2, .05, .02; limit 6.283, approached from below once m is under about 1 (at stronger coupling the rate rises again, 7.95 at m = 3).
On tori the seed quantity of F47 (per component; the total carries log N, so C grows at least like log N) has rate / w between 5.4 and 7.7 for n = 4 to 64 where w is above 3; at fixed beta it goes down as w grows, 7.12, 6.69 (beta .5, w = 6.1, 13.5). Consistent with kappa + C w^(-theta).
**The same model in d = 3 (critical point at finite beta).** B is of order 1/mu, so the rate is of order 1/m: fails (V; N: rate times m = 11.5 to 12.0).
 **The reason in one line:** the speed limit holds here when the bubble B at zero momentum is at least of order 1/mu^2 (d <= 2; d = 2 is the marginal case). In d = 3 it is too small, and a small change of beta moves the mass a lot.
**Transverse Ising chain.** Gap 2|h - J|, linear: rate 1/|h - J|, fails at the critical point (V).
**Two-dimensional XY model (C).** log m is of order -(beta_c - beta)^(-1/2), so the rate is of order (log(1/m))^3: it fails, also in the weaker Osgood form (which allows one power of the logarithm). So the test separates asymptotic freedom from an essential singularity at finite beta, which naive fits confuse.
**Where a healthy theory fails (C, from memory).** First order bulk transitions on the lattice path: SU(N), N >= 5, with the Wilson action; some modified sigma model actions. On the torus z reaches about log 2 there (two phases). A different path of actions around the transition would be needed. **So the speed limit is a statement about a chosen path of actions.** For SU(2) with the Wilson action no transition is seen in simulations, but the end point of the mixed action is near, so kappa(beta) may need a bump in the crossover, near beta = 2.2 (C).

## 5. The same thing without derivatives: the step form
Large N: SPEED follows from a LOWER bound on a fluctuation, the bubble of the light particle at scale 1/m, for each m. That is a bound on how much beta is needed per e-fold of length. This suggests turning F47 around.
Let z_0 = .022 and **b(n) = the first beta >= beta_0 at which z(n, beta) = z_0** (infinite if there is none). For beta < b(n) the box n is a seed, so m(beta) >= .055/(n + 1).
**Lemma to prove (STEP).** For the sizes n_k = 2^k n_0: b(n_(k+1)) - b(n_k) >= (log 2)/kappa - eps_k, eps_k summable.
**Theorem 2 (V, given STEP; only Theorem B (i) and the strong-coupling start are used).** Then b(n_k) >= k (log 2)/kappa - const, so m(beta) >= c e^(-kappa beta) for every beta. If the step is measured with the two-loop scale, that is log( Lambda(b(n_k)) / Lambda(b(n_(k+1))) ) >= log 2 - eps_k, then m >= c Lambda(beta).
*Proof.* Add the steps. Given beta, take the first k with b(n_k) > beta; the box n_k is a seed at beta, and k <= (kappa/log 2)(beta + const). []
**What is better than SPEED:** no derivative, no error term in w, one sequence of boxes, one number per box. The weakest useful statement is also visible: **b(n_k) -> infinity alone gives a gap at every beta.**
**What is not better:** it is Theorem B's seed condition (B1) at all scales, written as increments. It is M159's (SS) with the bare coupling. Same strength.
**Test (N, f48/steps.txt):** large-N model, step divided by (log 2)/(2 pi), for n = 4 to 256: see the table there; it tends to 1 from above, and the differences from 1 are summable. In a critical model b(n) stays below beta_c, so the steps tend to 0 and STEP fails (V). Same for U(1).
**Next piece:** what is known about the size of one step at SU(2)'s weak end: does anything in F29 to F34 (one smoothed step with the right rate) give a lower bound on b(2n) - b(n)? z = .022 sits at box size about 2 in units of the string tension, so the small-box results do not apply directly (C, M159 section 5).

*Status:* one referee pass: one serious error (the sizes of A_s and A_t in section 1) corrected, the other corrections applied; the step form follows the referee's sharpening of a remark in the first version.
