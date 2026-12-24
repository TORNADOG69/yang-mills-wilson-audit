# Actual D12 row10 arm-harmonic variance and exact marked ownership sum (2026-12-24)

**Proved finite actual normalized 4³ spatial SU(2) Wilson at beta=1, no four-dimensional or continuum claim.** The row10 modes have 10 fundamental raw links and 1 adjoint connector, 10 vertices, one invariant mode per support (theta or dumbbell). Prior raw uniform variance bounds 3.187 and 1.658 can be sharpened by actual unweighted staple moments and multiple independent links on each arm.

## 1. Actual conditional second tensor, both arms

For a selected singleton link conditioned on all other raw links, its actual SU(2) vMF mean in Peter–Weyl degree n is r_n(kappa) times evaluation in the staple direction, with r_n=I_(n+1)/I_1. If selected links are jointly plaquette-independent, conditional laws factor. For each fundamental arm (path or loop holonomy), select any subset of such raw links, together compatible across both arms. Freeze the complement. In adjoint representation D^1, multiplication/inversion of factors implies E D^1(A) = R_A D^1(a) with R_A=product of r_2(kappa_i) over selected links on arm A and a deterministic unit quaternion formed from frozen links and selected staple directions (appropriate inverse orientations). The nine entries of D^1 span the real degree-two harmonic space of S³, equivalently the nine-dimensional traceless symmetric quaternion second tensor. Constants and these entries determine Q_A=E AA^T=(1-R_A)I_4/4+R_A a a^T. Arm B likewise, and independent conditional on complement.

Use row10 theta formula F=(2/sqrt3) a^T(4ee^T-I)b, |F|²<=12, and dumbbell F=(4/sqrt3) a_vec^T D^1(e)b_vec, |F|²<=16/3. Previous exact conditional variance algebra gives
theta: E[F²|ext] <=1+2(R_A+R_B)+7 R_A R_B;
dumbbell: <=1+(R_A+R_B)/3+(11/3)R_A R_B.
No independence asserted for the exterior fields. Selected links' staple magnitudes are exterior-measurable and their actual distribution under this exterior marginal equals their distribution under the full normalized Wilson law.

Let c_m denote audited upper L^{2m} norm of r2(kappa), c1..11=[.216,.228,.239,.246,.252,.257,.262,.266,.269,.272,.274]. For s selected singleton links (<=10), define P(s)=c_ceil(s/2)^s, P(0)=1. Generalized Holder with all exponents s and monotonicity gives E R_A<=P(s_A), E R_B<=P(s_B), E R_A R_B<=P(s_A+s_B). All coefficients nonnegative. Therefore raw variance bounds B(theta;s_A,s_B)=1+2(P(s_A)+P(s_B))+7P(s_A+s_B), B(dumbbell)=1+(P(s_A)+P(s_B))/3+(11/3)P(s_A+s_B). Min over legal independent masks, round upward to 1/1000; no numerical integration.

All 278100 rooted row10 labels enumerated via length12 nonbacktracking closed walks with exactly one repeated edge; exactly 1722 canonical geometry types. Exact histogram (type 0 dumbbell,1 theta; B*1000, rooted count):
```
0 1002 4080
0 1006 2160
0 1009 1080
0 1018 7440
0 1023 1440
0 1076 29040
0 1086 6480
0 1132 29280
1 1030 2400
1 1049 21540
1 1101 2880
1 1123 37080
1 1206 15120
1 1435 7440
1 1443 73320
1 1475 37320
```
Thus universal Bθ≤1.475, Bd≤1.132, substantially smaller than prior 3.187/1.658. Geometry-specific caps further used below.

## 2. Exact all-intersection classes with actual neighbor count-specific singleton and own-pair moments

