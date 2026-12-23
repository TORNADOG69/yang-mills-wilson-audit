# R7 adjacent and higher Wilson representation coefficient envelopes

**PROVED fixed-label support bounds only, independently audited.** Through β≤2.5 the direct cyclic positivity argument reaches four adjacent adjoint corners per raw vertex, with density slack; the LP countermodels at five corners refute sufficiency of that inequality family, not actual coefficients. Edge-disjoint dimension3–6 and verified adjacent 3/4,4/4 path classes, and spatially segregated high-label blocks with small interface, are distinct sufficient coefficient bounds. These do not sum all support/label assignments or produce a normalized connected physical gap.

## A. Direct three-corner cyclic cancellation

### Theorem
For a fixed normalized SU(2) Wilson character term on an even nondegenerate four-dimensional lattice, with F fundamental faces, A adjoint faces and others trivial, allow at most THREE adjoint faces at each raw vertex (including shared raw links and a triangle of three local adjoint edges). Uniformly beta_p≤2.5,
  |term| ≤ .996^F .810^A.
No sum over supports or irrep labels. No connected source covariance or continuum claim.

Use prior independently audited exact local tensor norm J_v and direct single-adjoint surgery. In local old fundamental graph H, denote c=|E(H)|, Q_H=2^c J_H, and Q_H²≤(98/25)^c. The occupied fundamental incidence is even, since adjoint is center even. At any site whose single adjoint cable has no fundamentals, the singlet is absent, so such configurations contribute zero. Consequently for a candidate unordered subset S of absent local graph edges, discard those for which some node has adjoint degree1 and old fundamental degree0. All others are included, whether or not globally realizable.

### 1. Exact positivity permits a mixed cyclic inequality
For each local absent edge i, define A_i=chi_3(g_u g_v^-1) and D_i=chi_2(g_u g_v^-1)^2=1+A_i. For subset B⊂S, define R_B=J(H+{adjoints B})/J_H≥0; use R_empty=1. Positivity is the exact Frobenius-squared identity for arbitrary irrep labels, NOT pointwise positivity of the characters. The old graph's moment J_H>0 (empty graph has J=1, nonempty even H has positive circuit count).

For any i∈S, insert A_i into the *unrestricted fundamental multigraph* H+{double edges D_j : j∈S\{i}}. The exact one-adjoint surgery proof gives
  sum_{B⊂S, i∈B} R_B ≤ λ_i sum_{B⊂S, i∉B} R_B,
where λ_i=L(m_u+a_u−1,m_v+a_v−1), L(m,n)=3 min(m,n)/(2+min(m,n)), and m_u=d_H(u)/2, a_u=degree of node u in S. Indeed each D_j contributes two fundamental strands at its endpoints. Expand the D_j=1+A_j pointwise before integrating; no sign assumption beyond R_B≥0. For |S|≤3, all half-degrees after these insertions are ≤3: d_H(u)+a_u≤6 since each adjoint occupies an absent corner edge, and d_H even. Thus λ_i≤9/5<2.

Write r_i=R_{i}≤L(m_u,m_v) and s_ij=R_{ij}, t=R_{123}. For |S|=2, the inequality says s_ij+r_i≤λ_i(1+r_j). Add both choices to obtain
  2s_ij ≤ λ_i+λ_j +(λ_j−1)r_i +(λ_i−1)r_j.
This retains the subtraction that was dropped in the previous two-corner proof. For |S|=3,
  t+s_ij+s_ik+r_i ≤ λ_i(1+r_j+r_k+s_jk).
Add all three choices:
  3t ≤ Σ_i λ_i + Σ_i(Σ_{j≠i}λ_j−1)r_i + Σ_{i<j}(λ_k−2)s_ij.
All pair terms have negative coefficients; hence they can be discarded rigorously using s_ij≥0. Unlike a crude triple D bound, the cyclic subtraction substantially reduces the worst local ratio. No need to enumerate mixed multigraph circuits.

Uniform upper ratio for k=2,3:
  M_S = [sum_i λ_i + sum_i max(0,sum_{j≠i}λ_j−1) L(m_u,m_v)]/k.
For k=1 use M=L(m_u,m_v) directly. Only the dense missing-triangle graph below needs an improved single-insertion input.

