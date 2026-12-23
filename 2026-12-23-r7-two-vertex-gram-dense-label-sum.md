# Exact shared-edge Gram purity and dense full-parity label-sum suppression

## Main result candidate
On a nondegenerate periodic four-dimensional lattice with all periods even and at least 6, fix the FULL plaquette support O (A=6V). Every face label is dimension2,4,or6, with higher labels (4 or6) globally pairwise vertex-disjoint as plaquettes. Then through β≤2.5,
Σ_{all such label assignments} |normalized actual Wilson character coefficient| ≤ .9992^A.
In particular this sums which labels are fundamental vs higher on a dense full parity support, not just odd support with ≤19 local corners. The new ingredient is actual two-vertex spin-network tensor contraction before Frobenius bounds. It bypasses the demonstrated per-vertex label-Finner obstruction. No sum over occupied subsets, even-strand labels, general adjacent higher faces, signed partition normalization, continuum or mass gap. Independent audit required.

## 1. Exact vertex tensor network and pair contraction
Expand each Wilson face in characters with normalized coefficient n r_n. Each raw edge Haar integral is the orthogonal projection on invariant tensors of the incident representations (dual legs according to face orientations). Choose orthonormal invariant basis indexed ℓ_e; the projector is Σ_ℓ v_ℓ⊗v_ℓ^*. Contract the representation indices at each raw vertex along the corresponding plaquette corners. The resulting finite tensor T_v has one index ℓ_e for each incident raw edge; depending orientation, complex conjugate conventions can be absorbed into local tensors or unitary basis changes. The actual normalized coefficient is ∏_faces n r_n times complete contraction of the T_v, each raw edge index shared by its two endpoints. Its local squared Frobenius norm is the direct Haar vertex factor J_v (sum of squared invariant tensor contractions).

Partition vertices into disjoint neighboring pairs by a fixed raw-link perfect matching, e.g. pair even first-coordinate slice with the next slice along direction1. All periods even guarantee a perfect matching, and no two paired vertices share any second distinct raw edge under the chosen nondegenerate lengths. For pair v,w, contract their shared edge index FIRST:
B_{vw}(a,b)=Σ_ℓ T_v(ℓ,a) T_w(ℓ,b)
(up to a fixed unitary or conjugation; bounds unchanged). Reduced Gram M_v(ℓ,ℓ')=Σ_a T_v(ℓ,a) overline{T_v(ℓ',a)} is PSD and trace J_v. Define normalized purity P_v=tr(M_v²)/(tr M_v)^2∈[0,1] if J_v>0; zero J_v means coefficient zero. Then squared block Frobenius norm is contraction of reduced Grams (transpose/conjugation as appropriate), bounded by Cauchy-Schwarz ≤sqrt(tr M_v² tr M_w²). Hence
||B_{vw}||_F≤sqrt(J_v J_w)(P_v P_w)^{1/4}.
After all matching contractions, each remaining external raw edge index belongs to exactly two distinct block tensors. Generalized Hölder/Finner on counting indices with exponents2 (each variable occurs twice) bounds complete contraction by product of block Frobenius norms. Thus
|coefficient|≤(∏ n r_n) ∏_v sqrt(J_v) P_v^{1/4}.
This is a genuine tensor improvement rather than grouping label-reference probabilities (no loss or gain from changing counting measure). No assumption of positivity of scalar spin-foam contraction.

## 2. Exact full fundamental reduced Gram purity
A clean vertex has full fundamental local graph G=K_{2,2,2,2}. Each raw halfedge node has six spin1/2 legs and invariant dimension5. Distinguish one node u as shared matched edge. Expand invariant projectors at other seven nodes by the fundamental singlet matching resolution P6=(1/3)Σ_{π of 6 legs}|v_π><v_π|, with v_π product of three normalized singlets. For each fixing of those seven matchings the open tensor at u's six legs is a signed/phase multiple of normalized matching-singlet tensor v_τ. Indeed after converting all dual fundamental legs to standard by invariant antisymmetric unitary J, every node pairing and every corner contraction is the invariant two-leg bilinear tensor (normalized at node pair, unnormalized at corner). A circuit alternates these tensors, even number, contributing ±2; an open path contributes ± the unnormalized singlet tensor, so product over three open paths gives normalized v_τ times 2^{3/2}. Seven normalized pair-products contribute 2^{−21/2}, leaving vector magnitude 2^{−9}·2^{L_closed}. Signs or phases disappear in the Gram. Therefore on the shared invariant space
M=(1/3)^7 2^{−18} Σ_τ S_τ |v_τ><v_τ|,
S_τ=Σ_{outside matching choices inducing τ} 4^{L_closed}.
No assumption of independent τ. Any fixed dual-orientation conventions produce unitary-equivalent Gram. Trace of each rank-one tensor is1. Independent check below: Σ S=Z4(full)/192, so tr M equals direct J_full.

