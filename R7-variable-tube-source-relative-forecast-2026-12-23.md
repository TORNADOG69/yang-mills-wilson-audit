# R7 variable smooth tubes and actual nested-source normalization

**PROVED in explicit restricted Wilson subcomplexes and locally annealed cap models, independently reviewed.** The dense-plus-tube signed gas and independence assumptions are stated separately. The stronger actual nested forecast theorem is for positive local tube factors, not the full signed Wilson expansion. Hidden correlated geometry can invalidate normalization even with every conditional source mean zero; the fixed-source obstruction is in the integrated cap-only model, not full isotropic Wilson or a raw-filtration counterexample. No continuum claim.

## A. Variable tube/cap linked sector
December 23, 2026. Broader restricted pure-fundamental signed hard-core polymer gas at 0≤β≤2.5. Uses audited .996^F fixed-support bound for the capped dense portions; smooth tube factors are integrated exactly instead of applying the coarse local envelope. Allows arbitrary per-layer connected polyomino cross-sections of at most seven cells, subject to smooth tube geometry. Not full lattice series, registered shear, or continuum mass-gap claim.

### A1. Exact cap insertion and character factorization

Given a pure-fundamental support S, suppose it has a certificate consisting of a capped dense support B and disjoint smooth tube blocks. Each open tube is a connected orientable smooth cubical annulus (genus zero, two boundaries) whose boundaries are two disjoint elementary square loops, with all other raw links private to that tube. Every cap is a distinct unit plaquette in B; the actual support S contains B with these cap plaquettes removed, plus the tube sidewall faces. Different tube interiors use disjoint raw links and do not overlap B except at the prescribed boundary loops; boundary loops may be required edge-disjoint for simplicity. There may be multiple tubes joining the same dense component or cycling among dense components. No need for the capped dense B to be link-connected. Independently allow closed smooth tube rings (genus one) or isolated capped smooth prisms (genus zero), private to their own component.

The normalized fundamental coefficient on every actual occupied plaquette is d_1 r_1(β_p)=2r_1(β_p), multiplying χ_1 of its holonomy. For a smooth annulus, exact interior Haar orthogonality yields
[∏_{p in annulus} r_1(β_p)] χ_1(C_1) χ_1(C_2),
because Euler χ=0 of the annulus gives d_1^0. This is a conditional amplitude on the two raw seam loops, no denominator approximation. Each boundary character is precisely equivalent to inserting its missing cap plaquette fundamental factor divided by its spectral coefficient. Give all such dummy caps the fixed coupling β*=5/2, r_*=r_1(β*)>.5 and <.508 (exact rational Bessel series checks as below). Thus with m open tubes,
w_S = w_B · ∏_{open tubes T} [(∏_{p∈T}r_1(β_p))/(2r_*)²].
Here w_B is the actual pure-fundamental Haar coefficient of B with dummy caps at β*, all its other couplings unchanged. This equality follows by independence of private interior links, then adding the cap χ_1 factors to the dense integral; signs are retained exactly. If closed tube rings or isolated capped prisms are present, their factors are ∏ r_1 and 4∏ r_1 respectively by their Euler characteristic. Since every actual coupling≤5/2, monotone r_1≤r_*<.508 and (2r_*)^{-2}<1, the absolute bound is
|w_S| ≤ .996^{|B|} ∏_{open/ring T} .508^{|T|} ∏_{capped T} 4 .508^{|T|}.
No loss per tube attachment; the two dummy cap coefficients are deliberately fixed at maximum coupling, and already included in the capped dense bound. Inhomogeneous β, including β=0, is covered; absent actual cap couplings do not affect the formula. For r_*>.5, check with Bessel series x=5/2: T_n=Σ_{k=0}^{10}(5/4)^{2k+n}/[k!(k+n)!], U_n=T_n+t_11/[1−25/(16·12·(n+12))]. Exact cross multiplication gives 2T_2>U_1, and U_2/T_1<.5072<.508 (also independently verified). Every constant is rationally certified.

This avoids the difficulty of a pointwise bound on conditional dense-body amplitudes: the extra boundary words are made into actual missing cap faces, and the prior integrated fixed-support estimate is applied to that exact augmented dense support. If a cap were already occupied in the actual support, χ_1² would appear instead, and this argument would not apply; the certificate excludes that case.

### A2. Exact cross-section entropy and arbitrary longitudinal variation

A variable tube is the boundary of a union of consecutive longitudinal 3D unit-cell slices P_i×[i,i+1], using one longitudinal coordinate axis and a fixed pair of transverse coordinate axes; the remaining fourth coordinate is fixed. Each P_i is any connected polyomino of one through seven unit cells in the transverse square lattice, containing a distinguished fixed base cell at the origin. Longitudinal shape choices may vary independently before imposing smoothness; retain only shapes for which the boundary is an actual smooth orientable cubical annulus (after removing the two unit-square caps), a capped sphere (for isolated finite prism), or a smooth closed genus-one ring in the wrapped case. For an open/capped tube, first and last layers are the base cell alone, so the cap loops are elementary squares. For tile crossings impose also base-only first and last slices of every sparse tile, to make inter-tile transitions unambiguous. Any pattern failing smooth nonbranching or the topology certificate is simply omitted. This is deliberately a sufficient family rather than all polycube shapes.

