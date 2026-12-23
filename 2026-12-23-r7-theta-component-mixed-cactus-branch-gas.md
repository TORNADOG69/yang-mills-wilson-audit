# Theta biconnected modules in arbitrary branch incidence block-cut trees
December 23, 2026. New restricted normalized all-label branch polymer theorem through β≤1.12: any connected incidence graph whose maximal biconnected graph components are bridges, simple cycles OR theta graphs (three internally vertex-disjoint paths joining two distinct endpoints), with no bound on number/density of these components. Theta is a genuine noncactus module (two cycles share a path). Actual square-seam primitive geometry and original SU(2) fusion integrals retained. No completely unrestricted 2-connected graph, full Wilson or continuum claim.

## 1. Base geometry, actual coefficient, and recursive state types

Use the same primitive closed smooth surfaces and elementary square cap seam certificate as the audited tree/cactus theorem. Seam arity3..5, distinct shared seam raw link sets disjoint, cap plaquettes pairwise vertex-disjoint within each primitive, remaining faces disjoint between primitives, private raw links disjoint, occupied support connected. Primitive library unchanged: two-orientation unit-square rods (transverse plane12, longitudinal3 or4), long smooth variable hole-free tubes, long smooth fixed perforated prisms. Original support all-label integrated coefficient equals block common irreps, dimension powers and exact seam invariant multiplicities regardless of incidence cycles; absolute majorant ∏ 5ρ^{F_i−k_i}, ρ=.267, each residual block area≥3. Up to two elementary marks per block bounded by dimension-four tail as previously. Choose area KP a=.07F and retained area tilt .005F; ρ exp(.075)<.288=r (e^.075<1.078). Inflated block weights 5r^{F_i−k_i}.

Connected incidence graph now has standard block-cut tree of maximal biconnected components; require each component a bridge, a simple cycle, or a theta graph. A theta graph has exactly two degree-three terminal vertices, all other vertices degree two within that component. In bipartite incidence graph, terminal types can be block/block, seam/seam, or block/seam. A graph articulation vertex can belong to several components, which otherwise attach only there. Root at a primitive block containing chosen root raw link. Each graph vertex has one parent component (except root), consuming h=1 slot (bridge), h=2 slots (cycle or internal theta vertex), or h=3 slots (theta terminal). At seam slots are incident blocks; at primitive block slots are distinct cap plaquettes. All other incident components are child components. This is a genuine decomposition of any graph of the specified class, even many theta components meeting cactus/other theta at articulation vertices. It is NOT arbitrary overlapping cycles inside a more complicated biconnected component.

Use simultaneous supersolution constants:
Q=.06 (block ordinary-parent fixed cap root), t=.17 (symmetric two-cap block kernel row), u=.33 (symmetric THREE-cap block kernel row over ordered other two caps);
M=.002 (cycle rooted at seam, uses2 slots);
M2=.0011 (theta rooted at seam internally, uses2 slots),
M3=.00003 (theta rooted at seam terminal, uses3 slots).
All subtree quantities exclude the reserved parent component and include other descendants. They will be verified below.

## 2. Seam slot counting including theta attachments

At seam, child ordinary bridge contributes Q, consumes1 slot; child cycle or internally-rooted theta consumes2, contributes respectively M or M2; terminal-rooted theta consumes3, contributes M3. Set v=M+M2=.0031, w=M3=.00003. Sum ordered lists of components (overcount actual unordered), counted by total occupied slots. Generating series 1/(1−Qz−vz²−wz³) first coefficients:
n0=1; n1=Q; n2=Q²+v; n3=Q³+2Qv+w; n4=Q⁴+3Q²v+v²+2Qw.
A seam with one parent incidence needs 2..4 child slots, q_o=n2+n3+n4=.00737765.
A seam with two parent incidences needs 1..3, q=n1+n2+n3=.067318.
A terminal seam with three parent incidences needs 0..2, s=1+n1+n2=1.0667.
This explicitly handles extra components sharing any articulation seam; no requirement of an off-component child at a terminal theta seam, where the three path incidences already fill minimum arity.

