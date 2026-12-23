# R7 resummed marked twist surfaces

**Status: independently checked within the stated finite/support-restricted scope. Not a continuum mass-gap result; actual registered-source contraction remains open.**

## A. Smooth-cover all-occupation argument
Finite actual paired SU2 Wilson law on a closed orientable nonbranching plaquette surface, possibly split vertices; all face multiplicities exactly resummed. No assertion for branched links or full 4D partition normalization. Checker: `check_r7_cube_twist_cover_bessel.js`.

### A1. Twist variables and exact cover
Assume connected closed orientable plaquette surface with every original edge incident to exactly two distinct selected faces. Split each pinched vertex into its local corner cycles before counting Euler χ=V−E+F=2−2g. Ambient lattice bipartite. Even-cycle graph H has one vertex for each even corner cycle, one edge for each face joining its two even corners. Its natural cellular embedding in the surface has odd corner cycles as dual faces. Write N_e,N_o for even/odd cycle counts; E(H)=F, rank R=F−N_e+1=N_o−1+2g. Graph connected (neighboring selected faces across edge share an even cycle).

For each face e with even corners v,w, choose face orientation and half-path replica transports A,B at v and C,D at w. Normalize Wilson weight W_β=e^{β w(g)}/z0(β), w=ReTr/2, z0=2I1/β. Twist ρ_e=+1 uses W(AC)W(BD), twist −1 uses W(AD)W(BC). These are exp(C_p+ρ_p J_p)/z0² with exact C,J definitions. Integrate all original paired Haar links. Twists modulo vertex gauge ρ_vw→g_v ρ_vw g_w from swapping all copy labels in even corner cycle (independent raw link swap). There are 2^R classes.

Construct two copies of each face disc; on a given face its two even half-paths use replica labels both corresponding (ρ=+) or crossed (ρ=−). For each original replica link, exactly one face copy on either side uses that link, coherent opposite directions. Glue along those links. At each even vertex every original corner cycle gives two distinct copy cycles. At each odd vertex, traversing its dual face of H swaps sheet whenever crossed face encountered, so product of incident ρ gives two vertex cycles if + and one if −. Set B={odd cycles with negative product}, b=|B|, b even since product over all dual faces =1. Thus glued closed orientable cover after splitting vertices has Euler 2χ−b: two face copies, two edge copies, 2V−b vertex loops. Cover components correspond exactly to graph H's 2-sheet lift (adjacent physical faces along edge force connection in same even corner cycle). If ρ gauge-trivial (all cycle products +), two components each original surface; otherwise lift connected, including possible unbranched nontrivial homology twist in genus>0.

Character expansion of normalized W=Σ_j d_j r_j χ_j with d_j=2j+1, r_j(β)=I_{2j+1}/I1. On glued cover each Haar edge appears exactly twice, imposes equal j via Schur; all faces of a connected component then common j. Vertex index loops give d per loop, edge integrals 1/d, face coeff d. Thus exact integrated normalized partition:
 Z_flat=(Σ_j d_j^χ ∏_p r_j(β_p))²;
 Z_ρ=Σ_j d_j^{2χ−b} ∏_p r_j(β_p)² if nonflat.
All positive, arbitrary face couplings β_p>0 and all multiplicities included; no deterministic-time heat-kernel replacement. Formula is the ordinary 2D surface character gluing applied to explicit branched double cover (compare Rusakov hep-th/9410004 Eq8–14 for disk and topology, but our Wilson Bessel coefficients exact). No branched-link extension.

### A2. Exact Fourier coefficients of resummed odd J subsets
Exp(C+ρJ) expands as exp(C)cosh J +ρ exp(C)sinh J per face. The Fourier coefficient a_Γ of Z_ρ (normalized z0 factors) is the raw paired Haar integral for odd J subset Γ and even complement, fully resummed all Taylor multiplicities. Gauge invariance forces Γ even incidence at each split even cycle; otherwise zero. For even Γ, write χΓ(ρ)=∏_{e∈Γ}ρ_e. Define Δ=Z_flat−Σ_j d_j^{2χ} ∏ r_j²≥0, since square of positive sum minus diagonal. Then
 a_Γ=2^−R [Δ +Σ_j d_j^{2χ} (∏r_j²) S_j(Γ)],
 S_j(Γ)=Σ_{twist classes ρ} χΓ(ρ) d_j^{−b(ρ)}.
