# Mixed higher-corner component grammar: exact local packing certificate

## Theorem (independently audited)
On an even bipartite nondegenerate 4D Wilson lattice, fix a normalized character expansion support using dimensions2–6 (other faces trivial), with F dimension2 faces and A_n dimension-n faces for n=3..6. At each raw vertex form higher-corner graph: one edge of K_{2,2,2,2} for each higher-representation plaquette corner, labeled by its dimension. Assume every connected marked component is one of:
- a singleton, any label 3–6;
- a length-two path, ANY unordered pair of labels 3–6;
- a length-three path with labels 3,4,3;
- a triangle with labels 3,3,4;
- a three-edge star with two leaves labels3 and third leaf label4.
Then the coefficient bound is
|term| ≤ .996^F .674^{A_3} .272^{A_4} .0259^{A_5} .00326^{A_6}.
Empty support is 1. These are genuine mixed supports with adjacent higher faces, potentially global extensive networks; restriction is only local connected component grammar. New component tables and packing DP need independent replication. Existing pairs except last two, and previous absent-path budget, already independently audited. No support or normalization sum beyond fixed high label placements.

## Local ratios for remaining pair types
Use same exact outside-stub checker from adjacent higher path note. Last two labels completed using faster exact leaf-induced-center algorithm described below. Table a,b,c = numbers of outside fundamental stubs at shared node and at first/second leaf, old and new shared cable lengths from dimension parity and full dimension−1. All table ratios from Z_new/Z_old times λ ratios.
Pair (4,6):
a,b,c | max R approximate | x,y,z | oldZ,newZ
2,3,5 | 12.4444445 | 0,2,3 | 1728,4838400
2,5,5 | 13.9377778 | 0,2,3 | 13824,54190080
4,3,5 | 18.4888889 | 1,3,2 | 10368,75479040
4,5,5 | 23.0328292 | 2,2,3 | 58752,666040320
Pair (6,6):
0,5,5 | 26.5481482 | 0,0,5 | 2880,96768000
2,5,5 | 36.6617284 | 1,1,4 | 10368,1122508800
4,5,5 | 53.5902895 | 2,2,3 | 58752,18596044800
All old and new Z integers exact. Last (6,6) ratio is <53.591; multiplying by baseline Q_F=3.92 gives <211. This motivates setting Q6=211 (other budgets Q3=19,Q4=79,Q5=101). With Q6 so increased, these remaining pairs pay the separate label factors; the packing checker below uses their exact ratios rather than product over separate maxima.

## General outside-stub enumeration for connected components
For a marked component with h raw halfedge nodes, baseline degrees d_i and incident virtual odd-strand marked edge counts o_i, let a_i=d_i−o_i outside stubs (all fundamental), and require a_i+number marked edges incident≤6. Each marked edge l has old cable t_l=1 if label n_l even, else0, and new cable t_l=n_l−1. The component node set is disjoint from other marked components. Remove matching choices at every node of this component in bounding local circuit model. The rest of the local graph, even with other already modified components and symmetrized cable constraints, induces pairing of remaining outside stubs and disjoint closed loops. Under independent permutation of outside stubs within each group, such pairing specified by nonnegative cross counts x_{ij} for i<j with Σ_{j≠i} x_{ij}≤a_i, difference even. Canonically pair that many among groups (lex order), remaining consecutive within group's outside list. Introduce shared cable labels for each marked edge. At each node enumerate complete matchings of its outside list plus all incident marked cable labels, excluding pairs within any one cable. Sum 4^L over product of matchings after joining canonical outside pairings. Circuit count via union-find over stub/segment labels. Compute both old and new cable sums Z0,Z1. Uniform conditional ratio:
R_C=max_cross (Z1/Z0)∏_i [λ_{(a_i+Σ_{l∋i}new t_l)/2}/λ_{(a_i+Σ_{l∋i}old t_l)/2}],
λ_m=2^m/(m+1)!.
All outside closed-loop factors cancel. Outside occurrence restrictions irrelevant once other matchings fixed, because group stub relabel invariance holds; no conditional independence assumption among outside matchings. The ratio applies in nonnegative local entropy model, not to signed scalar coefficients directly.