## 3. Primitive kernels at actual cap locations

At x=.3 define fixed symmetric T(f,g)=Σ_{B containing fixed distinct vertex-disjoint caps f,g} 5x^{F_B−2}, and symmetric U(f,g,h)=Σ_{B containing fixed pairwise vertex-disjoint caps f,g,h}5x^{F_B−3}. These are proposed uniform majorants of primitive block plus descendants when reserving two or three actual parent component cap locations. Ordinary-parent cap-root sum at x=.3<.05668<Q as earlier. T row Σ_g T(f,g)<.17 at x=.3 (same audited cactus proof). Three-cap row Σ_{g,h}U(f,g,h)<.33. For rods of length m, fixed incoming cap placements ≤max(4,2m), choose ordered other two among F−1,F−2; m1 cube impossible triple (only opposite face disjoint), F=4m+2. Thus U row rod part≤5 Σ_{m≥2} max(4,2m)(F−1)(F−2)x^{F−3}<.324 (approx .323377071; rational first10 terms plus tail ratio<.1 for m≥10). Long variable/perforated precursor contributions <.0005: count ≤12 orientations×2F translations to hit incoming cap's chosen raw edge, ≤F² further cap choices, so ≤120/x³ Σ F³ x^F. With y=.302, t0=x/y=150/151, F³ t0^F≤(3/(1−t0))³=(3·151)³ (maximize F³ exp(−F(1−t0))), variable length≥100 sum y^F≤.7^100/.3, perforated≤2 y^400/(1−y⁴); rational total <.0005. Hence u=.33 safe. T long contribution <.00001 as in cactus note; denote T_R the matrix contribution of unit-square rod precursor only and T_L=T−T_R, row T_L<.00001. All kernels retain actual cap face identities.

For any path INSIDE a theta or cycle component:
- between two seam vertices f,g, path with m≥1 internal primitive blocks and m−1 internal seams is bounded by
A(f,g)=Σ_{m≥1} q^{m−1} T^m(f,g). Symmetric row a=t/(1−qt). Define R=A−T_R, nonnegative, row e≤.00001+qt²/(1−qt); it comprises all paths except a single rod block.
- between two terminal blocks at prescribed outgoing caps f,g, direct common seam possible, otherwise endpoint-adjacent internal seams plus A. Kernel B=q I+q² A, row b=q(1+qa).
- between terminal block cap f and terminal seam g, direct incidence possible, otherwise one initial internal seam plus A. Kernel C=I+q A, row c=1+d where d=qa. Write C'=q A (indirect), row d. B,C symmetric numerical matrices on cap location indices; endpoint semantics distinguish their use.

All these path kernels are nonnegative geometric overcounts of actual simple paths with ordinary child component decorations at every internal vertex. Paths may revisit vertices in upper bound; actual simple theta internally vertex-disjoint paths are a subset. Endpoint decorations excluded and counted separately. If endpoints are one block and one seam, at most one of their three theta paths is direct incidence, because graph simple and block has only one cap face at a given seam location. This is also enforced by distinct reserved caps below.

## 4. Critical geometry: two distinct rods cannot be parallel one-block paths

Suppose two primitive rods in a valid certificate shared two distinct vertex-disjoint cap plaquettes. Any raw link of a precursor survives deletion of its cap faces (each link has two incident precursor faces, and cap faces vertex-disjoint so no link loses both). Therefore a raw link shared between precursors must be a prescribed common seam raw link, and lies in the boundary of a removed cap in each. If two precursors share an entire plaquette face, its four raw edges form a connected elementary cycle, and within either precursor the removed cap boundary loops are vertex-disjoint. Hence all four edges must lie in one such removed seam loop, exactly that plaquette face; it must be a common cap removed in BOTH blocks. In particular adjacent shared precursor plaquettes are impossible in any valid certificate, because their required caps would share vertices.

