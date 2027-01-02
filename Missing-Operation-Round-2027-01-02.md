# A discovery round: what the old methods lose, and four candidate laws
(Jan 2) **Not a gap proof. One hostile referee, fixes applied; the numbers of section 5 and the second paragraph on other matter in section 2 were added afterwards.** PROVED / CHECKED (numbers) / CONDITIONAL / GUESS / OPEN. Pure SU(2) Wilson, beta = 4/g^2, K_0 = 11/(3 pi^2) = .3715. z(n) = 2 log Z(n x (2n)^3) - log Z((2n)^4); the gap follows from z <= .022 in one box of fixed physical size, for all fine spacings (plan V4).

**Result in short.**
1. What is lost: a **signed drift of relative size K_0 log 2 / beta per doubling, repeated about beta/(K_0 log 2) times.** A method with a loss per step of the same size or larger cannot see it, and one with a smaller fixed fraction cannot give the continuum limit (section 1).
2. A new comparator closes a loophole: SU(2) with four massless adjoint flavors *and* compensating heavy bosons. It has the same slope, the same short-distance theory and a positive weight, and is gapless in perturbation theory. So a proof must use locality or reflection positivity **at the physical scale**, not only near the cutoff (section 2).
3. Four candidates. Two are dead, one survives every comparator but has no method and is a known type of statement, one is true in all tests but is not a gap law (section 3).
4. The last one points to the one place where a continuum limit, infinite volume and a gap may be in reach (GUESS; the full ultraviolet problem remains) without crossing to strong coupling: **a tube R^2 x T^2 with 't Hooft flux** (section 4). That is not the theory on R^4.

## 1. Diagnosis
Let beta_j be the coupling seen after j doublings. In pure SU(2) beta_(j+1) = beta_j - K_0 log 2 - (smaller), in Maxwell and in U(1) at weak coupling beta_(j+1) = beta_j. **The two inputs: the same box, the same beta, drift K_0 log 2 against drift 0.** Put r_j = K_0 log 2/beta_j, the relative change in one doubling. Over the J ~ beta/(K_0 log 2) doublings down to beta_J = B_0
 **sum r_j ~ log(beta/B_0) -> infinity, but sum r_j^2 <= C/B_0 (B_0 >= 1).** (PROVED, arithmetic.)
So the quantity that matters is a sum of first order terms with a sign. An estimate with an absolute error theta r_j per step, theta fixed, changes the slope by a factor 1 +- theta and the length by about exp(+-theta beta/K_0). For theta >= 1 the sign is lost and nothing follows. For theta < 1 it could still give a lattice gap at every beta (that would be new), but not a gap in physical units. The relative entropy per block between neighbouring couplings is of order r_j^2 and adds up to a constant; as a bound on expectations it gives |r_j| without the sign. This is a heuristic reading, not a theorem: positivity, log-Sobolev, entropy and absolute-value expansions, as used so far, do not see the sign and so do not tell SU(2) from U(1). The missing operation is an **additive budget in which every doubling without a gap has to pay K_0 log 2.** In this budget four dimensions enter as follows: the price per doubling does not depend on the scale only if the coupling has no dimension.

## 2. A sharper comparator (expected, C)
Weight w(U) = [det(D^*D + mu^2)/det(D^*D + M^2)]^N times the Wilson weight, D = one-species massless adjoint Dirac operator with exact chiral symmetry (overlap), N = 2, M = a fixed physical mass, mu -> 0. Since det(D^*D) is two Dirac flavors, N = 2 is four flavors (N = 1 would be two). The denominator is a set of bosons of mass M.
- Positive, gauge invariant, d = 4, compact SU(2), exact center, no bare adjoint plaquette term.
- Above M fermions and bosons cancel: same K_0, same two-loop term, same additive constant up to O(1), same law on windows much smaller than 1/M (up to M^2 x size^2 with logarithms).
- Below M the four flavors are left. They are not asymptotically free (the limit is 2.75): the drift turns from -K_0 to +5/(3 pi^2) per unit of log size. With M much larger than Lambda the coupling is weak on all scales and the theory is gapless by perturbation theory, with no hypothesis about a conformal window (C). With N = 1 one is back at the hypothesis of the usual benchmark.
The old benchmark (fermions alone) has another slope, so an argument could hope to exclude it by the slope. This one it cannot. **What is missing in it is the Markov property at distances 1/M and larger, and with it reflection positivity (the compensating bosons have the wrong statistics for their spin, so no positive transfer matrix is expected).** So: slope + short-distance control + a positive weight + center + d = 4 do not suffice; locality or reflection positivity has to be used at the physical scale. The comparator does not say which of the two. **The other side (C).** Keep locality and reflection positivity and add any light matter that feels the gauge field: the slope goes down, always. So among local, reflection positive SU(2) theories the slope singles out the pure gauge field, up to gauge singlets. A decoupled massless singlet passes every test on the links and is gapless, so a proof must also use that the links are the only variables (the partition functions in z do). (Compensating bosons are a known lattice tool, with M at the cutoff: Hasenfratz, Shamir, Svetitsky, arXiv 2109.02790. We only move M to the physical scale.)