Fast exact star/path-two-edge checker: enumerate only leaf matchings, join with canonical outside pairings, leaving a perfect matching τ among center stubs and closed circuits. Aggregate weights 4^(closed) by type of τ, where type is vector of pair counts between center's groups (outside group and separate marked cable groups). Sum over center allowed matchings once per type (representative τ), since allowed center matchings invariant under permutations inside groups. Multiply aggregated weights by corresponding center sum. This is exactly equal to direct product enumeration by regrouping finite terms. It reduced (6,6) endpoint work dramatically. Same method used for 3-leaf star; center has four groups and ten type counts. Previous (4,4) largest row and (6,5) all rows matched slow direct enumeration exactly.

## New triple component tables
Notation: integers in each row are outside group sizes a, maximizing cross tuple x, Z0,Z1. Cross tuples ordered lex pairs (01,02,03,12,13,23) for four groups; (01,02,12) for triangles. Exact R derived by formula above, no floating point needed. Every feasible outside type enumerated (counts included).

### Length-three path labels 3,4,3
Node order path 0-1-2-3. Old incidence strand counts [0,1,1,0], new [2,5,5,2]; outside a0,a3=2 or4; a1,a2=1 or3. Reverse symmetry.
a | number types | maximizing x | Z0,Z1
2,1,1,2 | 6 | 0,1,1,0,1,0 | 4,2880
2,1,1,4 | 7 | 0,1,1,0,1,0 | 24,24192
2,1,3,2 | 11 | 0,1,1,0,1,0 | 24,31104
2,1,3,4 | 16 | 0,1,1,0,1,2 | 72,165888
2,3,1,4 | 16 | 0,1,1,0,3,0 | 72,181440
2,3,3,2 | 25 | 1,0,1,2,0,1 | 72,316224
2,3,3,4 | 41 | 1,0,1,1,1,2 | 288,1852416
4,1,1,4 | 11 | 0,1,3,0,1,0 | 72,108864
4,1,3,4 | 27 | 0,2,2,0,1,1 | 288,1064448
4,3,3,4 | 76 | 1,1,2,1,1,1 | 1008,11598336
Max R≈115.06286. Each row independently fits product budget R3_bound*R4max*R3_bound, but packing DP uses exact R.

### Triangle labels 3,3,4
Node0 connects two adjoint edges to nodes1,2; node1-node2 dimension4. Old strand counts [0,1,1], new [4,5,5]. a0=0,2,4 and a1,a2=1,3 (symmetry).
0,1,1 | 1 | 0,0,1 | 4,1440
0,1,3 | 1 | 0,0,1 | 24,15552
0,3,3 | 2 | 0,0,3 | 72,134784
2,1,1 | 2 | 1,1,0 | 4,5472
2,1,3 | 3 | 0,2,1 | 24,74304
2,3,3 | 6 | 1,1,2 | 72,711936
4,1,1 | 2 | 1,1,0 | 24,57024
4,1,3 | 4 | 1,3,0 | 72,508032
4,3,3 | 9 | 2,2,1 | 288,5847552
Several rows exceed naive product R33*R4max (e.g a0=0,a1=a2=3); exact packing below pays these using available baseline slack.

### Star labels 3,3,4
Node0 center, leaves1,2 dimension3, leaf3 dimension4. Old strand counts [1,0,0,1], new [7,2,2,3]. a0=1,3; a1,a2=2,4; a3=3,5 (symmetry leaves1,2).
1,2,2,3 | 11 | 0,1,0,0,2,1 | 24,28224
1,2,2,5 | 12 | 0,1,0,0,2,1 | 192,327168
1,2,4,3 | 16 | 0,1,0,1,1,2 | 72,153792
1,2,4,5 | 21 | 1,0,0,0,1,4 | 576,1963008
1,4,4,3 | 27 | 0,1,0,2,2,1 | 288,953856
1,4,4,5 | 39 | 0,1,0,1,3,2 | 1728,10865664
3,2,2,3 | 25 | 0,1,2,1,1,0 | 72,353088
3,2,2,5 | 31 | 0,1,2,1,1,0 | 576,4253184
3,2,4,3 | 41 | 0,2,1,1,1,1 | 288,2128896
3,2,4,5 | 58 | 1,0,2,1,0,3 | 1728,23196672
3,4,4,3 | 76 | 1,1,1,2,1,1 | 1008,13423104
3,4,4,5 | 117 | 1,1,1,1,2,2 | 5760,136747008
These use fast leaf-induced-center checker. Max R=158.272. All ratios exact rational via table integers and λ.