Checker-ready exact weights:
- Choose u=0, auxiliary neighboring node v=2. Graph edges in lex vertex-pair order, groups floor(i/2). Remove uv direct graph edge. U/V each five incident terminal edges at u/v respectively, excluding uv. Enumerate 15^6 perfect matchings at the other six graph nodes. Join paired incident graph-edge labels by union-find. Every component is either a closed circuit or path connecting exactly two terminal labels; obtain perfect matching on ten terminals and number of closed circuits. Aggregate weight 4^{closed} by this terminal matching. There are exactly 945 distinct matchings, weight sum 17,554,752 (as in previous full dense diagnostic, but retaining full terminal matching rather than only crossing count).
- Add uv edge as eleventh label joining u and v, and for each aggregate terminal matching enumerate all 15 matchings at v (on its five terminal labels plus uv). Join the labels. The resulting components are closed circuits and three paths pairing six u stubs (U plus uv). Aggregate original weight times 4^{new closed} by induced u matching τ. Exact 15 weights are: one 19,814,656; six 27,785,984; eight 32,532,736. Total S=446,792,448 =85,784,150,016/192.
- For precise replay, using six u stubs ordered as first U's graph-edge labels in lex order then uv, list partner arrays and weights:
5,2,1,4,3,0 ->19814656;
3,2,1,0,5,4 ->27785984;
4,2,1,5,0,3 ->27785984;
1,0,5,4,3,2 ->27785984;
2,5,0,4,3,1 ->27785984;
1,0,3,2,5,4 ->32532736;
1,0,4,5,2,3 ->32532736;
2,3,0,1,5,4 ->32532736;
2,4,0,5,1,3 ->32532736;
3,4,5,0,1,2 ->32532736;
3,5,4,0,2,1 ->32532736;
4,3,5,1,0,2 ->32532736;
4,5,3,2,0,1 ->32532736;
5,3,4,1,2,0 ->27785984;
5,4,3,2,1,0 ->27785984.
Each list is involution p(i)=partner of i with 0-based indices.

Two normalized matching singlets satisfy |⟨v_τ,v_π⟩|²=4^{L(τ,π)−3}: their overlay on 6 labels has L alternating cycles, each contraction factor2, normalized total 2^{−3} at amplitude level. Signs disappear. Therefore purity is
P=Σ_{τ,π} S_τ S_π 4^{L(τ,π)} / [64 (ΣS)^2]
=2,568,376,107,921,309,696 /12,775,903,461,749,293,056
≈.20103283619909604 <.202.
All sums exact BigInt; individual S fit safe integer. For full fundamental raw vertices the two-vertex norm factor is √P=.44836685 relative to individual Frobenius norms. This concrete finite block contraction makes label-sum improvement possible. The local invariant dimension5 implies purity ≥1/5, so result is close to maximal mixing but not assumed.

## 3. Dirty vertices need only trivial purity, not mixed Gram estimate
For full odd occupancy with high dimension4/6 faces vertex-disjoint, every raw vertex is clean or touches exactly one higher plaquette. All clean vertices have same purity P on their matched raw edge (by graph symmetry). Any dirty vertex has P_v≤1, even if its matched-edge invariant dimension changes. If a matched pair has one clean endpoint, their shared edge is necessarily full-fundamental (a higher face touching that edge would contaminate both endpoints), so both reduced Grams act on same space; general contraction Cauchy also holds regardless. With H higher faces, there are exactly 4H dirty vertices, so
∏_v P_v^{1/4} ≤ P^{V/4−H}.
This holds for ANY fixed perfect matching, without requiring clean-clean edges or adapting to labels. It is stronger than discarding contaminated pairs: clean-dirty pair retains half of improvement. Dirty purity not estimated except trivial1.

