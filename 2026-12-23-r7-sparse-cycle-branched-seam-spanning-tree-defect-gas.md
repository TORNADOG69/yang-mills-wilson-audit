# Sparse incidence cycles in true branched seam polymers via marked spanning-tree surgery
December 23, 2026. Extension of audited degree-3-to-5 branched square-seam tree gas. Allows connected cyclic incidence graphs of sparse cycle rank with exact representation fusion and actual raw-link incompatibility. No arbitrary high cycle density, no full Wilson or continuum claim.

## 1. Actual support geometry and exact coefficient unchanged

Use the exact same primitive closed smooth precursors and disjoint elementary-square cap removals as in the audited branched-tree theorem: rods in two fixed longitudinal directions with transverse plane12, long smooth hole-free variable tubes, and long smooth fixed-cross-section perforated prisms. Distinct blocks' remaining faces disjoint, private links disjoint, only shared raw links are prescribed entire seam cap loops; distinct seam raw link sets disjoint, each seam originally connects k=3,4,5 blocks, caps vertex-disjoint within every precursor, remaining punctured blocks smooth dual-connected surfaces. The only change is that the connected bipartite incidence graph of block vertices and seam vertices may have cycles. Define its cycle rank c=number incidences−number vertices+1. Actual occupied face count F=Σ_i(F_i−k_i), k_i number removed caps in block i. Require c≤F/10000 (tree c=0 included), and in this extension treat c≥1 separately. Thus one-cycle allowed for F≥10000, more generally any number of cycles satisfying this sparse density condition.

Private Haar integration of each block and independent seam Haar holonomies is exactly as in the tree proof and does NOT require a tree incidence graph. Seam labels are shared correctly around cycles: every block has one common irrep, and seam J_s=∫∏χ_d is the nonnegative invariant dimension with those actual labels. Distinct seam raw-link sets disjoint so these seam integrals factor after the block label assignment, even if the effective graph cycles. No independence of block representation labels assumed. Upper bound J_s≤∏d cancels boundary powers, yielding exact support coefficient nonnegative and bounded by product 5ρ^{F_i−k_i}, ρ=.267 through β≤1.12. Up to two distinct elementary marks are bounded by the same dimension-four per-block argument as before. All actual used raw links valence≥2 so E≤2F.

## 2. Deterministic spanning-tree cut and two classes of defects

Root a certificate at any precursor containing a chosen actual root raw link (overcount all possible roots). Choose a deterministic spanning tree of the original incidence graph, e.g. ordered Kruskal using canonical lattice encodings of block supports/seam plaquettes; delete exactly c incidence edges. The spanning tree retains every block and seam vertex, and every seam retains at least one incidence because graph connected with >1 vertex.

Each deleted incidence (block i, seam s) creates:
- a dangling removed cap on block i: the corresponding precursor cap face is STILL REMOVED in the actual support although its incidence is not followed in the counting tree;
- one missing-incidence mark at retained seam s, recording the integer m_s of original incidences deleted there.
Assign fugacity η per dangling cap and λ per missing incidence. Product fugacity is λ^c η^c exactly. This is solely a combinatorial majorant; we do not change physical seam matching or actual face count.

Orient the retained tree away from its root block. At a seam vertex the retained parent block is one, and number of retained child blocks is j. If seam had no deletions (m=0), then j=2,3,4 (original arity3,4,5). If seam lost m≥1 incidences, its retained child count j satisfies
3≤1+j+m≤5, j≥0,
equivalently m=1..4 and j from max(0,2−m) to 4−m. In particular a weak retained seam may be a leaf (j=0), corresponding to original seam with at least3 blocks after restoring dangling incidences. The retained parent cap face is removed even for j=0. For every other removed precursor face not serving parent incidence, its tree encoding is exactly one of: ordinary child seam; weak child seam with missing count m; dangling removed cap with no retained seam at this block. A face left occupied is the other option.

A tree encoding includes each precursor support, its marked parent cap face, the other chosen removed faces and their child lists or dangling mark, and each weak seam's missing count. The original support is precisely the union of these precursor supports after deleting all marked cap faces, regardless of how dangling incidences are re-matched. Therefore decoding or counting possible matchings is unnecessary for an upper bound on distinct actual supports: for each actual support choose one certificate and deterministic cut, and an encoded tree determines that actual occupied support. In fact actual deleted cap faces specify their geometrically matching seam plaquette (no duplicate distinct seams at same face), but we safely ignore that matching and all geometry compatibility when summing possible tree encodings. Canonical child ordering or summing all ordered lists overcounts. If some tree encoding fails original matching/geometry, including it only enlarges the fugacity-weighted majorant. Actual genus/area cost controlled by exact original seam coefficient in §1, not by falsely treating missing incidences as independent Haar boundaries.

## 3. Defect-fugacity rooted subtree majorant