Each slice contributes at least its transverse perimeter p(P_i) sidewall plaquettes, all distinct by their longitudinal anchor. Transverse transition faces between different slices, end caps and any dense-collar extra step only increase area. Accordingly .508^{tube area}≤∏_i .508^{p(P_i)}. The following exact rooted polyomino counts by cell size n and perimeter p are obtained by exhaustive adjacency growth:
n=1: p4:1.
n=2: p6:4.
n=3: p8:18.
n=4: p8:4, p10:72.
n=5: p10:40, p12:275.
n=6: p10:12, p12:240, p14:1044.
n=7: p12:154, p14:1176, p16:3990.
These count literal coordinate sets containing the origin, not free shapes up to translation or rotation. Exact reproducible pseudocode: initialize S={(0,0)} as the single one-cell set; for each n, perimeter of a set is count of directed nearest-neighbor edges from its cells to complement; increment n,p table; form S_next as the set of sorted coordinate tuples obtained from each S by adding one absent nearest-neighbor cell, dedup exact tuples; continue through seven. Every rooted connected polyomino appears by growing a rooted spanning tree of its cell graph, no duplicates counted. Aggregating table across n≤7 gives
P(x)=x^4+4x^6+22x^8+124x^10+669x^12+2220x^14+3990x^16.
At x=.508=127/250, exact numerator/denominator with denominator 250^16 is
190955091871721042621632272297263722390 /
232830643653869628906250000000000000000,
which is <821/1000 (cross multiplication). Approximate .820145875. Hence the total per longitudinal-step entropy-weighted character envelope is below .821, even allowing all the listed seven-cell rooted shapes, not just a single optional protrusion. The next n=8 shapes alone have counts p12:48,p14:1072,p16:5416,p18:15264; adding them raises the polynomial value above 1.10 at .508. That is a limitation of independent per-slice perimeter-only summation, not a claim of actual divergence: transition faces may recover it.

### A3. Concrete mixed certificate and tile entropy

Use ℓ=8192 lattice tiles and the same anchor convention as the core/collar note; periodic side lengths divisible by ℓ. A polymer support is admitted if it is link-connected and has at least one certificate of the following restricted form.
- Dense tiles: capped support B contains all core plaquettes anchored in local coords 1,…,ℓ−2, arbitrary one-layer collar pattern. B is anchored only in dense tiles. Every dummy cap belongs to the collar of a dense tile and is removed in actual S.
- Sparse tiles: exactly the sidewalls and transverse transition faces of one variable tube crossing the whole tile along a straight coordinate axis, or an isolated fully capped variable prism of longitudinal length ℓ−2 lying wholly in that tile. The per-slice shape is as in §2, with distinguished base positioned at least seven transverse cells away from tile boundary so all plaquettes remain inside transversely. Sparse crossing tiles belonging to a tube form a straight run with the same axis, transverse plane and base origin, and the tube ends at adjacent dense tiles or wraps periodically with no dense endpoint. Impose first/last slices unit base, including every tile boundary. For a run along the positive axis, lower end cap is one layer inside the adjacent lower dense tile (local longitudinal coord ℓ−1), followed by one extra straight unit sidewall step in that dense collar before the sparse run starts; upper end cap is at the first plane of the upper dense tile (coord 0). Those cap plaquettes are distinct, fixed by run geometry, and belong to B. Extra lower-collar tube faces are entirely prescribed by run geometry, not free additional patterns. The final actual tube must be smooth with private raw interior edges and only the prescribed cap-loop overlaps with B. Other tubes and isolated prisms have disjoint private edge sets. Actual S is reconstructed by removing these prescribed caps from B and adding all tube faces.
- A dense tile can adjoin other dense tiles or any number of admissible tube ports, subject to the no-private-overlap certificate. A candidate certificate whose actual S fails link-connectivity is not counted as a polymer. Multiple certificates for the same S only overcount the upper bound. A sparse tile pattern determines its selected tube geometry including axis/plane/base; consecutive sparse tile matches and validity can be ignored in entropy bounds, but in reconstruction the straight run endpoints and caps are deterministic from the tile labels and matched geometry. No additional free endpoint choices.

The capped dense tile sum is the prior ≤exp(−100): at most 2^{6(ℓ⁴−(ℓ−2)^4)} collar patterns times .996^{6(ℓ−2)^4}. For sparse crossing tile, at most 12ℓ³ choices of longitudinal axis, transverse pair and base position; summing all longitudinal shape choices weighted by actual character area gives at most 12ℓ³ (.821)^ℓ. For isolated capped variable prism in one tile, the factor4 from Euler and at most 12ℓ³ placements gives ≤48ℓ³ (.821)^{ℓ−2}. Hence total two sparse options <60ℓ³ (.821)^{ℓ−2}. Since 60<2^6, ℓ³=2^39 and ln2<.7, and ln(.821)≤−.179, this is at most exp(45·.7−.179(8190)) <exp(−100). Wrapped tube rings need no factor4 and fit the crossing bound. Open tubes have no endpoint constant loss by §1; extra dense-collar steps only suppress. Every certificate reconstructs an admissible actual S, with coefficient bounded by the product of the capped dense and sparse tile accounting above; counting every possible tilewise choice, even unmatched and invalid ones, is an upper bound. Thus for prescribed connected active tile set of N tiles, absolute sum over the admitted polymers is <exp(−99N), uniformly at every coupling≤2.5. Notice that actual S and capped B have same dense tile labels (core unchanged), and sparse run faces all occupy their assigned sparse tiles, so this is the same physical tile support used for incompatibility.

The previous deterministic straight-tube dense parity construction is retained by choosing all slices to be the base cell. In addition the isolated capped prism choices have actual nonzero smooth Haar coefficient 4∏r_1. The arbitrary branching dense bodies with tubes may have zero Haar weights; this does not affect absolute convergence and is not asserted otherwise.

### A4. Connected normalized gas and elementary coupling derivatives

As before tile support of each link-connected polymer is connected in the ≤80-neighbor Chebyshev tile graph. Rooted N-tile animal count ≤80^{2(N−1)}. Incompatibility is shared raw link, so an incompatible polymer has some tile in the inclusive 81-neighborhood of the other polymer's tile set. Consequently
Σ_{γ:t∈Tγ}|wγ| exp(2|Tγ|) ≤ exp(−97)/(1−6400 exp(−97)) <2^(-96),
and Σ_{η∼γ}|wη| exp(2|Tη|) ≤81·2^(-96)|Tγ| < |Tγ|.
The prior self-contained connected polymer proof (Kruskal tree-graph partition of connected graphs, rooted exponential tree recursion) applies verbatim, with strict slack: this enlarged signed restricted gas has nonzero normalization and an absolutely convergent linked logarithm, including retained exp(total tile count) tilt. It is also an absolute linked subseries of the original formal pure-fundamental polymer expansion; mixed clusters with other polymers are NOT controlled. No new positive-density full-lattice conclusion.

