# F16. The worst boundary found loses its grip as the block grows; where the criterion of F15 would be met
Lane F, Dec 30 2026. Same setting and notation as F15 (= Lane C's X91): Gamma = sum_b D_V(b)/|V|, |dV|/|V| = 6/L, criterion Gamma < 1, i.e. L > 6 D. All numbers N (Monte Carlo) unless marked. **Evidence only; nothing is certified.**
**Answer (replaces a first version that the referee broke).**
- **beta = 2.4 and above: closed for practical purposes.** One explicit family of boundaries forces side > 48 at 2.4 (lower bound, still rising at side 10) and > 200 at 2.7. The needed side grows much faster than the correlation length.
- **beta = 2.0 to 2.2:** the same family needs side at least 7 to 8 at 2.0 and about 15 at 2.2; other estimates at 2.0 are 2 to 4 times larger.
- **beta = 1.2 and 1.5:** nothing found keeps Gamma above 1 at every side. The worst cases found ask for side about 4 and 6 to 7. These are search results, so only lower bounds.
What does the damage is not a vortex sheet but a soft collective motion along the wall of the block (§2).

## 1. Search with a near-field objective (f16/orb16.cpp, design.py)
Objective: F15's near-field D (plaquettes at and next to b). Moves: sign flips and rotations of the boundary links within two steps of b; every gain is confirmed with fresh samples; 100 to 8,000 steps; final value with new samples.
Links b are split by position: "face" (away from the rim of a flat face) and "corner" (rim). As L grows only faces matter (rim links are a fraction ~1/L).
| beta | side 1 | side 2, face | side 3, face | side 3, corner | side 4, face | F15's designed star, side 1 |
|---|---|---|---|---|---|---|
| 1.2 | .57 | .45 | .42 | .47 | | .63 |
| 1.5 | .82 | .63 | .56, .54 | .68 | .55 | .87 |
| 2.0 | 1.25 | .98 | .83 | .99 | .83 | 1.38 |
For comparison, untouched Haar data at side 5: .45, .58, .80; at side 6: .61 (1.5), .86 (2.0), 1.05 (2.4).
On this measure the search gains almost nothing over random data at sides 3 and 4. **That is misleading**: the objective sees only plaquettes next to b, so it cannot see many links moving together. At beta <= 1.5 the referee's far-field estimates agree with it to about 30 percent; at 2.0 they do not.
Designed boundaries, sides 2, 3, 4 (beta 1.5 / 2.0): a cluster of normal links with cancelling couplings on its rim .54 to .57 / .78 to .85; the same rim on all faces .49 to .58 / .63 to .73; **centre-vortex sheet .45 to .46 / .47 to .50, the smallest of all**; sheet with noise .53 to .54 / .70 to .76.
A vortex sheet through the block is therefore not a bad boundary here at beta <= 2. (Main's M223 concerns coarse data inside the block and larger beta; this says nothing against it.)
Control: a random gauge transformation at the outer vertices leaves D unchanged (.504 against .508).

## 2. The soft wall mode (N; f16/soft.cpp)
**Boundary.** All boundary links +1, except those crossing the hyperplane between x1 = c and c+1, which carry checkerboard signs on every face. The +1 links tie the normal links of each half together; the mixed signs cancel the tie between the halves.
So the two halves can rotate against each other by a common SU(2) element h, and rotating one crossing link b tilts h for the whole wall region.
**Strict lower bound.** H_y = n t n'^(-1) at a crossing boundary plaquette is invariant under the interior gauge group. A sum of Im_a H_y over link-disjoint plaquettes is 1-Lipschitz in every link, so D_V(b) >= LOW := beta sum_y <Im_a H_b Im_a H_y>. The only error is statistical (a few percent).
LOW averaged over the links b of the cut:
| beta | side 3 | 4 | 6 | 8 | 10 | side needed, 6 LOW |
|---|---|---|---|---|---|---|
| 1.2 | .31 | .31 | | | | 2 |
| 1.5 | .43 | .43 | .43 | | | 3 |
| 2.0 | 1.05 | 1.09 | 1.06 | 1.04 | | 6 to 8 |
| 2.2 | 1.59 | 2.03 | 2.32 | 2.26 | 2.39 | 14 to 15 |
| 2.4 | 2.30 | 3.59 | 6.04 | 7.35 | 8.1(5) | > 48 |
| 2.7 | | 6.56 | 14.5 | 23.9 | 35.5(1.0) | > 200, not saturated |
(Links near the centre of a face reach 1.3 at beta = 2.0 and 9.5(8) at 2.4.) Random or striped signs instead of the checkerboard give the same at side 3 (.93, 1.13).
The value saturates in the side: at 1.5 at once, at 2.0 from side 3 to 4, at 2.2 near side 6, at 2.4 beyond side 10. So the mode has a finite correlation length along the wall, which grows fast: the saturated LOW is multiplied by about 2.3 from beta 2.0 to 2.2 and by at least 3.5 from 2.2 to 2.4.
A physical length grows only by a factor of about 1.7 to 1.9 per .2 in beta there (G, from the usual scale setting).
Interpretation (G): a two-dimensional sigma model living on the cut of the wall, with the checkerboard field forcing h into the imaginary directions (S^2). This is the same mechanism as M223's hidden O(3) model, produced here by boundary data instead of coarse data.
**Independent confirmation.** The referee's own boundaries and code (two clusters of outer vertices, link-disjoint test functions) give LOWER = 1.50, 1.38, 1.32 for face links at sides 2, 3, 4 at beta = 2.0, and 1.74, 2.87, 4.0 for rim links, growing about like L up to side 4; at 1.5 .50 to .69, at 1.2 .35 to .40. With a transport estimate (not a bound): 2.4 to 4.9 at 2.0, .6 to 1.1 at 1.5, .5 to .6 at 1.2.
**Meaning.** Every boundary link can be put on such a cut, and the criterion takes the supremum for each link separately. So Gamma >= about 6 LOW / L. At beta = 2.4 that is still about 5 at side 10.
It is an effect at the wall, not in the interior: uniform control of what happens next to the boundary fails at weak coupling although the bulk is confining. Statistical mechanics knows this difference (weak mixing in the bulk against strong mixing up to the boundary).
**Consequence beyond F15.** Any certificate asking for strong mixing or small total influence uniformly over ALL boundary data, including influence along the wall, meets this mode. That covers F15, X91 and the finite-size conditions behind M206. They remain possible at beta about 1.2 to 1.5 and are hopeless in the scaling region.

## 3. Sanity test: a theory without decay does not pass (C, f16/free.py)
For the free Maxwell field (real-valued links) the same quantity can be computed exactly. In d = 4, Gamma_free = 2.00, 2.07, 2.07, 2.06 at sides 1, 2, 3, 4; in d = 3, 2.00, 1.96, 1.92, 1.90 at sides 2, 4, 6, 8 (least-squares gauge; an l1 optimisation over the gauge changes nothing visible).
It neither falls like 1/L nor drops below 1: a massless field has D = .34 L. So the criterion separates the two behaviours, as it must.
It is a consistency check, not a test of the theorem (referee: matrix, sign, gauge and boundary set are right; l1 optimum confirmed by duality).
I first read this as "the side needed is a fixed physical size". §2 shows that this is wrong for the supremum over boundaries.

## 4. Can the supremum over boundaries be bounded rigorously?
- Logic (V): any bound on D_V(b) uniform in the block AND in the boundary data suffices, however large, since L can then be increased; even D <= cL with c < 1/6 would do (the free field has c = .34).
- Easy bounds are far off. Gauge averaging gives D <= (pi beta/4)|V|. A bound C sqrt(|V|) would follow from a spectral gap uniform in the block and the boundary, which is itself open.
- At a fixed side (5 at beta = 1.2) one would need integrals over 3,000 links for every boundary; M217 rules out all known exact methods at side 3 already.
- Smaller certified blocks do not help: a block that satisfies the criterion is needed to start any induction. Side 1 (8 links, 24 couplings, 8 spins on S^3) is the only size where a certified supremum looks possible. It needs D < 1/6, i.e. beta below about .45 to .5 (referee's estimate with random signs: .174 near .5, .197 at .55).
- I know no method in between, so the uniform bound is open at beta = 1.2 to 1.5 and the route is closed in practice from about 2.2 on.
- A way around the wall mode, not worked out (OPEN): ask only for small influence of the boundary on the CENTRE of the block. The wall mode does not reach the centre if the bulk confines. For spin systems this gives uniqueness and decay. For gauge fields the local couplings obtained in overlapping blocks would have to be glued with one common gauge transformation, and I have no argument for that step.

## Referee note
One fresh pass, Dec 30. It broke the first version's claim at beta = 2.0 by exhibiting the collective mode; §2 was then measured with a separate program and agrees with the referee's bounds where they overlap (1.38 against 1.29 for a face link at side 3). The final table of §2 has not been through a second referee.
