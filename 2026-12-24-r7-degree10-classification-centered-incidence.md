# Degree-ten connected/disconnected gauge labels and exact centered 4+6 incidence (Dec 24 11:04 UTC)
Status: new exact combinatorial classification and finite actual centered frame decomposition. Both enumeration replays PASS. No aggregate covariance bound for degree≥10, no full finite seed, no continuum claim. This is next-step geometry and source estimate, not merely generic tail assertion.

## 1. Complete label decomposition via nonbacktracking walk merging
On side4 3D torus, total degree D=Σ_e n_e (irreducible spin n_e/2). Admissible SU2 vertex invariant iff total incident degree even and largest n_e≤sum of others (Clebsch-Gordan). Invariant epsilon-pairing realization of tensor products of symmetric SU2 fundamentals permits a cable-strand pairing at every vertex with no pair from same edge (because it vanishes under symmetric projection). Thus any admissible label vector decomposes into nonbacktracking closed walks (seam also nonbacktracking), with edge multiplicity n_e. Conversely any such walk decomposition produces local pairings with no same-edge pair, so necessary/sufficient triangle+parity admissibility holds.
For **connected** support, all constituent cycles can be merged into one seam-NB closed walk by pair switches at shared vertex. If two cycles at v each use distinct edge pairs (e,f),(g,h), at least one reconnection (e,g)+(f,h) or (e,h)+(f,g) consists of two distinct-edge pairs: both choices bad would force e=f or g=h. A valid switch between distinct cycles merges them. The support intersection graph is connected; repeat until one walk. Thus connected degree10 labelings are exactly seam-NB closed walks length10 up to edge multiplicity deduplication. This includes all spin label multiplicities; no assumption of simple/fundamental cycles.
Disconnected degree10 support has components each even degree≥4 (girth4, no leaves), so only 4+6 components. Previous degree4/6 classification each simple fundamental loop; disconnected pair components must vertex-disjoint. All other partitions impossible (2 absent, 4+4+2 absent, etc).

## 2. Independent exact connected label enumeration and geometry
Checker `check_r7_degree10_connected_labels.js` traverses all seam-NB length10 closed walks rooted at vertex0, prunes by remaining torus Manhattan distance, encodes n_e in 4-bit nibble BigInt (192 edges). Dedup rooted label set; for each root-support label, translate each of its support vertices to0 and dedup to obtain rooted orbit. Translation stabilizer size=number support vertices/number distinct rooted translations, full orbit size=64/stabilizer; mark all rooted translations visited. For each label, exact invariant multiplicity at each vertex via Clebsch-Gordan integer recurrence (start spin0 multiplicity1, fuse incident labels j in steps2 from |j−n| to j+n), multiply vertex multiplicities.
Output:
 rooted ordered seam-NB walks 303,360; rooted unique labels130,500; translation orbits13,458; connected supports861,312; invariant modes947,712.
By label multiset:
 - n2×3,n1×4 (odd4): 3840 supports/modes. Odd simple4 plus adjoint path length3 through two external vertices (connects adjacent odd-loop vertices). No other pattern.
 - n2×2,n1×6 (odd6): 7680 supports/modes. Odd simple6 plus adjoint path length2 through one external vertex. No two-chord or n3 cases.
 - n2×1,n1×8 (odd8), one odd component: 49,920 supports/modes. Odd simple8 plus adjoint chord, yielding 4+6 theta (arc lengths3,5 plus shared chord). No odd figure-eight chord occurs.
 - n2×1,n1×8 (odd8), two odd components: 19,200 supports/modes. Two vertex-disjoint fundamental4 cycles joined via a single adjoint edge. At each endpoint unique half-half-spin1 coupling; this is a new color-transported pair, not scalar disconnected product.
 - all n1, odd10, no valence4 vertex: 698,112 simple10 supports/modes.
 - all n1, odd10, one valence4 vertex: 80,640 figure-eight supports (one 4 and one 6 cycle touching vertex), 161,280 modes (multiplicity2).
 - all n1, odd10, two valence4 vertices: 1,920 supports, 7,680 modes (multiplicity4), four internally disjoint paths between two junctions: one direct edge, three length3 detours. To see classification suppress valence2 paths: if two junctions connected by only two paths with self-loop at each, three cycles require ≥12 edges. Therefore four paths. Same-parity junctions require all even lengths summing10 ⇒three length2 paths, impossible because distinct vertices on side4 torus have ≤2 common neighbors. Opposite parity all odd; simple graph at most one length1, hence 1+3+3+3. Each edge lies in5 simple4 cycles (4 elementary,1 winding), choose3 detours ⇒192 C(5,3)=1920.
