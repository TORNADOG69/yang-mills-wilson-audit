# F50. The starting box (SEED0), pinned down
Lane F, Dec 31 2026. Labels V, N, C, OPEN. Not a gap proof, no runs. Numbers taken from our notes M103, M120, M121, M124, M143, B42, B46/B47, B71 and F39; scale a sqrt(sigma) = .37, .27, .19 at beta 2.3, 2.4, 2.5 (rough, from F39's table).

**Verdict.**
1. **SEED0 is finite, but far out of reach of every certified method we know** (that is not an impossibility result). In the best case (matching works from beta about 2.3) it is one number per beta for all beta from 2.3 to about 2.7, on a box that grows with beta: 12^3 x 8 sites at 2.3, 21^3 x 14 at 2.5, about 33^3 x 22 to 36^3 x 24 at 2.7. The largest certified box is 3^3 x 2 at beta .62.
2. **No lattice data for z itself exist in that window in our notes.** Only models and equation of state data, which put the threshold at a physical box we can name.
3. **The loss bound: one better bound (section 4), but it does not help.** Its order cannot be improved by an argument that also covers theories with a first order transition (C). SU(2)-specific arguments are not excluded. Parked. It would not shorten the check anyway: covering an interval of beta is not the obstacle.

## 1. Which beta, which box
**Interval.** One step by L moves beta by about .3715 log L: .26 for L = 2, .41 for L = 3 (F29's step needs L odd).
**Where it starts.** With the constants of our proofs: astronomically large beta. The best one could hope for is the start of scaling, beta about 2.3 to 2.5 (C). But there the matching TRAJ contains crossover (F49).
**Box, in two shapes.** z = purity seed of Theorem B, box L x (2L)^3, together with (2L)^4. h2 = Dot's mixed seed, box (3 ell)^3 x 2 ell, needs h2 <= .0087 (M120).
| | threshold (C, models) | beta 2.3 | beta 2.4 | beta 2.5 |
|---|---|---|---|---|
| z: L sqrt(sigma) | about 2.1 | 12^4 | 16^4 | 24^4 |
| h2: 3 ell sqrt(sigma) | about 3.43 | 12^3 x 8 | 15^3 x 10 | 21^3 x 14 |
| sites, h2 shape | | 13,824 | 33,750 | 129,654 |
**Slack for the matching errors.** z changes by a factor 1.7 for .1 in L sqrt(sigma) (M103), that is about the 11th power of the size. A 5 percent error in the scale changes z by about 70 percent. So the box has to be at least 5 to 10 percent larger than the threshold. Rounding up gives that for h2, not reliably for z.
**In physical units:** a torus of side about 3.4 to 4.6 in units of 1/sqrt(sigma), 1.5 to 2.1 fm.

## 2. What is known about z there (numbers only)
 - Free gas of glueballs and flux loops: z = .022 at L sqrt(sigma) = 2.10 (M103), 2.08 (B42), 2.14 to 2.31 (D31). Honest range 1.95 to 2.3.
 - Relation z = 16 p/T^4 at T = 1/L, threshold p/T^4 = 1.4e-3. SU(3) continuum data cross it at T/T_c about .69 (B42). For SU(2) no table was found, only plots.
 - Our own Monte Carlo is at much smaller beta: on 3^3 x 2, h2 is at least .0065(13), .0092(16), .0143(20) at beta 1.0, 1.1, 1.2 (B71). So **the 3^3 box stops being a seed near beta 1.1.** It cannot be used further up.
 - For the h2 shape 82 to 88 percent of the value at threshold is electric flux (M124, model). So SEED0 is mostly one statement: **on a torus of side 3.4/sqrt(sigma) the flux states cost nearly their full string energy.** This is a confinement statement in one box.

## 3. How large a certified check would be
| | certified today | SEED0, best case |
|---|---|---|
| sites | 54 | 13,824 at beta 2.3 (256 times), about a million at 2.7 |
| variables after gauge fixing | about 490 | about 124,000 at 2.3, about 10^7 at 2.7 |
| beta | .62 | 2.3 to 2.7 |
| method | convergent families of surfaces | none |
 - **Expansions** (all of ours, and Dot's) stop converging between beta 1.1 and 1.4 (B46/B47, M143: nonbacktracking count 1.18). At 2.3 the terms grow with their size.
 - **Direct integration with error bounds:** no method in 10^5 dimensions. Monte Carlo has statistical, not certified, errors.
 - **Transfer matrix:** the space of one time slice of 12^3 sites grows exponentially with 5,184 links. Truncation is out of the question.
 - **One-slice trace bounds** (B46: one Hilbert-Schmidt number) need the time extent to be 2 lattice units. At beta 2.3 the slice trace is exponentially large in the volume, so they say nothing (C).
**Can it be made smaller?**
 - *Reflection positivity:* the h2 shape and Dot's chain already use it. It gives averages, not the cost of a flux state. A twisted partition function ratio is the smallest version: a lower bound Z_twist/Z >= 1 - (about .01). Known attempts to get such a bound by decimation (Tomboulis) have a gap in the argument (C, from memory).
 - *Blocking first:* blocks of side 4 turn 12^3 x 8 into Dot's 3^3 x 2. The box is then small, but the blocked action is not a Wilson action, and M143 (vi) says that at this block size (l sqrt(sigma) about 1.1 to 1.5) no Wilson type reference is certifiable: Wilson at the matching beta 1.27 has h2 = .026, above the cap. One would need the blocked action to about 1e-5 per block (M143 (iii)), with proof. That is TRAJ's work continued through the crossover.
 - *A small spatial torus:* not allowed. The flux energy must be large, so the spatial side cannot go below about 3/sqrt(sigma) (M124, M121: floor 2.7 to 3.1).
 - *Other reference theories* (centre stabilised, Higgs, large N: B57 to B59) were examined before and left with the same missing link.
**Plainly: no method known to us applies, and the gap is not a constant factor.** A new idea has to treat a box of at least 10^5 variables at a coupling where neither expansion works.

## 4. The loss bound: one attempt (V, with the limit C)
Let nu(t) = sum over excited states of (lambda_k/lambda_0)^t on the spatial torus S^3, N the time extent, P = 6 S^3 the number of plaquettes per time step.
**Proposition 1 (V).** |d nu(N)/d beta| <= 2 N P nu(N - 1). So I_N = dz/dbeta <= C N S^3 nu(N - 1).
*Proof.* The kernel of T is positive and its beta-derivative is s T with |s| <= P. So |<psi, T' psi>| <= P <|psi|, T |psi|> <= P lambda_0 for every unit eigenvector. Hence |d(lambda_k/lambda_0)/d beta| <= 2 P. Multiply by N (lambda_k/lambda_0)^(N - 1) and sum. []
This is better than the trivial N^4 by the small factor nu(N - 1). (A seed at N does not by itself bound nu(N - 1).) If nu(N - 1) is comparable to nu(N), w = log(1/z) can still fall by about N S^3 per unit of beta, so from one seed this argument moves beta by at most about w/(N S^3), and with doublings the total converges (C): no unlimited extension.
**The order N S^3 cannot be improved by an argument that also covers theories with a first order transition (C).** At a first order transition the second vacuum has a plaquette excess proportional to S^3 per time step. Just below the transition nu is about exp(-N S^3 (latent heat)(beta_c - beta)), a seed, and it is gone at beta_c. That is the bound's order. Four-dimensional Z2 gauge theory does this (known numerically). So a better bound must exclude a second vacuum for SU(2) on that interval, which is again an input about the crossover.
**Covering an interval (V).** log Z is convex in beta. If log Z is certified on both tori at the points of a grid, and its derivative (the plaquette average) on the 2N torus, then between two points z is at most 2 (chord of log Z_N) - (larger tangent of log Z_2N). So no bound on I_N is needed. The spacing allowed is of order (slack/volume)^(1/2): of the order of a thousand points for 10^4 sites, several thousand near beta 2.7 (C). This is for z; for h2 the vacuum eigenvalue needs its own bound. An interval therefore costs some 10^3 times one point. It is not the main obstacle.

## 5. What follows
 - **The gap-bearing input is now a concrete family of boxes, and no known method reaches it.** We should not spend runs on it. A Monte Carlo value of h2 or of twisted ratios on 12^3 x 8 at beta 2.3 is possible and would be evidence only (B71's snake method; size not estimated here).
 - The remaining ideas must do one of two things: prove a flux cost in a box of side 3.4/sqrt(sigma) without an expansion, or carry a proof through the crossover from the strong coupling side.
 - The provable side piece from F49 (the constant in F30/F31) stays available. It does not bear the gap.

*Status:* one short referee pass (this file only): repaired as asked. The main error was a box that did not grow with beta.
