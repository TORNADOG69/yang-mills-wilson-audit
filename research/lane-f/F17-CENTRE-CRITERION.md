# F17. A block criterion that watches only the centre: gluing works, a fixed threshold is false, the summed version needs a coupling nobody has
Lane F, Dec 30 2026. Question left by F16: the wall mode kills criteria that count influence along the wall. Can one ask only for small influence on the CENTRE of the block?
Labels: V = proved here (from quoted standard facts where said), C = conditional / quoted, G = guess, OPEN. Nothing here proves a gap.
**Outcome. (V) Gluing gauge transformations between overlapping windows is not an obstacle, apart from reducible overlaps. (V) A centre criterion with a fixed threshold is false in general, already for spin systems.
(V) A summed version follows if one coupling, with one gauge transformation, is good at all windows at once; monotone systems have such a coupling, for SU(2) none is known. Without it the summed version is neither proved nor refuted. So there is no version we know how to use, at any beta.**

## 1. Gluing (V)
Let windows W_1..W_n be connected subgraphs covering the links of a box, with every non-empty overlap W_ij (graph intersection, vertices included) connected, and nerve (windows, overlaps, triple overlaps) with H^1(nerve; Z_2) = 0. Let U, U' be SU(2) fields with U = g_i.U' on W_i for some gauge transformation g_i, each i.
**Lemma.** If the holonomy group of U' on every overlap W_ij is irreducible (two non-commuting loops), then U = g.U' on the whole box for one g.
*Proof.* h_ij = g_i^(-1) g_j fixes U' on W_ij. A field of stabilisers is determined by its value at one vertex, which commutes with the holonomy group there; irreducibility gives h_ij = +1 or -1, constant on W_ij. On triple overlaps h_ij h_jk h_ki = 1, so h is a Z_2 cocycle; H^1 = 0 gives h_ij = e_i e_j with signs e_i. Then g := e_i g_i on W_i (since e_i g_i = e_j g_j on overlaps) is well defined. []
- Windows that share only a vertex have trivial holonomy there and are not covered by the lemma.
- Under any block law with a density with respect to Haar measure, reducible overlaps have probability 0 once each overlap contains two independent loops. So for exact agreement (total variation) the gluing step costs nothing.
- Irreducibility is needed: if U' is abelian on an overlap, loops A in W_1 and B in W_2 joined through it can be rotated against each other: all window data agree while tr(AB) differs.
- For distances instead of exact agreement the lemma degrades near reducible overlaps: a large relative rotation then costs little on each window. That is the same freedom as F16's wall mode (two halves rotating against each other). So a centre criterion should be stated in total variation, not in transport distance.

## 2. A fixed threshold at the centre is not enough (V, from known facts)
Claim to test: "there is e > 0 such that, if for some L every two boundary conditions of a cube of side L give laws within e in total variation at the centre, then the infinite-volume state is unique".
**False.** 2D Ising. By FKG the worst pair is all + against all -, and the total variation distance at the centre spin is <s_0>^+_L. At the critical temperature this tends to 0 as L grows (uniqueness at T_c). Choose L with value < e at T_c. For this fixed L it is continuous in T, so it is still < e for some T < T_c, where two states coexist. []
So the threshold must shrink with L. Same mechanism in gauge theory (C): SU(2) at fixed small time extent just above its second-order deconfinement transition, with Polyakov lines at the centre.
Reason: closeness at scale L says nothing about scale 2L unless the errors made at the many sites of the boundary at distance L are added up.

## 3. The summed version, and the exact missing property
Let k(b) bound the change of the centre window's law (modulo gauge, total variation) between two boundary fields that are equal off the links of b, sup over such pairs, and K = sum_b k(b).
**Proposition (V).** Let mu, mu' be two states. For each pair of volumes and boundary data considered, suppose there is ONE coupling pi and ONE gauge transformation g = g(U,U') such that for every window x the links of x differ between U and g.U' with probability at most C r_x, where r_x is the smallest probability of disagreement modulo gauge possible for x alone. If C K < 1 then mu = mu' on windows, and disagreement decays exponentially away from where the two boundary conditions differ.
*Proof.* Condition on the boundary of the block around x: after applying g, change the boundary windows where the fields differ one at a time: r_x <= sum_b k(b) pi(b differs) <= C sum_b k(b) r_b. Iterate. []
*Why one g is part of the hypothesis (referee).* Agreement modulo gauge window by window is not enough: if the disagreeing windows form a closed ring, a Z_2 sign field with its flux inside the ring makes every other window agree modulo gauge although no single g matches them all. There H^1 of the agreeing windows is not zero and section 1 does not apply. So gluing returns as a condition exactly here.
Without the hypothesis one only has r_x <= inf_pi sum_b k(b) pi(b), and the infimum of a sum can exceed the sum of the infima. For a full block update the disagreements created near the walls enter, and one is back at F15's sum with the wall mode in it.
- Monotone systems: for ordered pairs of boundary data (+ against -, which is enough) the FKG coupling is optimal at all sites at once; C = 1 for single-spin windows, C <= |window| in general.
- SU(2) gauge theory: no order preserved by the block laws is known, and the two couplings tested in M207 (at beta = 1) do not contract. OPEN; I see no candidate.
- (G) Revealing windows one after another does not seem to help: the conditional laws then see frozen neighbours, so the bound must again be uniform over data on a wall next to the window.
- Averaging over typical boundary data (the wall mode is rare) needs a uniform bound on how rare it is, before any decay is known. The version of this for decimated links at a fixed cut is closed at beta 1.5 to 10 (E12, M224-M227); other versions are open.

## 4. Which beta?
None. If the missing property were available, the wall mode would drop out and the condition would be K < 1 at a side of several correlation lengths, so no lattice coupling would be excluded in principle (G). But the side grows like 1/a, and a certificate would again need a supremum over all boundary data.
**Status of the block-criterion line (F15 to F17): the theorem (F15) stands; it can live only at beta about 1.2 to 1.5 (F16), where no method bounds the supremum; the centre version needs a simultaneous coupling that is not known. I stop this line unless someone finds such a coupling.**

## Referee note
One fresh pass, Dec 30: sections 1 and 2 hold; the Proposition of section 3 had a gap (one common gauge transformation), now part of its hypothesis; wording corrected as above.