The individual vertex norms themselves are the direct J_v. Clean value J_H is known. At a dirty vertex n4 replacement ratio J4/J_H=347432878080/857841500160≈.40500824 (exact dense note). Therefore replacing one actual face dimension2 by4 changes global independent-vertex coefficient bound by
y4=(4r4)/(2r2)·(J4/J_H)^2 ≤ .218·(.40500825)^2<.036,
since four vertex sqrt ratios multiply to square. For dimension6, direct vertex norm is at most cable entropy bound: J6≤2^{−(c+4)} W_new² (each normalized pair contributes 1/2, total strand incidence c+4). Pure J_H=2^{−c}W_H². From exact n6 conditional cable surgery R6≤224/45, get J6/J_H≤(224/45)/16=14/45. Hence
y6=(6r6)/(2r2)·(J6/J_H)^2 ≤3·.00518·(14/45)^2 <.00151.
Exact Bessel relative ratios r4/r2<.109,r6/r2<.00518 independently certified in sparse odd-label note. Orientation sign of mixed direct J irrelevant since J is squared norm; direct cable upper valid. No purity estimate for mixed vertices is needed.

## 4. Sum actual coefficient upper bounds by hard-core Finner
Let A=6V total full support faces and q_F=(r2_max/2) W_H^{4/24}, where W_H²=33509433600000000/2562890625 and r2_max=.508 (audited rational bound). Then q_F^24=(127/500)^24 W_H^4≈.888962064429. Every fixed allowed higher label assignment obeys
|coefficient|≤q_F^A P^{V/4} ∏_{f high} (y_{n_f}/P).
This uses actual tensor-block bound, not a normalized surrogate divided by its own pressure. Sum the RHS over vertex-disjoint high labels and fundamental elsewhere. It is positive hard-core gas with two activities y4/P and y6/P. No need uniqueness theorem for this sum: apply counting-label Finner across raw vertices. Each face variable belongs to exactly four vertex factors; allocate a fourth root of activity to each corner and enforce at most one high face at each vertex. Its fourth-power local sum =1+24(y4+y6)/P. Thus partition of this positive gas ≤[1+24(y4+y6)/P]^{V/4}. Combine with clean purity factor:
Σ |coeff| ≤ q_F^A [P+24(y4+y6)]^{V/4}
= [q_F^24 (P+24(y4+y6))]^{A/24}.
Uniform rational upper with P<.202,y4<.036,y6<.00151 yields bracket ≤
(127/500)^24 (33509433600000000/2562890625)^2 ·(.202+24·.03751)
= .97984954589625... < (.9992)^24 <1
(certifiable by direct integer cross multiplication). This gives stated actual absolute LABEL SUM on fixed dense full parity support, despite true per-vertex local fourth-power sum >1. It crucially uses raw tensor block contraction and clean purity at both clean-clean and clean-dirty blocks, then counting-label Finner with exactly four incidence factors; no entropy normalization mistake. The proof bounds signed coefficients in magnitude before summation and does not equate this restricted coefficient sum to physical Wilson marked/unmarked ratio.

## Scope and next test
Periodic even side lengths ensure full local G at every vertex and perfect raw matching. Open boundaries or smaller cycles require separate boundary/control; no thermodynamic claim beyond specified periodic class. Higher faces vertex-disjoint so J ratio exactly isolated per dirty vertex, and ∑ dirty count precisely4H. The argument may extend to overlapping high labels with local marked component grammar if one can bound partial J ratios and retain enough clean purity; or to nonfull parity supports by calculating shared-edge purity for arbitrary even local graph. The latter would combine sparse vertex label sums with dense block suppression. No sum over parity supports O, no even labels, no full normalization, no continuum claim.

### Exact final rational checks
P<202/1000 is direct cross multiplication of displayed purity fraction. y4 upper uses 2 I4/I2<218/1000 and exact J4/J_H fraction; y6 uses 3 I6/I2<1554/100000 and 14/45 ratio. The comparisons against 36/1000 and 151/100000 respectively pass by integer cross multiplication. Combined bracket certification after raising desired per-face constant 1249/1250=.9992 to power24 is
127^24 (33509433600000000)^2 ·110224·1250^24
< 500^24 (2562890625)^2 ·100000·1249^24.
Here 110224/100000=.202+24(.036+.00151). Exact BigInt check passed. All periods even and ≥6 are sufficient for nondegenerate cells and full raw perfect matching (pair first-coordinate even slice to next odd slice). No boundary extrapolation assumed.