Prior proof: choose one of 4 odd directional parity q masks (prevents opposite parallel plaquette edges), and split common vertex mark S between the two supports by owner subset T of S and complement. Remove all edges whose two endpoints lie in S, and all links incident at vertices not owned by that support; selected masks consequently private and cross-face-independent. Own supports may use face-independent singleton fundamental, singleton adjoint, and adjacent own fundamental pair blocks. Actual conditional mean E|m|² upper
min(D*f_b^{2s}*a_b^{2n}*p_b^{2p}, B*.86^{s+p}*.47^n)
where b=s+n+p blocks, D=12 theta or16/3 dumbbell; f_b,a_b,p_b from independently exact actual-neighbor count-specific L^{2b} constants (all b<=11):
f=[.539,.539,.545,.550,.555,.560,.564,.567,.571,.574,.576],
a=[.216,.228,.239,.246,.252,.257,.262,.266,.269,.272,.274],
p=[.482,.483,.484,.485,.486,.487,.488,.488,.489,.490,.490].
Joint Holder valid despite arbitrary exterior dependencies; actual B can be used in deterministic relative contraction cap since .86/.47 pointwise band ratios uniform and .86 own pair via conditional x|y. Optimize on exact gamma=199/200 grid with B gamma^d >= cap > B gamma^(d+1) and subset-DP. Geometric mean over q and all 2^|S| owner choices; use dbar=floor(sum d/(4*2^|S|)), round B gamma^dbar upward to integer w/10^8 (exact BigInt). Translation invariant by odd parity permutation and owner averaging. Exact covariance factor one due conditional independence. Same winding χ only, other sectors zero.

For each k≥1 and exact common vertex mark S containing origin, group all labels whose vertex set contains S by (V,χ). Sum weights. In each group χ, residual U=V\S. Ordered pairs with residual intersection empty evaluated exactly, either direct when few groups or full inclusion-exclusion ∑_T(-1)^|T|(∑_{V⊃S∪T} w)^2. Sum rooted marks, factor 64/k with exact divisibility. This counts each ordered global pair with intersection exactly k once; includes diagonal (safe upper). For k0 use w(S=empty), full alternating binomial incidence ∑_{j=0}^{10}(-1)^j M_j, M_j as prior rooted subset incidence multiplied64/j for j≥1; M0 from global total weights per χ with factor64/10 before square.

Exact raw replay results using geometry-specific B from §1, all-interior edge removal, new .490 count-specific pair table, and complete exact incidence (no positive-excess approximation). W scaled by 10^16; final HS² = W*lambda_upper²/10^16, lambda=.039226*.2402^10:
```
k0 8428394832334762335944448
k1 8970584671906933091382528
k2 21374395369607800720551552
k3 31908286150389276450631680
k4 58389231648497123951181312
k5 60137261967270126034116096
k6 51636224458283683964409600
k7 22008036596944337753544960
k8 8157681087827961739897344
k9 1075795641655317809497344
k10 166213580770560000000000
TOTAL 272252106005487883851156864
```
Sum **<1.7123e−5** by exact integer comparison. Earlier full direct census with old B and new count-specific own pair table gives 2.79285e−5; prior positive-excess reweight 3.6851e−5. This is only row10 self block of omitted tail; not all D12 support types, cross with other families or full kinetic tail. No mass gap claim. 

Replay files in workspace:
- r7_row10_actual_variance_gen.js builds the exact B table (uses positive rational integer formula).
- r7_row10_actual_variance.cxx enumerates rooted labels, canonical geometry and histogram.
- r7_row10_actual_variance_rates.js creates exact log-grid score/weight tables for geometry-specific B.
- r7_row10_actual_variance_guard.cxx runs full k=1..10 ordered masked correlation aggregate.
- r7_row10_actual_variance_disjoint.cxx runs k=0 incidence; call with args 0 10, take signed sum.
Commands: node first generator, node count-pair generator for initial histogram-only wrapper, compile C++17 -O3 (g++), run histogram then rate generator, compile/run guard and disjoint. Programs use unsigned 64-bit vertex masks and signed __int128 aggregate squares (total <2^128, in fact <2^100), exact Integer arithmetic. All final divisions verified. The files use /tmp for intermediate data. Peer analytic audit of arm identity received; independent raw replay requested.

## 3. Connector harmonic repair (additional proved local bound)