For distinct actual plaquette coupling marks β_p,β_q∈[1,2.5], the actual pure-fundamental support coefficient's derivative is still exactly multiplication by r'_1/r_1 on occupied marked faces (dummy caps in the proof are fixed and do not insert marks). This ratio≤5. The earlier exp(L_c)-tilted rooted cluster argument therefore gives mixed linked derivative absolute sum ≤75·2^(-96) exp(−(d_tile(p,q)+1)/2). This is an elementary two-coupling connected response of the restricted gas and the all-admitted contribution to the formal original series, not full Wilson normalized covariance or registered filtered shear.

### A5. Remaining gap and next concrete improvement

This expands sparse geometry substantially: each longitudinal slice can be any rooted connected polyomino up to seven cells, including arbitrary longitudinal changes and multi-cell bumps, with smoothness and cap topology certification. Dense cores with arbitrary collars can be connected by these tubes, exact cap insertion preserving actual integrated character factors. The original coarse local .996·.92 entropy obstruction is bypassed in this lane using exact smooth character spectral r_1 area suppression. Not covered are sparse tubes that bend across tiles, broad cross-sections of arbitrary size, multiple tubes in one sparse tile, smooth regions with non-elementary seam loops requiring other cap fillings, and dense/sparse bodies with branched raw links inside the tube or overlapping private edges. To enlarge beyond seven-cell slices, use the transition cost |P_i symmetric-difference P_{i+1}| (transverse plaquettes at slice interface) instead of dropping it: transfer kernel on rooted shapes weighted by r^{(p(P)+p(Q))/2+|P△Q|}. A rigorous spectral norm <1 on larger shape spaces would replace the crude per-slice independent entropy, and potentially include bending via a larger finite state space. No full series or continuum proof.


## B. Improved transition bound through 12-cell rooted cross-sections
December 23, 2026. Extension of the exact mixed character tube lane. Broader restricted normalized pure-fundamental subseries only.

### B1. Actual longitudinal face cost

Let P_i be the rooted connected square-lattice polyomino cross-section of longitudinal slice i, in a fixed transverse plane, all containing the same origin cell. Define p(P) as its ordinary grid perimeter (including any hole edge boundaries), and d(P,Q)=|P symmetric-difference Q|. The boundary of the union of longitudinal prisms has exactly p(P_i) side faces per slice and exactly d(P_i,P_{i+1}) transverse faces at each interior slice transition. We retain only actual smooth orientable annular/capped/ring tubes of the certified topology as in the prior mixed-cap note; all invalid shapes and transitions may be overcounted in a nonnegative absolute bound. End caps contribute nonnegative extra area; ignore them in the bound. r=r1 max envelope=127/250=.508. The shape sequence weight is bounded by
∏_{i=1}^L r^{p(P_i)} ∏_{i=1}^{L−1} r^{d(P_i,P_{i+1})}
= h(P_1) [∏_{i=1}^{L−1} K(P_i,P_{i+1})] h(P_L),
where h(P)=r^{p(P)/2} and K(P,Q)=r^{(p(P)+p(Q))/2+d(P,Q)} is real symmetric positive-entry. All shapes of size at most N are finite because rooted and connected. This includes shapes with holes as an upper bound, not as automatically smooth admissible cross-sections.

### B2. Containment-refined Schur bound (new)

The Schur row with positive potential h is
(Kh)(P)/h(P) = Σ_Q r^{p(Q)+d(P,Q)}.
Let s=|P|, S_n=Σ_{|Q|=n} r^{p(Q)} and m_n=minimum perimeter of size-n rooted connected polyomino. Trivial size-only bound replaces d by |s−n|. Improve by splitting containment: if neither P⊂Q nor Q⊂P, then d(P,Q)≥|s−n|+2. The exceptional containment weighted count has uniform bound
Σ_{|Q|=n, containment} r^{p(Q)} ≤ min(S_n, C(s,n) r^{m_n}),
where
C(s,n)=binom(s−1,n−1) if n<s,
C(s,s)=1,
C(s,n)=∏_{j=s}^{n−1}(2j+2) if n>s.
Indeed a rooted subset Q of P contains the common origin, giving the binomial bound (connectivity ignored). Equal size containment means Q=P. Any connected superset Q of P can be generated by repeatedly adding an adjacent cell of Q\P (root spanning expansion from the connected P). A connected size-j polyomino has at least j−1 internal shared sides, so perimeter≤4j−2(j−1)=2j+2, and at most that many adjacent outside cell choices. The product over additions is an overcount and hence safe. Since r<1 the maximal weight per exceptional shape is r^{m_n}.

Consequently for every shape of size s, regardless of its geometry,
(Kh)(P)/h(P) ≤ U_s,
U_s=Σ_{n=1}^N r^{|s−n|} [r² S_n + (1−r²) min(S_n,C(s,n)r^{m_n})].
This makes the large same-size population much less costly: only the one identical shape has zero transition cost, not the whole area sector. The bound does not rely on approximate intersection statistics.

### B3. Exact enumeration through 12 cells and reproducible rational check

