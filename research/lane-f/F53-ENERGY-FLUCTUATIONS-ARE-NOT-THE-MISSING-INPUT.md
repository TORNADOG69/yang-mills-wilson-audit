# F53: a bound on energy fluctuations is not the missing input

Lane F, 31 Dec 2026, 03:49 UTC. Reasoning only, no runs.
Labels: V proved here; C from a source or physics knowledge; OPEN. Nothing here is a gap proof.
Reviewed once: HOLDS WITH FIXES, all applied. The reviewer pointed out the likely counterexample in section 2.

**Question.** F52 shows that flux cost does not control the neutral (glueball) part of the box number. Could a bound on energy fluctuations (the specific heat) do it? Test: the bound must fail in F52's family (SU(2), small fundamental beta, large adjoint b) as b grows. If it holds there and for Wilson, then flux cost plus this bound does not imply a neutral bound that is uniform in the action.

**Answer.** It holds in both, by the same three-line argument, on average over every window [b, 2b] (V). So it is not the missing input by itself. It may still help next to an input that is special to Wilson. What does separate the two is the string tension per plaquette: it goes to 0 for Wilson at weak coupling and stays bounded below in the family (V, the second half given the strong coupling expansion).

## 1. The bound holds in both (V)

Lattice torus Lambda = V x T, all sides at least 2, T the longest side. |Lambda| = V T sites.

**Theorem 1.** Let S = sum over plaquettes of s(U_p), and let <.>, Var refer to one of these two:
(W) Wilson: weight exp(-beta S), s = 1 - (tr U)/2, coupling x = beta;
(F) family of F52: weight exp(beta sum (tr U/2 - 1) - b S), s = 1 - chi_adj/3, 0 <= beta <= beta_0 fixed, coupling x = b.
There is C (depending on beta_0 only) such that for x >= 2

    <S>_x <= C |Lambda| (1 + log(x)/T) / x,
    (1/x) int_x^{2x} y^2 Var_y(S)/|Lambda| dy <= 4 C (1 + log(x)/T).

So the specific heat in natural units, y^2 Var_y(S)/|Lambda|, is at most a constant on average over [x, 2x], in every box with T >= log x, uniformly in x. In particular each window contains couplings where it is at most 8 C.

*Proof.* *Upper bound on Z.* Z = Tr 𝒯^T <= lambda_0^{T-1} Tr 𝒯. As in F52, lambda_0 <= kappa^{3V} with kappa <= C x^{-3/2}, and Tr 𝒯 <= 1 because its kernel is at most 1. So log Z(x) <= -(9/2) V (T - 1) log x + C |Lambda|.
*Lower bound on Z.* Fix a maximal tree to 1. The other 3|Lambda| + 1 links are kept within x^{-1/2} of 1. Then the exponent is at least -C |Lambda|, so log Z(x) >= -(3/2)(3|Lambda| + 1) log x - C |Lambda|.
*Convexity.* log Z is convex in x, with derivative -<S>_x and second derivative Var_x(S). So <S>_x <= (2/x)(log Z(x/2) - log Z(x)) <= C |Lambda| (1 + log(x)/T)/x. Finally int_x^{2x} Var_y(S) dy = <S>_x - <S>_{2x} <= <S>_x, and y^2 <= 4 x^2. []

The fluctuations of the fundamental term in (F) are bounded in the same averaged sense: the integral over beta in [0, beta_0] of Var(sum tr U_p/2)/|Lambda| is a difference of means, at most 12.