## 5. Nonfull odd supports: no corner-density restriction needed for vertex-disjoint high labels
The same block argument extends to **every fixed even odd-parity support O**, with arbitrary missing plaquettes, still allowing label choices dimensions2,4,6 and requiring higher faces pairwise vertex-disjoint. This removes full occupancy and earlier c≤19 local-density restriction (but loses adjacent pair freedom). The normalized actual coefficient label sum satisfies ≤.9992^{|O|} on even periodic lattice as before.

Use the full raw vertex perfect matching even when a matched edge is unused by occupied support: invariant space of an unused edge is dimension1, so pair contraction is ordinary tensor product and purity1. This is legitimate graph tensor representation including trivial edge indices. A full-graph clean vertex cannot share an unused matched edge because all its incident plaquettes are occupied. At every vertex H⊂K_{2,2,2,2}, c=|edges H|; if H full and no high corner, purity P<.202 as computed. If H partial or has high corner, use purity≤1. Candidate higher label assignment has at most one replacement at any vertex.
After block contraction, coefficient bound is product over v of local weight
w_v=(sqrt(J_v)P_v^{1/4})·∏_{incident occupied face corners}(n r_n)^{1/4}.
Counting-label Finner again bounds sum by ∏ (Σ_local w_v^4)^{1/4}; face label participates in exactly four vertices irrespective holes. At full H, local fourth-power sum ≤ W_H^4 (.508/2)^24 [.202+24(.036+.00151)] as before. At partial H, no purity gain assumed. Base w^4≤W_H^4(.508/2)^c. For one dimension4 replacement on present edge with outside degrees a,b∈{3,5}, direct J ratio bounded by cable R4/4 (new corner strands increase by2), so local fourth-power ratio ≤R4² (r4/(8r2))≤R4²(109/8000). Use R4=5/2,14/5,112/25 according to a,b. Dimension6 replacement requires a=b=5 and gives ratio ≤R6²·(3r6/(256r2))≤(224/45)^2·(777/12800000). This is exactly the single-component spectral-ratio calculation from sparse label sum; higher face virtual baseline corner only, no double spectral weight. Sum over all present edges and admissible labels, ignoring global vertex-disjoint compatibility outside this vertex; the latter only weakens estimates. Thus define
B(H)=W_H^4(127/500)^c * [1+Σ_{present admissible e} (R4(e)^2·109/8000 + R6(e)^2·777/12800000)]
for partial H, omitting impossible labels. Full H uses special purity bracket 110224/100000. Empty H B=1.

Exact checker loops over all 560 pure even graph orbit records. For partial H, obtain each present edge's endpoint degrees by 24-bit mask; accumulate rational S=[1,1] plus allowed singleton ratios above. Set Z=Z4 C_H,D=D_H. Check
127^c Z² S_num 1250^c ≤ 500^c D² S_den 1249^c.
For full H S=110224/100000. All 560 BigInt comparisons pass. Maximum B^{1/c} among partial nonempty H occurs c=21 (mask7733247), approximately .9855729868; c20 max .9519376228, c19 max .9090291476. Full H gives .9991521828 (the joint purity+label bracket). Thus every vertex H satisfies B(H)≤.9992^c, and since sum c=4|O| the claimed label-choice sum follows. No additional graph purity enumeration needed; full clean vertices carry their own useful contraction even paired with dirty or sparse partners, while sparse vertex J slack pays their labels.

This is strictly broader fixed-parity-support theorem than full-O dense result and removes the earlier local corner bound for the vertex-disjoint high family. It still does not sum placements O, even labels3/5, or adjacent higher replacements. The even lattice/perfect matching hypothesis remains. Exact local arithmetic reuses existing independently audited graph orbit table and n4/n6 singleton ratios; independent replay of this new mixed-full/partial local sum formula requested.


## Independent verification
The conjugation/orientation, shared-index normalization, all 15 matching weights and exact purity were independently reconstructed. A second reviewer independently enumerated all 11,390,625 outside tuples, 945 terminal classes and every weight, verified the direct dimension-4 replacement ratio, and rebuilt all 560 nonfull/full local label-sum inequalities. Maximum partial per-face estimate .9855729868 (21 corners); full .9991521828. Thus the final nonfull extension is proved in its stated vertex-disjoint higher-label and fixed even odd-parity support scope. No selection of O, adjacent higher components, even representations or continuum implication.