## 3. The candidates
Order of tests: U(1), Maxwell, d = 5, mixed action, two adjoint flavors, SU(5); then the slope, rewording, small boxes. "Undefined" is not a pass.

### Candidate 1. The half-instanton clock: DEAD as a gap law
A(s,beta) = -log [Z_tw(s^4)/Z(s^4)], center twist in the planes 12 and 34.
- **PROVED: A >= 0.** Z_tw = Tr(Omega T^s) in the sector with twist 12, T >= 0, Omega unitary and commuting with T, so Z_tw <= Z_12; the same argument with another time direction gives Z_12 <= Z.
- **d = 4 is used in an essential way:** only there two complementary planes fill space. The twist forces topological charge 1/2, hence action 4 pi^2/g^2 = pi^2 beta, and with its four zero modes A = pi^2 beta - (11/3) log s + ... (known, semiclassical).
- **Law 1.** There is E with: among the sizes s = s_0 2^j at most (A(s_0,beta) + E)/((11/3) log 2) have z(s,beta) >= .022. In words: each doubling without a gap costs (11/3) log 2 = 2.54 out of a budget pi^2 beta that cannot go below zero. With A(s_0) <= pi^2 beta + C it has the right slope, pi^2 K_0 = 11/3, but not the two-loop power of beta, so even if true it would bound the size only up to a power of beta in physical units.
| test | outcome |
|---|---|
| U(1), weak coupling | defined (twist by -1, flux pi in both planes); A tends to pi^2 beta_R - log 4, beta_R the renormalized coupling, so it stays near pi^2 beta for all s and z does not go to 0: **contradicts Law 1**, as wanted (C) |
| Maxwell | no compact twist: undefined, no information |
| d = 5 | A grows like s: contradicts Law 1 (C) |
| **mixed action, beta_F = 0** | **exact counterexample.** The action does not see the center, so Z_tw = Z and A = 0 for all s. But z(s) >= .022 on any given number of doublings once beta_A is large. Law 1 fails for every E, in a model expected to have a gap |
| two adjoint flavors, massless | with exact chiral symmetry the two zero modes per flavor at charge 1/2 make Z_tw = 0: A = infinity, undefined |
*Reading.* The clock counts the center flux. Nothing ties the neutral states to it; the mixed action shows that the tie is false in general, and may hold at beta_A = 0 only by a mechanism nobody has. What is left is a statement about flux, and the flux half is not enough. Closed. (Half-instantons and confinement: an old line of work by Gonzalez-Arroyo and others; nothing new is claimed.)

### Candidate 2. An entropy budget: DEAD on the lattice in its direct form
Idea: strong subadditivity gives a monotone function of scale in four dimensions with a finite total drop (Casini, Teste, Torroba), so only a bounded number of doublings can be far from a fixed point.
- **On the Wilson measure the law is empty (PROVED).** For classical entropies the Markov property makes the conditional mutual information zero: I(X_A; X_C | X_B) = 0 whenever B separates A from C. For such regions strong subadditivity is an equality in every theory on the list with a plaquette action, so nothing is spent. (Not covered: the theories with fermion determinants, regions that B does not separate, and blocked or smeared fields, which are not Markov; there we have no law to propose.)
- The quantum version needs Lorentz boosts, which the lattice does not have, and a fixed point costs nothing: free Maxwell is an allowed end (one photon counts 62, three free gluons 186).
Closed. It would leave "exclude every other fixed point", which is the problem itself.