Now two rods with different allowed longitudinal axes3 and4 share face orientations only plane12 (end caps); their two end cap locations differ along distinct longitudinal directions, so they cannot share two. Two rods with same longitudinal axis in different fourth-coordinate layers share no face. For same longitudinal axis and same transverse base square, any longitudinal interval overlap containing a unit step gives four shared sidewall plaquettes at that step, including adjacent faces, impossible as above. Without step overlap they may touch at one end cap only. For distinct transverse base squares sharing an edge, common faces lie along the shared lateral strip in the overlap of longitudinal intervals; they are consecutive unit-step faces. If there are two vertex-disjoint such common faces, the strip also contains adjacent shared intermediate faces, impossible. If just two adjacent shared faces they violate cap disjointness already. Base squares diagonally touching or disjoint have no common faces. These cases exhaust the two allowed rod orientations. Thus two distinct rod precursors cannot share two complete cap seams in valid geometry. In particular among parallel paths between two distinct terminal SEAMS, at most one can be a single-rod path. For two such paths, weighted ordered product majorized by 2 A(f,g)R(f,g); for three, by 3 A(f,g)R(f,g)^2. This is the essential spatial compatibility improvement; without it a crude pair of A kernels would lose the entropy margin. Long primitive single-block paths are included in R and need not satisfy this rod property.

## 5. Cycle components

Exactly as audited cactus recursion but with q (updated seam decorations), a cycle rooted at seam has upper weight
M_cycle ≤ t² q/(1−t q)<.002
(return path length≥2, one root seam excluded). Cycle attached at primitive block via unordered distinct cap pair has symmetric path kernel q² A(f,g), row H_c=q² a. Cap pairing count done later together with theta attachments. Orientation of a cycle attached to block can be fixed by canonical order of two cap faces, so no extra factor2.

## 6. Theta child rooted at SEAM: two cases

A theta component rooted at a seam either has this vertex as a terminal (uses 3 slots) or internal on one of the three paths (uses 2 slots). In all formulas below endpoint seam decoration cost≤s (unless root itself, then excluded). Terminal primitive block weight is U on its three reserved caps. The path kernels already contain all nonterminal primitive and seam decorations. All actual terminal/path geometry constraints may be dropped after using necessary cap distinctness and the rod exclusion of §4. Summing ordered three parallel paths overcounts valid unordered paths by 6 if all start at same seam; for a distinguished path through internal root, remaining two are unordered and can divide by 2. The valid paths are distinct (internally vertex-disjoint; at most one direct incidence), so divisions legitimate BEFORE relaxing invalid paths. If endpoint orientation also counted multiple times it only increases bounds.

### 6a. Root seam terminal, bound M3

Other endpoint seam g: three parallel A(f,g) paths, at least two exceptional R. Weight≤[3 A R²]/6 times endpoint s. Sum over g ≤s a e²/2, using max R≤e and A row a.

Other endpoint primitive block on distinct reserved caps g,h,i: three C(f,·) paths. At most one direct delta due cap distinctness. For no direct, use C' rows d, U row u and two sup C'≤d: contribution ≤u d³; one direct gives three options, each≤u d². Divide by6 for unordered paths. Thus
M3_new ≤ [3 s a e²+u(d³+3d²)]/6.

### 6b. Root seam internal on distinguished path, bound M2

Endpoints both seams g,h: split distinguished path through root f into A(f,g),A(f,h). Other two paths between g,h are unordered, at most one single rod; product≤2 A(g,h)R(g,h), times s². Row sums from f give a², sup product ≤a e. Before divide2 bound 2 s² a³ e.