Exact structural checker records odd component counts and extra vertices; thus geometry claims follow directly from all connected labels, no unsupported exclusion theorem. Center parity charge weight0/1/2: supports232,704 /433,920 /194,688; modes271,872 /471,936 /203,904. Triple charge impossible at D10 (minimum three winds length4 each).
 
## 3. Exact disconnected 4+6 counts
Checker `check_r7_degree10_disconnected_pairs.js`: enumerate all unoriented simple4 (240) and simple6 (2560) by DFS starting minimum vertex, close nearest neighbor, orientation keep second vertex<last; compute center charge by wrapping-edge odd parity; classify simple6: R planar neutral rectangle384, H neutral bent chair768 (shares projected length2 path in unique temporal direction), S neutral skew256, C single winding detour1152. 4 types P elementary192, W straight winding48. Vertex masks test strict disjointness.
All disjoint pairs=466,560, Haar orthonormal gauge-invariant product basis (distinct disconnected components size4 and6 uniquely recovered from support, private edge orthogonality; product Haar norm1). Kinetic weight r1^10. Center sectors aggregate charge0 221,184; charge1 220,032; charge2 25,344 (no triple). Counts by type and charge:
 WC 16,128 neutral +25,344 double;
 WR14,208 single; WH28,416 single; WS9,216 single;
 PC168,192 single; PH112,128 neutral; PR56,064 neutral; PS36,864 neutral.
Per P4, disjoint H6 counts C876,H584,R292,S192; per W4: C864,H592,R296,S192. Per C6, disjoint P4 count147 (768 loops) or144 (384 loops), W4 count36. Per R6/H6: P146,W37. Per S6: P144,W36. Counts identical by symmetry within listed types. Connected+disconnected total degree10 supports1,327,872 and invariant modes1,414,272.

## 4. Exact actual centered incidence decomposition
Let μ actual 4³ Wilson law, μ_A=Eχ_A,μ_B=Eχ_B; x_A=χ_A−μ_A, y_B=χ_B−μ_B. Use Haar mode weights in covariance: leading vectors X_A=r1² x_A (degree4), Y_B=r1³ y_B (degree6), product Z_AB=r1^5(χ_Aχ_B−μ(χ_Aχ_B)). Exact identity
 Z_AB = Q_AB + A_4 X + A_6 Y,
 Q_AB=r1^5(x_A y_B−μ(x_A y_B)),
 row A_4 only entry indexed A equals r1³ μ_B, row A_6 only entry B equals r1² μ_A.
Center-charged loop mean exactly0, so incidence preserves center sector. Unlike pair same degree incidence, each separate map has diagonal column Gram EXACT:
 (A_6* A_6)_BB = r1^4 Σ_{A disjoint B} μ_A²,
 (A_4* A_4)_AA = r1^6 Σ_{B disjoint A} μ_B².
(A_4* A_6)_AB = r1^5 μ_A μ_B if disjoint,0 else. Nonzero only neutral P4 / neutral6 cross. This explicitly separates deterministic low-mode copies from centered product residual, which MUST be controlled rather than dropping all degree10 into generic arbitrary-tail bound.

Actual mean bounds usable without archive assumption beyond independently audited minmax 3D:
 - μ_P4≤2r1+δ<.485208, δ=.004808; μ_W4=μ_C6=0 exactly.
 - |μ_R6|<.214: exact 2D reference rectangle expectation≤2r1²+1e−6, vacuum reference Hellinger ||ψ−u||<√.000587, discrepancy of bounded trace≤4||ψ−u||, finite slice thermal≤4h4.
 - |μ_H6|<.367: choose time direction far3, near1. In open endpoint expansion for B_Gu, degree1 direct path coeff≤r1+1e−6 and trace constant2, degree3 matching detour coeff1, opposite detour difference rectangle coeff≤r1²+1e−6, reverse winding coeff0. Bound low trace sup2 gives 2r1(r1+1e−6)+2r1³(1+r1²+1e−6). Tail norm<.125 (audited open forest). Replace both ψ endpoints by u costs≤4||ψ−u||; thermal finite mean correction≤2(h3+h4). Sum <.367.
 - |μ_S6|<.297: diagonal endpoint distance2, far/near distinct shortest L paths. Matching far coeff1 trace single plaquette expectation≤2r1+1e−6 under u, other near coeff≤r1+1e−6 trace constant2. Low mean≤r1²(4r1+3e−6); tail<.144, replace both ψ endpoints cost≤4||ψ−u||, same thermal. Sum<.297.