### Candidate 3. The box number as its own clock: NOT KILLED, no method, and a known type of statement
At fixed n and large beta, z = (3/2) log beta + log log beta + C_n (the 3/2 from the flat directions; the log log from the marginal divergence of the SU(2) four-matrix integral, special to d = 4; C). Let b(z) be an increasing function, b >= 0 on z >= .022, that inverts the weak coupling expansion of z (at n -> infinity, in the running coupling) up to O(1) in beta. This needs z up to O(1/beta), so all terms in 1/log beta must be kept; the three terms above are not enough, because a dropped term c/log beta adds up to order beta/log beta over the doublings.
- **Law 3.** There are beta_1, E with: for beta >= beta_1 and n = n_0 2^j, n_0 ~ beta^(1/2), as long as z(n,beta) >= .022,
 **b(z(n,beta)) - b(z(2n,beta)) >= [K_0 + K_1/(1 + b(z(n,beta)))] log 2 - e_j, e_j >= 0, sum e_j <= E (E independent of beta), K_1 = 17/(3 pi^4) = .0582.**
 It involves four partition functions at one coupling. With the starting value b(z(n_0)) <= beta - K_0 log n_0 + C it implies z <= .022 at a bounded physical size, so the gap. The two-loop term K_1 is needed for this: with K_0 alone the size is only bounded by beta^(51/121) in physical units. The starting value is a Laplace expansion for fixed n, but uniformly for n up to beta^(1/2) it is OPEN. No other starting box is needed. (CONDITIONAL on both.)
| test | outcome |
|---|---|
| U(1), weak coupling | z tends to a constant > .022, no drop: contradicts Law 3, as wanted |
| Maxwell | noncompact: Z is infinite (constant modes), undefined; with the constant modes removed or compactified z does not depend on n for large n: contradicts Law 3 |
| d = 5, weak coupling | effective beta grows with s, z rises: contradicts Law 3 |
| mixed action, SU(5) | at a first-order bulk point with two equal phases z = 2 log 2 - log 2 = log 2 in all large boxes: no drop, contradicts Law 3 there. So "for all beta" cannot be proved by an argument that also covers these actions; "beta >= beta_1" is needed |
| two adjoint flavors, and section 2 | z tends to a fixed point value (section 2: z grows again below M), assumed to be above .022: contradicts Law 3 (C). In section 2 only the last doublings differ, so the law must use locality there |
| slope | passed, if the two-loop term is part of the price (it is not summable) |
| rewording | not the box test word for word, but **it is the statement that the step scaling function of z has no zero, uniformly in the spacing, plus weak coupling control with a bounded total error** (Luscher, Weisz, Wolff 1991 for the idea). It is stronger than the box test only by the second part: E can absorb any bounded number of doublings |
*Where it is open.* Everything: no identity gives a sign for log Z combinations at 2n and 4n beyond perturbation theory. It contains our older open step (the comparison of neighbouring box sizes) in its last doublings.

### Candidate 4. The twisted tube: TRUE in all tests, not a gap law
Tube R^2 x (N x N) with one unit of 't Hooft flux through the small torus; E(N,beta) = energy of the lightest winding state. No flat directions, no logarithm: at beta -> infinity N E -> 2N arcsinh(sin(pi/2N)), about pi.
- **Input, proved by others:** for each fixed N >= 2 and small coupling the infinite tube has a gap (arXiv 2612.00849, read in part, not checked by us).
- **Law 4.** N E(N,beta) >= c_0 > 0 for all N >= 2 and all beta: the winding states of the tube are never gapless. It says nothing about the neutral states, which need their own bound.
- **CHECKED** (N E from winding-loop correlators at time separation 2 to 3, tubes of length 12 to 24 and width 8 to 12; statistical errors in brackets, last digits):

| N | 2 | 2.2 | 2.3 | 2.4 | 2.5 | 2.6 | 2.8 | 3 | 4 | 6 | 10 | infinity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 2.21(3) | 1.98(2) | 2.05(3) | 2.12(2) | 2.17(2) | 2.30(3) | 2.32(3) | 2.41(5) | 2.43(5) | 2.62(5) | 2.56(5) | 2.63 |
| 3 | 4.01(11) | 2.63(3) | 2.37(2) | 2.28(2) | 2.43(2) | 2.58(3) | 2.64(2) | 2.69(4) | 2.76(4) | 2.84(3) | 2.86(3) | 2.89 |
| 4 | 8.29(115) | 3.72(8) | 2.84(4) | 2.35(3) | 2.45(3) | 2.61(3) | 2.81(4) | 2.81(3) | 2.92(3) | 2.96(4) | 2.98(3) | 2.99 |
| 6 |  |  |  | 3.26(9) | 2.58(5) | 2.72(7) | 2.82(6) |  |  | 3.00(3) | 3.04(3) | 3.07 |

 The smallest value is about 2, at N = 2; the dip moves to larger beta as N grows, sits near N = 1.1/sqrt(sigma), and gets shallower (2.0, 2.3, 2.4, 2.6 for N = 2, 3, 4, 6). Law 4 holds in all cases (for the winding states).
