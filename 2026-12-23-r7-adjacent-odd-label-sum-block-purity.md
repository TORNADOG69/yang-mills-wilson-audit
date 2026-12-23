# Actual fixed odd-parity support label sum with adjacent higher pairs

## Theorem candidate
Fix any even plaquette parity support O on a nondegenerate 4D periodic lattice with all periods even and at least6. Choose nontrivial representation labels among dimensions2,4,6 on O, trivial elsewhere. Require that at every raw vertex the higher-corner graph (edges labeled4 or6) is empty, a singleton, or ONE connected path of length2 (two higher corners sharing a raw halfedge node). Thus actual higher faces may share raw edges in long global strips, but no vertex contains two disconnected high corners or ≥3 high corners. Uniformly β≤2.5,
sum_{these label assignments} |actual normalized Wilson character coefficient| ≤ .999^{|O|}.
This removes the previous vertex-disjoint higher-face hypothesis, allows adjacent labels4/6, and imposes no occupied-corner density restriction. Independent audit needed for new local direct J pair ratios, mixed Gram purity, and final arithmetic. No entropy sum over different O, no even-strand labels, no continuum or physical normalization claim.

## 1. Block purity with geometric mean over eight matchings
For each of four coordinate axes, pair vertices along that axis in either of the two match offsets (eight raw vertex perfect matchings total). As established in audited Gram note, actual coefficient magnitude ≤∏face n r_n ∏_v sqrt(J_v) P_{v,e}^{1/4} for each raw matching, where e is v's matched raw edge and P_{v,e} is purity of its reduced invariant-index Gram. Absent matched edges have trivial 1D index; pairing still valid. Take geometric mean of these eight bounds (a number bounded by each is bounded by their geometric mean). Define local average purity G_v=(∏_{8 matchings}P_{v,e})^{1/8}. Then coefficient ≤∏face n r_n ∏_v sqrt(J_v) G_v^{1/4}. Matching choice fixed independently of labels, no normalization change.
At a vertex whose parity graph H is full and all labels fundamental, every matched edge has P<.202, hence G_v<.202. If exactly one dimension4 corner, it affects two of the eight oriented raw halfedge nodes. Exactly two of eight matching choices select an incident shared edge at v; use P≤1 in these. Other six are nonincident, for which exact mixed Gram purity note gives P<.213 in both symmetry classes. Consequently G_v≤.213^{3/4}<.314 (rational .213³<.314⁴). For full H with one dimension6 corner or two adjacent higher corners, and for all partial H, use trivial G_v≤1. This suffices; no uncomputed mixed purity for pair corners.

## 2. Exact direct J ratios for adjacent pairs on full H
Local direct factor J(H)=integral ∏ χ_{n}(g_i g_j^-1) over eight Haar group variables equals squared vertex tensor norm. Write x=χ2. Exact identities χ4=x³−2x, χ6=x⁵−4x³+3x. For two modified corners sharing node u with leaf nodes v,w, full graph K2222 has two symmetry classes: leaves opposite (not joined in graph) or leaves in distinct axis groups (joined). There are 24 unordered adjacent edge pairs of the opposite class (8 centers ×3 opposite neighbor pairs), 96 of distinct class (8×12).
Exact unrestricted fundamental multigraph moment Z_{t,s} for replacing shared uv,uw by respectively t,s independent fundamental strands (odd t,s) gives direct J ratios by normalization:
J_{t,s}/J_{1,1} = (Z_{t,s}/Z_{1,1}) times λ-node ratios and 2^{−(t+s−2)} (total added corner strands), λ_m=2^m/(m+1)!.
Relevant normalized factors for t,s: (3,1),(1,3):1/25; (3,3):1/750; (1,5):1/900; (3,5):1/31500. Thus actual adjoint-free higher ratios by polynomial subtraction:
R44=(Z33−60Z31−60Z13+3000 Z11)/(750 Z11).
R46=(Z35−168Z33+3780Z31−70Z15+10080Z13−189000Z11)/(31500 Z11).

Exact direct moment table:
Opposite leaves class u=0,v=2,w=3 (outside groups sizes 4,5,5, 18 outside types):
Z11=85,784,150,016;
Z31=Z13=5,157,789,696,000;
Z33=378,628,345,036,800;
Z15=513,058,671,820,800;
Z35=44,356,593,254,400,000.
R44=17046031564800/64338112512000≈.26494453908<.265.
R46=106685094297600/2702200725504000≈.03948081772<.0395.
Distinct leaves class u=0,v=2,w=4 (outside groups 4,4,4, 15 outside types):
Z11=85,784,150,016;
Z31=Z13=5,157,789,696,000;
Z33=381,782,340,403,200;
Z15=513,058,671,820,800;
Z35=44,920,386,846,720,000.
R44=20200026931200/64338112512000≈.31396673204<.314.
R46=140607465062400/2702200725504000≈.05203442651<.0521.
These are actual direct J ratio calculations, not merely cable entropy upper.