If selected singleton adjoint connector E is compatible with selected arm links, let r_E=r2(kappa_E), t_E=r4(kappa_E). For theta with one arm Haar second tensor I4/4 and other fixed unit a, conditional E_e F² <=1+2r_E; both Haar gives 1. For both fixed unit a,b, let c=a·b, x=a·v,y=b·v staple direction v. Decompose P(e)=(a·e)^2(b·e)^2 into degree4/2/0 spherical harmonics. H0=(1+2c²)/24; H2(v)=(x²+y²+4cxy−(1+2c²)/2)/8; H4(v)=x²y²−H2(v)−H0. This follows applying Euclidean Laplacian to homogeneous quartic (Δ(r² H2)=16 H2, Δr⁴=24r² in d4). In F²=(4/3)(16P−8c(a·e)(b·e)+c²), degree0≤1, degree2 equals 2(x²+y²)−1≤3, degree4=16H4(v)≤5. For latter set A=x²,B=y²,z=c−xy, use z²≤(1−A)(1−B), and |xyz|≤[A(1−B)+B(1−A)]/2. Direct substitution gives 16H4≤1+8AB/3+2(A+B)/3≤5. vMF harmonic average then yields fixed-arm E_e F²≤4/3+4r_E+(20/3)t_E. Expand two arm tensors as positive mixture Haar plus point mass. The r_E cross terms exactly cancel in resulting upper:
Bθ conditional ≤1+2r_E(R_A+R_B)+(1/3+20 t_E/3) R_A R_B.
Dumbbell both nonuniform fixed imaginary vectors: spin2 part of symmetric rotation tensor averages by r4; E(a_vec^T D^1(e)b_vec)^2 ≤(1+2t_E)/3 times norm squares. One Haar arm contribution ≤4/3 independent e; both Haar 1. Expansion gives Bd conditional ≤1+(R_A+R_B)/3+(1/9+32t_E/9) R_A R_B.
Thus actual unconditional B use P(s_A+1),P(s_B+1) for theta main terms, P(s_A+s_B) for cross term; mixed degree4 product bounded by .0372*c_ceil((s_A+s_B+1)/2)^(s_A+s_B) since audited L22 r4≤.0372, total selected links<=11. No arbitrary frozen-boundary claim. Select best independent mask with/without connector. Exact geometry histogram with connector:
```
0 1002 4080
0 1006 2160
0 1009 1080
0 1018 7440
0 1023 1440
0 1076 29040
0 1077 3840
0 1086 2640
0 1091 29280
1 1007 1200
1 1011 12420
1 1030 24600
1 1049 2160
1 1050 4320
1 1101 18360
1 1123 6000
1 1206 9960
1 1435 7440
1 1436 15360
1 1443 57960
1 1445 12240
1 1475 25080
```
This improves some geometries but universal Bθ remains1.475. Full connector-capped incidence pending. No continuum inference.

## 4. Connector-capped complete charge-resolved self and momentum operator (14:23 UTC)

The connector harmonic refinement of §3 was independently analytically audited PASS. Recomputed *both* exact marked overlap sums and disjoint binomial incidence with connector-capped per-shape B. All k0..10 classes exact. Charge vectors q∈{0..7}, cubic invariance checked (same Hamming class equal, χ7 absent). Final integer W for summed exact self blocks, scale10^16 and λ² as §2:
neutral 140975556123975041737268736;
each single 40683938517247882472473856;
each double 1963145940110306061370624;
triple 0.
Thus per-sector weighted HS² E <.000008866495/.000002558770/.000000123470/0. Total E<.00001691322. Exact finite guards: compare W*39226²*2402²⁰*10^12 < respective [8866495,2558770,123470] times 10^6²*10^4²⁰*10^16. Actual approximations 8.866494026e−6,2.5587691069e−6,1.234697860e−7. Distinct translation and cubic enumeration gives 690 full cubic orbits, total1,779,840 labels. Counts theta neutral383616, each single228096, each double64512; dumbbell249600,80896,8704. All one Haar mode per label, χ7 absent.

