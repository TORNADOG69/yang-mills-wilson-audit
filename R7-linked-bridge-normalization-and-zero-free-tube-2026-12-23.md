# R7 linked bridge normalization and fixed-width zero-free tube

**Status: independently checked within the stated finite/support-restricted scope. Not a continuum mass-gap result; actual registered-source contraction remains open.**

## C. Formal normalized linked bridge and sparse sector

23 December 2026. Actual single-replica Wilson slab at fixed spatial cut configurations, ordinary even cubic spatial torus sides >4, b temporal slabs. This removes spectator factors in the *formal normalized* bridge expansion, with a uniform bound for one sparse excess sector of linked clusters. It does not prove full expansion convergence at crossover, or any registered-source physical contraction.

### C1. Exact finite-volume polymer identity with normalized activities

Fix both boundary spatial link configurations x,u. Let Z_b(x,u) be the slab integral over all free spatial and temporal links, with Wilson spatial interior and temporal plaquette factors. Boundary half magnetic weights in T^b are deterministic factors of x and u separately and are omitted. Haar-normalize every free-dependent plaquette factor to w_p=e^{β Re U_p}/z(β), z=∫ e^{β Re g} dg. Set f_p=w_p−1. Each f_p has exact zero Haar marginal over any one free link in p, even keeping all its other links fixed. The omitted powers of z are boundary-independent.

Introduce a common formal occupation fugacity t: Z_b(t;x,u)=∫∏_p(1+t f_p). This is a polynomial with constant 1, and Z_b(1) is the normalized actual slab integral. Define dependency graph of plaquettes sharing a FREE link. A polymer γ is a nonempty connected plaquette subset, activity a_γ=∫∏_{p∈γ} f_p (conditional on endpoints). Two polymers incompatible if their plaquette sets overlap or share a free link. Unoccupied gaps and shared *fixed* links do not create dependencies: integrals factor across compatible polymers because their free variables are disjoint. Thus exactly
 Z_b(t)=Σ_compatible families ∏_γ t^{|γ|} a_γ.
Formal logarithm around t=0 is Σ_{n≥1} 1/n! Σ_{γ_1,...,γ_n} φ^T(γ_1,...,γ_n) t^{Σ|γ_i|} ∏ a_γi, where φ^T=sum over connected graphs of products of −1 for incompatible edges, zero otherwise. Repeated polymers allowed. Standard inclusion-exclusion proof expands ∏_{i<j}(1−1_incompatible) and partitions labeled graphs by components; exponential generating function gives log. No convergence at t=1 asserted.

Define mixed boundary difference D=log Z_b(t;x,u)−log Z_b(t;x',u)−log Z_b(t;x,u')+log Z_b(t;x',u'). Every cluster not meeting both boundary cuts cancels exactly in each coefficient. Same for factors depending on only one endpoint. This is true without source sign, vacuum dominance, or assuming spectator partition bounded. All coefficients consist only of incompatible clusters linking both boundaries. Touching one fixed link on each cut alone does not connect distinct supports: incompatibility shares free links only.

For actual bridge k_A(I), A=(x,y), I=(u,v), k_A=T^b(x,u)T^{M−2b}(u,v)T^b(v,y)/T^M(x,y), exact log likelihood oscillation at t=1
 log[k_A(u,v)/k_A'(u,v)]−log[k_A(u',v')/k_A'(u',v')]
 = D_b(x,x';u,u') + D_b(y,y';v,v')
where each D_b is actual mixed log slab above. Central kernel and prescribed-boundary normalizers cancel EXACTLY. A uniform bound |D_b|≤ε implies oscillation≤2ε; since normalized likelihood has mean 1 under k_A', each log ratio magnitude ≤2ε. Then KL(k_A||k_A')≤2ε and affinity≥exp(−ε). This would imply exterior retention loss / far loss ≥exp(−2ε) via prior marked overlap identity, even for arbitrary source h. If ε scales with transverse boundary area, no cutoff-uniform conclusion unless chosen b balances it or a source-conditioned version localizes endpoint changes.

### C2. Resummed straight runs IN individual linked activities