Translation-canonical enumeration (do NOT quotient rotations/reflections) gives fixed shape counts; multiply each by n for rooted shapes containing the distinguished origin. Each translation class has exactly n distinct placements containing origin, no finite shape has a nonzero translation stabilizer. Exact perimeter table for rooted shapes:
n1: 4:1
n2: 6:4
n3: 8:18
n4: 8:4, 10:72
n5: 10:40, 12:275
n6: 10:12, 12:240, 14:1044
n7: 12:154, 14:1176, 16:3990
n8: 12:48, 14:1072, 16:5416, 18:15264
n9: 12:9, 14:648, 16:5904, 18:24372, 20:58257
n10: 14:300, 16:4820, 18:30080, 20:107240, 22:222020
n11: 14:88, 16:3410, 18:28556, 20:148016, 22:462132, 24:845746
n12: 14:24, 16:1812, 18:25032, 20:156408, 22:704904, 24:1961928, 26:3220224.
Fixed shape totals n1..12: [1,2,6,19,63,216,760,2725,9910,36446,135268,505861]. Computed exactly with a 16×16 BigInt bitboard. Pseudocode (directly replayable JS with BigInt):
- S={1n}; row=(1n<<16n)-1n; col=Σ_{i=0}^{15}1n<<(16i).
- For each shape x∈S size n, set p=4n−2(popcount(x & (x<<1n))+popcount(x & (x<<16n))); increment table[n,p] by n.
- For next size, shift shape a=x<<17n so it has one empty row/column margin. Set b=((a<<1n)|(a>>1n)|(a<<16n)|(a>>16n)) & ~a. For each lowbit z=b & -b, candidate y=a|z; if !(y&row) shift y right 16; if !(y&col) shift y right 1. Insert into next BigInt Set; remove z from b. Translation normalization makes min row and column zero. All widths/heights ≤12 here, no bit row wrap.
- Repeat to n12. Every connected polyomino can be grown by adding a neighbor, so enumeration exhaustive; exact set dedup. Popcount by repeatedly x&=x−1n.
The table agrees with the earlier independent rooted enumeration through n9.

Exact rational row verification at N=12, r=127/250:
Represent S_n on denominator 250^26 (all p≤26), with numerator s_n=Σ_p count(n,p)127^p 250^(26−p). Let c_n(s)=min(s_n,C(s,n)127^m_n 250^(26−m_n)). Then row U_s has numerator on common denominator 250^40
z_s=Σ_n [127² s_n + (250²−127²)c_n(s)]·127^{|s−n|}·250^{40−28−|s−n|}.
All exponents nonnegative. Exact BigInt cross multiplications verified 5 z_s < 2·250^40 for every s=1,…,12. Descriptive row approximations:
[.159337812,.158078948,.176099707,.202834357,.223865609,.268918111,.321383938,.361154242,.392819592,.371453901,.398118159,.374291332].
Thus uniform U_s<2/5, with best worst row at s=11. Also Σ_n S_n≈3.448267385<4 (exact check on denominator 250^26). All conclusions use the rational inequalities, not floating approximations.

By symmetric Schur test, ||K||_{2→2}≤2/5. A self-contained proof is |Σ_{P,Q}K_{PQ} f_P f_Q| ≤ Σ_{P,Q}K_{PQ}(f_P² h_Q/h_P + f_Q² h_P/h_Q)/2 ≤ (2/5)Σ_P f_P², using symmetry. Consequently
Σ_{P_1,…,P_L} ∏ r^{p(P_i)} ∏ r^{d(P_i,P_{i+1})}
= h^T K^{L−1} h ≤4(2/5)^{L−1}.
The bound permits every rooted connected shape up to 12 cells, and all transitions, before restricting to actual smooth tubes. The much smaller entropy rate is due to actual transverse face area.

### B4. Extension of restricted mixed normalized linked gas

Use precisely the prior capped dense support and private smooth tube certificate, now allowing each transverse slice up to 12 rooted connected cells rather than seven. Increase transverse base margin from seven to twelve so no shape exits the tile. A sparse crossing tile of length ℓ=8192 has at most 12ℓ³ axis/plane/base placements and weighted shape-sequence sum ≤4(.4)^{ℓ−1}. A capped isolated prism of length ℓ−2 similarly ≤4(.4)^{ℓ−3} times its Euler factor4. First/last slices base-only and topology admissibility only reduce these bounds. Between tiles enforce base-only slices as before, hence transition areas are internal to tiles; even dropping extra intertile/dense-collar faces is safe. For wrapped rings, dropping the last-to-first transition also enlarges the bound. Combined sparse tile weight ≤240ℓ³ (.4)^{ℓ−3} < exp(−100), e.g. 240ℓ³<2^47 and ln(.4)≤−.6. Dense capped support coefficient bound and exact cap insertion (dummy β*=2.5) unchanged. Thus per tile combined dense/sparse weight <exp(−99) and the prior rooted-animal, connected logarithm nonzero normalization, and marked derivative estimates all continue unchanged. Actual smooth tube coefficients rather than coarse local support weights are essential; this bound is not a new assertion for unsmooth or arbitrary high-valence surfaces.

### B5. Next target / precise limitation

There is now quantitative room even at 12-cell cross-sections: the coarse size-only weighted matrix would already fail around n11, but actual containment cost yields <.4. One can extend to larger n by canonical enumeration or refine further by allowing overlap deficit one, two, etc., counting near-containment shapes via deletions/additions. No all-size convergence proved. The sum S_n grows with n because the perimeter-only entropy eventually exceeds the r cost; a size-only truncation or fixed r² correction cannot automatically handle arbitrarily large cross-sections. Need geometric control of full symmetric-difference transition convolution, not just generic shape-counts. Bending, multiple tubes per tile, and dense interconnections outside the restricted private-seam certificates remain open. No full Wilson or continuum claim.


## C. Exact normalized source forecasts and hidden geometry counterexamples

Status: proved restricted actual Wilson subcomplex/fugacity model. Exact normalization uses the same joint Gibbs measure for all forecasts. Arbitrary rooted fixed polynomials and even arbitrary L² source functions contained inside the near separator, with no replacement by elementary traces. Tensorized multiple independent rings permit arbitrarily many source positions and arbitrary cross-ring polynomial products. This is not a decomposition of the full isotropic Wilson lattice, nor an identification of the registered #64 source with a source in this restricted subcomplex. No continuum mass gap claim; no repo writes.