**Translation momentum op bound.** On row10 coefficient Gram (weighted λ common), translations act by signed permutations of one-dimensional invariant-mode label spaces (can reorient signs). For each ordinary label translation orbit of size n_t (divides64), its representation is induced from at most a one-dimensional character of stabilizer, so each momentum has at most one normalized coefficient vector supported on that orbit. If the momentum is present, its quadratic Gram diagonal is ≤ row absolute sum (translation covariance makes same absolute sum each orbit row; Rayleigh sum phases of unit modulus/n_t). Since Gram PSD and translation-invariant, operator norm at each momentum ≤ its trace, sum of these diagonals over translation orbits. Charge sectors are independent. Bound each row absolute sum by λ Σ_t sqrt(w_n(S)w_m(S))/10^8 over distinct translated labels m (one copy per actual orbit element); S actual common vertices, m weight computed as n weight on S−t, exact ceil square root. This includes diagonal, no needed phase assumption. Each cubic orbit has N/n_t translation orbits, n_t and absolute-score bound invariant by cubic symmetry; aggregate by Hamming charge, divide total single/double by3. Exact weighted W for row cap (before λ/10^8 and Hamming divide) [9454780368006,14301466185384,3021838991268,0]. Consequently per-sector op o <.002371131/.001195538/.000252613/0 (all <sqrt(E)). Scope row10 self only. No statement that arbitrary Fourier momentum reached this value. 
Exact checker files `r7_row10_connector_variance_gen.js`, `r7_row10_connector_variance.cxx`, `r7_row10_connector_variance_rates.js`, `r7_row10_connector_sector_guard.cxx`, `r7_row10_translation_op.cxx`. Use count_pair_gen.js once for old score tables needed by histogram constructor only. Final sector checker computes k0 and k1..10 together and prints all eight W per k, disjoint W. Op checker prints 690 representative data and exact W. All actual raw arithmetic author replay completed; independent numerical replay pending. 

## 5. Exact row10 direct low-family cross (14:20 UTC)

Using same 690 full cubic orbit representatives and connector-capped B. The existing independently reviewed grouped-mask sample-space projection (other connected D12 nonproduct direct cross) adapts exactly: fix high F and private selected high mask M that every low member in a group avoids. Conditional high mean g=E[F|outside M]. For the weighted centered low group covariance sample operator C, sum over low weighted cross squares =λ_H <g−μF,C(g−μF)> ≤ λ_H η_group E g². Group η≤min(full low family op, sum low variance weights); use actual count-specific singleton/own-pair and relative cap from §2. No assumption of independence between actual fields. Every grouped low support avoids each selected high link, including adj connector if selected; own paired blocks only fundamental. Deterministic greedy three groupings used solely to choose valid partition, each cost independently upward fixed-point exact. Low K4/K6 simple loop model uses previously independently reviewed low operator unweighted caps neutral/single 1.517/4.43,71.12/7.136 respectively. For transfer-qualified low/high supports in cyclic slabs separated by two positive gaps, use previously verified finite transfer two-gap bound, high raw variance B and sup²D; compare all-low grouping vs separation+remaining-group upper, choose min per orbit. Low Krest/S10 grouping uses earlier known trace/eta construction (same weighted low definitions) from independent nonproduct direct cross. No overlap with pure fundamental high D12. λ_H=.039226*.2402^10 upper.

One-way cross HS² caps (neutral / each single / each double / triple):
- K4 <.000029975393/.000003390289/0/0;
- K6 <.000028037231/.000002691641/0/0;
- Krest <.000219566371/.000025671925/.000000627969/0;
- S10 <.000234628507/.000035568403/.000000639792/0.
Direct Krest/S10 may be weaker than generic PSD Cauchy cross estimates; take min. Cross with other low families not asserted. Exact author standalone code adapted from current checked grouped projection and low group trace code, high orbit data generated in `r7_row10_orbits.cxx`, checkers `r7_row10_K4_K6_cross.js`, `r7_row10_Krest_S10_cross.js`. All representative counts sum correctly, low pattern assignments audited explicitly, exact outward final arithmetic. Independent raw replay pending. 

**Reconcile classification.** This note is V=10 row10 only. All connected D12 n2×1,n1×10 also include V=9 two subgroups (old highlabel PW table row7 1620 rooted dim3, row11 12960 rooted dim2), 103,680 additional supports/218,880 modes. Thus full class 1,883,520 supports/1,998,720 modes, but V9 assigned separately, not included in these numerical bounds. No full finite seed, no continuum proof.

## 6. Unrestricted pair-specific private masks: stronger momentum and high overlap

