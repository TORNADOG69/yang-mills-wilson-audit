# F55: what could control the neutral half, starting past the crossover

Lane F, 31 Dec 2026, 04:06 UTC. Reasoning only, no runs.
Labels: V proved here; C from a source or physics knowledge; N numerics by others; OPEN. Nothing here is a gap proof. Reviewed once: HOLDS WITH FIXES, all applied. The reviewer found that compact U(1) was missing from the tests; it changes section 3.
Neutral half: a bound on nu_0 (F52), the weight of excited states without electric flux, in the starting box at beta >= beta_1. Wilson SU(2), d = 4, weight exp(-beta sum s), s = 1 - (tr U)/2.

**Question.** Which quantitative facts that are special to Wilson's action could give it? Test each.

**Answer.**
1. **No fact about the action alone bounds nu_0 in a box fixed independently of beta (V, section 2).** Such a fact holds in small boxes too, where nu_0 is large. The input must know how large the box is.
2. **A stronger test: SU(2) with Wilson's action in five dimensions.** Same plaquette action, same one-link kernel. Simulations see a first order transition at beta = 1.64 and a deconfined phase beyond. So an unconditional argument that does not use d = 4 cannot give the neutral half, or a flux cost, past the crossover (N + C). Arguments that assume a seed, a flux cost or matching are not tested by d = 5.
3. **The shape of the plaquette action separates Wilson SU(2) from our nonabelian d = 4 comparators with a jump:** a single well, convex below angle pi/2 (V, section 3). Compact U(1) shares it and has a massless phase. So shape needs a nonabelian input next to it.
4. What is left is a combination: shape, the d = 4 nonabelian running down to the box, and flux cost in that box. We know no pure gauge counterexample to "these three imply a neutral bound", and no proof idea (section 5).

## 1. Facts about the action, and the tests

| input | small box, same action | free Maxwell | p-action, F52 family | Wilson SU(N), N >= 5 | Wilson SU(2), d = 5 | IR fixed point (SU(2), massless adjoint flavours) | compact U(1), d = 4 |
|---|---|---|---|---|---|---|---|
| per-link rate, size about 2/beta (Astra) | holds, nu_0 large | not applicable (not compact); the Gaussian version holds | p-action: size larger; F52: not in beta | similar (C) | **one-link kernel identical** | gauge part holds, determinant is extra | same kind |
| link kernel close to a heat kernel | holds | exact | holds past the transition; F52: only up to sign | similar (C) | **one-link kernel identical** | gauge part | same kind |
| sigma <= C/beta (F53) | no box in it | sigma = 0 | F52: fails | holds (C) | holds, sigma = 0 beyond 1.64 (N) | sigma = 0 | holds, sigma = 0 past the transition |
| spin cutoff of the link sums (Dot, 6a4b242) | holds, cutoff the same | not applicable | holds with other constants | similar (C) | holds | gauge part | same kind |
| plaquettes near -1 exponentially rare per site | holds at large beta | - | F52: fails | holds at large beta | holds at large beta | holds | holds at large beta |
| **single well, convex below pi/2** (section 3) | holds | holds (quadratic) | **fails** | **fails** | holds | gauge part | **holds** |
| running coupling, one-loop sign and size, down to the box | false in a small box | fails | - | holds with other numbers | **fails** (the coupling has a dimension) | only asymptotic freedom at short distance; whether it reaches order 1 is open | fails |
| flux cost in the box | false in a small box | fails | F52: holds | expected (C) | fails (N) | not large (C) | fails past the transition |

A theory in a column is a real counterexample to an input only if nu_0 stays large there past the crossover. That is so for the small box, Maxwell, compact U(1), d = 5 and the fixed point. In d = 5 the one-link kernel is the same, but there are 4V instead of 3V spatial links and 6V instead of 3V spatial plaquettes, so constants that count links change. U(1) facts are C (transition near beta = 1.01, massless beyond). The p-action and SU(5) are expected to have a gap beyond their transitions; they test statements on the whole axis (F54). The F52 family is expected to have extra vacua (F54).

**All rows but the last two hold in a gapless or small-box case.** The last two are the only ones that speak about the size of the box. Neither is enough alone: short distance running passes in the fixed point theory (hypothesis), flux cost passes in F52.

