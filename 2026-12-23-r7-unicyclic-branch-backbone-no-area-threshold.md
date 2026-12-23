# Genuine single-cycle branch seams without area threshold: exact cycle backbone counting
December 23, 2026. Removes the prior F≥10000 threshold for incidence cycle rank one in the audited elementary-square branched polymer library at β≤1.12. Keeps exact original SU(2) fusion tensor; geometric count uses unique cycle backbone and ordinary tree branches. No arbitrary high cycle rank or full Wilson/continuum theorem.

## 1. Actual topology and activity input

Same geometry as audited branched-square-seam-tree gas: primitive smooth closed blocks are two-orientation unit-prism rods, long hole-free variable tubes and long fixed-cross-section perforated prisms. Remove pairwise vertex-disjoint elementary cap faces in each block and glue only complete equal square boundary loops, each seam arity3,4,5. Remaining block faces disjoint, private raw links disjoint, only shared raw links are prescribed seam loops, distinct seam raw links disjoint. Every block smooth connected with removed cap disk boundaries; actual support raw-link connected. Now allow its connected bipartite block/seam incidence graph to have cycle rank EXACTLY ONE, regardless of area. Such graph has a unique simple alternating cycle; all off-cycle edges belong to trees attached at its block or seam vertices. No multiple incidence between same block and seam; cycle has ℓ≥2 block vertices and ℓ seam vertices.

The exact integrated SU(2) coefficient and absolute derivative bounds from tree theorem hold unchanged for cyclic geometry: common irrep d_i within each private block, dimension power 2−2g_i−k_i, boundary characters on each cap seam loop; independent raw Haar seam holonomies integrate ∫∏χ_{d_i} equal nonnegative invariant multiplicity. The original graph's cycle imposes matching of the SAME block labels at all its seams; no independent label simplification. Bounding each seam multiplicity by ∏d cancels cap dimension powers, so actual positive coefficient≤∏_i 5ρ^{A_i}, A_i=F_i−k_i≥3, ρ=.267 through β≤1.12. Area-inflated exp(.085F) activity bounded by product5 r^{F_i−k_i} at r=.292, retaining previous area KP parameter .08F and extra tilt .005F. Up to two actual elementary coupling marks multiply block majorant by ≤5 per marked occurrence, as before.

Ordinary off-cycle tree child sum rooted at prescribed parent cap face already audited Q≤.06. Summing optional true branching child seams (j=2..4 children) on noncycle/nonparent faces renormalizes per-face r to r_eff=r+Q²+Q³+Q⁴=.29582896< x=.296. Thus for a primitive block with h designated removed faces used by the cycle or its parent/root-path connections, other ordinary branches are bounded by 5 x^{F_i−h}, after summing optional attachments on remaining faces. This counts actual cap removals, not a loose factor per global cycle. All chosen cap faces in valid geometry vertex-disjoint; count only where useful, otherwise overcount.

## 2. Four explicit precursor-root potentials

Let T be supremum over prescribed incoming cap face f of Σ blocks containing f, outgoing vertex-disjoint cap g, 5 x^{F−2}. Let T3 be analogous with incoming parent cap f and ORDERED two additional cycle cap choices g,h, pairwise vertex-disjoint, each weighted 5 x^{F−3}. Let R1 be supremum over prescribed actual root raw link e of Σ precursor blocks containing e and any one outgoing cap face, weight5 x^{F−1}; R2 same with ordered pair of vertex-disjoint cap faces and weight5 x^{F−2}. Root bounds may include raw e lying on ultimately removed cap, safe overcount. These potentials bound block contributions after arbitrary ordinary child trees already summed.

For rods of length m, F=4m+2, four lateral faces per longitudinal step t=0,…,m−1 and two end caps. At fixed incoming end cap, #vertex-disjoint other faces = 4(m−1)+1=4m−3 (all later side steps plus opposite end). At fixed lateral face, four sides of square cross-section: opposite side all m steps disjoint; other three sides (including same side) disjoint only for step intervals with |s−t|≥2. Add end caps disjoint when t≥1 (lower), t≤m−2 (upper). Thus count D_t=4m−3c_t+e_t, c_t=#steps in {t−1,t,t+1}, e_t=1_{t≥1}+1_{t≤m−2}. In particular D_t≤4m−3. Sum over t: Σ c_t=3m−2, Σ e_t=2m−2, giving Σ D_t=4m²−7m+4. Total ordered vertex-disjoint pairs in a rod =2(4m−3)+4ΣD_t=16m²−20m+10 (six for unit cube). For m=1 no triple pairwise vertex-disjoint faces are possible (only opposite face is disjoint from any fixed face), important for T3.

