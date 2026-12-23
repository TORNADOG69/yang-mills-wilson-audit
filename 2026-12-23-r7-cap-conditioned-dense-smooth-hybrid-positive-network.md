# Positive cap-conditioned dense/smooth hybrid network with summable normalized influence
December 23, 2026. Hybrid restricted signed dense expansion integrated against genuine positive smooth Wilson surface factors on shared seam holonomies. Unlike disjoint patterned polymers, the dense sector induces conditional many-body interactions between the same seams used by the smooth network. No full lattice comparison, registered-source contraction, or continuum mass-gap claim.

## 1. Explicit geometry and input

Use even nondegenerate 4D finite lattice boxes/tori, side lengths divisible by ℓ=8192 for tiling. Fix a finite collection of pairwise vertex-disjoint elementary unit square seam loops C_v. Their raw link sets B are disjoint and Haar prior holonomies independent. They serve as prescribed boundary loops of the smooth positive surface-block network already audited in the annular/multi-boundary theorem: each orientable smooth private block is a disk (possibly genus, onsite factor) or genus-g surface with k≥2 vertex-disjoint seam boundaries, all private raw edges disjoint between blocks and no overlapping plaquette slots. Its integrated positive Wilson factor is
K_R(u_1,…,u_k)=Σ_{n≥0} d_n^{2−2g−k}∏_{p∈R}r_n(β_p) ∏ χ_n(u_i).
All β_p∈[0,2.5]. Smooth factor area A≥3k−2+2g, and same ε_A=Σ d_n²r_n(2.5)^A controls sup |K_R−1|. The previous geometry proof gives square seam degree≤5 among nonunary smooth factors, at most4 short A=4 annuli. (All seams here elementary square; we retain nonsquare state bounds in estimates to make comparison with prior theorem transparent.)

The dense expansion uses allowed plaquettes with private raw links disjoint from smooth blocks' private raw links; it can use raw links on the prescribed seam loops. Assume a sparse port budget: for each ℓ-tile, the number of distinct seam raw links incident to ANY plaquette anchored in that tile is ≤K=64. This is a condition on the fixed seam placement, not an assertion for arbitrary dense decompositions. The dense allowed plaquettes can be restricted arbitrarily further; counting over all anchors enlarges bounds. A dense polymer γ is a nonempty raw-link-connected support entirely of fundamental labels, such that every active anchor tile has all core plaquettes (coordinates 1,…,ℓ−2) occupied, and arbitrary collar. It may contain a subset of seam raw links. Its conditional activity w_γ(U_B) is product of normalized fundamental spectral face coefficients times actual Haar integral over its private links, keeping all seam raw link variables fixed.

Input: audited open fundamental L² doubling estimate on fixed occupied supports:
||w_γ||_{L²(Haar seam)} ≤ .996^{F_γ} C_B^{V_γ/2}, C_B=132^8·2^24,
where V_γ counts endpoints of seam links used by γ. This is the prior open-support theorem: square norm glues two private copies on shared raw boundary links; full interior corner bound and crude endpoint penalty. Apply exactly the same proof for inhomogeneous β≤2.5 (all normalized fundamental spectral coefficients increase). This input is not replaced by absolute Taylor weights.

## 2. Uniform conditional sup activity and true signed normalization

Let b_γ be number of fixed seam raw links actually used and N_γ its active tile count. The port budget gives b_γ≤64 N_γ; V_γ≤2b_γ. On each seam link variable the integrand is a polynomial in quaternion coordinates of degree≤6, since at most six incident fundamental plaquettes and each trace linear in that raw link (or inverse). Private integration preserves this degree bound. Peter–Weyl on SU(2)=S³ for polynomial degree≤6 is contained in irreps n=0,…,6. With normalized Haar and orthonormal matrix coefficients sqrt(d_n)π_n, their pointwise evaluation norm squared is Σ_{n=0}^6 d_n²=140, by unitarity. Tensor product over the b_γ used links therefore gives
||w_γ||∞≤140^{b_γ/2} ||w_γ||₂ ≤ .996^{F_γ} (sqrt(140) C_B)^{b_γ} ≤ .996^{F_γ} 2^{92 b_γ}.
Indeed 132<2^8 gives C_B≤2^88, sqrt140<2^4. Thus the boundary cost is at most 2^{5888 N_γ}; no bound depends on total number of seams outside the active tiles.