Use exact character expansion f_p=Σ_{n≥1}(n+1)r_n(β)χ_n(U_p), χ_n spin n/2 full trace, r_n=I_{n+1}/I_1. Any nonzero a_γ has no free link incident to just one plaquette, by Haar zero marginal. If γ occupies temporal slab t, its spatial edge graph E_t has minimum nonzero degree≥2, hence ≥4 faces even if adjacent boundary spatial cut fixed. At size 4 it is one elementary square, and size 5 impossible (simple bipartite cubic graph; 4-cycle plus extra edge cannot preserve min degree2; no 5-cycle). This is occupation count, not Taylor degree. For a linked cluster touching both boundaries, some polymer crosses each slab because dependency graph path cannot skip a temporal slab. Count with multiplicity N_t=Σ_i number temporal plaquettes of γ_i in slab t. Then N_t≥4; if exactly 4, one polymer occupies one square and all others none; if >4 then ≥6.

At two adjacent N_t=4 slabs with no occupied spatial interface, their squares must be the SAME and belong to the SAME polymer. Indeed a free interface spatial link in just one of its plaquettes would kill that polymer. This implies equality of square edge sets and polymer labels, no reliance on center parity (all spins nontrivial in f). Consequently maximal good run of l consecutive such slabs uses exactly one polymer, and each internal link meets only its run's faces.

In each slab of this run, integrate the four temporal Haar links after character expansion. Schur orthogonality forces common n on all four faces; dimensions cancel, giving Σ_{n≥1} r_n^4 χ_n(U_L)χ_n(U_R). In consecutive slabs, independent free spatial link Haar integrals force same n; ∫χ_nχ_m=δ_nm. Therefore the exact internal run kernel, conditional on exterior links, is
 H_l(U_L,U_R)=Σ_{n≥1} r_n^{4l}χ_n(U_L)χ_n(U_R).
Uniform convergence by factorial Bessel tails at bounded β. For 0<β≤2.5, coefficient series I_{ν+1}/I_ν≤β/[2(ν+1)] for integers ν≥1 (termwise compare denominator matching series index). Thus r_1≤β/4, and r_n/r_1≤(β/6)^{n−1} for n≥1. Since |χ_n|≤n+1, for l≥1
 ||H_l||∞≤C r_1^{4l}, C=Σ_{n≥1}(n+1)^2(2.5/6)^{4(n−1)}<∞.
Exact resummation, no absolute over independent character labels before Haar. All defect factors bounded ||f||∞≤1+e^{2.5}, since z≥1. A polymer with several distinct runs can integrate all run interiors simultaneously; their free interiors disjoint, and only endpoint link variables may remain shared.

### C3. Sparse excess linked-cluster coefficient estimate

Define E=Σ_i|γ_i|−4b (multiplicity). Only interior spatial and all temporal faces are counted; deterministic spatial faces at endpoint removed. Then E≥0. Bad temporal slabs N_t>4 ≤E/2; occupied spatial interfaces ≤E. Good runs ≤1+3E/2 and total bad temporal plus occupied spatial plaquette occurrences ≤3E. Time pattern count ≤Σ_{j≤3E/2} binom(2b,j). Fix pattern. Replace each good run's repeated square by one potential node indexed by the run interval and square location; all remaining possible defect plaquettes are nodes. Adjacency if shared free links. The compressed potential graph has degree bounded by dimension only: a run can meet defects only near its two endpoints, no active spatial or extra temporal defect face inside; each endpoint square faces bounded adjacent plaquettes and run squares. Each polymer maps to connected node set (only compress full assigned good runs), and incompatible polymers share/neighbor nodes. Total compressed sizes L=Σ_i s_i≤1+5E. Multiplicities retained. Good run nodes have total occurrence one. Admissible cluster touches first boundary, so root at occurrence of boundary temporal face/compressed run square; number root choices N∂=O(spatial volume). For broad upper counting, allow all connected compressed sets and disregard incompatibility unless tree edge. This may count many inadmissible clusters but only to upper-bound combinatorics, not apply run weight to inadmissible diagrams.

Hard-core connected-graph bound |φ^T|≤#spanning trees of incompatibility graph: assign each connected subgraph a canonical rooted BFS spanning tree by fixed vertex order, each tree's preimage an interval [T,T∪R(T)] in edge-subset poset. Alternating sum over optional edges is either zero or ±1. Thus absolute sum bounded by tree count.