Fixed incoming cap rod placements: if end cap plane12, four choices (two longitudinal axes 3/4 and either end); if lateral face, only matching rod axis and ≤2m placements. Thus maximum max(4,2m). Fixed raw link rod placements ≤4(m+1) exactly as prior tree proof. These give rooted sums bounded by:
T_rod ≤5 Σ_{m≥1} max(4,2m)(4m−3) x^{4m},
T3_rod ≤5 Σ_{m≥2} max(4,2m)(F−1)(F−2) x^{F−3},
R1_rod ≤5 Σ_{m≥1} 4(m+1)F x^{F−1},
R2_rod ≤5 Σ_{m≥1} 4(m+1)(16m²−20m+10)x^{4m}.
T3 ignores actual pairwise disjointness for m≥2, safe. Exact rational checks: sum m=1..10 (or m=2..10 for T3), then bound tail by first omitted term/(1−.1), since consecutive term ratio at m≥10 is <.1 (polynomial factor degree≤3 with ratio<2 there, times x⁴<.008). These give
T_rod<.160 (approx .159548203),
T3_rod<.2941 (approx .293966679),
R1_rod<.5561 (approx .555960813),
R2_rod<1.967 (approx 1.966059141).
All are rational terminating bounds.

Long variable and perforated primitive contributions jointly <.0003 to EACH of these four potentials. A common overestimate: at most 12 coordinate choices, ≤2F translations to hit a specified raw link (for cap root choose one of its edges), at most F² cap choices, largest denominator penalty x^-3. Bound by 120 x^-3 Σ F³ x^F over longitudinal shape families L≥100. At y=.302, t=x/y=148/151, F³ t^F≤Σ_{m≥1} m³ t^m≤6/(1−t)^4. For variable tubes, prior all-size perimeter S(y)<.7 gives sum of y^F ≤.7^100/(1−.7). For perforated prisms ≤2 y^400/(1−y^4) using cap area prior bound. Exact rational expression
120 x^-3 [6/(1−t)^4] [ .7^100/(1−.7) + 2y^400/(1−y^4)]
<.0003.
Consequently use safe combined constants
T<.161, T3<.32, R1<.6, R2<2.
No finite shape-size assumption on the long primitives.

## 3. Cycle seam factors and ordered backbone sum

Each seam ON the unique incidence cycle has exactly two incident cycle blocks (the neighbors along the cycle), and at least one, at most three ordinary off-cycle child blocks because original arity3..5. In a rooting ON the cycle, its off-cycle child-list sum ≤P=Q+Q²+Q³<.064. Ordered lists overcount compatible choices; each child pays its own removed parent cap through Q. For a cycle block, its two cycle cap deletions are already counted in the T/R2/T3 weights, and other off-cycle seams summed through x. Traverse the unique cycle in one of its directions, choosing the two ordered cap faces at root. Each next block has a prescribed incoming cap face (same actual lattice plaquette as preceding outgoing cap) and one outgoing cap. For closure, final outgoing cap must equal the original root cap (and original cycle graph simple/private geometry). Dropping this matching and all remaining restrictions yields an upper bound by the product T for each traversed additional cycle block. No count of independent arbitrary translations at closure is needed: each step starts at the preceding actual cap location. No physical fusion changed; the count merely overcounts geometry.

With ℓ≥2 cycle blocks, given root's own two cap choices and weight, the rest of the cycle plus its seam child lists costs ≤P^ℓ T^{ℓ−1}. Sum over ℓ≥2 gives
H=P²T/(1−PT).
For actual root raw link lying in any cycle block, root there and use R2, so contribution ≤R2 H. If the root raw link lies on a cycle seam, it belongs to its incident cycle blocks; this rooting also applies. Counting all possible roots/cycle directions only enlarges.

## 4. Root off cycle: distinguish entry at block AND entry at seam

A unicyclic graph rooted at a block not on its cycle has a unique tree path to the cycle, first hitting either a cycle BLOCK vertex or a cycle SEAM vertex. Need both cases. Let U bound cumulative single-cycle subtree given a prescribed incoming parent cap on its initial block, with parent seam off-cycle. Its off-cycle branches not carrying the unique cycle have ordinary Q.

