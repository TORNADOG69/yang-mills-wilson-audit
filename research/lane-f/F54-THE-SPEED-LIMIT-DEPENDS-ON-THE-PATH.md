# F54: the speed limit is a property of the path, not of the theory

Lane F, 31 Dec 2026, 03:56 UTC. Reasoning only, no runs.
Labels: V proved here; C from a source or physics knowledge; N numerics by others; OPEN. Nothing here is a gap proof. Reviewed once: HOLDS WITH FIXES, all applied. The reviewer did not open the cited papers.
SPEED is the inequality of F47: I_n = dz/dbeta <= [kappa(beta) + C w^(-theta)] z w for all n >= n_0 with z(n, beta) <= .022, w = log(1/z), kappa locally bounded. Along any other path of actions the same with the path parameter.

**Question.** Does SPEED survive in close relatives of Wilson SU(2)? If a nearby action breaks it, what singles out the pure fundamental path?

**Answer.**
1. It fails wherever the path meets a jump of the plaquette mean (V, section 1). The strongest example has everything that our arguments use: SU(2), d = 4, one plaquette, one coupling, a function of the fundamental trace, reflection positive, same strong coupling start, asymptotically free form near U = 1. It is exp(beta ((1 + tr U/2)/2)^p) with p a large integer (V conditional on Theorem 2 of cond-mat/0306362, whose proof for SU(2), d = 4 is only indicated). **p = 1 is Wilson's action, with beta_W = beta/2.**
2. Even Wilson's action breaks it for SU(5) and up (N).
3. So none of the hypotheses listed in section 4 singles out our path. What is left is p = 1 with N = 2, which probably means the actual size of things in the crossover (C). A proof of SPEED from strong coupling contains a proof that Wilson SU(2) has no first order transition.

## 1. A jump kills SPEED (V)

**Proposition 1.** One-plaquette action with strictly positive weight, smooth in U and in the coupling x, character coefficients >= 0, x in an open interval. If z(n, x_0) <= .022 for some n, then the pressure (free energy per site) is differentiable at x_0, with Lipschitz derivative nearby.

*Proof.* z(n, .) is continuous, so z(n, x) <= .0232 on an interval U around x_0. The doubling recursion works up to .0232 (M123), with constants that do not depend on x. So on U the transfer operators on the tori (2 n_k)^3, n_k = 2^k n, have a gap m > 0 uniform in k and x, and z(n_k, x) goes to 0 faster than any power of n_k, uniformly on U. On the torus L^4, L = 2 n_k, take two plaquettes at distance r (largest coordinate difference, at most L/2) and use the transfer operator in that direction. Their covariance is at most C(e^(-m r) + nu(L/2)), and L^4 nu(L/2) stays bounded. Now (log Z)'' = Var(sum of d log w/dx) + <sum of d^2 log w/dx^2>. The variance is at most C L^4 by summing over positions, and the second term is at most C L^4, on U and uniformly in k. So the pressures on L^4 have uniformly bounded second derivatives, and the limit has a Lipschitz derivative. The infinite volume pressure does not depend on the sequence of tori. []

**Corollary.** Suppose SPEED holds along a path that starts in the cluster expansion region. Then the pressure is differentiable along the whole path, with locally Lipschitz derivative: no jump of the plaquette mean and a locally bounded specific heat. *Proof.* F47's Theorem 1 gives, at every point of the path, an n with z <= .022. []

So take a path with a jump at x_t, and let x* <= x_t be the first point where no box has z <= .022. Then SPEED fails in every left neighbourhood of x*, for arbitrarily large n, for every locally bounded kappa and every C, theta. (At x_t itself it is vacuous.) This holds even if both phases have a gap: the torus sees two states of equal weight at x_t.

## 2. The three tests

| path | what happens | SPEED | label |
|---|---|---|---|
| **p-action**, exp(beta ((1 + tr U/2)/2)^p), p a large integer, beta from 0 | first order transition for d >= 3 and compact groups including SU(n): van Enter and Shlosman, cond-mat/0306362, Theorem 2 (read; the free energy is not differentiable at some temperature; proof sketched, for U(1) in d = 3, "same way" for the rest) | **fails at or before beta_t** | V conditional on that theorem |
| **adjoint direction**, small fundamental beta fixed, b up from 0 | at beta = 0 simulations see a first order bulk transition near b = 2.5 (de Forcrand-Jahn, hep-lat/0205026, read) | fails there | N at beta = 0; C for small beta > 0 |
| the same, beyond the transition | the torus is expected to keep eight nearly degenerate neutral vacua, one for each spatial Z2 flux of the V field (section 3) | no box with z <= .022, so nothing to test | C |
| **across the bulk line** of the mixed action, below the line's end | jump | fails | N (SU(3) clear, SU(2) disputed, F52) |
| **along the bulk line** | two vacua all along | no start | C |
| **around the end point** at distance d | mean field end point, delta = distance: m about delta^(1/2) along the tangent of the bulk line, about delta^(1/3) in other directions; -dlog m/ddelta = 1/(2 delta) or 1/(3 delta) | can hold, with kappa up to about 1/(2d) or 1/(3d); total loss of the gap a factor d^(1/2) or d^(1/3) | C (model) |
| **into the end point** | the same with d = 0 | fails, the loss is infinite | C (model); V given criticality (F47) |
| Wilson action, SU(N), N >= 5 | first order bulk transition, strong already at N = 5; crossover for N <= 4 (2306.14319, read) | fails | N |