These deliberately conservative mean bounds (do not require previous sharper candidate mean estimates).

Therefore with r1<.2402:
 ||A_6||²≤147(.485208)^2(.2402)^4<.115204,
 neutral A4 ||A_4||²≤(.2402)^6[292(.214)^2+584(.367)^2+192(.297)^2]<.020929,
 charged A4 (W rows) ≤(.2402)^6[296(.214)^2+592(.367)^2+192(.297)^2]<.021171.
Neutral cross op ||A_4* A_6||≤sqrt(rowSum·colSum) by Schur, row cap (.2402)^5(.485208)[292(.214)+584(.367)+192(.297)]<.129519, col cap (.2402)^5(.485208) max(146·.214,146·.367,144·.297)<.020788, cross<.051889. Thus joint linear map [A4 A6] op² neutral ≤largest eigenvalue of 2×2 matrix with diag .020929,.115204 and offdiag .051889 <.138171. In charged sectors cross exactly0, joint op²≤.115204. Double-charge pairs have both means0, purely residual. This sharper exact diagonal incidence is essential for future aggregate.
Residual direct moment formula: ordered types distinguish A and B, so no factor1/4: define replica overlaps S4=Σ_A x_A(X)x_A(Y), S6=Σ_B y_B(X)y_B(Y); E_Q≤(r1)^20 E[S4² S6²] (sum over all distinct disjoint A,B rows bounded by all pairs since squared moment entries nonnegative, centered covariance PSD≤uncentered Gram). Mixed fourth moment and direct residual cross with known families still OPEN. Generic HS cap remaining .00002714 is not automatically met; deterministic linear6 copies alone at worst contribute (~.1152)^2 E6 ≈.000019. Need incorporate explicit degree10 product frame with actual mixed moment, not infer seed.

## 5. Exact all4×6 overlap partition and recoupled top scalar channels (11:06)
Checker `check_r7_degree10_all_pair_overlap.js` exact PASS classifies all 240×2560=614400 unordered-by-type pairs by (#shared edges,#shared vertices): (0,0)466560; (0,1)80640; (0,2)5760; (1,2)49920; (2,3)7680; (3,4)3840. In all shared-edge cases common edges form one contiguous path, all common vertices lie on it. The elementary 4+6 pair basis union therefore has a sharp scalar recoupling mechanism: for path length k=1,2,3, orient two loops with common path holonomy U, write A=Ua,B=Ub. Product χ_Aχ_B has exactly two Haar channels on shared path (internal degree2 enforces equal label): singlet =½χ_C, C=symmetric-difference simple loop length10−2k, and normalized adjoint-top θ=(2/√3)(χ_Aχ_B−½χ_C). Same orthonormal proof as degree8; path Haar holonomy is Haar. Top kinetic λ=r2^k r1^(10−2k), so relative coefficient of scalar product vector vs r1^5 is κ_k=(2/√3)(√r2/r1)^k<1 for k≥1 (β1 ratios). Lower loop correction into degree(10−2k) known family coefficient (1/√3)r2^(k/2), after dividing by lower kinetic root. Multiplicities of lower-loop injection rows remain to be bounded. This includes all adjoint shared paths, not the 19,200 odd4+4 joined by a single adjoint connector.
No-edge 1-vertex case gives figure-eight scalar χ_Aχ_B and second imaginary-dot basis (as degree8); no-edge 2-vertex case consists of four-path junction (one direct and three length3 detours): each such support has 3 pair-product rows, choose which detour pairs with direct edge; Haar Gram of these three products diag1 off1/4 by integrating common path holonomies twice. Eigenvalues1.5,.75,.75; span dimension3 of invariant dimension4, orthonormalization has op≤√(4/3), missing fourth basis vector separate. All614400 products can therefore serve as a unified residual tensor plus these explicit top/lower recouplings, with one small finite Gram inflation only on four-path supports. This does not yet bound the all-pair mixed fourth moment. Independent audit of degree10 new geometry/recoupling requested; exact enumeration replays executed, incidence numerical checker `check_r7_degree10_centered_incidence.js` exact PASS.


## Checkpoint audit 11:07 UTC
Author exact checkers replayed. Independent full degree10 audit pending. Classification/incidence only; mixed fourth moment, remaining top channels and all higher degrees remain open.