Here is an explicit exponential count including 1/n! factors. Overcount anchored cluster by distinguishing one boundary-touching polymer and root node therein. Sum rooted labeled tree contributions; n choices of distinguished label cancel n in n!, giving 1/(n−1)! with root label fixed. Convert to ordered rooted (plane) tree shapes with weight ∏_v 1/k_v! where k_v child count: for each labeled rooted tree, choosing every child order gives ∏ k_v! plane versions; each plane shape has (n−1)! labelings of nonroot nodes. The polymer type sums are symmetric under relabeling. Number plane tree shapes ≤4^n. For prescribed positive compressed sizes s_v summing L, composition count ≤2^L. Choose root connected node set anchored at specified node: ≤D_0^{s_root} via depth-first traversal on bounded-degree graph. Every child must share/neighbor a parent node; ≤D_1 s_parent anchor options, and connected child set at any anchor ≤D_0^{s_child}. Multiplying over all and dividing plane factorial yields
 D_0^L∏_v (D_1 s_v)^{k_v}/k_v! ≤ D_0^L exp(D_1 L).
Summing shapes/sizes/n/L up to 1+5E preserves C^E times constant. Root choices N∂ explicit. Counting allows labeled multiple identical sets as required, and counts trees rooted at any eligible boundary occurrence (overcounts harmlessly). Thus no E! or b^E hidden after time-pattern count.

For a cluster in true admissible sparse class each good run contributes ≤C r_1^{4l} inside its unique polymer, while defect factors cost ≤C_β^E. Therefore product activities ≤C C_1^E r_1^{4b−4 bad}. For β bounded in a fixed positive compact interval, replace removed bad slabs by factor C_2^E and retain r_1^{4b}; alternatively uniformly 0<β≤2.5 replace all r_1^4 by α=(2.5/4)^4 and removed slabs by α^-E/2. Mixed boundary difference fourfold triangle adds factor 4; all activity bounds uniform x,x',u,u'. Combined for each E:
 Σ_abs_linked sparse E |mixed term| ≤ C N∂ α^b C_3^E Σ_{j≤3E/2} binom(2b,j).
With E≤η b and sufficiently small η>0, binomial entropy plus C_3^E swallowed by α^b, giving C N∂ e^{-c b}. This is an absolute sum of a specified sector of formal LOG coefficients evaluated at t=1, not merely raw numerator. It uses resummed nontrivial character channel and exact spectator cancellation. No radius-of-convergence assumption enters this restricted sector.

### C4. Remaining obstacle and safe interpretation

The exact formal linked series at t=0 need not converge at t=1; Z_b(t)>0 for real 0≤t≤1 follows (1−t)+tw_p>0 pointwise, but complex zeros can block Taylor continuation. Even if one proves analytic continuation of full log, sparse subseries estimate cannot bound defect-rich E>η b, nor show cancellation of their tails. In particular no estimate on actual D_b(1), bridge KL, or source-normalized loss follows yet. Must control full linked clusters (possibly through resummation or positively weighted interpolation), or use actual source-conditioned endpoint law to prove stronger localization. This route eliminates extensive independent spectator factors coefficientwise exactly, but interacting spectator attachments are precisely high-excess clusters, not automatically canceled. A proof of linked expansion at β≈1.5–2.5 remains indispensable for transferring this partial bound.

Also note bound has N∂ root factor; source-specific boundary mark and coupling could reduce it only with further information. Actual registered h may annihilate leading tube coefficient or weight configurations with substantial marked likelihood. No continuum claim, no claim of full strong-coupling convergence. The sparse sector itself is rigorously resummed in β and linked in occupation fugacity.


---

## D. Actual analytic continuation at fixed transverse width

23 December 2026. Actual Wilson slab with finite spatial torus, β in [0,2.5], free temporal and interior spatial links. This gives a uniform-in-temporal-width zero-free neighborhood of the full real fugacity segment by positive transfer, and aggregate dense-excess control at fixed transverse width. It does not establish the zero-fugacity Taylor radius reaches 1, nor any width-uniform or continuum estimate. No source substitution.

