# B63: independent audit of Dot's far simple-cycle tail (two notes, research/dot-ir-r7-20261223 @ 05d951b) (Lane B, 23:35 UTC Dec 24)

Notes audited: 2026-12-24-r7-matching-far-simple-tail.md (trace bound) and 2026-12-24-r7-far-simple-matching-overlap-tail.md
(positive overlap moments, whole simple-tail block). Lane B's code: b63/tail.py, b63/overlap.py, b63/color.py. Own code,
different implementation (floating log-space, mpmath for the matching optimisation), not a run of Dot's checker.
**Verdict: both hold (V for the combinatorics, C for the two cited inputs below). Not huge; it is a small piece of the finite β = 1 seed.**

## Checked step by step
1. Cycle → two ordered k-matchings, exactly 2 per cycle; second matching is a perfect matching of the endpoint bipartite
   graph minus the first, row degree ≤ 5; Brégman gives ≤ (5!)^{k/5}. The 4³ torus is bipartite and simple. V.
2. Davies–Jenssen–Perkins–Roberts (J. LMS 2017): normalised matching partition function of a d-regular graph ≤ that of
   K_{d,d}; used as M_k t^k ≤ Z_{K66}(t)^{16/3}. Statement matches the paper as I know it. C (cited theorem).
3. Non-backtracking bound 64·6·5^{L−2}/(2L). V.
4. Conflict degree ≤ 6 on a simple cycle (2 adjacent perpendicular links + 4 opposite links), so a greedy mask of size
   ⌈L/7⌉ exists. V.
5. Run counting (L/c)C(j−1,c−1)C(L−j−1,c−1); B's gaps must have length ≥ 1 because distinct runs of a simple A have
   distinct endpoints, so B can never join two runs directly; 5^{h−1} per gap; edge-transitivity bound N_M·M/192;
   containment forces equality. V.
6. Tail-moment identity Σ f(I) = f(0)·#pairs + Σ_i [f(i)−f(i−1)]·#{I ≥ i} with #{I ≥ i} ≤ C_j / binom(i,j); f is nondecreasing. V.
7. Four-colouring c_i(x) = α_i + Σ_{j≠i}(x_j mod 2)β_ij: every one of the 192 plaquettes of the 4³ torus carries 4 colours (b63/color.py). V.
8. Colour-class conditioning: same-colour links share no plaquette, so they are conditionally independent; conditional covariance
   vanishes; forecast |Tr| ≤ 2ρ^k with ρ = r₁(4) = 0.658048 (κ ≤ 4 at β = 1); geometric mean over colours gives
   ρ^{(L+M)/2−I} and the (r/ρ) exponent ≥ ½(min(L−I,11)+min(M−I,11)). V given input (ii).
Cited inputs taken as given (audited elsewhere by Dot's reviewer, not by me): (i) ‖r₂‖_{L²₂} ≤ .275, (ii) the actual marginal L²₂ norm r = .576.

## Numbers (mine vs Dot's outward-rounded)
| bound | Lane B | Dot |
|---|---|---|
| trace, L ≥ 54 | 0.0196430 | < 0.019643368 |
| trace, L ≥ 56 | 7.04899e−4 | < 7.04979e−4 |
| trace, L ≥ 58 | 1.73458e−5 | < 1.73460e−5 |
| trace, L ≥ 60 | 2.68814e−7 | < 2.68928e−7 |
| whole block HS², L,M ≥ 52 | 1.99006e−4 | < 1.99366e−4 |
| L,M ≥ 54 | 5.16155e−7 | < 5.16175e−7 |
| L,M ≥ 56 | 7.21112e−10 | < 7.21268e−10 |
| L,M ≥ 58 | 5.79883e−13 | < 5.7990e−13 |
Every value of mine sits just under Dot's, as outward rounding should give. Sanity: the matching bound is far weaker than the
true count at short lengths (L = 18: 1.5e18 vs exact 5.0e10), so the non-backtracking bound is the one used there.

## Where it stops (Dot says the same)
Simple lengths 20–52, and every mixed, repeated or disconnected family, are not bounded usefully here. This closes only the far tail.