M=6ℓ⁴ anchors per tile, core M_c=6(ℓ−2)^4. Sum conditional sup weights of all possible dense patterns on any specified active N-tile set is at most
[2^{M−M_c}(.996)^{M_c}2^5888]^N < exp(−1000N).
Here ln2<.7, 1−M_c/M≤8/ℓ, so exponent per tile ≤M[.7·8/ℓ−.004(1−8/ℓ)]+5888·.7 <−1000 at ℓ=8192 (huge margin). Counting all collar patterns disregards parity/connectivity/matching and can only enlarge. Rooted connected N-tile sets count≤80^{2(N−1)} as before. Incompatibility of polymers is shared raw link (including seam links, even if conditioned). Disjoint link-component supports factor after private integration; therefore their restricted component sum is exactly the signed hard-core gas
Z_D(U_B)=Σ_{compatible dense polymer families} ∏ w_γ(U_B).
It is the restricted pure-fundamental support expansion conditioned on seam raw variables, not the full Wilson conditional partition.

The exp(3 N)-tilted rooted sup activity satisfies
R_t=Σ_{γ:t∈Tγ} ||wγ||∞ e^{3Nγ} ≤ e^(−997)/(1−6400e^(−997)) <2^(−990)=:ε_D.
Then Σ_{η∼γ}||wη||∞ e^{3Nη}≤81 ε_D Nγ<Nγ because a shared raw link puts an anchor tile of η within inclusive Chebyshev neighborhood of Tγ. Applying the previous self-contained Kruskal spanning-tree bound and rooted exponential tree recursion with inflated activities ||wγ||∞e^{2Nγ}, we obtain an absolutely and uniformly convergent log expansion
log Z_D = Σ_C Φ_C(U_B)
indexed by connected incompatibility clusters C (tuple terms including 1/n! Ursell coefficient; one may group identical scopes), with L_C=Σ_{γ occurrence in C}Nγ and
Σ_{C: some occurrence's tile set contains t} e^{2L_C} ||Φ_C||∞ ≤ ε_D.
Proof is exactly the earlier rooted log bound with one extra retained exponential tilt: recursion majorant e^{Nγ} consumes the third unit. The strict slack permits fugacity radius>1. The finite polynomial Z_D with common complex fugacity is equal to exponential of the connected log series by the formal expansion near zero and analyticity on that disk. In particular at fugacity 1, for EVERY seam configuration, Z_D>0: activities real (SU(2) characters real), log series real, Z_D=exp(real). This is true denominator positivity of a restricted signed dense gas, not positivity of its individual terms or of a dense internal probability measure.

## 3. Gauge reduction and effective log factors

Each activity wγ(U_B) is invariant under gauge transformations at seam vertices: simultaneously transform all its raw link variables, including private links being integrated; every closed plaquette trace invariant and private Haar product preserved. It is also independent of seam raw links not used by γ. The seam graph consists of vertex-disjoint simple loops, so arbitrary gauge assignments can independently tree-gauge each loop, leaving its holonomy up to conjugacy. Hence every gauge-invariant activity is a class function of the individual u_v, and if it uses only a proper subset of one seam loop's raw edges it is independent of that loop: the used boundary edges there form a forest, all link assignments on that forest gauge equivalent without affecting other loops. This argument relies on vertex-disjointness; loops touching at vertices can retain joint relative gauge information and are not claimed.

The same gauge invariance and raw-dependency property applies to cluster term Φ_C, which is a product of activities. Assign its scope S_C to the seam labels used by at least one occurrence (possibly overcounting true dependency). Then |S_C|≤64 L_C. For a prescribed seam v, any cluster with v in scope has some occupied face incident to a raw link of C_v, and that face's anchor lies in at most 4·6=24 possible tiles (there are four seam links, at most six incident plaquettes each). Its cluster is therefore counted in the rooted bound at one of those tiles. This gives
Σ_{C:v∈S_C} (|S_C|−1)_+ e^{L_C} ||Φ_C||∞
 ≤64·24 ε_D,
since L_C e^{L_C}≤e^{2L_C}. All multiplicities, arbitrary cluster sizes, and repeated scopes are included. If |S_C|=0 or1, absorb into constants or onsite positive fields.

The joint normalized seam model is
dμ(u) ∝ [∏_{smooth blocks R} K_R(u)] Z_D(u) ∏_v dHaar(u_v)
= [∏ K_R] [∏_C exp Φ_C(u_{S_C})] ∏_v dHaar(u_v).
Every factor positive; raw seam Haar reduces to independent Haar holonomies by vertex-disjoint loops and gauge invariance. The infinite log-factor product is uniformly convergent on finite seam sets, since the cluster series is absolutely uniform. No dense internal random-variable law is asserted, only this positive seam marginal and its restricted partition function.

## 4. Combined exact normalized influence with area/geometry exponential

For a dense log hyperedge factor exp Φ_C, changing one seam coordinate while fixing other coordinates multiplies the marginal of its remaining scope by a ratio whose max/min≤exp(4||Φ_C||∞); the exact likelihood-range TV bound from prior factor-deletion theorem gives ≤tanh||Φ_C||∞≤||Φ_C||∞. This remains valid after conditioning arbitrary coordinates, with arbitrary positive other interacting factors. Thus its total weighted outgoing cost over all other seam choices, charging e^{L_C}, is ≤(|S_C|−1)e^{L_C}||Φ_C||∞. Its sum at any seam is at most 1536 ε_D by §3. Infinite factor count is harmless: truncate to finite log factors, apply the exact generalized factor deletion recursion, then pass to uniform positive density limits (conditional pin kernels converge uniformly since log sums uniform); this carries the same estimates. Partially pinned factors can only reduce their effective scope; chosen factor becomes unary after telescoping all other scope pins, so factor-self-avoiding path expansion as previously proved.

For smooth nonunary factors use previous area-tilted edge costs exp(.001 A) ε_A; short A=4 cost <.277·1.005, and long aggregate (k−1) cost <.137·1.006, at all β≤2.5. Short incidence≤4 and total smooth degree≤5 at square seams (and ≤6 at general nonsquares if considered). The previous incoming-state potentials are a=1 for short arrival, b=1.13 for long arrival at square, c=.8 at nonsquare. To include dense hyperedges introduce arrival state d=2 after traversing any dense factor. Then original (smooth-arrival) nonbacktracking weighted destination row sums before dense additions were:
short arrival ≤.831·1.005+.15481·1.006<.991,
long arrival at square ≤1.108·1.005<1.13,
nonsquare arrival ≤.77405·1.006<.8,
with maximum normalized row ratio <.992. Their outgoing dense cost inclusive of destination potential d is ≤3072 ε_D<.001; old normalized row ratios therefore <.994 (indeed .992+.001/.8<.994). At a dense arrival, no smooth factor exclusion is assumed: all short/long smooth factors may remain. At square, maximum smooth cost ≤4·.277·1.005+.15481·1.006<1.27; nonsquare at most6·.15481·1.006<.935. Add dense cost <.001; total <2=d, normalized ratio <.636. No restriction on number of overlapping dense log factors, only the proved sum. First step at any root bounded by the same all-outgoing estimate. Therefore weighted nonbacktracking factor path sum is uniformly finite (e.g. geometric ratio .994, root destination sum<1.3, potentials min .8, gives crude constant C_0=400 including root). Exact influence recursion upper bounds total self-avoiding factor paths, so
Σ_t e^{σ d_lattice(v,t)} I(v,t) ≤ C_0
for seam representative vertices and any pinning/positive onsite fields, where σ below.

The weight on a smooth step exp(.001 A) dominates exp(σ·lattice distance) because connected 1-skeleton E≤3A. For a dense log cluster C with nonempty scope, its tile union is connected (linked incompatibility path), cardinality≤L_C. Every scoped seam edge is incident to some face anchored there; choose a fixed representative vertex of each elementary square. Any two such representatives have distance≤10ℓ L_C (Chebyshev tile moves cost ≤4ℓ per step, plus within-tile distances and unit-face offsets; this conservative bound holds already for L_C≥1). Therefore exp(L_C) dominates exp(σ distance) for σ=1/(10ℓ)≤.001/3. Along any factor path lattice distances add by triangle inequality. The displayed weighted influence bound is thus valid; even long-range dense hyperedges are explicitly paid for by their cluster tile extent, not silently treated as nearest neighbors.

Bounded functions of disjoint seam scopes have covariance ≤ product of their oscillations times Σ_{v in first,w in second} I(v,w), by pinning source coordinates one at a time, coupling target coordinates successively conditional on shared histories, and using the same influence bound after pins. With overlap include I(v,v)=1 and the trivial oscillation bound. This is genuine normalized seam covariance control for the restricted hybrid. A bounded local observable inside a smooth block may first be integrated conditional on its seam holonomies under its positive Wilson block law, producing a bounded boundary function; different blocks private interiors independent given seams. Long dense log factors can cross geometric separators, so this result does NOT give exact Markov nested-cut forecast factorization, nor source norm contraction from local covariance alone.

## 5. Elementary dense coupling derivatives under joint normalization

For an actual dense plaquette p with β_p∈[1,2.5], normalized fundamental coefficient derivative multiplies each support occurrence containing p by r'_1/r_1, of absolute value≤5 (r'_1=variance≤1, r_1(1)>.2). This identity holds conditionally on all fixed seams too. Consequently ∂_p Φ_C is zero unless a polymer occurrence contains p, and ||∂_p Φ_C||∞≤5 L_C ||Φ_C||∞. For distinct p,q the mixed derivative bound is ≤25 L_C² ||Φ_C||∞, zero unless both marks occur. All derivatives are uniform by the retained e^{2L_C} absolute convergence. For the full joint restricted partition Z (smooth factors independent of these dense couplings),
∂_p∂_q log Z = E_μ[∂_p∂_q log Z_D] + Cov_μ(A_p,A_q),
A_p=∂_p log Z_D.
This exact normalized derivative decomposition separates the conditional dense contact term and seam-mediated term. It does not interpret A_p as a conditional expectation under a positive dense microscopic law.