Branch signs B range over all even subsets of N_o dual faces; each has 2^{2g} homology fiber. If Γ cycle has nonzero mod2 homology, χΓ is nontrivial on fiber, so S=0. If Γ is boundary of subset S of dual odd faces, χΓ(ρ)=(-1)^{|S∩B|}. Hence exactly
 S_j=2^{2g−1}[(1−d_j^−1)^|S|(1+d_j^−1)^{N_o−|S|}+(1+d_j^−1)^|S|(1−d_j^−1)^{N_o−|S|}] ≥0,
 with 0^0=1. Thus EVERY even-subset resummed Fourier integral nonnegative in this restricted smooth surface. j=0 (r0=1,d0=1) yields 2^R for empty Γ and zero otherwise. Hence a_empty≥1. Sum_Γ a_Γ=Z_flat, total nonempty≤Z_flat−1=O(r_*^F) for common β in a compact bounded interval, r_*=r_{1/2}<1; χ≤2 and ∑ d² r_j finite uniformly, using ∑ d² r_j^F≤r_*^{F−1}∑d²r_j. This controls repeated-face entropy on a FIXED nonbranching surface, but not entropy of embedding many surfaces or normalizing background. No assumption actual full lattice decomposes into independent such covers.

### A3. Exact full Wilson cube resummation
Elementary cube has χ=2,g=0,F=6,N_e=N_o=4,R=3. H=K4, each odd corner dual face is triangle. Gauge classes indexed even branch subset: one flat, six b=2, one b=4. At equal β:
 D=Σ d² r^6, Z0=D², Z2=Σ d² r^12, Z4=Σ r^12.
Empty coefficient a0=(Z0+6Z2+Z4)/8. Each triangular Γ is boundary of one dual face, among b2 classes three +,three −, b4−; a_triangle=(Z0−Z4)/8. Each square Γ boundary of two dual faces, b2 contributes2−4=−2, b4+; a_square=(Z0−2Z2+Z4)/8. There are4 triangles,3 squares. Sum odd/nonempty relative to a_empty = (7Z0−6Z2−Z4)/(Z0+6Z2+Z4).
Certified upper via directed fixed-point Bessel series (checker companion): at β=1 <.001345 (numerical .001344412633), β=1.5 <.011645, β=2.5 <.120823. This resums all face occupations in cube conditional-star action, unlike doubled-cube fixed order. Small-β leading nonempty coefficient ~r_{1/2}^6 per Γ from cross-replica Δ, as expected unit smooth surface activity. Label entropy restores original total smooth cube weight; no generic gain from merely changing labels.

### A4. Opposite-face and general marked elementary Wilson derivative
Use UNNORMALIZED face weight e^{β w}. On distinguished face p choose a marked even endpoint v_p. Label its two face copies by local sheet at v_p; couple them at β_p+h_p and β_p−h_p. Similarly distinct source face q marked at v_q. Derivative with respect to each h at0 inserts difference of w on two face copies referenced to chosen endpoint (for ρ=+ ordinary δ=w(U)−w(V), for ρ=− crossed difference). Changing marked endpoint multiplies the crossed-source sign by ρ_p, consistent with actual source star Fourier decomposition. Define M(ρ) mixed derivative ∂_{h_p}∂_{h_q} integrated unnormalized partition. Under gauge swap ρ→g_vρg_w, M transforms by g_{v_p}g_{v_q}; therefore Fourier support requires ∂_H Γ={v_p,v_q} (empty if same endpoint). For nonflat twists the cover connected and common rep j appears on both marked face copies. Their coefficient product [z0 r_j](β+h)[z0 r_j](β−h) even separately in each h, so M(ρ)=0 exactly. Uniformly absolutely convergent series permits derivative at bounded positive β (factorial high-spin decay). For flat twists ρ=g_vg_w, M(ρ)=g_{v_p}g_{v_q} M(1), because swapping local copy labels changes marked difference sign. Thus every even-affine Γ with stated boundary has Fourier coefficient exactly 2^{−R} M(1), all others zero. There are 2^R such Γ (connected H graph), so sum restores precisely original source response. This is exact linked marked-sector cancellation on nonflat twists, BUT no extra distance damping after summing label entropy.

At ρ=1 two independent Wilson surface copies. For distinct p,q,
 M(1)=2Z_single² Cov_W(w_p,w_q).
For cube equal β, Cov=Var_π(ℓ_j), π_j=d²r_j^6/D, ℓ=r'_j/r_j (see actual cube note). For opposite faces at β1 covariance≈.000653656 and pair source response≈.001307312, previously rigorously lower >.00128. Each affine Γ coefficient of normalized derivative is M(1)/(8 z0^{12}); normalized final paired covariance recovered by dividing z0^{12}D². No hidden prefactor reduction. This is for elementary plaquette differences (or separately derived marked polynomial analogues), not automatically registered continuum shear.

### A5. Scope and next target
This exact smooth-cover resummation removes repeated occupation entropy and proves positive signed Fourier coefficients on each fixed connected orientable nonbranching surface. Marked source difference has only the flat-twist contribution, and exact affine label count restores the original neutral response. To reach R7 need sum/normalize embedded connected smooth surfaces plus handle truly branched original links, where character equality and 2-manifold Euler counting fail. No generic 4D Wilson cluster convergence at β≈1 nor continuum proof.