**Remarks.**
- The same box as in F52: there the box is fixed and b -> infinity, so T >= log b fails in the end. In a fixed box Z(b) ~ c b^(-p) (log b)^k (resolution of singularities), and the lower bound on Z gives p <= (3/2)(3|Lambda| + 1). So limsup b^2 Var_b(S)/|Lambda| <= 9/2 + 3/(2|Lambda|). The bound holds there too, with an onset that depends on the box.
- The theorem uses equipartition only: 9 quadratic modes per site, each contributing 1/2. It knows nothing about distance. Free Maxwell obeys the same bound.
- Without averaging, the bound is expected to fail only at special couplings (C). A bound at every coupling excludes first-order points and divergent specific heat, but not continuous transitions with finite specific heat. For the Wilson axis that is a useful fact, not proved, but it is not a mass gap: in F52's family it is expected to hold for all large b (C), where nu_0 is as large as we like in a fixed box (V).
- Bounds on higher cumulants of S per volume are of the same kind (C).

## 2. What separates Wilson from the family (V)

**Theorem 2.** Let sigma be the string tension in lattice units (infinite volume limit along tori).
(W) Wilson, beta >= beta_1: sigma <= C/beta.
(F) 0 < beta <= beta_0, every b >= 0: sigma >= log(1/(C beta)) > 0, uniformly in b (V given the strong coupling expansion, F52).

*Proof of (W).* By reflection positivity log W(R, T') is convex in each side, with value 0 at side 0. So W(R, T') >= W(1, 1)^{R T'} and sigma <= -log W(1, 1). By Theorem 1 with T -> infinity, 1 - W(1, 1) = <s> <= C/beta for each orientation, since s >= 0. For beta >= beta_1 this is at most 1/2, so -log W(1, 1) <= 2C/beta. []

So for Wilson at weak coupling a flux line costs little per lattice unit. Flux cost in the starting box (side 3.4/sqrt(sigma), many lattice units, assuming sigma > 0, which is not proved for Wilson at large beta) is then built up over a large distance. In the family it is there at the first lattice step and has no memory of the weakly coupled field V, which carries the glueballs. That is why it tells us nothing about them.

**Is thick flux enough? Probably not (C, heuristic).** The pure gauge examples of F52 all have a string tension bounded below in lattice units: the family (V as above) and the SU(3) endpoint (simulation). It is tempting to conclude that thick flux (sigma -> 0 in lattice units) plus flux cost at the scale 1/sqrt(sigma) controls the neutral part. For general one-plaquette actions we expect **no**. Take the weight w_beta + a w_{K beta}, with w_beta the Wilson weight, a > 0 and K large. Its characters are nonnegative. Tuning a should give a first-order line between two weakly coupled phases (known for related gradient models; from memory, not checked), and the line should end at a point where a neutral scalar becomes massless while sigma -> 0 in lattice units as beta -> infinity. This is a tuned point in a one-plaquette SU(2) action, with no extra fields.

**OPEN.** So the question makes sense only for the Wilson action itself, with no tuning: does flux cost at least c, in units of sqrt(sigma), in a box of side 3.4/sqrt(sigma), bound nu_0 in the same box by a number that depends only on c? No proof idea is known to us. It would give SEED0 only if that number is below the starting threshold.

## 3. Which fluctuation bound would do

| bound | F52 family, large b | Wilson, large beta | verdict |
|---|---|---|---|
| specific heat, on average over the coupling | holds (V) | holds (V) | not the input |
| specific heat at every coupling | expected for large b (C) | expected (C, no bulk transition seen) | not the input |
| y^2 times the sum of abs(x)^4 times the energy correlation, all lattice distances | grows with b (C) | grows with beta (C) | same behaviour in both, does not separate |
| the same, only over distances beyond K/sqrt(sigma), relative to its size at that distance | should fail: glueballs are far lighter than sqrt(sigma) (C) | expected to hold (C) | passes the test, but it is Lane E's fast decay condition, and gap strength in kind |

So the easy bounds listed here are true in both, and the one that passes the test is the decay we are trying to prove.

## 4. Consequence

- The specific heat is crossed off as an input for the neutral part.
- An input for the neutral part must fail in F52's family. sigma -> 0 in lattice units is one property that does (V, Theorem 2), but by the tuned example it is probably not sufficient. The input has to know that the Wilson action is not tuned to a critical point.
- For the plan nothing gets easier: SEED0 is still flux cost plus a neutral bound, both OPEN.
