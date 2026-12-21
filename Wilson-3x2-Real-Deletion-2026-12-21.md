# Uniform real occupation partition positivity for the 3×2 Wilson strip at β=1

Draft research note, 21 December 2026. The transverse rectangle has 3×2 plaquette cells (4×3 vertices), standard isotropic Wilson coupling β=1. The remaining plane is longitudinal space × Euclidean time.

**Result and scope.** For the actual real, normalized occupation activities of this connector, arbitrary frozen class data and every finite nonwrapping admissible plane domain D, the occupation partition Xi(D) is strictly positive. Its site deletion ratios are uniformly bounded below by exp(−0.189), and the more precise typed bounds below hold. This is NOT a class-contraction theorem, a periodic-pressure theorem, a transfer spectral gap, or the continuum Yang–Mills mass gap.

## Numerical inputs and all-width tail

Let P be a finite connected induced occupation shape of n cells, e its internal edge count, g=e−n+1 its cycle rank, h,v its horizontal and vertical maximal run counts. Let c=Σ over occupied vertices of (horizontal degree)(vertical degree), K=c−2g. The normalization of K here is important: the weighted stencil K8/8 equals K+2, so the global exp(2χ) factor is included in the bounds.

The full actual singleton is positive, z1≥0.002596549853478279, |z1|≤0.034667. The full dimer is real with z2≥−0.000559685599682, |z2|≤0.002573633; use negative cap 0.000559687. These bounds are uniform in class twists. The full unit-square absolute cap is 0.000067431523. For every induced path with n≥3, |z(P)|≤0.002656·0.072136^(n−2). Other shapes through size ten use directed rational caps from the fixed-spin whole-sector local-port computation. All sectors are retained.

For n≥11 let w(P)=1.19^n exp(−0.048 K). The independently replayed full all-width combined weighted absolute tails, over fixed translation-normalized orientations, are:

| marker | upper bound |
| --- | ---: |
| Σ n |z(P)| w(P) | 0.080497566709120279 |
| Σ h |z(P)| w(P) | 0.030092849659407637 |
| Σ v |z(P)| w(P) | 0.039526454531716871 |

These include every finite connected shape n≥11, not merely trees or fixed-width cores. The exact slab tree bound handles full temporal span >9; the direct nearest-column frontier W9−W8 counts span ≤9. Subtraction is by lower coefficients of the SAME positive majorant through the finite head; the exp(0.096) shift correction is included. These are absolute bounds, so also bound negative parts. The arithmetic/geometric scope of the combination was independently replayed.

## Geometric deletion cost

Let N(P) be the closed nearest-neighbor neighborhood. Exterior redundancy gives |N(P)|≤3n+2−K. The local inequality h_x t_x≤degree(x)−1+1_{degree=4} implies K≤4n/3−8/3+2g/3. Indeed all occupied unit squares and full eight-cell rings around empty centers account for distinct bounded faces; this controls the correction from perpendicular pairs in the exterior redundancy count.

The horizontal run graph of P is connected (neighboring row runs sharing a vertical occupied edge). Each run expands into three intervals in N(P); adding runs along a spanning tree overlaps its parent interval in both shared rows, hence adds at most one horizontal component. Therefore h(N)≤h(P)+2, and likewise v(N)≤v(P)+2. Also h(P)+v(P)=n+1−g.

Fix a root x in P and known missing nearest neighbors B disjoint from P. Let kH,kV be their horizontal/vertical counts. Delete N(P) without x and B in a breadth-first order rooted at x; each deletion sees a known hole. More holes can only decrease the assigned lower-log penalty b. Initial B is pairwise nonadjacent; total known horizontal holes across the deletions is E_H(N)−kH, and temporal analogously. If, for nonempty hole masks, b_B≤A−dH kH−dV kV, then with c0=A−dH−dV,

C_B ≤ c0 |N| + dH h(N) + dV v(N) − A − (A−dH)kH − (A−dV)kV.

Set A=.0952, dH=.02735, dV=.0202, c0=.04765, dmax=.02735. The geometric inequalities give

C_B ≤ .1703 n − .04765 K − .02735 g + .12255 − .06785 kH − .075 kV.

Using K≤4n/3−8/3+2g/3, the effective size exponent is at most .170766667<log(1.19), with favorable leftover cycle-rank term. Hence exp C_B ≤ w(P) exp(.12255−.06785 kH−.075 kV).

For one or two specified horizontal holes the number of allowable root placements per shape is at most h; vertical analog v; perpendicular pair min(h,v). Three holes H2,V1 require a temporal leaf isolated in its horizontal run; D2 reflection gives at most h/2 for each specified vertical sign in the reflected sum, analogous for H1,V2. Four holes impossible for n≥2. Thus typed omitted-tail reserves in order kH+3kV=0..8 are [.10,.031,.031,.040,.031,.0155,.040,.020,0]. Actual full tails above strictly fit.

## Simultaneous real ratio induction

For finite D, the exact occupation recurrence is Xi(D)=Xi(D−x)+Σ_{P⊂D,P∋x} z_P Xi(D−N(P)). Assume smaller domains positive, with deletion ratio u in [exp(−b_B),U_B]. Dividing gives u(D)=1+Σ z_P q_P, q_P=Xi(D−N(P))/Xi(D−x)>0 and q_P ≤ exp C_B(P) by the successive smaller inverse ratios. Full absolute caps control the upper bound U_B. The exact witness has nonempty-hole U_B≤1.125. For P={x}, the positive singleton term has q_P≥1.125^{−(4−|B|)}, because every remaining neighbor after removing x has x as a known hole. Discard other positive terms and bound negative terms by their negative caps times exp C_B. Thus no circular use of upper/lower ratios: every invoked ratio is in a smaller domain.

Use b=[.189,.0618,.0405,.075,.0439,.0168,.052,.0216,.00005], typed as kH+3kV. These are monotone under additional holes and satisfy the nonempty affine inequality above. For the finite head use the exact greedy deletion order (largest number of known holes first) and aggregate counts in each of the nine types; all 12,871 D2 shape representatives through size ten, all compatible root-hole masks and root placements, with reflected multiplicities. Directed Taylor exp upper through term 40 plus two next terms, reciprocal lower for negative arguments, and fourth-order alternating lower for 1−exp(−b). Tail uses the typed reserves above. The positive singleton term uses rational lower .00259654·(8/9)^(4−|B|). All arithmetic below is integers divided by 10^18.

| type | upper U_B numerator | strict lower margin numerator |
|---:|---:|---:|
|0|1231469374757262156|321102727535251|
|1|1113249360388516572|97248628668337|
|2|1087454828168982386|72028769841045|
|3|1124701842957279940|257679518719238|
|4|1089903016685085583|247328660512224|
|5|1058498873082198393|390440117723261|
|6|1096772733116964966|471190801282891|
|7|1062599944298323950|441530084645368|
|8|1034667000000000000|2646538750020832|

The lower margin means 1−exp(−b) minus the negative sum plus the positive singleton term. Every margin is strictly positive; maximum nonempty upper bound 1.124701842957279940<1.125. With Xi(empty)=1, induction establishes the claimed all-size real positivity and uniform deletion bounds.

## Verification and limitations

Independent replays checked the all-width tail partition, seam correction arithmetic, typed hole geometry, and every induction row. This manuscript is a compressed numerical certificate; the full spin enumeration and finite-head count data are needed for independent external reproduction, and are being preserved with the research checkpoint. It is an audited intermediate result, not external peer review. It gives no complex zero-free assertion, no result for arbitrary polymer subcollections that omit the positive singleton, no full class response contraction, and no transfer or continuum mass-gap conclusion.
