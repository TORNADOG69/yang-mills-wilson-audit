# A product-tail bound for clusters of bad staple insertions

2026-12-05 UTC. A one-scale result for the original periodic 4D SU(2) Wilson law. Assumptions, normalization, and partition-function bound are those in Fixed-Link-Staple-Errors.md: L=4·2^n, n≥1, β≥1, L≥1+log β.

Call a vertex bad if any of its four outgoing links has anchored absolute error R>δ. There exist absolute c>0, C<∞ such that, for every deterministic vertex set S and βδ≥1,

    P(all vertices in S bad) ≤ min(1, C exp(-c sqrt(βδ)))^(|S|/256).

This is a joint bound, not an assumption of independence.

Proof. Let u_e=βD_e. R_e≤C_1(u_e+u_e²)/β, so R_e>δ implies u_e>c_1 sqrt(βδ) for βδ≥1, with c_1 sufficiently small. Also u_e≤10β Σ_{p∋e} E_p. Consequently the bad-vertex indicator is bounded pointwise by

    exp(-c_1 sqrt(βδ)/20) Σ_{e outgoing} exp((β/2) Σ_{p∋e} E_p).

Choose a residue class modulo 4 in all coordinates containing at least |S|/256 vertices. Translate the 4-block partition so that the vertices in this class occupy relative coordinate (1,1,1,1). They are in distinct blocks. The four outgoing link stars lie in the corresponding closed block. Every plaquette in each star includes a link with both endpoints strictly inside the block, even when its transverse edge touches a boundary. No star plaquette is fully contained in a block-boundary hyperplane. This remains true under the block reflections.

For each occupied block pull back its bad-vertex indicator to a reference block before applying the multi-function chessboard inequality. On dissemination its support can move to reflected interior offsets, and outgoing edges may reverse, but the same pointwise bound holds with four reflected stars in each block. In the expansion over one of four stars per block, each term picks disjoint plaquettes across blocks (overlap would require a plaquette entirely on their common boundary). Each term thus has expectation at most Z(β/2)/Z(β). For N=(L/4)^4 blocks, the 1/N power of every disseminated expectation is at most 4 exp(-c_1 sqrt(βδ)/20) [Z(β/2)/Z(β)]^(1/N). The last ratio is bounded uniformly by the earlier partition-function sandwich. Multiplying the factors over the occupied blocks and using the trivial bound 1 proves the result.

Consequence. Write q=min(1, C exp(-c sqrt(βδ))) and let graph adjacency be nearest-neighbor on the torus. For n≥1, the chance that any all-bad simple path of n vertices exists is at most L⁴ (8q^(1/256))^n by counting paths. This rules out percolation in subsequential infinite-volume periodic laws when 8q^(1/256)<1 (apply the count from a fixed site, without L⁴, and take a countable union over sites). At any fixed δ>0 and sufficiently large β it also rules out bad clusters spanning a fixed positive physical diameter on a fixed physical torus at a→0: take n of order 1/a and L of order 1/a. It does not say there are no bad vertices, control good-region accumulation, justify a blocked Wilson law, or supply a state-uniform transfer insertion bound. It is a specialization of standard chessboard methods, not a claim of novelty.

Checks: check_staple_blocks.py enumerates link stars, verifies every star lies in its reference 4-block with a strictly interior link, and checks that the reflected star collections do not overlap across blocks on tori of side 8 and 16. The algebra above, not the finite test, gives the all-volume bound.

Transfer-state criterion for this event only. On any fixed physical torus, if A_a is the event of a bad cluster of diameter at least r>0, the path bound gives log(1/P(A_a)) ≥ c_r sqrt(βδ)/a for fixed δ and sufficiently small a. For any probability Q<<P, binary data processing for relative entropy gives Q(A_a) ≤ (H(Q|P)+log 2)/log(1/P(A_a)). Thus the conclusion survives reweightings of entropy o(sqrt(βδ)/a); a uniform L^q bound on the full path density is not needed for this event. No such entropy growth bound has been proved here for transfer states. Even if it were, absence of large clusters does not estimate the transfer insertion at a specified point.

Reference: [Biskup, Theorem 5.8 and Corollary 5.9](https://www.math.ucla.edu/~biskup/PDFs/papers/Biskup-Prague-notes.pdf#page=44); see the fixed-link note for literature on Wilson plaquette-source multireflections.