Endpoints seam g and block on three caps h,i,j: distinguished split A(f,g) and C(f,h); other two paths C(g,i),C(g,j), at most one direct. Joint sum over h,i,j with U:
if h direct=f and one of i,j direct=g (2 possibilities), remaining C'≤d and fixed-cap U row u ⇒2ud;
if h direct and neither other direct, or h indirect with one other direct (2 cases), total≤3u d²;
if none direct,≤u d³ by row d in h and two sup d.
Multiply A(f,g) row a and s endpoint. Before unordered-two division bound s a u(2d+3d²+d³).

Endpoints both blocks on triples h,i,j and h',i',j': distinguished split C(f,h) and C(f,h'), remaining B(i,i'),B(j,j'). Row c for both splits, u for each triple given its distinguished cap, sup B≤b. Before division bound c²u²b².
Combining
M2_new ≤ [2 s² a³ e+s a u(2d+3d²+d³)+c²u²b²]/2.

## 7. Theta child rooted at PRIMITIVE BLOCK: actual pair/triple cap kernels

Define symmetric actual-location attachment kernels for root block's reserved caps: L3(f,g,h) for theta terminal (3 distinct caps, excluding root block weight); L2(f,g) for theta internal (2 distinct caps, excluding root block weight). Exact majorant weights symmetric under cap permutation; derive uniform ordered row sums H3= sup_f Σ_{g,h} L3(f,g,h), H2=sup_f Σ_g L2(f,g). Unlike root seam scalar sums, root cap identities retained for the matching bound. All descendant components counted via same state majorants.

### 7a. Terminal root block triple row H3

Other endpoint seam s0: three paths C(f,s0),C(g,s0),C(h,s0), root caps distinct hence at most one direct. Fixed f row over g,h,s0: no direct ≤d³; direct at one of f,g,h gives d² each (if f direct s0=f, remaining row d twice; if g direct s0=g, sum remaining s0 by f-indirect row d, h row d). Multiply endpoint s. Other endpoint block on triple g',h',i': three B paths, fixed f row and other root caps summed give b³ u using symmetric column row b and U row u. Thus
H3 ≤ s(3d²+d³)+u b³.
Do not divide by6 here: row sum is over ordered other caps, division for unordered triple counted once in the block hypermatching below.

### 7b. Internal root block pair row H2

Endpoints both seams: split path from f and g via C(f,s1),C(g,s2); other two paths A(s1,s2), at most one rod. Before divide2 for the other two paths, use fixed f row c, sum g column c, Σ_{s2} A(s1,s2)R(s1,s2)≤a e. Bound 2 s² c² a e.

Endpoints seam s0 and block on triple h,i,j: first orientation f→seam C(f,s0), g→block B(g,h); two remaining C(s0,i),C(s0,j) with at most one direct. For fixed seam s0, sum of U(h,i,j) times those two C factors ≤u(2d+d²), by distinguishing one direct or none (sum indirect row d, remaining sup d). Sum f row c and g column b; endpoint cost s. Reverse orientation f→block, g→seam yields same bound: for fixed i≠j, Σ_{s0}C(s0,i)C(s0,j)=(C²)(i,j)≤2d+d², because identity×identity term is zero off diagonal, C' row≤d. Thus both orientations total 2s c b u(2d+d²).