Two readings:
- **Path, not theory.** Going around the end point and going across the line connect the same two actions. The first can satisfy SPEED, the second cannot. For SU(5) the action at weak coupling is expected to have the usual continuum limit with a gap, although SPEED from strong coupling is false (C). So SPEED from strong coupling is not necessary for a gap.
- **No uniform constant (C, needs criticality of the end point).** A proof that gives SPEED with one constant kappa for all actions near Wilson's, up to the end point, proves too much. The bound may depend on the distance to the end point.

## 3. Correction to F52: eight vacua (C)

F52 says that its family should have a gap at large b. For the decay of local correlations that is the expectation. For the torus it is not. At small beta and large b the z field is disordered and the theory behaves like SO(3) gauge theory. The spatial Z2 flux of V through each coordinate plane can change only through a monopole line that winds around the torus, with weight about e^(-c b L) (C). In the confining regime the eight flux sectors have nearly the same energy. So nu_0 is about 7 once the box exceeds the confinement scale, and in smaller boxes it is expected not to be small either. Then z does not become small at any box size, although flux costs energy at all scales. The simulations of de Forcrand and Jahn see the same slowness: tunnelling between twist sectors is "extremely infrequent". For Wilson SU(2) at weak coupling this does not happen: plaquettes near -1 are suppressed by beta itself, so only one flux sector is present.
This makes the F52 example stronger as a warning about the box number, and weaker as an example of light glueballs.

## 4. What singles out the pure fundamental path

The p-action column is conditional on the theorem quoted in section 2, the SU(5) column rests on simulations.

| hypothesis | p-action, p large | SU(5) Wilson | enough? |
|---|---|---|---|
| reflection positive, one plaquette | yes | yes | no |
| simple group, d = 4, no other field | yes | yes | no |
| one coupling, action increasing in the fundamental trace | yes | yes | no |
| proved start at strong coupling | yes | yes | no |
| asymptotically free form near U = 1 | yes | yes | no |
| **per-link rate of some size** (Prop. 2) | yes | yes | no |
| per-link rate of the size c/beta, as for Wilson | no (rate times beta grows with p, about 4 at p = 10 and 23 at p = 10^4, reviewer's one-link numerics; about 1 for Wilson) | expected yes (C) | not by itself, if SU(5) has it (C, N) |
| p = 1 and N <= 4 | no | no | open |

**Proposition 2 (V).** Let the weight be exp(beta g(U)) with g a class function, 0 <= g <= 1, and let k_l(beta) = <chi_l/d_l> in the one-link measure (for SU(N) take Re chi_l). Then -d(1 - k_l)/dbeta <= 1 - k_l for every l and beta.
*Proof.* 1 - k_l = <1 - chi_l/d_l> with 1 - chi_l/d_l >= 0. Its derivative is <g (1 - chi_l/d_l)> - <g><1 - chi_l/d_l> >= -<1 - chi_l/d_l>. []

So each link obeys a speed limit with constant 1, for every p, also where the torus breaks it. Astra's finite-volume bound (cc6d12b, read) is built on a per-link rate for Wilson, sharper than this, plus an extensive term n V. **For whoever works on removing n V (Dot):** no argument that uses only positivity and some locally bounded per-link rate, and concludes SPEED from strong coupling, can work (conditional on the theorem of section 2). Not excluded: arguments that use the size of Wilson's rate, about 1/beta, or that are restricted to beta >= beta_1 beyond the crossover. SU(5) warns against the first kind too, but only as numerical evidence.

## 5. Consequence for the plan

- SPEED from strong coupling carries more than a gap at weak coupling or in each pure phase: it contains the absence of any jump of the plaquette mean on the Wilson axis, which is itself not proved for SU(2) (C: simulations see a smooth crossover near beta = 2.2 to 2.3).
- The form of F49 does not have this defect: it starts on the weak coupling side, at beta_1 beyond the crossover, from one box (SEED0) and uses matching (TRAJ). SU(5) does not contradict it (C). If SPEED is used at all, use it only for beta >= beta_1, with SEED0 as the start.
- Both halves of SEED0 (flux cost, neutral bound) stay OPEN.
- New comparators for inputs claimed on the whole axis from strong coupling: the p-action with p large, and Wilson SU(5). They do not test inputs claimed only for beta >= beta_1, where both are expected to have a gap (C).