### C1. Actual local annealed annulus gas

Use the normalized SU(2) Wilson plaquette weight Wβ with coefficients r_n(β)=I_{n+1}(β)/I_1(β), d_n=n+1. Actual smooth quadrangulated orientable annulus of area A, edge-disjoint from all other blocks except its disjoint simple boundary seams, integrated over private raw links, has exact positive kernel on full cap states x,y
 Q_A(x,y)=1+Σ_{n≥1} r_n^A χ_n(H_x)χ_n(H_y).
For nonconstant face β_p replace r_n^A by product over faces. Boundary seam state may be the entire tuple of raw links; H is its ordered holonomy. Distinct seams have disjoint raw links. Character kernel is insensitive to gauge frame. At β_p≤2.5, b_A=Σ_{n≥1}d_n² r_n(2.5)^A, |Q_A−1|≤b_A. Prior exact coefficient estimates give b_4<.284, r_1<.508; hence b_A≤b_4(.508)^(A−4) for A≥4 by monotonic Bessel ratio r_n≤r_1^n. All statements below require regular disjoint private interiors for every candidate local geometry.

At each edge e of a finite cap graph choose a local geometry ω_e, with independent nonnegative fugacity law ν_e before Gibbs reweighting, consisting of N_e≤M parallel annuli (possibly zero), each area ≥A_e≥4. Finitely many choices suffice; one can also integrate over countable choices provided ν probability and kernels uniformly bounded. For different graph edges require disjoint candidate raw interior link sets, including all possible alternatives. Put Haar measure on union, unused links integrate to 1. Any factors from unnormalized raw Wilson weights depending only on local geometry can be absorbed in its fugacity. Include arbitrary fixed positive unary cap weights and local positive root/exterior blocks as described below. The exact annealed marginal after integrating private links and local geometries is a positive cap model with independent edge factors
 K_e(x,y)=∫ ∏_{r≤N_e(ω)} Q_{A_r(ω)}(x,y) ν_e(dω).
The posterior geometries generally are NOT independent marginally; their conditional factorization given cap states is already included exactly. This construction is an actual Wilson action for each chosen subcomplex and its local geometry mixture, not a claimed rewriting of full Wilson.

Pointwise (1−b_{A_e})^M≤K_e≤(1+b_{A_e})^M, so its cross-ratio sup D_e=max K(x,y)K(x',y')/[K(x,y')K(x',y)] satisfies
 D_e≤[(1+b)/(1−b)]^(2M).
