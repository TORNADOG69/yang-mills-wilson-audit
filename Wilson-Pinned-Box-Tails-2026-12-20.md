# Pinned-box Wilson defect concentration under the two-cut marked law

20 December 2026. Base 9179cb5593f0142879f2ab711a8b5b726b520b69. Builds on [#36](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/36) and [#251](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/251).

## 1. Exterior-uniform comparison with pinned interior links

Use normalized link Haar measures, isotropic SU(2) Wilson density proportional to exp(−β∑d_p), and d_p=1−ReTr(U_p)/2 in [0,2]. Let B be an ordinary embedded cube of L≥3 vertices per side (ambient periods at least L+2). An internal edge has both endpoints in B. Fix arbitrary exterior link values and a deterministic subset F of f internal links. Let R be the remaining mutable internal edges, Q_R the interior faces with all four edges in R, and π_L the unpinned periodic Wilson law on the L⁴ vertex torus at the same β, identifying its nonwrapping internal edges with B. For every nonnegative measurable h of R the canonical finite-volume conditional specification satisfies

    E_W[h(R) | exterior,F] ≤ exp(72βL³+24βf) E_{π_L}[h(R)].   (1)

Proof. Compare both laws to the reference probability on R with only the common action ∑_{p∈Q_R} d_p. The crossing faces meeting an internal edge leave through one coordinate facet and have an inside tangential edge; their count is M_cross=8·3·(L−1)L². Interior faces omitted by F are at most 6f, since each link meets six plaquettes. The conditional density before normalization differs from the reference by a factor between exp(−2β(M_cross+6f)) and 1; constant-only factors cancel. Divide by its mean for the upper comparison. In the periodic law integrate over F and artificial wrap links. There are M_wrap=6L⁴−6(L−1)²L²=6(2L−1)L² extra wrap faces and at most 6f other deleted faces. The integrated factor lies in [exp(−2β(M_wrap+6f)),1] pointwise on R. Its normalized marginal dominates the reference by the same lower factor. Combining costs gives 2β(36L³−30L²+12f)≤72βL³+24βf. No independence, convexity or mass gap is used.

## 2. Weighted conditional face tails

Let nonnegative deterministic weights w_p be supported on Q_R; W=∑w_p>0, w*=max w_p, N_eff=W/w*. For v>3/2 define I(v)=v−3/2−(3/2)log(2v/3)>0. Then

    P_W(∑w_p βd_p ≥ vW | exterior,F) ≤ min{1,exp(72βL³+24βf−N_eff I(v))}.   (2)

Indeed #36 bounds the periodic moment generating function with sources λβw_p/w*, 0<λ<1. Convexity gives −log(1−λw_p/w*)≤(w_p/w*)[−log(1−λ)]. The log moment is bounded by −(3/2)N_eff log(1−λ). Apply Chernoff at λ=1−3/(2v) and (1). Uniform weights over m distinct free faces give N_eff=m. If f≤κL³, N_eff≥αL⁴ and L≥(144+48κ)β/[αI(v)], (2) is bounded by exp(−N_eff I(v)/2). Thus the threshold can be any fixed v>3/2 with an appropriate fixed L/β. Thin face lists do not in general pay the surface cost. Selection of weights using only already frozen data is allowed by conditioning first, not selection by unrevealed mutable edges.

A stronger *one-sided MGF* cost follows without changing the symmetric density comparison (1): the reference free-link law is obtained from the periodic law by deleting all faces D outside Q_R, with |D|≤M_wrap+6f, and then marginalizing F and wraps. Its moment of the eligible sources is a periodic moment with those additional full-deletion sources β on D divided by E_{π_L} exp(β∑_D d_p)≥1. The first bound of #36 (which allows full deletion) charges only z(β)^{−|D|} on D, where z(β)=∫exp(−βd(g))dg. In the host comparison, every nonconstant omitted face has a proper nonempty subset of mutable edges in its four-cycle. At some vertex exactly one of these mutable edges is incident. Local gauge action on the R edges preserves the reference law and kills the expected trace of this face, even with its fixed edges held constant. Thus E_ref d_p=1. Jensen bounds the normalization of the host extra weight below by exp(−β N_host), N_host≤M_cross+6f; the unnormalized weight is at most 1 after dropping constant-only factors. We may therefore replace the cost in (2) by

    β(M_cross+6f)+(M_wrap+6f) log(1/z(β)).               (2a)

Here log(1/z(β))=O(log β) at β≥1 (integrate a Haar cap of angular radius β^−1/2). This improvement applies to the conditional tail/MGF, not a claimed two-sided RN estimate with the same smaller exponent.

## 3. Exact transfer to the two-cut marked law

Let C be both actual cut configurations on the original periodic lattice. Include all their internal edges in F. A complete spatial cut plane contributes at most 3L³ pinned links; for at most two planes κ≤6 (any extra pinned links are counted separately). The cube can straddle a cut but (2) covers only fully mutable faces Q_R. Let H(C)≥0 be any integrable cut-measurable weight, including H=|f_C|²/D0 for the actual two-cut conditional forecast at positive registered anchor D0. Since all C links are frozen in the conditional specification, for any bad event A of (2), with p its bound,

    E_W[H 1_A] ≤ p E_W H.                                (3)

This retains the original joint cut law, without inverse bridge density or higher moment assumptions on H. For pairwise disjoint mutable edge sets R_j, and events A_j measurable on R_j and common previously frozen data, iteration by conditioning on the complement of R_j gives E[H∏_j1_{A_j}]≤E[H]∏_j p_j. The boxes can interact through crossing faces; no independence is assumed. Deterministic choices, and choices from C before sampling interiors, admit a union bound. Arbitrary overlapping or mutually adaptive mutable sets are excluded.

At each fixed finite physical period and spatial volume, under β(a) comparable to log(1/a), take L of order β with a sufficiently large constant. The physical cube size aL vanishes, N_eff≳β⁴ for dense weights, and O(a^−4) selected boxes pay exp(−cβ⁴) tails. If E H is bounded at fixed period, as with the antipodal reflected mark in #251, this yields cutoff-vanishing weighted bulk bad-event mass even in boxes straddling the cuts. In-slice pinned faces and temporal faces touching pins are excluded. #251 instead controls appropriate cut-measurable bad events. This estimate gives no lower bound on retained shear.

## 4. Scope

Controls bulk mean-deficit failures under arbitrary fixed data, not joint endpoint matching or a mixed cross-ratio. Smooth flat cuts may have different gauge-invariant winding holonomies despite zero magnetic deficits. Related special cases are #211–212. Their deterministic action cost does not by itself bound the full bridge kernel after cutoff removal. An exterior-uniform box energy estimate of coarser threshold appears in Bhattacharjee et al., [v2 Theorem 35](https://www.preprints.org/frontend/manuscript/45164ff2d060ed374e9d7894f6574814/download_pub#page=133). Here the weighted pinned-interior extension follows directly from #36; no mass-gap result from that preprint is assumed.

Three independent checks audited the box counts, gauge-averaging or RN comparisons, weighted Chernoff, tower, multibox measurability and cutoff scaling. Lattice enumeration at L=3,…,9 checked 14 crossing/interior count identities; 400 deterministic pinned-link patterns checked the incidence upper bound. These checks supplement the symbolic proof.

**The uniform late-time registered Wilson shear contraction and continuum mass gap remain unproved.**