### D1. Wilson fugacity transfer and explicit real comparability

Use prior linked note normalized plaquette w=e^{β Re U}/z(β), f=w−1, g_t=1+t f. For real t=s∈[0,1], 0<m=e^{-2β}≤g_s≤M=e^β since 1≤z≤e^β. Let N denote number of one-step plaquette factors, counting both half endpoint magnetic factors as one full spatial slice, plus all temporal plaquettes in a slab. Gauge-projected temporal kernel is integral of product of N_temporal g_s over temporal links; dressed T_s multiplies square roots of endpoint magnetic products. Therefore pointwise real symmetric continuous kernel satisfies
 m^N≤T_s(x,u)≤M^N
uniform s and spatial endpoints. Spin or gauge projection can equivalently be encoded in temporal-link integration, which preserves bounds. Product Haar base is probability. Strict positive compact kernel has simple top positive Perron λ_s, ψ_s>0 normalized L² Haar; e.g. positivity-improving Krein-Rutman and compactness. Bounds λ_s∈[m^N,M^N] from integrating eigenrelation against Haar and ψ ratio sup/inf≤R=(M/m)^N=e^{3βN}; thus R^-1≤ψ_s≤R.

Define Markov transform A_s=λ_s^-1 ψ_s^-1 T_s ψ_s on bounded functions. ν_s(dx)=ψ_s(x)^2 dx probability stationary, and A_s kernel relative ν_s is p_s(x,u)=T_s(x,u)/(λ_s ψ_s(x)ψ_s(u)). Hence uniformly
 ε≤p_s≤ε^-1, ε=R^-3=e^{-9βN}.
For convenience replace ε by min(1/2,e^{-9βN}) so 0<ε≤1/2. Πf=ν_s(f)1, A_s=εΠ+(1−ε)P' with P' Markov stationary ν_s. Therefore ΠA_s=A_sΠ=Π and
 ||A_s^k−Π||∞→∞≤2(1−ε)^k for k≥0.
This is fixed transverse width, no assumption mass gap or perturbative β.

Complex t near s: every g_t/g_s=1+(t−s) f/g_s and |f/g_s|≤L=2e^{3β}. Choose |t−s|≤1/(2L), use analytic square roots for magnetic halves, positive at real s. Product relative deviation of one-step integrand ≤exp(CNL|t−s|)−1≤C' NL|t−s| if NL|t−s| small. Integrated temporal kernel obeys same relative bound because real integrand positive. Consequently A_t defined with SAME ψ_s,λ_s has kernel q_t relative ν_s satisfying
 |q_t−p_s|≤d p_s, d=C' NL|t−s|,
 ||A_t−A_s||∞→∞≤d, |q_t|≤(1+d)ε^-1.
These are analytic operators on C(spatial configurations) and L∞, including uniform kernels. Constants universal.

### D2. Perturbed rank-one transfer and zero-free large b

For a real-fixed s, write A=A_s. Away from 1 and closed disk of radius 1−ε, resolvent
 (ζ−A)^−1=(ζ−1)^−1Π+Σ_{k≥0} ζ^{−k−1}(A^k−Π),
 ||...||≤|ζ−1|^-1+2/(|ζ|−1+ε).
On contours C1:|ζ−1|=ε/4 and C0:|ζ|=1−ε/2 this norm ≤C/ε. Outside the two contour disks, same bound holds (possibly improve at large ζ). If d≤c ε², Neumann perturbation gives both contours in resolvent set, all spectrum inside their union, perturbed resolvent ≤C/ε there. Riesz Π_t on C1 satisfies ||Π_t−Π||≤C d/ε by resolvent identity and contour length. It has rank1 since norm difference <1. Eigenvalue ρ_t analytic near1, with |ρ_t−1|<ε/4. In fact |ρ_t−1|≤C d: v_t=Π_t1, ||v_t−1||≤Cd/ε, ν_s(v_t)≈1, and integrate A_t v_t=ρ_t v_t against ν_s to get (ρ_t−1)ν_s(v_t)=ν_s((A_t−A_s)v_t).