---

## B. Marked smooth-support coefficient
December 23, 2026. Independent extension of the two-sheet smooth-support cover; no conclusion for the actual #64 source, branching supports, cutoff-uniform neutral gap, or continuum theorem.

### B1. Setting and exact connected subtraction
 
Let S be a finite connected orientable closed quadrangulated lattice surface of F distinct faces, each occupied original edge incident to exactly two faces, each vertex link a single cycle. Allow any genus (Euler χ≤2). The even-star graph H has one edge per plaquette joining its two even vertices and is assumed connected (holds by face adjacency). There are two raw SU(2) link variables on each edge with independent Haar reference. The face twist τ_p∈{0,1} specifies whether to swap the two replica labels at the second even corner before pairing the two half-paths. Write w(g)=Re g, k(g)=exp(βw(g))/zβ, r_n=I_{n+1}(β)/I_1(β), d_n=n+1. Unmarked resummed active face factor is Rτ=k(U_p^τ)k(V_p^τ)−1, not merely a first-order Taylor term. Its Haar marginal over the entire pair at ANY original edge of p is zero, since each twisted loop uses exactly one variable of that pair and the normalized kernels each integrate to one. Thus every proper nonempty subset of faces has at least one boundary edge appearing once, and its moment is zero. The joint connected cumulant of all face factors is the full product integral (not a bound on the physical full lattice log expansion; this is the squarefree coefficient in labels multiplying the resummed active face factors). This handles all repeated Taylor occupations at any given face in the restricted support, without assuming a normalized conditional Ising denominator.

### B2. Smooth branched cover

The twist construction yields a two-sheeted oriented surface away from odd vertices; an odd vertex branches iff the sum mod 2 of incident face τ is one. Even vertices do not branch: their halves use consistent star labels. At an odd vertex, two local index cycles merge precisely when the product of the local sheet-switches is odd. The Euler characteristic of the cover is 2χ−B where B is the number of branched odd vertices. The cover is disconnected iff τ is a coboundary on H, τ_{vw}=t_v+t_w mod2 for some even-vertex sheet assignment t. Indeed each face transport matches its two even corners, and consistent sheet labels along all edges exactly mean this condition. If connected, the character integration forces one common n on the cover by Haar orthogonality across every edge; if split, it permits one n and one m. In the no-source resummed factors, exclusion of the pair (0,0) on each face removes the entire common trivial contribution and no others. Standard oriented edge orthogonality contributes d^{-1} per lifted edge and vertex index loop d, while each lifted face contributes d r_n. Thus the integral for connected cover is Σ_{n≥1} d_n^{2χ−B}r_n^{2F}, and for split cover Σ_{(n,m)≠(0,0)}(d_nd_m)^χ(r_nr_m)^F. This agrees with the independent two-sheet cover calculation above.

### B3. Two actual elementary normalized Wilson face insertions

Mark two distinct faces p,q with elementary replica differences, including the full normalized paired face Boltzmann weight at each marked face:
Dτ=k(U_p^τ)k(V_p^τ)[w(U_p^τ)−w(V_p^τ)].
The first even corner is the reference label. Its expansion in the two lifted face characters has coefficient d_n d_m A_nm, where A_nm=r_n' r_m−r_n r_m'. This follows by differentiating the first normalized single-face weight minus the second; the identical z'/z terms cancel. A_nm=−A_mn, A_nn=0. The pair Haar marginal also vanishes exactly on every edge (independent identical Haar tilted w expectation), so the proper-subset moment argument in §1 applies to the two source faces too. Neither marked face is required to be Taylor-first-order. This is an elementary face replica difference, not the full registered shear stencil.

Every connected twist cover contributes zero: edge orthogonality forces the common n, but A_nn=0 at either source. For split covers all unmarked coefficients and dimension factors are unchanged. At each marked face, the character factor A_nm gets the sign (−1)^{t_s} for the reference even corner s, because swapping the global sheet labels reverses that face difference. Thus the integrated source pair factor is
(−1)^{t_{s_p}+t_{s_q}} M_F,
M_F = Σ_{n,m≥0} (d_nd_m)^χ (r_n r_m)^{F−2} A_nm².
It is nonnegative. The assignment t is defined only up to simultaneous flip; the product sign is well-defined.