Consequently under ANY positive downstream weight w(y), the two conditional laws proportional to K_e(x,y)w(y) and K_e(x',y)w(y) have TV≤θ_e=(√D_e−1)/(√D_e+1)≤tanh(M arctanh b_{A_e}). This is the sharp TV likelihood-ratio inequality using ratio range (not absolute density ratio). If certain geometry choices are forbidden it remains valid as long as constraints are local within an edge and reflected in ν_e; global shared occupancy not covered.

For each finite uniform M there exists γ_M>0 such that θ_e≤exp(−γ_M A_e) uniformly A_e≥4. Indeed θ_e≤M b_A≤M b_4(.508)^(A−4) by tanh subadditivity, so for large A threshold A0 gives ≤(.508)^(A/2); finitely bounded smaller A use θ_4<1 and exponent −log θ_4/A0. This does not give γ_M uniform as M→∞.

### C2. Actual bridge through two side tubes in a periodic cap ring

Take a ring whose near separator consists of two cap states X=(x_L,x_R), whose farther separator is Y=(y_L,y_R), disjoint. Source inside near arc. The two intervening side paths are edge-disjoint, interiors separate from source and exterior. Each side has local variable-tube factors as above. Positive unary weights along each side arbitrary. The integrated source-side and exterior-side blocks can themselves induce arbitrary positive joint potentials H_N(X), H_F(Y); no cap-local factorization is needed for those two potentials. Their private interiors and latent variables must disjointly attach only to their own boundary cap states. Thus the exact joint marginal factors as
 p(X,Y) ∝ H_N(X) H_F(Y) L(x_L,y_L) R(x_R,y_R),
with L,R path-integrated kernels. H_N,H_F need only be integrable positive and normalized total mass finite; one may absorb product unary measures into them.

For any path and any positive terminal weight, its conditional endpoint law as a function of initial pin has TV contraction bounded by τ=∏_{e∈path} θ_e≤exp(−γ_M Σ A_e). Proof: the path with arbitrary terminal weight, conditioned initial pin, is an inhomogeneous Markov chain; each edge transition is K_e(s,t) times a downstream partition/terminal weight depending only on t. Its Dobrushin TV coefficient ≤θ_e exactly as in §1. Compose transitions. No invertibility or positive character sign beyond positive integrated factors is needed. Reverse direction has same bound.

For pinned X, compare Y joint marginals when x_L changes and x_R fixed. The conditional Y_R|Y_L remains identical; the marginal Y_L contains terminal weight ∫ H_F(y_L,y_R) R(x_R,y_R)dy_R. The path TV bound therefore gives ≤τ_L for the joint change. Analogous change of x_R gives ≤τ_R. Telescoping two pins, and reversing roles with H_N, gives bidirectional joint TV coefficients
 Δ(X,Y), Δ(Y,X)≤ρ=min(1,τ_L+τ_R).
This is independent of the two arbitrary root/exterior potentials. In particular ρ≤min(1,2 exp(−γ_M D)), D=min of the two accumulated side areas, if both sides long. A single chain separator has only one path and no factor2.

Upgrade to normalized maximal correlation: conditional operator S:L²(p_Y)→L²(p_X), adjoint reverse; both preserve constants and mean-zero. Joint density relative product marginals uniformly bounded at any finite graph because X,Y interaction factors L,R have strictly positive finite upper/lower ratios (integrating path K_e under unary weights preserves a finite ratio; any side unary factors can be absorbed into H_N,H_F). Thus S Hilbert-Schmidt and nonzero eigenfunctions of S*S bounded since S,S* map L²→L∞. Both operators contract oscillation by respective joint TV coefficient, so on centered subspaces any top eigenvalue λ of S*S satisfies λ≤Δ(X,Y)Δ(Y,X)≤ρ². Hence
 |Cov(f(X),g(Y))|≤ρ sqrt(Var f Var g)
for arbitrary actual L² functions, even with complicated coupled root/exterior cap weights. This step uses the exact same period measure; finite bounded density ratio needed for compactness does not enter final constant.

### C3. Exact nested forecast norm ratio for arbitrary actual polynomial

Let P be any real L² source measurable in the near arc plus its boundary, with all raw links and local geometry choices inside it allowed. This includes any fixed rooted gauge-invariant matrix-entry/conjugate polynomial, repeated paths, multi-trace products, arbitrary signed linear combinations and time-filtered source whose whole stencil lies inside. No nontriviality or favorable character coefficients assumed. Center by actual mean P0=P−E P. Let N be σ-field of full exterior of near arc including near cap raw states X; F the σ-field exterior of farther arc including Y. F⊂N. By exact conditional factorization, E[P0|N]=h_N(X), E[P0|F]=h_F(Y). The two exterior σ-fields may include local latent geometry and raw links; private variables are conditionally independent of source given separating caps. The transition from near to far needs no approximation:
 h_F(Y)=E[h_N(X)|F]=E[h_N(X)|Y].
The first equality is nested conditional expectation; second follows same separator independence (X lies inside far arc). If an actual boundary state includes full raw seam variables, use that state throughout; character kernel bounds hold pointwise on it. If gauge quotient to holonomy class is valid, projection down can only reduce norm; no assumption of source class-locality needed.

The maximal-correlation theorem now gives
 **||h_F||² ≤ ρ² ||h_N||².**
This is a genuine source-relative denominator, not a Haar norm or local bare variance proxy. It holds even if h_N is extremely small by exact cancellations, or identically zero. If a source polynomial is expressed in fixed basis Φ_λ and Ψ maps coefficient vector to actual near forecast, then C^*G_F C≤ρ² C^*G_N C for ALL coefficients. Thus G_F≤ρ²G_N in Loewner order on the finite source Gram (or infinite span) without any lower eigenvalue estimate. The same statement holds for every stencil in that support geometry, rather than a substitution of one elementary trace. It is a proof for this model, not the full #64/#210 registered geometry.

For same-period physical bridge requiring the usual nested forecast loss, this suffices in any restricted family with D→∞ and γ_M uniform in β≤2.5. If further normalization comparing forecasts in distinct period measures is required, this theorem alone does not provide it. The bound is not a continuum statement at β→∞ or for a full isotropic coupled transverse slice.

### C4. Volume-free tensorization over arbitrary independent tube rings

Now take any number K of independent cap rings (or chains) as in §2, including locally annealed geometry, with each near/far pair X_i,Y_i and ρ_i≤ρ*. The full Wilson subcomplex is their disjoint union (sharing only inactive gauge-neutral vertices is harmless if raw link actions disjoint), so pair law ∏_i p_i(X_i,Y_i). The source P may be any polynomial in raw variables from all near arcs, including products and arbitrary extensive signed sums. It is NOT required to be additive or disjoint-support by its algebraic terms. Source insertion does not change underlying square-integrable Gibbs law.

The joint conditional operator is tensor product ⊗_i S_i. Each L²(p_i) splits constants ⊕ centered, both invariant under S_i and S_i*. Orthogonal tensor decomposition indexed by subsets J of nonconstant factors gives operator norm ≤∏_{i∈J}ρ_i on that sector. Overall centered space excludes empty J, hence maximal correlation ≤max_iρ_i≤ρ*. This avoids any loss in K or support cardinality, even for arbitrary nonlinear source couplings across rings. Apply §3 to full collection:
 **||h_far||² ≤ (ρ*)² ||h_near||²**, no transverse-volume/support coefficient loss.
This is stronger than the prior additive disjoint-block estimate, but independence of rings is essential. Interaction coupling rings through arbitrary common root or exterior potentials destroys this tensor factorization (though each single ring theorem permits arbitrary own endpoint joint weights). No assertion that the interacting four-dimensional slice admits such a factorization.

### C5. Global geometry occupancy can generate a true neutral connected floor even with exact reflection symmetry

An explicit positive annealed Wilson subcomplex counterexample shows why one cannot simply average conditional near/far contraction over arbitrary random shared geometry. Take cap pairs a,b with a physical smooth annulus Q_A and a second private parallel detour Q_B (B≥4). At fixed one sheet, integrate other cap Haar: marginal x Haar, Eχ_2(H_x)=0. At double sheet the joint density is Q_A(x,y)Q_B(x,y)/Z, Haar on caps. Orthogonality gives Z=Σ_{n≥0} r_n^(A+B)>1. Fusion χ_n²=Σ_{k=0}^n χ_{2k} gives
 m=Eχ_2(H_x)=(Z−1)/Z>0,
exact same for either cap. This is the actual previously verified double-annulus local neutral occupancy effect, not a toy random variable.

Place two copies (labeled + and −) of such cap-pair blocks in a source region, and two in a distant region, all with disjoint raw links and no intervening interactions. Assign a single global binary geometry C∈{+1,−1}: if C=+ then in BOTH regions the + block has two sheets, − block one; if C=− reverse. Leave all other couplings zero. Priors choose 1/2 each: both configurations have identical Z product, so actual posterior C remains fair exactly. This is an actual positive fugacity mixture over Wilson subcomplexes despite failing the local-independent geometry hypothesis. Reflection swapping + and − in every region preserves full measure and changes C sign.

Let F=χ_2(H_{x,+})−χ_2(H_{x,−}) in first region, G analog in far region. Both are bounded gauge-invariant rooted trace polynomials, reflection-odd under the chosen region reflection, and globally centered. Given C, regions independent, with E[F|C]=m C and E[G|C]=m C. Therefore
 **Cov(F,G)=m²>0**
independent physical separation; normalization variances finite positive ≤36 each. This is true connected covariance, not an uncentered background. Even exact global source parity and complete conditional disconnection fail to control the occupancy mean. One can also take F directly as a source in a region whose near forecast is F itself (raw cap source accessible); nonzero distant forecast follows via covariance with G and Cauchy-Schwarz. If geometry C is observed in far exterior, its projection yields at least m²; if hidden, G already detects it.

The law of total covariance isolates the missing term:
 Cov(F,G)=E Cov(F,G|ω)+Cov(E[F|ω],E[G|ω]).
If all individual conditional geometries are reflection invariant and source odd under a symmetry preserving each geometry then conditional means vanish; this is a legitimate repair but not ensured by global symmetry of the annealed law. Similarly, if h_N,h_F are defined with ω in both σ-fields, a pointwise conditional centered contraction plus control of the conditional mean component suffices on average; dropping ω changes the conditional spaces and needs a new proof. The source in §5 is not asserted to equal the registered #64 polynomial; it is an exact neutral polynomial obstruction to an unrestricted mixture argument.

### C6. Scope and next test

The positive result closes source-relative normalization in a nontrivial actual variable-tube family for arbitrary rooted polynomial, no trace coefficient loss, including exact nonlinear multiring smear and nested conditional projection. No estimate of `G_N^{-1}` is necessary. The obstruction shows why conditional geometry contraction by itself doesn't survive full annealing; must either integrate a local factorized tube gas before applying mixing (as §1) or prove conditional source mean and occupancy long-range covariance controlled. Full Wilson branched and intersecting plaquettes do not currently have such an independent local tube decomposition. The actual registered abstract stencil #64 and #210 physical bridge geometry, weak-coupling/cutoff and period uniformity remain open. Next useful extension: source-linked tube decomposition with local occupancy constraints producing a bounded junction factor influence; test whether exact positive representation-geometric partition contains global occupancy sectors with nonzero reflection-odd conditional means, and quantify their source-specific contribution rather than requiring unconditional geometric percolation.

### C7. Stronger hidden-geometry obstruction: conditional means zero EACH geometry, still no relative contraction

This second exact positive local Wilson tube motif concerns the cap-observation filtration (private tube interiors integrated and global geometry label hidden). It avoids the conditional-mean issue in §5 and instead isolates the missing near-forecast normalization.

Take six disjoint square cap loops S1,S2,X1,X2,Y1,Y2, with independent Haar cap states before tube actions. Given a global fair choice C=+ or −, select four private annuli, two from S to X of equal fixed area A and two from X to Y of equal growing area B. For C=+, both matchings straight (1→1,2→2); for C=−, both matchings crossed (1→2,2→1). Every chosen geometry consists of two disconnected annulus chains. The construction applies to any embedded smooth annuli meeting only along intended seams; the formulas use only areas and disjoint private interiors. Such a selected subcomplex can be made by transporting square loops along separate paths transverse to their plane, choosing alternative matchings and equal-area padding; no simultaneously overlapping alternatives need be active. Equivalently use the exact integrated annulus cap model with these four factors for each C. Global choice correlates two otherwise local edge layouts and is not the independent gas in §1. All Wilson weights are ordinary positive untwisted; no sign of coupling is altered. Each chosen normalized partition is 1 (integrate leaves), so C posterior prior remains fair. Full law invariant under simultaneously swapping labels 1 and 2 on all three pairs; each fixed geometry also invariant under this symmetry.

Set the ACTUAL fixed gauge-invariant rooted polynomial P=χ_1(H_{S1})−χ_1(H_{S2}), with no C-dependent definition. Let f(X)=χ_1(X1)−χ_1(X2), g(Y)=χ_1(Y1)−χ_1(Y2), α=r_1^A, ε=r_1^B. Near σ-field N=σ(X,Y), far F=σ(Y); C is hidden in both. These cap-only nested observations are the ones after private interior integration; this counterexample is not a claim about observing all original raw exterior links, which could reveal more about geometry.

Given C, X and Y each have product Haar marginal and E[P|C]=0 exactly. Character convolution along selected first matching gives h_N^C=E[P|X,Y,C]=C α f(X). Because two crossings cancel, both paths S_i→Y_i have the same labels for BOTH C, so h_F^C=E[P|Y,C]=α ε g(Y). Thus for EACH geometry,
 ||h_F^C||²/||h_N^C||²=ε²→0.

The actual near posterior of C at fixed X,Y is proportional to
 K_+=Q_B(X1,Y1)Q_B(X2,Y2),
 K_−=Q_B(X1,Y2)Q_B(X2,Y1).
The first pair of tubes integrated S states contributes 1, so no other C weighting. Hence actual unaugmented forecasts are
 h_N=α f(X)(K_+−K_−)/(K_++K_−),
 h_F=α ε g(Y) exactly (same irrespective C).
Their exact joint cap-observation density is (K_++K_−)/2 with respect to product Haar on X1,X2,Y1,Y2. At any fixed β>0 bounded (in particular β≤2.5), monotone Bessel ratios and r_1<1 give uniformly
 Q_B(x,y)=1+ε χ_1(x)χ_1(y)+O(ε²).
Consequently K_+−K_−=ε f(X)g(Y)+O(ε²), K_++K_−=2+O(ε), and
 h_N/(α ε)→f(X)² g(Y)/2 uniformly while actual observation density→1 uniformly. Haar character moments Eχ_1=0, Eχ_1²=1 and Eχ_1⁴=2 (χ_1²=1+χ_2), hence E f⁴=2·2+6·1=10 and E g²=2. It follows
 ||h_N||²/(α² ε²)→5,
 ||h_F||²/(α² ε²)=2,
 **actual relative ratio → 2/5 >0 although each conditional relative ratio →0.**

All source means vanish, including conditionally C. The lost near forecast is a signed geometry cancellation, not a nonzero conditional mean or trace background. The unconditional relative contraction does not inherit the conditional exponential rate. This example does not preclude some fixed q<1 (its limit is 0.4) and does not refute a physical Wilson gap; it specifically disproves naive transfer of conditional exponential contraction to hidden-geometry source normalization even when all conditional source means vanish. The actual source is a fixed reflection-odd contractible trace polynomial, not the registered #64 shear. C correlation and cap-only observation scope are essential and stated explicitly.

Exact general repair inequality: for any latent Ω, N⊃F nested, define centered P, f=E[P|N∨Ω], h=E[P|N], m=E[P|Ω]. If each conditional geometry has centered relative contraction factor ρ², then
 ||E[P|F]||² ≤ ||E[P|F∨Ω]||² ≤ ρ²||f||²+(1−ρ²)||m||²
 =ρ²(||h||²+||f−h||²)+(1−ρ²)||m||².
All norms actual joint law; last equality tower/orthogonality. To transfer a useful actual bound need control BOTH conditional mean term and hidden-geometry near variance defect relative to actual near ||h||². In this motif m=0, but ||f||²=2α² and ||h||²≈5α² ε², so amplification defeats conditional ε². The independent local factor integration theorem §§1–4 avoids the defect entirely by operating on correct marginal before taking forecasts.


#### C7b. SAME fixed degree-one trace-difference source and growing hidden matching choice: actual ratio tends ONE

A stronger growing-slice counterexample removes the source-degree dependence of §7a. Keep source pair S1,S2 and far pair Y1,Y2 fixed. Near observation now contains m disjoint possible cap pairs X_i=(X_{i1},X_{i2}), i=1,...,m. A single global geometry chooses (I,C) uniformly from [m]×{+,-}. It activates ONLY the four annuli of §7 using near pair X_I; the other m−1 near pairs are isolated Haar. The first annuli have common area A_m (may grow with m to reach the candidate locations); the second common area B=B_m. For both signs use matching twice as before. For an actual union of candidate annulus subcomplexes, alternatives need only have disjoint private interiors WITHIN each selected configuration, not between different choices. Inactive raw links integrate to 1. One can choose separated caps and route square-loop annuli along paths in their normal plane, padding lengths equally for all admissible choices; fixed-area A_m is not required. Alternatively the exact integrated cap model suffices for the claimed cap-observation obstruction. Each selected configuration partitions to 1 exactly, so global choice remains uniform. It is not a local independent fugacity gas. Reflection simultaneously exchanges the two members of every pair; each conditional source mean zero exactly.

Use the SAME fixed source P=χ_1(S1)−χ_1(S2) for every m,B. Set f_i=χ_1(X_{i1})−χ_1(X_{i2}), g=χ_1(Y1)−χ_1(Y2), α_m=r_1^{A_m}, ε=r_1^B. Near observation N=σ(X_1,...,X_m,Y), far F=σ(Y), hidden (I,C). Given any chosen geometry, h_N^{I,C}=C α_m f_I, h_F^{I,C}=α_m ε g, so centered conditional ratio =ε². Define K_{i,+},K_{i,-} as straight/crossed second-annulus products for pair X_i to Y. Actual cap observation density wrt product Haar is Σ_i(K_{i,+}+K_{i,-})/(2m); posterior weights proportional K. Hence exactly
 h_N=α_m Σ_i f_i(K_{i,+}−K_{i,-}) / Σ_i(K_{i,+}+K_{i,-}),
 h_F=α_m ε g.

Uniform in all configurations and m, K_{i,+}−K_{i,-}=ε f_i g+O(ε²), K_{i,+}+K_{i,-}=2+O(ε), with finite constants since character bounds uniform and β fixed. After summing and dividing, for all m
 h_N/(α_m ε) = [g/(2m)] Σ_i f_i²+O(ε),
 cap observation density=1+O(ε),
where errors uniform independent m and α_m. The leading function is uniformly bounded because |f_i|≤4, |g|≤4. Product Haar has independent f_i and g, E f_i²=2, E f_i⁴=10, E g²=2. Therefore exactly for the leading term,
 E[(g/(2m) Σ_i f_i²)²]= (2/(4m²))(10m+4m(m−1))=2+3/m.
Thus actual near norm divided by α_m²ε² =2+3/m+O(ε), uniformly m, while far norm divided by same factor =2 exactly. At fixed m ratio tends 2m/(2m+3) as B→∞. In ANY simultaneous sequence m→∞, B_m→∞, fixed positive β, the actual relative ratio tends ONE, even though every conditional geometry ratio ε² tends ZERO and every conditional source mean vanishes. There is no nontrivial universal relative contraction under arbitrary hidden shared geometry, not even for one fixed local reflected trace source and ordinary positive couplings. This is a genuine growing near-cap observation obstruction, not dependent on increasing source degree. Source S1,S2 may be placed in fixed neighboring local positions; the number of near cap alternatives grows, not source support. Scope remains cap-only observation and an explicitly correlated random subcomplex ensemble, NOT a counterexample to fixed full Wilson action or the registered shear. The actual near and far norm shrink through geometry cancellation; the augmented near norm is 2α_m², vastly larger. This makes the conditional normalization defect in §7 quantitatively sharp.

## Reproduction

`node check_r7_polyomino_schur12.js` independently enumerates all rooted perimeter counts through 12 cells and verifies the 12 rational containment-refined Schur rows and total h norm. The exact analytic cap and forecast gluing arguments remain separate.

