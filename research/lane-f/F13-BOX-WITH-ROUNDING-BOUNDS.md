# F13. The box values with rigorous rounding bounds, and what they give for spin 1/2
Lane F, Dec 30 2026. Asked for by M212. V = argued, C = computed. **Not refereed yet.** Notation of F9, F11, F12. Weight e^{(beta/2) tr U}, u = I2(beta)/I1(beta).

## 1. Rounding (V + C, f13/wired_cert.cpp, cert.out)
The program only adds and multiplies positive floats, so relative errors add up and never amplify. Counting every operation (36 link updates per time step, 3.01 eps each, eps = 2^-24, normalisation, double sums of 2^28 terms) the final even and odd sums are right to 8e-5 relative at T = 6.
sigma_p = (A - B)/(A + B) is then bounded with A pushed up and B pushed down. No underflow (smallest stored ratio before the plaquette factor 6e-3, plaquette factor >= 1e-15).
Assumed: IEEE rounding without fused or fast-math reordering (compiled with -ffp-contract=off), pow correct to 1e-15.
| u' | .23 | .24 | .25 | .26 | .27 | .28 | .30 |
|---|---|---|---|---|---|---|---|
| q(u') <= | .0019971 | .0028023 | .0039794 | .0057419 | .0084490 | .0127093 | .0304039 |
These bound q on all of Z^4 (wired box, Griffiths).

## 2. All spin-1/2 polymers, crowded and self-touching included (C on V statements): beta <= .54
Use F9's vertex bound for EVERY one of the 131,071 vertex classes (exact table), not only the tame ones: if r = max over classes of r_v < 1, then S(x) <= 48u^6 e^{12x} + 3[q - 4u'^6(1-3q)^12] r^10 for the full spin-1/2 sum. Rate mu = max (x - S(x)):
| beta | .30 | .40 | .45 | .50 | .52 | .54 | .56 |
|---|---|---|---|---|---|---|---|
| mu | .395 | .333 | .267 | .140 | .084 | .029 | fails |
So for beta <= .54 the spin-1/2 sector has no open item: no Monte Carlo number, no exceptional class of surfaces. What limits it is the full star (24 corners), not q.
Spin-1 and higher plaquettes are NOT included, so this is not yet a statement about SU(2). Do not call it new or furthest: Dot's finite-volume proofs reach .62 and an unrefereed record (Zenodo 24592591) claims about .53.

## 3. Sets without a closed loop of touching links (F12): beta <= .85
| beta | .60 | .70 | .75 | .80 | .84 | .85 | .86 |
|---|---|---|---|---|---|---|---|
| mu | .168 | .093 | .060 | .0295 | .0064 | .0008 | fails |
Best u' = .24. This replaces M212's .025 at .80.

## 4. Why closed loops of touching links resist even at beta = .75 (V as a description, no bound)
One loop alone is cheap. The difficulty is several far-apart loops on the same surface: their number is not bounded by the area slack (2^b1 can grow like 2.2 per plaquette on dense sets, against a slack of about 1.2 to 1.3), and
the estimate for one loop, multiplied over all positions, does not see that the loops must be joined by the same surface. A proof needs a joint bound for "these loops are touching AND lie on one connected surface", i.e. a tree estimate for open surfaces between loops.
A route not tried: treat each loop with its star as a vertex and the open surfaces between loops as edges, bounding the edges by <sigma_boundary> in Z2 gauge theory (M204's exact identity), and sum over trees.