### 2. Dense missing triangle calibration
Among all 560 even graph orbits, the sole c=21 graph is mask7733247 under the lexicographic K_{2,2,2,2} edge order. Its missing edges form a triangle [3,5],[3,7],[5,7]; all three endpoints have old degree4. Inserting an adjoint on one edge gives the exact surgery identity r_i=9mn p/[(m+2)(n+2)]. The all-fundamental graph circuit sum is Z=573078528. The weighted count of selected old connection-pair pairs lying on the same circuit is K=915451904 for each missing edge (symmetry), with m=n=2. Here p=K/(mn Z). Thus r_i=9K/(16 Z)=.898553...<.9 by direct integer inequality. This K is from scale's exact first-pair table, part1 CSV (the companion research proof); a direct all-pairing replay is separately provided. The triangle symmetry acts by permuting the three coordinate-axis directions underlying the missing edges; it preserves H and all matching weights. This is the ONLY calibration from the first-pair count table needed for the theorem. For every other graph use the elementary p bound from the prior proof.

For this exceptional S=missing triangle, each λ_i=9/5 and use r_i<9/10 in the cyclic bound. Hence t≤[5.4+2.6*2.7]/3=4.14 instead of crude 5.7. This strict reduction is decisive: the former 5.7 would be marginally too large for an adjoint coefficient below one.

### 3. Exact finite check of pure-graph slack
Iterate all 560 even graph orbit records, and all unordered absent-edge subsets S of size 1,2,3 satisfying the no-adjoint-singleton filter. With M from §1 and dense triangle calibration §2, certify
  B_S := Q_H² M_S² / (98/25)^c < .382 (k1, 5668 comparisons), < .86 (k2, 30753), < 2.91 (k3,111099).
Calculate Q_H as Z4*2^n4/3^(n4+n6) and M as exact rational, then cross multiply using BigInt. Exact checker check_r7_direct_adjoint_three_corner.js uses prior fundamental-orbit CSV and the single dense K value. All comparisons passed; diagnostic maxima .3818064691005, .8590645554762, 2.9084489590201. The k3 maximum is the dense missing triangle and uses conservative .9, not exact .898553. All other 111098 admissible triples have max B≈2.383295 (c20). The global condition is consistent even with overlapping three-edge configurations.

For each vertex v with k adjoint corners, sqrt(J_v) ≤2^{-c_v/2}(98/25)^{c_v/4} B_v^{1/4}. Summing c_v=4F, k_v=4A, and using n r_n ≤ 2*.508 on fundamental, 3*.189 on adjoint, gives |term|≤.99568^F ( .567)^A ∏_v B_v^{1/4}. Since for k=1,2,3 the exact bounds satisfy (.567)^k B_bound(k) < (.810)^k, the claimed global factor follows. The integer inequalities are part of the checker.

Using ALL exact single-insertion K data (not required by the minimal checker) numerical envelope maxima improve to B1=.1370088463, B2=.6447743640, B3=2.9031669805, but we do not rely on them.

### 4. Scope
The argument exploits nonnegative squared local tensor norms, not positivity of scalar spin-foam terms. It controls fixed fundamental/adjoint assignment coefficients, including shared-link junctions at three corners per vertex, without summing support entropy. For k≥4 cyclic summation leaves higher mixed subset coefficients where λ may no longer be smaller than multiplicity in the sum; new combinatorial weighting is needed. No implication for continuum mass gap.

## B. Four-corner density slack and five-corner hypothesis obstruction

### Result
For a fixed Wilson character term with F fundamental and A adjoint faces, all others trivial, at most FOUR adjoint faces per raw vertex (arbitrary shared-link configurations), on nondegenerate even-period 4D lattice, uniformly beta_p≤2.5:
  |term| ≤ .999^(F+A).
This weaker per-total-face factor handles dense configurations missed by trying to enforce a separate adjoint factor below one. The previously audited ≤3 adjoints bound .996^F .810^A is sharper on its narrower geometry. No connected support sum or continuum claim.

### 1. Cyclic-subset LP and exact inductive upper bounds
Use prior direct Frobenius squared J(H+adjoint labels), H the old even fundamental corner graph, and R_B=J(H+adjoints B)/J_H≥0, R_empty=1. For any subset T of absent graph edges and any i∈T, exact single-adjoint surgery on unrestricted multigraph H+D_{T\i}, each double fundamental D_j=1+chi3, gives
  Σ_{B⊂T,i∈B} R_B ≤ λ_i(T) Σ_{B⊂T,i∉B} R_B,