Let D=d_lattice(anchor p,anchor q), σ'=σ/2. If a cluster contains both p,q, D≤10ℓ L_C, so exp(σ'D)≤exp(L_C/2). Root at p tile and use L_C²≤3 exp(L_C/2) to get
|E ∂_p∂_q log Z_D| ≤75 ε_D exp(−σ'D).
For the covariance, expand A_p,A_q as sums over their derivative cluster functions. For cluster C containing p and any v in scope, d(anchor p,v)≤10ℓ L_C; same for D-cluster at q and w. Therefore exp(−σ d(v,w))≤exp(−σ'D) exp((L_C+L_D)/2). The seam influence/covariance bound with oscillations≤2 sup norms yields
|Cov(A_p,A_q)| ≤4C_0 exp(−σ'D) [Σ_{C containing p} |S_C| ||∂_p Φ_C||∞ e^{L_C/2}][analogous q sum].
Each bracket ≤320 Σ L_C² e^{L_C/2}||Φ_C||∞ ≤960 ε_D, since |S_C|≤64L_C and L²≤3e^{L/2}. Thus the entire joint normalized mixed response is bounded by [75 ε_D+4C_0(960 ε_D)^2] exp(−σ'D), uniform in volume. This is an actual elementary two-coupling derivative of the restricted positive joint partition, NOT the full Wilson covariance or the #64 registered source. In particular it does not prove a relative decay ratio w.r.t. source norm surviving continuum refinement.

## 6. Remaining limitations

This is a meaningful hybrid: a conditional signed dense expansion creates small but genuinely interacting long-range positive log factors on the same seam variables used by a smooth Wilson network, and the exact normalized influence estimate withstands those factors. It relies on sparse vertex-disjoint elementary seams, fixed cap-link budget per large dense tile, all-core dense support restriction, and the smooth private-block certificate; the entire Wilson lattice has no proven such decomposition or dominance. The normalized seam marginal is positive, but dense individual activities are signed and cannot furnish arbitrary microscopic Markov forecasts. Any attempted registered-source proof needs an exact comparison and leakage control across cuts crossed by dense hyperedges, plus source normalization and cutoff/period uniformity. No full Wilson series claim, no continuum gap, no PR.