Checker algorithm: remove pairings at u,v,w, enumerate 15^5 unrestricted matchings at other five nodes of full local graph, union-find all remaining segments excluding internal edges among u,v,w. Aggregate weight4^{closed loops} by cross counts x,y,z of induced terminal path pairing between three outside groups (remaining stubs pair within own groups). This is exact because relabeling within each group preserves unrestricted endpoint matching sums. For each type use canonical outside pairing and introduce t u-v cable segments, s u-w cable segments, and a single v-w segment if leaves joined. Enumerate matchings at leaves v,w (unrestricted, including within-cable pairs). Joining these with outside paths induces a perfect matching τ of center stubs plus closed loops. Since center matchings also unrestricted, sum over center matchings of 4^{L(π,τ)} is independent of τ and equals ∏_{j=0}^{m−1}(4+2j), m=half center degree (standard loop insertion recurrence). Thus sum leaf matchings' 4^{closed} weights times this center factor, multiply outside aggregate weight, and sum types. For Z35 use BigInt for final type products/sums (values exceed 2^53); individual leaf closed-loop sums fit safe integers, can use BigInt throughout. This checker reconstitutes Z11 full circuit moment exactly. Polynomial identity is applied to direct J integral, so subtraction implements actual symmetric irreps without ignoring signs.

For n6+n6 pair use existing projected cable ratio R66≤53.591 (W²), giving direct J66/Jold≤53.591/256 (added eight strands), no exact direct subtraction needed. Single n4 y4<.036 and n6 y6<.00151 as in Gram note.

## 3. Full H local fourth-power label sum
In local Finner across face labels, actual coefficient bound allocated to raw vertex is
w_v= sqrt(J_v) G_v^{1/4} ∏_{incident occupied f}(n_f r_n)^{1/4}.
Thus w_v^4 = J_v² G_v ∏_{corners}n_f r_n. Every face label appears in four vertices; independent counting-label Finner yields Σcoeff magnitudes≤∏(Σ_local w_v^4)^{1/4}. Zero out local assignments violating allowed one-component condition. For full H, baseline B0=W_H^4(r2/2)^24. Use upper r4/r2<.109, r6/r2<.00518 (already certified), so actual face spectral replacement ratios 2r4/r2<.218 and 3r6/r2<.01554. There are 24 singleton choices per label, 24/96 unordered adjacent pair choices by leaf class for same labels, 48/192 ordered assignments for different labels. Then
Σ_local w_v^4 ≤ B0 S_full,
S_full=.202+24·.036·.314+24·.00151
 + .218²[24·.265²+96·.314²]
 + .218·.01554[48·.0395²+192·.0521²]
 +120·.01554²(53.591/256)².
All are rational. S_full=21355460733522251567/20480000000000000000≈1.042747106129016. Multiply B0 upper W_H^4(127/500)^24=.8889620644 to get .9269626202, per-corner factor .9968449029<.997. The key is actual pair J ratios PLUS purity reduction on singly n4-dirty vertices, rather than coarse positive cable bounds throughout.

## 4. Partial H local sum budget
For partial even graph H⊊K2222, use G_v≤1. Baseline factor (W_H^4(127/500)^c). Enumerate occupied present edges and unordered pairs of distinct occupied edges sharing a center node. Single dimension4 replacement direct ratio bound is ≤.5 if min(old endpoints degrees)=4, ≤.8 when both6; other degrees fusion impossible. This follows from audited direct adjoint surgery: unrestricted adding two strands to existing fundamental e has ratio1+9mn p/den, χ4 subtraction leaves 9mn p/den−1; p≤min((m+2)/(3m),(n+2)/(3n)). Single dimension6 use cable R6≤224/45, direct ratio R6/16. Adjacent pair use previously exact cable conditional R table (4,4),(4,6),(6,6), with outside degrees a=d_center−2,b=d_leaf1−1,c=d_leaf2−1; omit impossible entries. The local sum relative baseline upper:
S(H)=1 + Σ_present single admissible dimension4 .218·R4_direct²
 + Σ_present single admissible dimension6 (224/45)²·ρ6
 + Σ_adjacent present pairs, ordered labels4/6 R_pair² ρ_n ρ_m,
where ρ4=109/8000,ρ6=777/12800000 (spectral coefficient ratio in cable W² normalization; accounts extra strand factors). At most one component per vertex, so no product over disjoint pairs/singles (not allowed). Pair table gives actual cable W² ratio, so squaring it for w^4 and multiplying ρ's is correct; no additional direct ratio factor mixed in.

Exact BigInt checker using prior graph orbit CSV: compute S(H) as rational by finite additions; 15,137 candidate embeddings across partial H orbits. For full H use S_full above, not partial formula. Every one of 560 H orbits passes
(Z4 C_H)^2 127^c S_num 1000^c ≤ D_H² 500^c S_den 999^c.
Max B^(1/c) among nonempty graphs is .9981872359334333, at partial missing-triangle graph mask7733247,c21, exact B fraction
148908135425673039612879002369323225111464379130391088236081980138936201 /
154691400281237179115123581141233444213867187500000000000000000000000000.
All full and partial comparisons exact, including maximum-density H. Empty graph B=1. Hence every raw vertex local label sum ≤.999^c, sum c=4|O| gives theorem via counting-label Finner. This is a label-choice sum on fixed parity support, now arbitrary holes despite the local-overcount obstruction for the earlier unblocked methods. It still excludes two disjoint high corners at one vertex, larger local components, even-strand labels3/5, and any sum over O. The geometric-mean block bounds and direct ratios operate on actual signed character coefficients before absolute value; no surrogate normalization claim.