C0 contour gives ||A_t^k−ρ_t^k Π_t||∞→∞≤C ε^-1 (1−ε/2)^{k+1}, k≥0. The projected rank-one kernel π_t(x,u) relative ν_s exists continuously because Π_t=A_t Π_t A_t/ρ_t² and A_t continuous kernel. Its uniform deviation from 1 bounded C d/ε²: insert Π_t−Π between A_t and A_t (column bound ≤2ε^-1), replace A_t by A_s in remaining expression using operator/kernel deviation d and d ε^-1, and use |ρ_t−1|≤Cd. By shrinking c, |π_t−1|≤1/4. Rank1 implies π_t(x,u)=v(x)ℓ(u) pointwise, both factors nonzero; e.g. extract by evaluating at fixed endpoint, since kernel everywhere near1.

For b≥2 sandwich remainder A_t(A_t^{b−2}−ρ_t^{b−2}Π_t)A_t to get kernel bound C ε^-2 (1−ε/2)^{b−1}, using ||A_t||∞→∞≤2 and column sup ≤2ε^-1. Thus
 A_t^b(x,u)=ρ_t^b π_t(x,u)[1+e_{b,t}(x,u)],
 |e_{b,t}|≤C ε^-2 exp(−ε(b−2)/4).
Indeed |ρ|≥1−ε/4 and (1−ε/2)/(1−ε/4)≤1−ε/4, bounded prefactors. Choose B=ceil(C_0 ε^-1 log(C_0/ε)) so |e|≤1/4 for b≥B. Then kernel nonzero at all endpoints. T_t^b kernel relative Haar differs by deterministic nonzero factors λ_s^b ψ_s(x)ψ_s(u), so same. Since π_t rank-one, its mixed boundary log difference vanishes exactly; likewise ρ,λ and ψ. On local disk choose log branch continuing real positive T_s^b. The remaining mixed log is sum of four signed log(1+e), giving uniformly
 |D_b(t;x,x';u,u')|≤C ε^-2 exp(−ε (b−2)/4), b≥B.
This bounds actual log cross ratio, not formal sparse subset; all defect sectors in the true partition have been included, albeit at fixed width using exponential-volume Doeblin constants.

### D3. Small b and common tubular zero-free domain

For b<B, use actual Wilson slab integral directly, with ≤Nb free-dependent plaquette factors and boundary halves if retaining T^b. Relative integrand deviation ≤exp(CNL b|t−s|)−1, so relative integral deviation same by positive real weights. Choose universal c smaller if necessary; when |t−s|≤r=c ε²/(NL), exponent Cc ε² B≤C'c ε log(C'/ε) uniformly bounded below log(3/2). Then |T_t^b/T_s^b−1|≤1/2, so no zero for every b<B. Deterministic boundary magnetic half weights themselves nonzero; they cancel from mixed log.

The same r works for every real s∈[0,1] because ε,L,N uniform. The union of disks, {dist(t,[0,1])<r}, is convex simply connected. Every fixed positive-endpoint slab partition is analytic and nonzero there for all b≥1. The logarithm is uniquely continued from real positive values at t=0, and local mixed ratio bounds agree on overlaps (at real centers, logs are real; complex identity follows analytic continuation). Thus for fixed spatial volume there is a complex zero-free tubular domain around the entire [0,1], uniform temporal b and endpoint configurations, with real and complex asymptotic cross-ratio decay above.

For actual normalized equal-arc bridge k_A, prior log likelihood oscillation exactly equals sum of two D_b at t=1. Hence a fixed-width actual bound including all dense diagrams is log oscillation ≤C ε^-2 exp(−ε(b−2)/4) for b≥B, giving KL and marked Hellinger estimates uniformly A,A' at this width. Central/far arc length never enters the bound beyond geometry allowing b. This is an elementary positive transfer control, not width-uniform. Crossover bounded β alone does not improve ε=e^{-9βN} or radius; at growing transverse widths r collapses, and time b needed is exponential in N. Even if b=O(a^-1) physically, it is far too short. Nor does the tubular domain imply Taylor series at 0 converges at 1; complex zeros outside tube but inside unit disk remain possible. The sparse sector bound from prior note is not upgraded to absolute convergence of all occupation clusters. Rather, this gives analytic continuation of the *whole* actual log at fixed width and quantifies the precise bottleneck in doing so by this route.


---