For counting use slightly higher area inflation exp(.087 F), exceeding the normal exp(.085 F) by exp(.002 F). Still ρ exp(.087)<.292 (e^.087<1.091 can be checked by short series, .267·1.091=.291297). Set r=.292 conservative. Each block activity majorant is 5r^{F_i−k_i} where every originally removed cap pays r^-1. Set λ=.015=15/1000, η=.002=2/1000, and induct uniform child-root weight Q≤.065. Allow arbitrary numbers of both types of defects in the counting trees (only extracting the actual restricted cycle exponent later).

At a nonparent face, optional contribution for ordinary seam is r^-1 Σ_{j=2}^4 Q^j; weak seam r^-1 Σ_{m=1}^4 Σ_{j=max(0,2−m)}^{4−m} λ^m Q^j; dangling cap r^-1 η; retaining the face cost1. No other options. Thus effective radius
r_eff = r + Σ_{j=2}^4 Q^j + Σ_{m,j} λ^m Q^j + η.
Exact terminating-rational calculation at Q=.065:
ordinary = .004517475625,
weak = .001286715,
r_eff = .299804190625 < .3.
A child precursor with prescribed one removed parent cap has possible descendant weight bounded by 5 r_eff^{F_i−1}, and root precursor by 5 r_eff^{F_i}. This is the same independent face-choice overcount as prior tree proof, now including weak/dangling defects and their fugacities. Depth truncation gives monotone recursion; base case no children/dangling choices already overcounted.

The prescribed cap rooted sum at r_eff≤.3 is bounded by:
- two-orientation rod primitives: ≤20(.3)^5/[1−(.3)^4]^2=.04939699…<.05, same cap placement bound ≤4m at length m;
- long variable and perforated primitives: each raw-link-rooted inflated sum at .3 <.001, hence cap-rooted sum of 5(.3)^{F−1}≤.001/.3<.00334 each.
Total <.05668<.065, closing induction. Therefore cumulative root raw-link sum over ALL fugacity-marked counting trees is bounded by ordinary precursor raw-link root sum at .3, <.032, just as previous tree gas proof. This includes any number of weak/dangling fictitious defects, no matching demands.

## 4. Extract actual cycle-sparse support weights

Each actual connected cyclic support S with a chosen certificate of cycle rank c yields at least one encoded, fugacity-weighted counting tree carrying factor λ^c η^c times its inflated actual activity majorant. Decoding removed cap sets determines support, so assigning one certificate per support cannot exceed the total counting tree sum. For the originally desired normal area inflation exp(.085 F), remove the extra exp(.002 F) and fugacity marks:
(λη)^(-c) exp(−.002 F).
Since λη=.00003, inverse 33333.33…<e^11 (e.g. Taylor lower bound), and c≤F/10000, this factor ≤exp[(−.002+.0011)F]=exp(−.0009 F). For c≥1, F≥10000; hence factor≤e^(−9). The entire rooted sum of cyclic admitted support activities at normal inflate is therefore ≤.032e^(−9)<.001, uniformly in lattice volume, including all sparse cycle ranks. This is not a bound for arbitrary c; if c/F exceeds the chosen density, defect fugacity compensation may dominate. For c=0 the earlier sharper tree theorem applies directly, raw-link rooted sum <.032. Thus combined tree + sparse-cycle family rooted sum <.033. This covers every one-cycle incidence certificate of area≥10000 under the specified primitive and seam geometry, and any number of cycles up to the stated linear density. It intentionally excludes small-area cycles and dense cycle-rank support.

## 5. Genuine normalized branching-polymer convergence

All actual supports are raw-link-connected and weighted by the genuine positive seam-fusion all-label coefficients of §1. Two supports incompatible iff share any raw link; for disjoint raw links Haar integral factors exactly. Distinct actual supports counted once (certificates only overcount the upper bound). Use area KP parameter a(S)=.08 F and retained exp(.005 F). Since E≤2F,
Σ_{η incompatible S}|wη|e^{.085 Fη}≤2F·.033=.066F <.08F.
The earlier self-contained Kruskal connected graph/tree majorant and rooted recursion therefore prove exact absolute connected log convergence of this restricted normalized polymer gas, including sparse cyclic branch networks, with retained area tilt and nonzero partition. Marked elementary two-coupling response follows by the same actual all-label per-block derivative majorants from prior theorem (up to factor25 for two face insertions, count cluster occurrence area), rooting at one raw edge of p and using lattice distance≤3 total occupied cluster area. Exponential restricted marked bound unchanged except root constant .033 instead of .032. No full Wilson covariance or registered-source relative norm claim.

## 6. Residual and possible next work

The theorem now handles true branch seams with cycles without assuming independent label channels around a cycle: exact original tensor contraction is retained, only the positive absolute geometric activity uses spanning-tree overcount. The price of ignored matching is explicit per deleted incidence, controlled here when cycle rank density ≤10^(-4). Main limitations are high-density cycles, arbitrary branch seams not complete elementary cap loops, ordinary pair-gluing intermixed at unbounded frequency (linear child count), and unsmooth/nonprivate precursor components. A more efficient cycle matching bound could use prescribed cap face locations to avoid the λη compensation, likely necessary for general branch geometry. No continuum gap, no PR.