Endpoints both blocks: split paths B(f,h),B(g,h'); remaining B(i,i'),B(j,j'); root fixed f row b, g column b, U row u each, other two sup b. Bound b⁴u².
Other two paths unordered distinct, divide2, so
H2 ≤ [2s²c² a e+2s c b u(2d+d²)+b⁴u²]/2.

The actual-location L2,L3 are defined by summing permissible theta components with indicated root cap set and specified descendants, so symmetric by definition under cap reorder. Above path bounds hold for each finite-depth version; no need to assume all invalid kernel walk products correspond actual components. This supplies exactly the row bounds required for child hypermatching.

## 8. Simultaneous exact constants and pair/triple hypermatching

Use Q=.06,t=.17,u=.33,M=.002,M2=.0011,M3=.00003. These give previously computed q_o=.00737765, q=.067318, s=1.0667. With a=t/(1−qt), e=.00001+qt²/(1−qt), d=qa, c=1+d, b=qc, exact rational comparisons:
a≈.171968013, e≈.001978013, d≈.011576543, b≈.068097310.
M_cycle≈.001968013<.002, H_c=q²a≈.000779310.
M3_new≈.00002255688<.00003.
M2_new≈.000982822<.0011.
H3≈.000534730, H2≈.000961907.

At a primitive block with h reserved parent caps (h=0,1,2,3), remaining N=F−h faces choose:
- retained, or one ordinary child seam (cost q_o/r in factor weights);
- an unordered pair of faces used by child cycle or internally-rooted child theta (combined symmetric kernel row H_c+H2, divided r² for two cap deletions);
- an unordered triple used by terminal-rooted child theta (symmetric kernel row H3, divided r³).
All these child cap sets disjoint (valid geometry even requires vertex-disjoint), so sum over hypermatchings. Overcount ordinary choices at every face by (1+q_o/r)^N; hypermatching sum ≤ product over ALL unordered 2- and 3-sets of 1+their respective weights. For symmetric pair/triple kernels, sum unordered pair weights ≤N(H_c+H2)/(2r²) and unordered triple weights ≤N H3/(6r³), by ordered row definitions (each triple counted 6 times in ordered sum). Thus total block majorant
5[(r+q_o) exp((H_c+H2)/(2r²)+H3/(6r³))]^N.
Effective radius with r=.288 is approximately .299610073<.3. For exact certified exponential inequality use z=(H_c+H2)/(2r²)+H3/(6r³)<.014228; exp z≤1/(1−z), so effective radius ≤(r+q_o)/(1−z)<.299641<.3 by rational comparisons. Hence Q,t,u primitive kernel majorants all verified at x=.3; M,M2,M3 verified too.

Simultaneous induction over finite rooted block-cut component tree: a child bridge/cycle/theta contributes descendant decoration states at all its other vertices, whose component-depth is strictly lower; bound those by fixed Q,t,u or seam lists, then path expressions above bound the child components. At seam itself, sum child component lists as §2; at primitive block itself, use hypermatching row estimates above with reserved parent determinant h. This is monotone overcount of all finite rooted certificates; start with no descendant components and induct on depth. Every valid graph of designated block-cut class captured, including shared articulation seam or block with any allowed mixture of cycles/thetas. Actual original irrep fusion around interconnected theta paths is never factorized into independent labels; only the previously proved positive absolute geometric majorant is summed.

## 9. Rooted polymer sum and normalized linked convergence

Root at any primitive containing actual chosen raw link e, including seam link in its cap faces. Root block has h=0, descendants all included, giving activity bound ≤ordinary primitive sum at x=.3. As before raw-link-rooted precursor sum <.032, uniform volume. Distinct support certificates overcount; restricted polymer library includes each actual connected support once. Every used raw link valence≥2, so E≤2F and
Σ_{S' incompatible S}|w(S')| exp(.07F'+.005F') ≤2F·.032=.064F<.07F.
Exact normalized hard-core connected log convergence per earlier tree-graph recursion, retained exp(.005 area) tilt, nonzero partition. All labels summed exactly within actual smooth-private/seam geometry. Elementary two-coupling marked derivative bounds follow same per-block dimension-four majorant and connected cluster area tilt; not full Wilson covariance or relative registered shear.

## 10. Remaining scope

This goes beyond arbitrary cactus to arbitrary count of theta biconnected modules, including any rank-two noncactus incidence graph in this seam certificate and higher rank assembled out of such modules. It does not cover 2-connected components with more complicated overlapping cycles (e.g. higher-degree cores, network of multiple theta paths sharing substantial portions), ordinary arity2 glue mixed freely, overlapping/non-elementary seam loops, or nonsmooth private block components. The rare-event seam path geometry and primitive rod exclusion are essential to the entropy margin. No arbitrary isotropic support, cutoff, periodic source normalization or continuum mass-gap proof. No PR.


## Geometry correction after independent audit (periodic rod overlaps)

The theta extension in this note is restricted to globally box-liftable supports: all primitive surfaces and their relative placements admit a common injective lift to the ordinary 4D cubic lattice, preserving raw-link/face incidences. In particular longitudinal rods on the same axis have ordinary intervals in the common lift. Merely requiring each primitive separately to have no periodic self-identification is NOT sufficient for §4's two-rod cap exclusion: same-axis periodic arcs may overlap in two separated intervals, potentially permitting two vertex-disjoint shared side caps. The proof and all constants are valid for regular boxes and globally box-liftable supports on tori; arbitrary winding mixed theta certificates are not claimed. An alternative domain restriction would require connected longitudinal overlap for every pertinent pair of rods (not developed here). The earlier pure rod bond-animal theorem's lateral arity argument only uses common side faces at one step and is independent of this theta two-cap exclusion. Any union using this theta library should apply the corrected scope.


## Improved periodic repair by exceptional long-rod channels (supersedes box-only restriction)

The independent auditor proposed a stronger fix retaining general even tori of longitudinal side lengths at least six, with each primitive rod faithfully embedded as an arc shorter than its period. Redefine T_R in §3 to include ONLY single-rod primitive paths of length m≤3; T−T_R now includes longer rods as well as long variable/perforated primitives. Two rods in different longitudinal axes still cannot share two end caps. For same-axis rods with overlapping circular intervals, if their overlap has two disconnected positive unit-step intervals then their union covers the circle, and m_1+m_2≥L+2≥8 (two occupied overlap steps). In particular two short m≤3 rods cannot have disconnected step overlap. For connected overlap, the box geometric argument in §4 applies to side-face common strips: two vertex-disjoint common lateral cap faces would force adjacent common precursor faces, impossible. Same-base common sidewall overlap likewise impossible; shared end-cap cases unchanged (two short arcs with the same two endpoints but on complementary arcs would together form a wrapped full line, and can share two end caps despite zero step overlap: see caveat in next paragraph).

There is one further periodic exception needing exclusion: two complementary rods with identical transverse base can share their TWO end cap locations and occupy disjoint arcs on the circle if m_1+m_2=L. For L≥8, m_i≤3 excludes this as well. Accordingly the simple universal repaired theorem below is for longitudinal periodic side lengths at least EIGHT (or boxes). If L=6, use short cutoff m≤2 instead; then extra exceptional row m≥3 is larger and not evaluated here. For L≥8, two short rods cannot share two caps by any of these periodic mechanisms.

Extra exceptional row from rods m≥4 at x=.3 is ≤5 Σ_{m≥4}max(4,2m)(4m−3).3^(4m)<.000003 (approx .0000022684271; same rational geometric tail). Thus in all path formulas replace e=.00001+qt²/(1−qt) by e=.000013+qt²/(1−qt). All other chosen constants unchanged. Exact rational re-evaluation gives e≈.001981012251; M3_new≈.0000225579691<.00003; M2_new≈.000982838945<.0011; H2≈.000962506902; z=(Hc+H2)/(2r²)+H3/(6r³)≈.01423078356; conservative effective radius (r+q_o)/(1−z)≈.2996417875<.3. Strict comparisons can be checked by cross multiplication of terminating rational inputs in §8. The tree/cactus/θ simultaneous majorant therefore survives this periodic repair without box-lifting requirement, at even longitudinal periods≥8 and faithfully embedded precursor rods. Any other primitive faithfully embedded regular smooth topology certificate is unchanged. No claim for degenerate short-period wrapping cases. This supersedes the previous box restriction at these periods.