Case A: initial block is itself a cycle block. It has the prescribed off-cycle parent cap plus two cycle caps, all distinct vertex-disjoint. Use T3 H.

Case B: first departure from initial off-cycle block is an ordinary off-cycle child seam, with exactly one of its j=2,3,4 child subtrees containing the unique cycle. Distinguish that child; ordered list bound Σ_{j=2}^4 j Q^{j−1}U =D U, D=2Q+3Q²+4Q³<.132. The other ordinary child seams on initial block summed through x. Its parent cap and selected path-child cap are distinct; use T for their block choice.

Case C: first departure reaches a cycle seam immediately (parent initial block is its off-cycle incident block). This seam has TWO cycle neighbors and up to two additional ordinary off-cycle children (arity3..5); encode the two cycle neighbors by choosing one directed traversal around the cycle, and the additional child list separately (factor1+Q+Q²). The starting cycle seam cap f is prescribed by path child choice. Traverse ℓ≥2 cycle blocks each with prescribed incoming and selected outgoing cap, ignoring final matching to f, factor T^ℓ. Only ℓ−1 OTHER cycle seams need nonempty ordinary child lists P, because the starting seam already has the off-cycle parent. Thus this seam's cycle-hosting option is bounded by
W=(1+Q+Q²) Σ_{ℓ≥2} T^ℓ P^{ℓ−1}=(1+Q+Q²)T²P/(1−TP).
This handles the case a cycle is geometrically entered at a seam, which cannot be counted as one distinguished U child because the two cycle neighbors are linked around the cycle.

Combining, an upper recursion for all U (truncate distance to cycle then monotone limit) is
U ≤ T3 H+T(D U+W).
Since TD<1, U≤(T3 H+T W)/(1−TD).
For actual root block off-cycle containing raw link e, no parent cap; choose path-child cap via R1, with ordinary child departure D U or cycle seam departure W. Total rooted unicycle activity ≤R2 H+R1(D U+W).
At safe rational constants P=.064,T=.161,D=.132,Q=.06,T3=.32,R2=2,R1=.6, exact rational evaluations give
H≈.000664
T3 H<.000214,
W<.001783,
U<.000512,
R2 H+R1(D U+W)<.00245.
Direct exact expression of last bound approximately .0024428181. This includes ALL one-cycle areas; no arbitrary λη compensation or area threshold. All geometry certificates are recovered from rooted ordered cycle-plus-tree structures, and ignoring final match/private slot conflicts enlarges count. Different support certificates only overcount; actual labels around cycle never presumed independent.

## 5. Normalized one-cycle library and residual

Ordinary tree rooted activity <.032 at exp(.085F) inflation. Add all rank-one incidence supports by the preceding <.00245, total<.035. Each actual support raw-link-connected, every used raw link valence≥2, so E≤2F. Actual Wilson character coefficient nonnegative via independent seam invariant multiplicities; different polymers raw-link-disjoint factor exactly. Thus restricted hard-core gas of tree + all one-cycle branch supports satisfies area criterion
Σ_{η incompatible S}|wη| exp(.08Fη+.005Fη) ≤.035·2F_S=.07F_S<.08F_S.
The prior self-contained connected graph/Kruskal tree recursion gives absolute normalized linked convergence, nonzero partition, retained .005 total area tilt and the same elementary marked derivative decay (root constant .035 rather than .032). One may include prior rank≥2 sparse-cycle supports (<.001 additional root bound), total<.036 and criterion .072F<.08F still safe; optionally use the same area tilt. Distinct support families counted once, overcount estimates fine.

This fully removes the earlier area≥10000 threshold for a single incidence cycle in the specified genuine branch seam geometry. It does not cover arbitrarily many cycles without density restriction. For higher rank, the graph's cyclic core can have degree≥3 at block vertices and/or seam vertices, no longer a single alternating backbone with at least one off-cycle tree child at every cycle seam. Closing constraints could reduce entropy further, but repeated intersecting cycle paths and high-core junctions need a new bound rather than independent multiplication of the rank-one estimate. Ordinary arity-two glue, arbitrary non-square or overlapping seam raw edges, unsmooth primitive blocks, full occupied-support entropy, registered-source normalization, continuum and period limits remain open. No PR, no continuum claim.