For clarity in the even-star spin expansion, write the source difference evaluated at two local swaps σ_v,σ_w as (D0+D1)σ_v/2 + (D0−D1)σ_w/2, with v the reference corner and D1 the crossed-face difference. Choose one source attachment anchor s at each face; choosing the alternate w inserts an extra τ-character (−1)^τ_p. With a subset J of unmarked type1 edges selected, the joint type1 coefficient is consequently
2^{-(F−V_e+1)} 1_{∂_H J={s_p,s_q}} M_F,
with endpoints interpreted mod2 and all edges J unmarked. Proof: average all τ uniformly, retain exact split set im δ of size 2^{V_e−1}, and the sign over the uniform lift t becomes (−1)^{t·(∂J + e_{s_p}+e_{s_q})}, whose mean is the stated indicator. This Fourier average is the same expansion into K+ and K− local channels. The orientation at each source merely changes which endpoint is named reference.

Summing these nonnegative coefficients over all unmarked J and both source anchor choices recovers M_F exactly: put the alternate-anchor choice onto the marked edge bit, thereby bijecting such triples with the full affine current family {J_full: ∂J_full = e_{v_p}+e_{v_q}}. It has exactly 2^{F−V_e+1} elements for connected H. This is why the flat-twist suppression alone cannot be multiplied along a transport path: current counting restores it. The formula is a clean all-order character resummation on a smooth connected marked surface, not a full Wilson covariance.

### B4. Uniform per-support marked coefficient bound

For β∈(0,1], the Bessel ratio monotonicity from consecutive-ratio monotonicity for Bessel coefficients gives 0≤r_n≤r_1^n; r_1≤1/4 by m(β)=I2/I1≤β/4 (series term ratio). Since |χ_n|≤d_n and |w−E_k w|≤2, |r_n'|≤2, hence |A_nm|≤4. n=m terms vanish; n+m≥1. For F≥3 and χ≤2,
M_F≤16 r_1^{F−2} Σ_{(n,m)≠(0,0)} (n+1)^2(m+1)^2 (1/4)^{n+m−1}.
The geometric sum is explicit: Σ_{n≥0}(n+1)^2 t^n=(1+t)/(1−t)^3, so C=64[(80/27)^2−1] < 500. Consequently M_F < 500 r_1^{F−2}, uniform in volume, genus, and all repeated face occupations for this two-mark smooth support. No penalty factor per branching vertex can be inferred by multiplying this integrated per-support bound: it is already summed over all characters and currents.

The previous shortest refined path fixed-excess count on smooth supports therefore extends to the resummed lane: at any fixed excess K over the minimal internal repair cost, local minimal triangle and quadrilateral options yield transition polynomial 8r_1²+27r_1³ < 1 (at β1 r_1≈.24019). Choices of forced locations for at most K extra faces and finitely many local corner patterns produce only a K-dependent polynomial in L. The marked face factors use r_1^{F−2}, so the two prescribed source faces merely remove two powers for fixed β>0. This is useful for a fixed positive β and fixed excess K, but not for unbounded excess, arbitrary source stencils, or β across the upper crossover.

### B5. Exact all-corner detour counting obstruction

One cannot sum all extra smooth local corner repairs by independently enumerating simple cycles at the path turns. At a regular 4D even vertex, corner graph on eight directions is K_{2,2,2,2}; fixed incoming edge (0,2) for labels grouped in opposite pairs. There are 23 outgoing edges other than incoming, classified shared perpendicular (8), shared opposite (2), disjoint (13). Count all simple cycles containing both incoming and outgoing, fixing orientation starting 0→2 so no double count. For cycle length ℓ, local charged face budget is ℓ−1 (one outgoing path face plus ℓ−2 extra faces). Exact integer count arrays ℓ=3..8:
- shared perpendicular: [8,24,88,248,448,400]
- shared opposite: [0,10,32,72,112,96]
- disjoint: [0,17,120,480,1120,1240].
Independent enumeration pseudocode: for each outgoing edge e≠{0,2}, depth-first paths initialized [0,2], append unused neighbors in a different opposite pair; when returning to 0 and length≥3 check e belongs to the cycle; increment appropriate class and length. No continuum limit is involved.

Thus the naive independently summed local transition polynomial is
P(x)=8x²+51x³+240x⁴+800x⁵+1680x⁶+1736x⁷.
At β=1, x=r1≈.240194, P≈3.00938. Already the triangle and ALL quadrilateral terms alone exceed one (8x²+51x³≈1.169). This is not a lower bound on the actual globally compatible smooth surface count: local repair faces obey other odd/even vertices' link constraints and cannot be chosen independently. It is a rigorous failure diagnostic for this natural upper-bound factorization, whereas the earlier minimal-repair polynomial was below one. A successful unrestricted smooth support enumeration needs cross-turn compatibility or a global contour topology estimate; merely resumming repeated faces and using a per-support character gap does not close that entropy.

Next: exploit matching of odd-side raw link pairs across neighboring path turns to charge every extra corner detour by a genuinely global repair cost, or use an injective encoding of full compatible smooth quadrangulations. Branching link multiplicities >2 and actual extended registered smear remain separate hard issues. No mass-gap claim.


---