## Exact max-product packing DP on 8 raw halfedge nodes
This avoids forcing each new component to pay independently of baseline graph slack. Use pure graph orbit CSV (560 records; exact mask,c,Z4,n4,n6). Set Q_F=98/25, Q3=19,Q4=79,Q5=101,Q6=211. For fixed H compute W_H²=Z4 C_H/D_H, C_H=2^n4·5^n6,D_H=3^n4·15^n6. Enumerate every embedding of allowed component on its node subset in K_{2,2,2,2}, consistent with baseline edge presence (edge in H iff higher label dimension even). Determine outside a_i from H degrees minus virtual odd-strand incidence counts, fetch corresponding ratio table. Omit impossible fusion/degree cases (no table entry).
Component weight w_C=R_C² Q_F^{o_C}/∏ Q_n^{a_n(C)}, where o_C number of virtual baseline odd-strand faces (labels4,6), and a_n counts marked edges of dimension n. For each node mask keep maximum rational w among component embeddings with that mask. Define D[0]=1; for nonempty mask M let i=lowest set bit, and
D[M]=max{D[M\{i}], max_{S⊆M,i∈S,valid component mask} w(S)D[M\S]}.
Exact comparison of rationals via cross multiplication. Recurrence enumerates all node-disjoint component families without requiring no extraneous unmarked fundamental corners between them. Actual marked component decomposition is among these families; taking maximum over more choices only strengthens sufficient test. For every H compare
(W_H²)^2 (25/98)^c · D[255] ≤1.
Direct BigInt checker:
- Without star334, 114,887 valid component embeddings before max by mask. All 560 comparisons pass.
- With star334, 134,476 embeddings. All comparisons pass. Max normalized value is1 at empty H/no marked component; maximum among nonempty H is .986298609643... at full graph H/no marked component (exact numerator 19238419845407861430430784821510314941406250000, denominator 19505674708767007318612824581075000404396592241).
To reproduce embedding enumeration, use node indices0..7 grouped by floor(i/2), lex graph edges. Singles over i<j and labels3..6; pairs center u and v<w leaves, all labels3..6; path343 over distinct ordered u,v,w,x with u<x (reverse symmetry), triangle334 over center u connected to adjoint leaves v<w joined to each other by dimension4; star334 over center u, two adjoint leaves v<w and distinct third dimension4 leaf x. All graph edges must be valid. Fetch tables with orientation symmetry (pair swap leaves; path reversal; triangle/star interchange adjoint leaves). Rational ratio tables generated from displayed old/new Z and λ; prior pair tables in adjacent note, dimension (6,5) there, (4,6)/(6,6) above. DP only uses max weights, not sum, so no artificial independence between component choices.
Actual coefficient: since components are node-disjoint, conditional ratio bound applies sequentially to each and outside path structure already covers previously modified components. Packing gives W_final^4≤Q_F^{c−o}∏Q_n^{a_n}. Summing corners over lattice and inserting original spectral factors gives stated coefficient bound. In particular dimension6 factor is (6·.00263/1024)211=.0032515... <.00326; remaining factors from prior notes. Odd virtual faces counted only for parity/baseline graph, never with a second fundamental spectral weight.

## Fixed higher-placement label sum and limitation
For a fixed placement of F fundamental faces and A higher faces, sum over labels 3–6 satisfying grammar/fusion; overcount by independent labels. The summed coefficient magnitudes are at most .996^F (.674+.272+.0259+.00326)^A = .996^F .97516^A. This is the first label-sum suppression for this wider component grammar, but higher and fundamental PLACEMENTS are not summed. Even fixing the odd parity support and summing freely between dimensions2,4,6 gives coarse factor .996+.272+.00326>1. A possible sharper local method is Finner across face labels (each label participates in four vertex weights), bounding normalized label sum by product of local fourth-power sums, with component DP sum instead of max; local pressure increase near fully occupied H may prevent direct suppression. No claim of normalization, support entropy, actual connected neutral covariance, or continuum gap.