For any two actual labels n,m, remove exactly their shared raw links R (irrespective of representation). Construct cross-conflict masks C_i on m, each containing every raw link j sharing a Wilson plaquette with raw link i of n. For each subset A of private n links, permit B⊂private m links disjoint from union_{i∈A} C_i. Within each side use same exact optimal subset-DP on its allowed edge mask (components singleton or adjacent own fundamental pair; adjoint only singleton). Thus even if DP chooses a proper subset of A, all selected blocks across both sides are jointly private and face-separated. Conditional covariance factor one, with pair upper product of exact rounded per-side squared conditional-mean scores. Min over all A and original marked weight upper: valid pointwise pair covariance-square upper without parity or averaged owner restrictions. A fully legal A enumeration also sufficient, since any subset returned by DP is legal; either version upper bounds actual covariance. No mixed cross-pair conditional estimate used here.

Apply to each distinct translated partner of each cubic representative for momentum trace of §4. Exact author W [3189686909670,4000633890276,839970462888,0] (Hamming aggregate before divide single/double by3), scale λ/10^8. New per-sector op upper **.000799931/.000334435/.000070218/0**, exact integer strict guard PASS. This supersedes previous §4 operator only, not self E.

For exact k-common-vertex intersection class, use same 690 cubic representatives. Build sorted rooted-incidence index of (mark,S-root label) for every label containing origin and every k-subset mark containing origin. For each representative high label V and k-subset S⊂V, choose deterministic root = minimal coordinate vertex in S, translate S to origin, query all rooted labels containing translated mark. Translate candidate back. Accept only same winding and V∩V'=S exactly. Each candidate label has unique actual common set S, so each ordered pair for this rep counted once (diagonal included). Multiply by actual cubic orbit size. For pair-specific bound use true shared raw R and actual cross-plaquette conflicts, enumerate all legal masks on side with fewer private edges and optimal subset-DP on remaining allowed mask of other side. Same as above. For each pair use min with previous factorized marked score; exact integer products, no approximation. This may replace only exact overlap k classes in §4 (no double counting).

Exact k7–10 Hamming aggregate W (before division by3 single/double; scale λ²/10^16), and raw ordered pair counts:
```
k7 W 1069711647399367655087616 1317998524707545185152000 114568706558004773962752 0 counts 1379921664 1436270592 119428608 0
k8 W 648459692994218501687424 751698255420972713245440 81571367452087739913216 0 counts 365109120 353246976 34222848 0
k9 W 107750715807756024069120 144440552476060016035584 20377915388868194075136 0 counts 38419968 39499008 4773888 0
k10 W 35205733183164139443456 35611927594370136209664 4606332347212140724224 0 counts 5329536 4773120 607488 0
```
Replacing only k7–10 classes in §4 yields new total self per neutral/single/double W=[128249032922939253494628096,109402434428749355961437184,4980094471107109159219968] where 2nd/3rd Hamming totals. Thus E <.000008066075/.000002293580/.000000104406/0, total<1.526004e−5. More overlap replacements pending. Exact numerical author replay; peer audit requested. 

Code `r7_row10_translation_op_joint_optimized.cxx`, `r7_row10_joint_high_overlap.cxx` (args kmin kmax). Public-safe source replay manifest: `r7_row10_count_pair_gen.js`, `r7_row10_connector_variance_gen.js`, `r7_row10_connector_variance.cxx`, `r7_row10_connector_variance_rates.js`, `r7_row10_connector_sector_guard.cxx`, `r7_row10_translation_op_joint_optimized.cxx`, `r7_row10_joint_high_overlap.cxx`, `r7_row10_orbits.cxx`, `r7_row10_K4_K6_cross.js`, `r7_row10_Krest_S10_cross.js`, `check_r7_row10_final_guards.js`, `check_r7_row10_replay.sh`. Standalone replay shell and exact strict guard cover final connector results, direct low cross and stronger op; high-overlap run prints exact W separately. No generated data/binaries required. All claims finite 4³ beta1 actual Wilson only.

Additional exact k5–6 joint-mask replay (same Hamming aggregate conventions):
```
k5 W 1647601907331935925330432 1636691049763285042571520 60265835139030229334016 0 counts 13141324800 11975755008 738590208 0
k6 W 1955826239550790294891776 1992028115702368342021632 97029170357675932204032 0 counts 5624636160 5250038784 335377920 0
```
Replacing all k5–10 detailed classes in §4 yields E neutral<.000004830066, each single<.000001271258, each double<.000000053860, total<8.805415e−6 (actual upper approx8.80541475877e−6). Exact aggregate W Hamming [76797112117587328588112640,60638242366305329794889472,2569052986767745272174336,0]. New guard script `check_r7_row10_joint_overlap_guards.js` reads exact overlap outputs and unit-weight independent binomial counts when present. Standalone independent incidence count checker `r7_row10_independent_count_incidence.cxx`, computes M_j by rooted subset incidence and global translation factor, then JS descending binomial inversion verifies direct pair counts for every completed class. This is distinct raw counting algorithm, numerical weight optimizations independently reviewed separately. k1–4 active.

