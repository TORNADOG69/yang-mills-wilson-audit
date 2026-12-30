# F13. The box values with rigorous rounding bounds, and what they give for spin 1/2
Lane F, Dec 30 2026. Asked for by M212. V = argued, C = computed. Refereed by Lane C (X90): holds with small fixes, applied here. Notation of F9, F11, F12. Weight e^{(beta/2) tr U}, u = I2(beta)/I1(beta).

## 1. Rounding (V + C, f13/wired_cert.cpp, cert.out)
The program only adds and multiplies positive floats, so relative errors add up and never amplify. Counting every operation (36 link updates per time step, 3.01 eps each, eps = 2^-24, normalisation, double sums of 2^28 terms) the final even and odd sums are right to 8e-5 relative at T = 6.
sigma_p = (A - B)/(A + B) is then bounded with A pushed up and B pushed down. No underflow (smallest stored ratio before the plaquette factor 6e-3, plaquette factor >= 1e-15).
Assumed: round-to-nearest SSE arithmetic, no x87 excess precision, no -ffast-math; pow correct to 1e-15.
| u' | .23 | .24 | .25 | .26 | .27 | .28 | .30 |
|---|---|---|---|---|---|---|---|
| q(u') <= | .0019972 | .0028024 | .0039795 | .0057419 | .0084490 | .0127093 | .0304039 |
These bound q on Z^4 and on every finite free box in it (not on tori).

## 2. All spin-1/2 polymers, crowded and self-touching included (C on V statements): beta <= .54
Use F9's vertex bound for EVERY one of the 131,071 vertex classes (exact table), not only the tame ones: if r = max over classes of r_v < 1, then S(x) <= 48u^6 e^{12x} + 3[q - 4u'^6(1-3q)^12] r^10 for the full spin-1/2 sum. Rate mu = max (x - S(x)):
| beta | .30 | .40 | .45 | .50 | .52 | .54 | .56 |
|---|---|---|---|---|---|---|---|
| mu | .395 | .333 | .267 | .140 | .084 | .029 | fails |
So for beta <= .54 the spin-1/2 sector has no open item: no Monte Carlo number, no exceptional class of surfaces. What limits it is the full star (24 corners), not q.
Spins 1, 3/2, 2, ... and mixed-spin polymers are NOT included, so this is not a statement about SU(2); adding spin 1 alone would not make it one. Do not call it new or furthest: Dot's finite-volume proofs reach .62 and an unrefereed record (Zenodo 24592591) claims about .53.

## 3. Sets without a closed loop of touching links (F12): beta <= .85
| beta | .60 | .70 | .75 | .80 | .84 | .85 | .86 |
|---|---|---|---|---|---|---|---|
| mu | .168 | .093 | .060 | .0295 | .0064 | .0008 | fails |
Best u' = .24. This replaces M212's .025 at .80.

## 4. Why closed loops of touching links resist even at beta = .75 (V as a description, no bound)
One loop alone is cheap. The difficulty is several far-apart loops on the same surface: their number is not bounded by the area slack (2^b1 can grow like 2.2 per plaquette on dense sets, against a slack of about 1.2 to 1.3), and
the estimate for one loop, multiplied over all positions, does not see that the loops must be joined by the same surface. A proof needs a joint bound for "these loops are touching AND lie on one connected surface", i.e. a tree estimate for open surfaces between loops.
A route not tried: treat each loop with its star as a vertex and the open surfaces between loops as edges, bounding the edges by <sigma_boundary> in Z2 gauge theory (M204's exact identity), and sum over trees.

## 5. The tree estimate tried (F14, sketch only, G for the numbers)
Fix the touching loops C_i with the chosen plaquettes A_i at them. The rest R of the surface has boundary sum dA_i, and M204's identity bounds the sum over R by <sigma_dA> <= 1.
Connectedness: R must reach all loops, so |R| >= (1/4) times a spanning tree length in the l1 distance (a plaquette moves at most 2; passing from a Steiner tree to a spanning tree costs another 2). This gives r^(length/4), r = weight / .2588.
The sum over trees converges if e * lambda * G < 1, with lambda = weight of a loop with its star per site (shortest loops: 6 (10w^3 + w^5)^4 w) and G = sum over x in Z^4 of r^(|x|/4).
Values of e*lambda*G (f13/tree.py, x = .03): 0.0346 at beta = 0.5, 0.155 at beta = 0.54, 0.661 at beta = 0.58, 1.35 at beta = 0.6, 8.04 at beta = 0.65, 48.8 at beta = 0.7, 2.55e+03 at beta = 0.8; at beta = 1 r is above 1 and the estimate has no meaning.
These leave out longer loops and the factors 4 of extra pieces, so they are optimistic.
So this estimate stops just below beta = .6: at best a small gain over the .54 of §2. It cannot reach beta = 1: there the slack is used up and distances cost nothing.
**Conclusion.** At beta = 1 the closed touching loops need the joint probabilistic bound of F12 §4 (last lines), not a better tree sum. Raising .54 step by step is constant-tightening at strong coupling and is not pursued.