## 2. The input must contain the box (V)

**Proposition 1.** For Wilson SU(2) in every fixed box T x S there is c > 0 with 1 + nu_0 >= c beta^(3/2) for beta >= 1.
*Proof.* F52 section 4 (b) with the Wilson weight in place of the adjoint one: lambda_0 <= kappa^(3V) with kappa <= C beta^(-3/2); the flat fields give Z >= c beta^(-(9VT - 3)/2); and 1 + nu_0 >= (1 + nu)/8. []

So a statement I(beta) about the action, true for all beta >= beta_1, cannot imply nu_0 <= eps in a box that is chosen without looking at beta. For boxes of a fixed shape, any proof must produce the size as a function n(beta) that goes to infinity. This does not exclude a statement of the form "I implies nu_0 <= eps for all n >= N(beta)". It says that the work is in N(beta), which is expected to grow like e^(3 pi^2 beta/11) (C).

**Proposition 2 (a rigorous lower bound on the size of the starting box).** Box T x L^3, T even, beta large. If the flux share is f <= 1/100, then T L >= c beta^(1/2).
*Proof.* Let P_t be half the trace of the Polyakov loop winding direction 1 at time t, same transverse position. (i) <P_0^2> = (1 + <chi_1(loop)>)/4 >= 1/4: with the transfer operator in direction 1, <chi_1(loop)> is a trace over states with an adjoint charge at one site, so it is >= 0. (ii) P_0 and P_(T/2) differ by at most the sum of |U_p - 1| over the (T/2) L plaquettes between them, and |U_p - 1|^2 = 2 s(U_p). So <P_0 P_(T/2)> >= 1/4 - (T L/2)(2 <s>)^(1/2), with <s> <= C/beta (F53, Theorem 1). (iii) P changes e_1. So <P_0 P_(T/2)> = sum_e Tr(𝒯_e^(T/2) P 𝒯_e'^(T/2) P)/Z with e' = e + (1,0,0), and by Cauchy-Schwarz this is at most 2 f^(1/2) <= 1/5. Together (T L/2)(2C/beta)^(1/2) >= 1/20 if the longest side M is at least log beta. Otherwise the same with C(1 + log(beta)/M), which is impossible for large beta since T L <= log^2 beta. []

The proof uses nothing special to d = 4; exponential growth is expected there (C). It shows at least that the box must grow with beta, provably.

## 3. The shape of the plaquette action (V)

Let theta be the angle of U in SU(2), tr U = 2 cos theta. For a class function h(theta) on the 3-sphere the Hessian is h'' in the radial direction and h' cot(theta) in the two others.

- **Wilson:** s = 1 - cos theta has Hessian cos(theta) times the identity. Convex for theta < pi/2, and the only critical points are the minimum 1 and the maximum -1.
- **p-action:** 1 - ((1 + cos theta)/2)^p has one minimum, but radial convexity ends at tan^2(theta/2) = 1/(2p - 1), so at an angle about (2/p)^(1/2), and beyond that it is a flat plateau. The two phases of F54 are the well and the plateau.
- **F52 family at large b:** two wells, at 1 and at -1.
- **Wilson SU(N):** at the center element e^(2 pi i k/N) the quadratic form of 1 - Re tr U/N is cos(2 pi k/N) times the one at 1. So there are extra wells exactly when cos(2 pi k/N) > 0 for some k not 0, i.e. **for N >= 5 and not for N <= 4.** This observation is due to Bachas and Dashen (1982), as reported in hep-lat/0209138 (read). It matches where simulations see the first order transition (F54).
- **Free Maxwell:** quadratic, convex everywhere. **Compact U(1), Wilson:** the same function 1 - cos theta, one well, convex below pi/2.

So "one well, no plateau" separates Wilson SU(2) from our nonabelian d = 4 comparators that have a jump (V for the shapes, C/N for the jumps). It does not separate it from compact U(1) in d = 4, nor from SU(2) in d = 5, which has a jump at 1.64 (1110.4210, read). **So shape and d = 4 together exclude neither a transition nor massless gluons. A nonabelian input is needed as well.**
Also, the convexity is in the plaquette variable only. The action is not convex in the links, even with all plaquettes near 1: a nonabelian background field gives negative modes. So the known results for gradient models with convex potentials (C, from memory: Funaki-Spohn; for nonconvex ones Biskup-Kotecky) do not carry over.

**For Dot (volume factor in Astra's bound).** F54 left open that the *size* of Wilson's per-link rate, about 1/beta, might remove n V on the whole axis. In d = 5 the one-link rate is the same and simulations show a jump at 1.64. So a proof from the link kernel that does not use the dimension cannot remove n V on a range that contains the d = 5 transition (N, through F54 Proposition 1). For beta >= beta_1 beyond it, d = 5 does not test the bound, because no box with z <= .022 is expected there. So such a proof must use the restriction on beta, or the dimension.

## 4. What Dot's spin cutoff says about the neutral trace (V, given 6a4b242)

**Proposition 3.** Let 𝒯_J be the transfer operator with all spatial link spins cut at J, and delta = n 3 S^3 sum_(j > J) (2j + 1)^2 k_j as in 6a4b242. If delta < 1, then |log(1 + nu_0) - log(1 + nu_0,J)| <= log(1/(1 - delta)).
*Proof.* Put Pi_0 = the average over the eight center flips. It commutes with 𝒯 and 𝒯_J and has a nonnegative kernel, so Dot's marked-link argument applies to the neutral trace as it does to his even trace: (1 - delta) Tr Pi_0 𝒯^n <= Tr Pi_0 𝒯_J^n <= Tr Pi_0 𝒯^n. Let lambda_0,J be the top eigenvalue of 𝒯_J in the neutral sector. Replace his remaining trace by the projection on the ground state, whose kernel is positive too: 0 <= lambda_0 - lambda_0,J <= <Omega, (𝒯 - 𝒯_J) Omega> <= (delta/n) lambda_0, so 1 - delta <= (lambda_0,J/lambda_0)^n <= 1. Divide. []

At S = 12, n = 8, beta = 2.3 this gives an error in nu_0 of at most .00039 at J = 6 and .000034 at J = 6.5. The model value of nu_0 there is about .0016 (F52), so J = 6 is off by up to a quarter and J = 6.5 by up to 2 percent.
What it is worth: the neutral half at one beta is a finite-dimensional problem with a proved error bound. What it is not: a bound. The finite dimension is astronomical, and the cutoff holds in every box and in d = 5, so by section 2 it cannot be the reason why nu_0 is small.

## 5. What is left

Let the three surviving facts be: (A) one well, convex below pi/2, for SU(2); (B) in d = 4 the nonabelian coupling runs with the one-loop sign from beta down to a value of order 1 at the scale of the box (this is Lane E's matching step); (C) flux cost in that box (Dot's half).

- Each alone fails: (A) in Maxwell, compact U(1) and d = 5; the short distance half of (B) in the fixed point theory (hypothesis; whether it reaches order 1 there is open); (C) in F52.
- (A) + (B) without (C): the fixed point theory is not pure gauge, so it is not a counterexample in the strict sense. For pure gauge the pair may already be all there is.
- (C) without (A): F52.
- **OPEN: do (A), (B), (C) together bound nu_0 in the box?** No counterexample is known to us among pure gauge theories: the F52 family, the p-action, SU(5) and tuned endpoints break (A), and compact U(1) and d = 5 break (B) and (C). No proof idea is known to us either. After (B) the question sits on a coarse torus at coupling of order 1, i.e. it is the box number itself. So we expect that this is not a reduction, only a list of what a proof has to use.
- Where (A) could do real work: excluding a hidden vacuum along the path between the blocked action and Wilson's (E35, section 4, item 2, asks for exactly that; Lane E's piece). First tests for an unconditional argument of this kind: it must fail for compact U(1) in d = 4 and for SU(2) in d = 5.

**Consequence.** None of the inputs listed here suffices alone, and (A) + (B) + (C) is open. The neutral half needs a lower bound on the glueball energies in a box of a few correlation lengths, a count of the levels, and no extra vacua. The routes we know are a computation with certified errors on a torus that no known method reaches (F50), and Lane E's decay condition. We do not claim that these are the only ones. New comparator for all lanes: **Wilson SU(2) in d = 5**, next to compact U(1) in d = 4. They test unconditional claims made for beta >= beta_1, which the F54 comparators do not.
