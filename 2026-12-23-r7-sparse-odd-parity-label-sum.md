# Genuine label-choice sum on fixed sparse odd-parity support

## Result (independently audited)
Fix an occupied plaquette set O in a nondegenerate even bipartite 4D lattice such that every raw link meets an even number of faces of O. All nontrivial labels on O are allowed to vary independently among dimensions2,4,6, subject to the restriction that the higher-corner graph (corners of dimensions4,6) at every raw vertex has components either singletons or length-two paths. All faces outside O are trivial. Suppose every raw vertex has at most 19 incident occupied corners of O (the local link graph H_v⊂K_{2,2,2,2} has c_v≤19). Then uniformly β≤2.5,
sum_{admissible label assignments on fixed O} |normalized Wilson character coefficient| ≤ (19/20)^{|O|}.
This sums choices of whether a face is fundamental or higher, unlike the preceding fixed higher-face-placement label sum. It still does NOT sum the occupied plaquette set O, any even-strand nontrivial labels, or unrestricted higher corner components. The arithmetic is exact direct checker, pending independent replay.

## Finner across face labels
For each assignment define local vertex majorant
w_v = W_v · ∏_{plaquette corners f at v}(n_f r_{n_f} / 2^{2(n_f−1)})^{1/4},
where W_v is the positive local circuit entropy factor from the preceding cable theorem, satisfying global |coefficient|≤∏_v w_v. This equality of face allocation follows because each plaquette has four distinct raw vertices. If its local higher component grammar fails at v, set w_v=0; admissibility of a label assignment is conjunction over vertices.
Use generalized Hölder/Finner inequality on independent face label variables with counting measure (equivalently uniform probability over the three choices, then cancel normalization factors). Every face label occurs in exactly four vertex functions. Fractional weight1/4 at each raw vertex is admissible, giving
Σ_all labels ∏_v w_v ≤ ∏_v (Σ_{local label choices around v} w_v^4)^{1/4}.
The left includes admissible assignments only, since others zero. There is no independence claim for labels under physical measure: this is a finite sum inequality on a product reference.

## Local label-sum DP
For local old fundamental even graph H with c edges, pure factor W_H²=Z4 C_H/D_H (orbit CSV). Every higher face corner replaces one present graph edge by dimension4 or6; no absent corners or other labels. A chosen connected higher component C is a single edge or length-two path of occupied H. The previous exact conditional ratio R_C for W² from outside-stub tables applies regardless of other higher components, which are node-disjoint. Thus for any local label assignment,
w_v^4 ≤ W_H^4 (r2/2)^c ∏_{components C}[R_C² ∏_{l∈C} ρ_{n_l}],
where ρ_n=(n r_n/2^{2(n−1)})/(r2/2).
Use uniform bounds r2≤.508, r4/r2=I4/I2<.109, r6/r2=I6/I2<.00518 at β≤2.5. The adjacent Bessel ratios are monotonically increasing (Riccati proof in previous note), so compare positive series at β=5/2. For r4/r2 and r6/r2 independently, use k≤10 lower denominator I2, upper numerator I4 or I6 by this partial sum plus k=11 term times d/(d−25), d=16·12·(n+12). Exact rational comparisons pass. Hence
ρ4≤109/8000, ρ6≤777/12800000.
All are spectral ratios relative to the actual fundamental baseline; taking uniform upper bounds is justified even as β→0, with normalized limits at β=0.

Enumerate every candidate higher component C on occupied graph H:
singleton u-v labeled4 or6, with nonzero endpoint fusion (outside degrees d_u−1,d_v−1 ∈{3,5} for label4, both5 for label6);
length-two path u-v,u-w with v<w and ordered labels4/6 at the leaves, using exact conditional max ratio table (4,4),(4,6),(6,6). Outside groups a=d_u−2,b=d_v−1,c=d_w−1, allowed entries in tables. Assign component weight q_C=R_C²∏ρ_n. Aggregate sum of q_C over all candidate embeddings with the same raw node mask S (not max). Distinct labels or edge patterns at same mask represent different local assignments. Repeated orientations removed by center+ordered-leaf convention. Node-disjoint collections correspond uniquely to allowed higher-corner connected components; all unselected occupied faces have fundamental label. Define sum DP
P[0]=1;
P[M]=P[M\{i}]+Σ_{valid component masks S⊆M,i∈S} q_sum[S] P[M\S], i=lowest set bit of M.
This exactly sums all disjoint candidate component collections (possible overcount of globally incompatible label assignments harmless). Then local label sum majorant is
B(H)=W_H^4 (.508/2)^c P[255] = (Z4 C_H/D_H)^2 (127/500)^c P[255].
No max replacement here: this is actual positive summation of all local candidate label choices.

## Exact rational certificate
Use pure orbit CSV and ratio tables from higher component grammar note. For all 555 orbits with c≤19 (including empty), generate candidates as above. Total 14,165 candidate embeddings before mask aggregation. DP with exact rational addition and multiplication (reduce numerator/denominator if desired). Compare B(H)≤(19/20)^c by integer cross multiplication. All 555 pass. Maximum nonempty B(H)^(1/c)=.9498946249856021, mask3668863,c19. Its exact B(H) fraction is
N=201313583002096666021815472030029890880680021129995007573830822147564075419521153,
D=534613479371955691021867096424102783203125000000000000000000000000000000000000000.
Empty B=1.
Reproducibility: same lex graph edge order as orbit CSV; for singleton ratio use R4 5/2,14/5,112/25 depending endpoint outside degrees (3,3),(3,5),(5,5), and R6=224/45. For pair ratio use exact old/new Z extrema and λ ratios in adjacent and grammar notes. Ratio arithmetic rational only. The exact sum DP's upper weights use the fixed ρ rationals above, independent of actual face β_p. Use graph automorphism invariance to restrict to existing pure orbit reps; local marked geometry and candidate weights relabel covariantly.

Finally Σ_v c_v=4|O|; Finner yields ∏ B(H_v)^{1/4}≤(19/20)^{|O|}, proving stated sparse label sum if arithmetic reproduced.

## Scope sharpness and next step
The same upper-bound method fails its desired q<1 for denser local graphs: maxima B^(1/c) at c20≈1.00236, c21≈1.04639, c24≈1.18325. These are upper bounds, not counterexamples to actual signed/absolute label sum; no conclusion that denser physical supports fail to decay. The threshold c≤19 is a sufficient criterion for this particular rigorous positive majorant. It is compatible with arbitrary global extent and allowed pair adjacency, not just finite-size isolated defects. Summing the different parity supports O and adding even labels3/5 remain unproved. The exact local Finner sum method offers a new route for further sparse sectors or signed slack improvements, no continuum claim.