where λ_i(T)=L(d_H(u)/2+a_u(T)−1,d_H(v)/2+a_v(T)−1), L(m,n)=3 min(m,n)/(2+min(m,n)). This uses nonnegative squared vertex norms for ALL intermediate adjoint subsets and the same weighted-unrestricted-pairing estimate as prior note. For |T|≤4, after other doubles the largest half-degree ≤4. The same-circuit p estimate extends to m=4 (indeed any m) by elementary cycle partition counting: cut all u pairing connections, obtain m paired background paths. A cycle containing l paths has 2^(l−1)(l−1)! perfect-match arrangements, with weight4 per loop, hence partition weights proportional to 2^{#cycles} times counts of ordinary permutations of the m paths. Inserting one further label into a permutation gives m possible cycle insertions, each keeping the number of cycles, or one new singleton of weight2; closure under deletion gives probability two specified labels in the same cycle 1/(2+1)=1/3. Expected component size of marked background path=(m+2)/3, and random u pair lies in it with probability ≤(m+2)/(3m). This proves L for arbitrary m without needing new mixed cable constraints (D insertions remain unrestricted).

Sum over i∈T and isolate the target R_T:
  |T| R_T ≤ Σ_{B proper⊂T} [Σ_{i∈T\B} λ_i(T)−|B|] R_B.
For each positive coefficient substitute already verified upper U_B; drop all negative coefficients by positivity of R_B. For any T with some old fundamental degree0 node incident exactly one adjoint, set U_T=0 (singlet absent). U_empty=1. Singleton upper L(m,n), except four calibrated dense old graphs below. All higher subset U_T are computed increasing by cardinality. This is an explicit feasible dual bound; no numerical linear program is necessary for the theorem.

### 2. Dense singleton calibrations (only four graphs needed)
In old masks below, all missing edges are equivalent under graph automorphisms (checker verifies transitivity explicitly) and have endpoint half-degrees m=n=2. Thus exact one-adjoint insertion ratio r=9K/(16Z4), K=Σ_pairings4^L times the number of same-circuit selected old pairs at the two endpoints. Use upper:
- mask7733247 (missing triangle, c21): Z4=573078528, K=915451904, r<.900.
- mask7863679 (missing 4-cycle, c20): Z4=110688768, K=165302272, r<.841.
- mask3407871 (missing 4-cycle, c20): Z4=106421760, K=170070016, r<.899.
- mask1048575 (missing 4-cycle, c20): Z4=103583232, K=173334528, r<.942.

All K values independently recomputed by direct enumeration. For each c20 graph exactly 4,100,625 old pairing tuples, triangle 20,503,125. Companion check_r7_dense_missing_four_cycle_adjoint_counts.js and earlier triangle checker replay exact counts. All other graph singleton U values use only analytic weighted same-circuit bound; no exact large insertion table needed.

### 3. Density-weighted exact certification
As before Q_H=Z4(H)*2^n4 /3^(n4+n6)=2^c J_H, c=old fundamental corner count. For each vertex with k adjoint corners and ratio bound U_T,
  sqrt(J_v) ≤ 2^(−c/2) Q_H^(1/2) U_T^(1/2).
In the whole tensor network distribute the face factors over their 4 vertices. Local factor to fourth power is
  g_v^4 = (.508/2)^c (.567)^k Q_H² U_T².
Unlike previous proofs, require this quantity smaller than (.999)^(c+k), not separate pure and adjoint factors. The fixed graph c20 with all four missing edges filled by adjoints has slightly too large a separate adjoint envelope, but enough remaining pure face damping to pay for it.

Use all 560 verified even graph orbit records. check_r7_direct_adjoint_four_corner.js performs exact rational recurrence and integer cross-multiplication
  254^c 567^k N_Q² N_U² < 999^(c+k) D_Q² D_U²
for every nonzero admissible local choice; for k0 the pure inequality is non-strict to include empty graph. Passed counts k1=5668, k2=30753, k3=111099, k4=298104. Diagnostic per-occupied-face maxima k1 .8868074, k2 .9302145, k3 .9702238, k4 .9983685606. No floating point enters acceptance. Then sum_v c_v=4F, sum_v k_v=4A yields global .999^(F+A).

### 4. Exact five-corner obstruction to this complete LP inequality family, not to Yang–Mills
For k5, numerical simultaneous simplex solves of all subset inequalities with exact known singleton ratios failed to control the two dense old graphs H equal K_{2,2,2,2} minus a 5-cycle:
- mask1769471, c19, missing edges indices16,18,21,22,23.
- mask3668863, c19, missing indices7,10,19,22,23.
LP optima ≈22.5840 and 22.9346 for R_full, diagnostic per-occupied-face envelopes >1.0155, >1.0158. These numerical optima are not used for rigorous claims.

Instead companion check_r7_five_corner_lp_obstruction.js gives explicit rational feasible assignments to ALL R_B: R_empty=1, exact first-insertion ratios fixed (from prior exact first-pair table), every R_B≥0, all 80 subset/adjoint inequalities satisfied by integer arithmetic. Its full values 223582/10000 and 227052/10000 produce local fourth-power envelope >1 even with lower coefficients r2=.507 and r3=.188 (actual beta2.5 r2≈.507195, r3≈.188488; lower inequalities follow same Bessel partial-series rational calculation). This demonstrates logically that the entire family of cyclic-subset LP inequalities and those exact singleton inputs is insufficient to establish the local decay criterion for every k5 graph, not just that a particular recursive dual algorithm is weak. These feasible assignments are mathematical countermodels to the inequalities' sufficiency, NOT actual realizable mixed vertex norms or counterexamples to any Yang–Mills result. Stronger identities connecting two or more genuine mixed moment ratios are needed.

### 5. Next step
Investigate exact pair-moment calibration on just the two dense missing 5-cycle graph types, or a new simultaneous signed relation beyond the existing one-adjoint-on-unrestricted-D subset LP. Do not claim all higher corner counts from the established k4 theorem. Need support/label entropy and source-relative connected normalization separately.

## C. Edge-disjoint higher dimensions 3–6

### Theorem (retained pure character coefficient, not support sum)
On a nondegenerate even bipartite four-dimensional lattice, fix one SU(2) Wilson character expansion support with F dimension-2 (fundamental) faces, A_n faces of representation dimension n≥3, and all other faces trivial. Assume all higher-representation faces (n≥3, any combination of labels) are pairwise edge-disjoint; they may share vertices. Uniformly through β_p≤2.5, any coefficient with n≥7 face is zero. For the remaining supports,
|coefficient| ≤ .996^F ·.638^{A_3}·.272^{A_4}·.0121^{A_5}·.00152^{A_6}.
Empty support has coefficient1. For nonempty support the displayed rounded factors give strict inequality. This extends the independently audited dimension3 edge-disjoint theorem to dimensions4,5,6 simultaneously and uses only exact two-node finite tables plus the prior 36,047 rational comparisons for absent-edge matchings. It is not a sum over representation supports, not a full partition estimate or covariance claim.

### Baseline parity and cabling
Write each spin representation dimension n as Sym^{k}(C²), k=n−1 strands. Because higher faces do not share edges, every raw edge with a higher face sees at most five other fundamental faces (all other labels are trivial). Invariant tensor is zero if k exceeds number of other strands: any perfect matching after projection requires each of the k symmetric strands to pair with a strand of another cable. Thus n≥7 impossible. Center parity requires total strands on any edge even. Replace each odd-strand higher face (n=4,6) by a virtual fundamental face, and remove each even-strand higher face (n=3,5) from the baseline. The baseline fundamental face support is even at every edge (otherwise the actual coefficient vanishes). At a raw vertex it defines an even graph H⊂K_{2,2,2,2}; each higher face corner corresponds to a graph edge uv, absent for even-strand labels n3,n5, present as virtual baseline edge for odd-strand n4,n6. Edge-disjoint physical higher faces ensure these corner edges are pairwise node-disjoint at every raw vertex, including across distinct labels. Hence the endpoint nodes of a corner being modified have not been touched by another higher cable.
Use projected singlet pairing resolution P_cable P_N P_cable with coefficient λ_m=2^m/(m+1)! on N=2m strands. Delete matchings pairing within one symmetric cable exactly, and expand each symmetrizer as uniform permutations within that cable; these permutations preserve local allowed pairing sets. As in prior mixed adjoint proof, take absolute value of dimension-two circuit contractions and checkerboard Cauchy across raw vertices. If K=F+Σ(n−1)A_n, the global bound is
|coefficient| ≤ 2^{−2K}(2r2)^F ∏_{n≥3}(n r_n)^{A_n} ∏_v W_v.
At vertex, W_v² is weighted sum of 4^L over allowed local matchings, with weight ∏ λ_m over its eight graph nodes (node m=half strand incidence). The independent symmetrizer permutation expansion at each edge endpoint may alter routing but leaves local matching law invariant. Correlation between two endpoints of raw edge is handled by Cauchy across lattice parity; no independence across adjacent raw vertices assumed.

### Exact conditional two-node surgery: arbitrary outside pairings
Let modified graph edge uv have a outside strands at u and b outside strands at v, all fundamental since no overlapping higher corner. Remove u,v pairing choices from the local circuit graph, leaving dangling outside stubs plus any preexisting u-v cable strands. The rest of the graph (with arbitrary constrained pairings at other nodes) decomposes into closed circuits and disjoint paths pairing dangling outside stubs. Under independent relabelings of the a u-stubs and b v-stubs, such a pairing is determined only by k number of cross paths between u and v. The remaining a−k and b−k stubs pair internally, even counts. For fixed outside pairing, let Z(a,b,k,t) count sum 4^L of all allowed matchings at u and v using t shared u-v cable strands, with no two of those t strands paired to each other. Closed circuits entirely outside multiply both old and new weights by same factor and cancel. Matching sets at u and v are invariant under relabeling stubs separately, so canonical outside pairing suffices. The conditional local W² ratio when changing t=t0 to t=t1 is
R = [Z(a,b,k,t1)/Z(a,b,k,t0)] × [λ_{(a+t1)/2}/λ_{(a+t0)/2}] × [λ_{(b+t1)/2}/λ_{(b+t0)/2}].
All outside weights are nonnegative in the bounding circuit model; a uniform ratio bound therefore holds after averaging them, even when other nodes were already modified by disjoint higher corners.

Exact table (a,b,k; old Z,new Z; R):
Dimension4, t0=1,t1=3. Other fundamental neighbors count a,b∈{3,5}; k odd. Values for swapped a,b equal.
- 3,3,1: 144,288; 1/2.
- 3,3,3: 72,720; 5/2.
- 3,5,1: 1152,4608; 4/5.
- 3,5,3: 576,8064; 14/5.
- 5,5,1: 9216,73728; 32/25.
- 5,5,3: 4608,94464; 82/25.
- 5,5,5: 2880,80640; 112/25.
Thus R4≤112/25=4.48.
Dimension5, t0=0,t1=4. Necessarily a=b=4 (other fundamental incidence even, at least4, at most5); k even.
- 4,4,0: 576,4608; 8/25.
- 4,4,2: 144,8064; 56/25.
- 4,4,4: 72,20160; 56/5.
Thus R5≤56/5=11.2.
Dimension6, t0=1,t1=5. Necessarily a=b=5; k odd.
- 5,5,1: 9216,184320; 16/45.
- 5,5,3: 4608,322560; 56/45.
- 5,5,5: 2880,806400; 224/45.
Thus R6≤224/45≈4.97778.
For dimension3, previous doubled-edge surgery yields R3≤40mn/((m+2)(n+2)) for m=n=1, and ≤28mn/((m+2)(n+2)) if max(m,n)=2, where a=2m,b=2n∈{2,4}. In particular R3(2,2)≤7 when m=n=2.

Checker-ready algorithm (all tiny exact integers):
1. Labels U=0..a−1, V=a..a+b−1, C=a+b..a+b+t−1. Fix canonical outside pairing: pair U[i] to V[i] for i<k, then pair remaining U consecutive (k,k+1), etc, and remaining V consecutive.
2. Recursively enumerate all complete matchings of U∪C and V∪C by pairing least unused label with each other unused label. Delete candidates having a C−C pair. For each product matching, union every paired label in canonical outside pairing and both endpoint matchings. Number of union-find components L is exact circuit count (each outside path contracted to its two stubs; each shared cable label is one segment between u,v). Sum integer 4^L.
3. Multiply ratio of the Z integers for old and new t by the displayed λ ratios (rational 2^m/(m+1)!). Largest endpoint matching count in the restricted table is 120 (dimension6), so largest pair enumeration 14,400, straightforward independent replay.

### Combining all higher labels at shared vertices
Fix old baseline H with c edges and W_H. Sequentially perform all higher-corner operations at this raw vertex. All endpoint nodes disjoint, so each conditional bound above remains valid: outside paths may cross previously modified nodes, but are still pairings of stubs, and at the new endpoints no other cable restriction has been introduced. For the absent corner subset (n3 or n5), use the prior exact 36,047 matching-subset comparisons with R3 bound assigned to each such absent edge. For n5 its a=b=4 means m=n=2, so actual R5/R3_bound=(56/5)/7=8/5; multiply squared factor (8/5)². Consequently the baseline slack factor gives
W_after_absent^4 < (98/25)^c ·18^{a3} ·[18(8/5)^2]^{a5}
≤(98/25)^c ·18^{a3} ·47^{a5}
where a_n counts corners at the vertex. Empty absent subset just uses W_H^4≤(98/25)^c.
For present n4,n6 corners, each was counted as one virtual fundamental in c; now allocate corresponding factor to higher label instead. R4²(98/25)<79, R6²(98/25)<98 (exact rational arithmetic). Thus
W_final^4 ≤ (98/25)^{c−a4−a6} 18^{a3}79^{a4}47^{a5}98^{a6}.
Summing c−a4−a6 over raw vertices gives 4F; summing a_n gives 4A_n. Inserting into global coefficient bound results in per-face factors
fundamental (.508/2)(98/25)=.99568;
dimension3 (3·.189/16)18=.637875;
dimension4 (4·.055/64)79=.2715625;
dimension5 (5·.0131/256)47=.012025390625;
dimension6 (6·.00263/1024)98=.0015101953125.
All powers of 2 are from strand count k, specifically 2^{−2k} per face. The virtual baseline face is used only for local graph slack; its spectral coefficient is NOT included in actual higher-face term. This avoids double-counting fundamental spectral weights. Bessel upper bounds r4<55/1000,r5<131/10000,r6<263/100000 at β≤2.5 follow from monotonic adjacent Bessel ratios and exact positive series at β=5/2: retain k=0..10 for lower I1, upper I_n by same partial sum plus k=11 term times d/(d−25), d=16·12·(n+12). Exact rational comparisons for n=4,5,6 independently replayed in this run.

### Limits
This is a single-support mixed representation estimate under pairwise edge-disjointness of higher labels. When higher faces share an edge, endpoint nodes may carry multiple symmetric cables simultaneously; then the simple two-node surgery with unconstrained outside fundamental stubs is not valid. All-label full Wilson character expansion includes arbitrary neighboring higher faces; obtaining a normalized bound there still requires a new extension. Even this support-wise suppression cannot be summed without controlling surface entropy and signed connected normalization.


## D. Verified adjacent higher pairs 3/4 and 4/4

This is an independently audited extension from the independently audited pairwise edge-disjoint higher-face theorem. Work on actual fixed Wilson character coefficients on an even bipartite nondegenerate 4D lattice. At each raw vertex, mark the graph edges corresponding to higher-representation plaquette corners. Components of these marked edges are defined by sharing halfedge nodes (raw lattice links). Suppose every marked component is either a singleton of any dimension3–6, or a length-two path of labels (dimension3,dimension4) or (dimension4,dimension4). Thus two higher faces may be adjacent along a raw edge in these label pairs; a high face may participate in a longer global strip or network, but at any single raw vertex a marked component never has three corners. Different components have disjoint halfedge-node sets. Claim: the same per-support factors .996, .638, .272, .0121, .00152 as in higher-representation surgery remain valid under this condition. No support entropy sum or continuum claim.

### Joint three-node outside stub surgery
A marked path has shared node u and leaf nodes v,w. Old baseline uses virtual fundamental for dimension4 (odd strand count), no edge for dimension3 (even strands). Let a,b,c be numbers of other fundamental stubs at u,v,w, and let t,s count cable strands on uv,uw. Remove pairing choices at all three nodes; outside pairings, even if other marked components have already been modified, induce a perfect matching of the remaining outside stubs and some disjoint closed circuits. The matching type under separate relabeling of the three stub groups is specified by x=#u-v paths, y=#u-w paths, z=#v-w paths, with nonnegative counts satisfying x+y≤a,x+z≤b,y+z≤c and each remainder even. All remaining stubs pair within own group. The exact conditional weighted circuit ratio is obtained by taking old and new sums Z of 4^L over allowed matchings on u,v,w with that canonical outside pairing, then multiplying by the three λ_m(new)/λ_m(old) factors. The matching constraint forbids same-cable pairs, but permits pairing between the two distinct marked cables at u. Relabeling invariance and positivity of the bounding circuit weights make the conditional maximum uniform over arbitrary outside choices.

Checker algorithm: use a+b+c labels for outside stubs, then t labels T shared between u,v, and s labels S shared u,w. Canonical outside pairing first pairs x consecutive u-v stubs, then y of remaining u-w, then z of remaining v-w, then consecutive stubs within each group. Enumerate all perfect matchings on U∪T∪S at u, V∪T at v, W∪S at w, excluding any pair of two T or two S labels. Union-find over all strand/path labels with outside pairs and three matching lists gives number L of circuit components. Sum integer 4^L. Repeat old and new t,s; λ_m=2^m/(m+1)!, with m=(a+t+s)/2 at u,(b+t)/2 at v,(c+s)/2 at w. Enumerate all feasible x,y,z. This finite enumerator uses only integer arithmetic for Z and rational λ. Maxima below are exact direct replay; numerical decimals are exact finite ratios rounded for display where needed.

### Pair (dimension4,dimension3)
Choose uv label4, uw label3. Shared outside a=1 or3: total 3+2+a even and at most four other face incidences, so a odd. Leaf b=3 or5 (dimension4 requires ≥3 other F), c=2 or4 (dimension3 requires ≥2 other F). Old t=1,s=0; new t=3,s=2.
Table a,b,c | max ratio R | maximizing x,y,z | oldZ,newZ:
1,3,2 | 20/3 | 1,0,2 | 24,1440
1,3,4 | 7 | 0,1,3 | 72,6048
1,5,2 | 112/15 | 1,0,2 | 192,16128
1,5,4 | 56/5 | 1,0,4 | 576,96768
3,3,2 | 68/5 | 2,1,1 | 72,14688
3,3,4 | 74/5 | 2,1,1 | 432,127872
3,5,2 | 16 | 2,1,1 | 576,172800
3,5,4 | 552/25 | 2,1,3 | 1728,953856
All these ratios are ≤(112/25) R3_bound(m=(a+1)/2,n=c/2) with previous analytic R3 bound 40mn/((m+2)(n+2)) for m=n=1, else 28mn/((m+2)(n+2)). The old absent corner uw has both endpoint degrees positive, and its baseline degrees match these m,n. Thus joint surgery uses no more than the individual budgets, even when isolated dimension4 at u would be forbidden for a=1 (the adjoint partner helps fusion).

### Pair (dimension4,dimension4)
Shared outside a=0,2,4 (total 6+a even), leaves b,c=3 or5; symmetry exchange b,c. Old t=s=1; new t=s=3.
a,b,c | max R | maximizing x,y,z | oldZ,newZ:
0,3,3 | 5 | 0,0,3 | 72,4320
0,3,5 | 28/5 | 0,0,3 | 576,48384
0,5,5 | 224/25 | 0,0,5 | 2880,483840
2,3,3 | 33/5 | 1,1,2 | 288,38016
2,3,5 | 196/25 | 0,2,3 | 1728,338688
2,5,5 | 928/75 | 1,1,4 | 10368,4008960
4,3,3 | 46/5 | 2,2,1 | 1728,476928
4,3,5 | 904/75 | 1,3,2 | 10368,4686336
4,5,5 | 18.13082352941177 (exact 49932288/58752 times 8/375) | 2,2,3 | 58752,49932288
All ratios <(112/25)^2≈20.0704. The last decimal can be checked from displayed integers and λ ratios (shared m_old3,m_new5, leaf m_old3,m_new4 at both; λ ratios 4/(5·6)=2/15 times (2/5)^2=8/375). Thus two dimension4 corners jointly pay no more than their separate global maxima even though their raw shared node was modified simultaneously.

### Global budget
Process higher-corner graph components one at a time. They are node-disjoint from all previously processed components, so for each component its outside pairing is arbitrary but its endpoint stub groups are indeed all fundamental. For singletons use earlier ratios; for paired components use tables above. Every absent marked corner (n3 or n5) belongs to a globally node-disjoint subset of absent graph edges, because allowed pairs are either two present n4 or one absent n3 plus present n4. Therefore exact previous 36,047 absent-matching slack comparisons apply unchanged (sharing an endpoint with one present virtual n4 does not affect old graph degrees used in R3 bound; it is accounted for by joint table rather than sequential separate surgery). Every present marked corner uses its factor R4 or R6 budget, and every absent n5 gets ratio to R3_bound(2,2) as before. Thus local inequality W_final^4≤(98/25)^{c−a4−a6}18^{a3}79^{a4}47^{a5}98^{a6} remains valid. Summing corners and actual face spectral coefficients yields same rounded factors as higher-representation note.
This extension does not cover higher marked graph components with ≥3 edges, or other adjacent label pairs. In particular two adjacent dimension3 faces may give zero fundamental degree at shared node and need a new budget beyond isolated absent-edge surgery; another work track treats that case. Independent exact enumeration passed all 17 (3,4)/(4,4) table rows.



## E. Spatially segregated mixed support, open fundamental doubling

23 December 2026. Independently audited exact fixed assigned-label support estimate; not a sum over supports or continuum claim.

Let S be occupied faces in an even bipartite nondegenerate 4D Wilson lattice, partitioned into S_1 and S_2. S_1 has arbitrary labels n≥2 and at least 3/4 high labels n≥3; S_2 pure fundamental n=2. Let F_i=|S_i|, E_B raw links incident to faces in both groups, and V_B their endpoint vertices. Normalized Wilson character coefficient is exactly
I(S)=∫_{U_B} T_1(U_B) T_2(U_B) dHaar,
where T_i contains product of its normalized spectral face coefficients d_n r_n and integrates all links private to its group. Haar factorization, no positive product assumption. Thus |I|≤||T_1||∞ ||T_2||₂. The new point is that open pure fundamental support can be doubled to retain its interior signed spectral bound rather than replace by absolute Haar integrand.

### High-label group with fixed boundary
For any face f of S_1 having at least one private link, Haar distribution of its holonomy under free product Haar is Haar, with others fixed arbitrarily (a distinct raw private link appears once). For each private link at most six face factors depend upon it, so exact graph Finner/Hölder inequality for product Haar gives sup conditioned boundary |T_1|≤∏_{f private} (n r_n)||χ_n||_6 ×∏_{f all-boundary} n² r_n. From audited high-label Finner bound at β≤2.5, majorants b2=1.33, bn≤.892 n≥3 (indeed n≥4 <.6). For all-boundary f, n²r_n≤2.032 for n≥2: n2 <4*.508=2.032; n3<9*.189=1.701; n≥4 recurrence r_{n+1}/r_n≤1.25/(n+1) and r4<.055 gives decreasing n²r_n≤.88. Thus boundary all-fixed cost relative b_n majorants can be ≤2.4 for all labels if choose b_n=.892 for every n≥3. Consequently with >=3/4 high fraction,
||T_1||∞ ≤ .986^{F_1} 2.4^{F_b}
where F_b=#faces all four links shared. Since raw shared links E_B≤4|V_B| (degree≤8 and both endpoints in V_B), each belongs to ≤6 faces so 4F_b≤6|E_B|≤24|V_B|, i.e. F_b≤6|V_B|.

### Open fundamental group exact L² gluing
The squared norm of T_2 is exactly the fixed pure-fundamental coefficient on the abstract doubled complex of two copies of S_2, with private links independent and shared links identified between copies. Character weights real, so conjugation harmless. This is a nonnegative integral even though individual character terms signed. Its raw edges are ordinary variables, bipartite because gluing only identical boundary edges/vertices, potentially face copies and up to12 incidences per shared link; nonboundary edges retain ≤6. If an odd raw link incidence occurs away from shared edges, coefficient zero by center. For all even incidences, fundamental pairing projector resolution valid for every 2m≤12. With face count2F_2 and normalized fundamental r≤.508, same index-loop and bipartite Cauchy argument gives
||T_2||₂² ≤ (.508/2)^{2F_2} ∏_{v in doubled complex} W_v,
where W_v² = [prod incident Cat_m] E[4^{L_v}]. At non-shared-boundary vertices in either copy, corner graph is actual even subgraph of K_{2,2,2,2}; audited local W_v≤Q_*^{c_v/4}, Q_*≤3.92. At a merged boundary endpoint, at most 16 distinct halfedge nodes, each m≤6 and Cat_m≤132; c_v≤48, each circuit has at least2 corner edges even with parallel edges, so L_v≤c_v/2. Therefore W_v²≤132^16·2^48, W_v≤C_B=132^8·2^24. This crude bound may be enormous but independent of volume and applies to any cut. If gluing vertices produces pinched corners, circuit loops still trace products of delta/epsilon factors magnitude≤2, exactly as earlier projector derivation; no orientability assumption. ∑c_v=8F_2. Use Q_*≥1, so W_v≤C_B Q_*^{c_v/4} at boundary vertices. Then
||T_2||₂² ≤ (.508/2·3.92)^{2F_2} C_B^{|V_B|},
hence ||T_2||₂≤.996^{F_2} C_B^{|V_B|/2}.
Boundary set includes endpoints of all shared links; if vertex-only overlap not shared variables, no identification needed, views of copies remain separate, which cannot increase number of boundary exceptions.

### Combined explicit bound
|I(S)|≤.986^{F_1} .996^{F_2} [2.4^6·132^4·2^12]^{|V_B|}.
This node-boundary penalty can be absorbed for sufficiently thick high-label/pure spatially segregated blocks with |V_B|/F small. For example require |V_B|≤δ(F1+F2), δ=10^-5; bracket logarithm≈32.4, δ cost ≈.000324 per face while weakest spectral exponent −log(.996)>.004; uniform per-face contraction remains (<.997). Exact conservative check: 2.4^6≤3^6,132^4≤2^32,2^12; bracket≤2^54 (since3^6<2^10); log bound54*.7=37.8, δ=1e-5 yields .000378 exponent, hence q≤exp(−.003622)<.997. This is not an estimate of all supports or a normalized connected covariance. It covers an explicit mixed-density assignment class with large segregated components even if higher faces adjacent/arbitrarily high labels, unlike isolated cable surgery. The interface penalty is too large for arbitrary fine mixed configurations. All support/label entropy remains and RG/physical normalization open.

Independent audit passed the conditioned Finner and doubled fundamental proof. Date Dec 23 2026.


## Reproduction

The expanded `check_r7_fundamental_corner_entropy.py` regenerates the fundamental local orbit table and exact adjacent triple/four-corner calibrations and rational cyclic comparisons. `check_r7_five_corner_lp_obstruction.js` verifies the exact countermodels to the specified inequality family. The higher representation tables have explicit outside-stub enumeration recipes; these are finite coefficient checks, not a continuum verifier.