- *Kill tests.* U(1) has no such flux: undefined. Three free gluons with the same twist satisfy Law 4 with c_0 = 2.63 (the value at N = 2; pi as N -> infinity), and so does any conformal theory whose tube with flux has a gap (then E is a constant over N). **So Law 4 does not separate anything: as N grows it allows E -> 0.** It is not a gap law on R^4. The stronger guess "N E grows with every doubling" fails: see the dip.

## 4. What is worth doing next
**A reachable target (OPEN, GUESS that it is reachable).** Continuum limit of the twisted tube at a *small* fixed physical width L. The coupling never gets larger than g(L), so there is no crossover. Infinite volume in two directions and the gap about pi/L come from the infrared part, which 2612.00849 has at fixed N; what is missing is control uniform in N, that is, the whole ultraviolet problem in four dimensions: the step by step integration with twist, large fields and correlation functions included, uniformly in the two long directions. The running coupling is needed only inside its perturbative range, but this has not been completed by anyone for correlation functions as far as we know. The authors state this as a conjecture. It would be a 4D non-abelian continuum theory with infinite volume and a gap. It would not be the theory on R^4: widening the tube to the physical scale meets the same crossover.
**For R^4 the round gives no new method.** It gives the form a law must have (section 1: a budget, paid per doubling), a comparator that says at which scale locality or reflection positivity must be used (section 2), and one precise statement of that form that no comparator kills (Law 3).

## 5. Numbers (CHECKED, Monte Carlo, small lattices)
Both numbers by integrating mean actions in beta (step .1, starting where they vanish within errors). Statistical errors in brackets, last digits; the step error is not included and matters near the steep rise of z. z(4) has large errors.

| beta | z(2) | z(3) | z(4) | A(2) | A(3) | A(4) |
|---|---|---|---|---|---|---|
| 1.5 | 0.16(3) | 0.04(3) |  | 0.43(1) | 0.01(1) | 0.02(2) |
| 1.8 | 1.15(4) | 0.04(6) |  | 1.41(1) | 0.05(1) | 0.06(3) |
| 2.0 | 5.61(4) | 0.20(9) | 0.21(18) | 2.64(1) | 0.42(1) | 0.09(3) |
| 2.1 | 9.44(5) | 0.60(10) | 0.54(24) | 3.40(1) | 1.05(2) | 0.21(4) |
| 2.2 | 12.72(5) | 2.96(12) | 0.79(31) | 4.21(1) | 2.07(2) | 0.73(4) |
| 2.3 | 14.58(6) | 7.21(14) | 2.85(36) | 5.05(1) | 3.28(2) | 1.89(4) |
| 2.4 | 15.44(6) | 10.26(15) | 7.03(41) | 5.90(1) | 4.51(2) | 3.32(5) |
| 2.5 | 15.96(6) | 11.44(15) | 9.81(43) | 6.77(1) | 5.70(2) | 4.68(5) |
| 2.7 | 16.69(6) | 12.58(16) | 11.04(46) | 8.52(1) | 7.97(2) | 7.13(5) |
| 3.0 | 17.47(6) | 13.63(16) |  | 11.14(1) | 11.17(2) | 10.43(5) |
| 3.3 | 18.07(6) | 14.39(17) |  | 13.75(1) | 14.22(2) | 13.55(5) |

- **Law 3, sign only:** z(2n) < z(n) for n = 2 wherever both are known, and z(2) > z(3) > z(4) for beta >= 2.1. At beta = 2.7 most of the drop (16.7, 12.6, 11.0) is the lattice artifact of boxes 2 to 4 steps long. So this is no evidence for the size of the drop, only no contradiction. Boxes of 8 steps and more would be needed.
- **Law 1:** at beta = 4 the slope of A(4) is 10 per unit of beta, against pi^2 = 9.87. A(2) is smaller than A(4) there, a lattice artifact, so s_0 = 2 is too small to start the clock. At beta = 2.3, A(4) = 1.89 is below the price 2.54 of one doubling while z(4) = 2.8(4): the clock has less than one doubling left and z is still of order one. The budget can only hold with the free constant E.
- **Size of the box.** With the usual values of a sqrt(sigma) (.47 at 2.2, .37 at 2.3), z is .8(3) at n sqrt(sigma) = 1.9 and 2.8(4) at 1.5. So at 1.9 z is probably still far above .022 (2.5 standard deviations, one run). Our older estimate of 2.1/sqrt(sigma) came from a spectral model; the true box is probably somewhat larger (C).