Exact k3 joint-mask class W 627389446765831805190144 421604764955786020217856 8402851540038222547968 0; counts 47137218048 31281590784 1703491584 0. Independent unit-weight binomial inversion checks all direct classes k3 and5–10 PASS. Important aggregate reconciliation: theta V10 (1,261,440 modes) overlaps previously counted T12 core shared single-edge theta; do NOT add full row10 V10 as disjoint to T12. Dumbbell V10 518,400 modes is distinct. Filtered dumbbell-only source/checkers running for separate E/op and cross. Dumbbell direct cross already from type0 JSON: K4 neutral<.000004286922, each single<.000000236663; K6 <.000006288463/.000000243828; Krest <.000037766922/.000002379283/.000000019454; S10 <.000045967011/.000003856450/.000000021444. All one-way per sector. Exact dumbbell-only momentum op W [705012332412,637268780172,55852877232,0], Hamming totals. Thus o<.000176808/.000053273/.000004670/0 (195 cubic orbits). Filtered exact self pending. No overlap inference beyond explicit theta/T12 and separate V9 scopes.

## 7. FINAL disjoint insertion: dumbbell-only V10 (195 cubic orbits)

Filter exact raw labels to dumbbell type only (odd graph two disjoint fundamental loops joined by single adjoint edge; 81000 rooted,518400 global, one mode each). Thus no overlap with T12 theta shared-edge core. Counts neutral249600, each single80896, each double8704. Connector B per-shape ≤1.091 as in §3. Exact self: k0 disjoint incidence, k1–2 marked incidence, k3–10 unrestricted pair-specific private masks §6. Final Hamming aggregate W [1521313411328312191730688,435479332921643391846912,4771560289345628093952,0] with λ²/10^16 and divide single/double by3. Thus **E neutral<.000000095682, each single<.000000009130, each double<.000000000101, triple0.** Exact independent unit-weight binomial inversion counts PASS for k3–10. Momentum o strict as above .000176808/.000053273/.000004670/0. Direct cross caps type0 as above. This is the disjoint family to include, not full V10.

Exact dumbbell direct per-k Hamming W:
```
3 24217582606078024260096 3791031970645649068032 14125379735341340160 0
4 50960728191283231497216 11996820705455336551680 54288266416178526720 0
5 69898321854182463163392 22177761542003711283456 55113761168005377024 0
6 93195355042202928919296 38300143908714494925312 256298620609441239552 0
7 59424285711049065082368 30754239423079235819520 593980453033880908800 0
8 51191680825370266822656 29621112250444193317632 1384081490921150315520 0
9 9308674596508779667968 7448034120179927059200 631287437460050368512 0
10 4628725420736696934912 3764606647952350250496 301594985221063317504 0
```
Exact dumbbell baseline k0 per sector W neutral198564858025938297985536, single21015886155286814379520, double81587091114728425728; k1 263391297680228719934208,18692540416429285300224,165710143527657391616; k2 696531901374733717463040,56166767546006731510784,246299396951119749376. Filtered checker `check_r7_row10_dumbbell_guards.js` exact final totals and strict caps PASS. Source filters `r7_row10_dumbbell_sector_guard.cxx`, `r7_row10_dumbbell_joint_overlap.cxx`, `r7_row10_dumbbell_translation_op.cxx`, `r7_row10_dumbbell_count_incidence.cxx` (mechanical type0 filter; faster legal-mask sorting and lower-score pruning in joint overlap only: skip remaining once minimal independent B-side score times current sorted A-side score cannot beat current cap). Replay shell updated to run all dumbbell dependencies after full V10 base/class checks. Full V10 k4 and k1–2 pair-specific optimization deliberately stopped to prioritize disjoint dumbbell; no result claimed for incomplete classes. No full finite seed or continuum proof.
