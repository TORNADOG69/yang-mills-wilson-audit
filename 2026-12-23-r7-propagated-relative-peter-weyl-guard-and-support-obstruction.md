# Propagated forecast relative Peter–Weyl approximation at fixed β_B

This gives a rigorous degree cutoff and a same-law relative loss check, conditional on actual adjacent-cut retention, rather than an absolute error divided blindly by a tiny near forecast. It does not establish spatial support locality or the physical mass gap.

## 1. Exact conditional differentiation: only adjacent variance budget needed

On a finite actual Wilson lattice at fixed β>0, let Y consist of n designated raw near links (one or several cut layers) and X a source-side observation on disjoint raw links. All other links integrated as usual. Suppose the true signed source P has exact Markov geometry P→X→Y (possibly with additional common pinned exterior retained throughout), so G(X)=E[P|X], H(Y)=E[G|Y]=E[P|Y]. More generally any square-integrable G on integration variables independent of the near link coordinates as functions suffices. Include whatever labels/shells are needed for this identity; if G depends directly on a near coordinate, there is an extra derivative not controlled here. Assume centered forecasts and F=||H||²>0, F_in=||G||². The actual law on Y has smooth positive density q relative to product Haar.

For a unit tangent change of one near link e, conditional derivative of the Wilson exponent is score s_e with |s_e|≤6β (or fixed constant times β in a chosen metric; each link lies in six plaquettes). Differentiating the finite integral gives
∂_e H(Y)=Cov(G,s_e |Y).
For merely L² G the finite bounded conditional density and smooth score justify differentiation by dominated integral locally. Conditional Cauchy then
||∇_e H||_{L²(μ_Y)}≤ C β [E Var(G|Y)]^1/2=C β (F_in−F)^1/2
with fixed tangent dimension. This is the actual adjacent forecast loss, potentially much smaller than source norm. It is not a bound by ||H|| unless adjacent retention is known. Independently, if near links are right-shifted by ξ_e with geodesic angles θ_e≤π, the full action exponent change pointwise in all other variables is ≤CβΣ_e θ_e. Integrating those variables gives q(yξ)/q(y) between exp(±CβΣ θ_e). The constants are independent of total lattice volume and need no per-pin Gibbs mixing. For actual retained fixed couplings in [β,β(1+ε)], replace β by β_max. Averaging hidden labels still preserves density shift bound if label weights independent of link shift; differentiation of joint integral similarly works when G is fixed on non-Y variables.

## 2. Explicit positive central finite-band Jackson convolution

On SU(2) class angle θ∈[0,π], Haar angle density proportional to sin²θ. For integer m≥2 and fixed k=3 or larger define
J_m(θ)=c_m [sin(mθ/2)/sin(θ/2)]^{2k},
normalized relative Haar. This is nonnegative central and a polynomial in cos θ of degree k(m−1), because the squared Dirichlet ratio is the Fejér trigonometric polynomial. Thus its SU(2) Peter–Weyl expansion uses only highest weights ≤K=k(m−1). The normalization integral of the unnormalized kernel is ≥c m^{2k−3} from θ≤c/m, where ratio ≥cm and sin²θ comparable θ². Upper bound ratio²≤min(m²,Cθ^-2); split at θ=1/m and integrate θ·sin²θ ≤θ³. For k>2, first moment numerator ≤C m^{2k−4}; hence E_{J_m} θ≤C/m≤C'/K. For constant a≥0, E e^{aθ}≤1+a e^{aπ}Eθ≤1+C_a/K and E θ e^{aθ}≤C_a/K. Central convolution commutes with both left and right translations by any fixed group elements, by changing variable under conjugation. Its product over designated near links therefore commutes with all near gauge transformations (including dependent endpoint gauge rotations), preserves gauge invariance of H, and truncates each link's PW degree to ≤K.

For fixed right shifts ξ, telescope through the links and integrate the tangent derivative on each shortest group geodesic. At a partial shift, weighted L² derivative norm increases by at most exp(CβΣθ/2) using the marginal density ratio above. Thus
||H(·ξ)−H||_{L²(μ_Y)} ≤ Cβ (F_in−F)^1/2 (Σ θ_e) exp(CβΣ θ_e).
Take independent ξ_e with J_m and Minkowski. For S=Σθ_e, E[S e^{aS}]=n E[θ e^{aθ}](E e^{aθ})^{n−1}. Hence the finite PW approximate forecast H_K=J_m^{⊗n}*H obeys
**||H−H_K||₂ ≤ C_β (n/K) exp(C_β n/K) (F_in−F)^1/2**,
C_β explicit finite (crudely O(β e^{Cβπ}) with incidence constants).
Subtract E H_K to center if desired; ordinary L² error from centered H increases by at most factor 2 (indeed centering is orthogonal projection, so no increase). On a fixed finite cut, H_K is a gauge-invariant finite polynomial: Peter–Weyl matrix entries of SU2 highest weight j are restrictions of degree≤j in quaternion coordinates. For K≥n, relative error ≤C'_β(n/K) sqrt(F_in/F−1).

Thus an actual adjacent retained norm ratio lower bound F/F_in≥c0>0 supplies relative accuracy δ with degree K≥C_β n δ^-1 sqrt(c0^-1−1) (plus n). If a target nested sequence assumes no relative loss ≥c across a whole interval, every adjacent ratio in that interval is ≥1−c, so this approximation is available for each such adjacent guard with disjoint integration variables. If an adjacent ratio is instead small, a relative contraction has already occurred for that pair. This is a useful dichotomy; it does not identify that pair with a differently normalized physical cut without proving nesting and matching geometry.

A more efficient local-coordinate version smooths only a fixed subset A of near links: replace n by |A|; coefficients may still depend measurably on remaining near links, and gauge invariance is preserved. It does not establish support locality (smoothing a function of all links leaves dependence on all of them). Full finite polynomial degree grows at least with n in the present bound. No arbitrary effective collective action is asserted to have the same log-shift/score constants.

## 3. Adjacent retention and stationarity: valid spectral criterion, scope

For a genuine stationary reversible PSD transfer chain Q with invariant law π and centered local f, H_t=Q^t f. Let a_t=||H_t||²=∫ λ^{2t} dν_f(λ), λ∈[0,1]. Cauchy gives a_t²≤a_{t−1} a_{t+1}, so a_t/a_{t−1} nondecreasing whenever nonzero. Thus a verified first-step lower retention a_1/a_0≥c supplies all later adjacent ratios and the above relative PW bound with no absolute signal floor. This stationarity spectral statement cannot be silently applied to finite periodic two-cut bridge forecasts (different observation and conditioning); their adjacent ratio can instead be checked directly or used in the no-contraction dichotomy. Nor is a uniform first-step retention for the actual registered source on growing-width lattice proven here. Merely positivity of transfer gives log convexity but not a quantitative initial ratio.

## 4. Finite Haar-zero projection check at fixed β_B avoids degree-versus-loss circularity

Let the near variable Y split into a fixed finite active subset A and complementary pins B. Conditional density of A given B relative to product Haar has ratio between e^−L and e^L, L≤C β |A| (only plaquettes incident A vary; integrate any other variables and normalize). This holds even when A links interact. For ANY square-integrable q(A,B) whose product-Haar mean over A is zero for each B, the conditional variance lower bound is independent of polynomial degree:
Var(q|B)=min_c E[(q−c)²|B]≥e^−L min_c ∫(q−c)² dHaar_A=e^−L||q||²_Haar_A≥e^−2L E[q²|B].
This is weaker in β than the finite-degree cap inequality but crucially does not decay as PW degree increases at fixed β_B and fixed block size.

For a finite PW proxy g of H, define q=(I−C_A^Haar)g, where C_A^Haar integrates selected links independently Haar, retaining other links. It preserves local degree and gauge invariance (Haar invariance under independent left/right action), so q is in the neutral fixed-block certifiable class. Suppose farther observation Y_F fixes no more than B (sigma(Y_F)⊂sigma(B)) and actual nesting holds. Projection contraction and total variance give
sqrt(E Var(H|Y_F)) ≥ sqrt(E Var(q|Y_F))−||H−q||₂ ≥ e^−L ||q||₂−||H−q||₂.
Thus a computable sufficient source-relative floor is
E Var(H|Y_F)/F ≥ [ e^−L ||q||₂/√F − (||H−g||₂+||C_A^Haar g||₂)/√F ]_+².
The near/far relative norm F appears explicitly. The cutoff theorem supplies the first relative error from adjacent loss, and a finite local Gram certificate can bound Haar-constant part and q norm in the actual near marginal. At fixed β_B and fixed A one may take K large enough without causing this particular variance floor to vanish with degree. If A grows across an entire cut the factor e^−Cβ|A| is unusable uniformly. Most importantly, there is no general reason the propagated H has small Haar-constant part on a chosen local A; gauge invariance or signed original stencil does not guarantee it. The above criterion is a concrete finite check, not a proof it passes for the actual registered forecast. Approximation only on A, with arbitrary B coefficients, is sufficient mathematically; making those coefficients computationally explicit may require full finite cut integration or a separate locality certificate.

## 5. Sharp support obstruction for fixed-degree local source in actual retained Wilson cylinder

Consider a 2D SU(2) Wilson cylinder of spatial length L≥2 and one temporal slab, open temporal boundaries, all plaquettes retained. Boundary spatial links A_i (bottom) and B_i (top), active vertical V_i. Joint weight product of kβ(A_i V_{i+1} B_i^-1 V_i^-1), kβ(U)=e^{β Re U} (constant deficit factor cancels). Full near observation Y=(A_i,B_i). Gauge invariance on each boundary implies conditional mean of any one plaquette trace depends only on conjugacy classes of holonomies A=∏A_i, B=∏B_i. Spatial translation preserves these conjugacy classes, so the conditional means of all L plaquette traces coincide. This follows also by tree-fixing all but one boundary link on each cycle and shifting the tree location; the plaquette trace is gauge invariant.

Write kβ=Σ_n d_n c_n(β) χ_n (SU2 irreps, dimension d_n, unnormalized convolution coefficient c_n). Integrating vertical links by Schur orthogonality gives boundary density
Z(A,B)=Σ_n c_n(β)^L χ_n(A) χ_n(B)
(up to Haar normalization and central inverse conventions, characters real); follows by convolution along slab then conjugacy averaging. At L=1 formula is directly ∫χ_n(A V B^-1 V^-1)dV=χ_n(A)χ_n(B)/d_n, and each additional cell convolution multiplies c_n. It is positive as an integral of strictly positive weights. The common conditional plaquette mean is (1/L) ∂β log Z. It is NOT constant for any finite β>0: if derivative log Z were constant on all A,B, orthogonality and differentiating the absolutely convergent character expansion would force c_n'/c_n equal for every n. But normalized fundamental coefficient c_fund/c_triv=E_{kβ}(Re U)=m(β), whose derivative is Var(Re U)>0. Contradiction. Set P to the single chosen plaquette trace minus its actual unconditioned expectation; P is fixed-degree local source (with constant centering). H=E[P|Y] is therefore nonzero and centered for every L.

Under unweighted product Haar on both boundaries, any subset of spatial links missing at least one edge on EACH cycle is independent of the full holonomy pair: condition on retained links, one unobserved independent Haar multiplier on each cycle makes its ordered product Haar. Reweighting by Z(A,B), which depends only on holonomies, preserves that independence. Consequently H is independent of each such subset under the actual Wilson near marginal. Every square-integrable proxy supported on such a subset (even arbitrary nongauge-invariant, arbitrary degree) has zero inner product with centered H; best L² approximation has error ||H||, relative error exactly 1. In particular no bounded local support of raw near links approximates this propagated local source uniformly in L. A winding-loop trace feature on the full cycle could represent the needed information, but it is not spatially local.

This is a retained two-dimensional cylinder topology example, not the full four-dimensional registered contractible shear or an infinite-volume mass-gap counterexample. It precisely disproves the generic implication “fixed-degree local source + analytic conditional smoothing ⇒ bounded spatial support relative approximation” without a separate geometry/signed source mechanism. For simply connected blocks the winding example is not automatically applicable.

## 6. Sharp relative degree obstruction for arbitrary high representations, including tiny signal

In the exact SU2 convolution channel with actual positive Wilson kernel kβ(XY^-1), Haar marginal on X,Y, take centered harmonic source P(Y)=χ_n(Y), n nontrivial (loop holonomy trace representation), or a matrix coefficient. Then H(X)=r_n(β) χ_n(X), r_n=c_n/c_triv>0, tends factorially to zero with n at fixed β. Since Haar characters orthonormal, any PW cutoff below highest weight n−1 has relative error exactly 1 even though absolute near norm tends to zero. This is realized by the usual retained one-plaquette transfer/relative frame kernel (or gauge-invariant holonomy conjugacy kernel with character basis), not by an arbitrary analytic function. The incoming-to-near ratio equals r_n²; the cutoff estimate correctly depends on this tiny retention. Adding any independent centered spectator whose conditional forecast is zero increases raw source norm without improving relative approximability. If P is required to have fixed total degree uniformly, this high-representation example alone does NOT refute a fixed-degree theorem; the fixed-degree spatial support obstruction of §5 is separate. Under the abstract Sound-only family, high-degree Taylor-null modifications are known possible, so one must use the actual pinned source rather than infer uniform relative PW degree from radial soundness or raw norm.

The remaining target is a finite β_B verified adjacent retention OR a no-loss dichotomy on the correct physical interval, plus a spatially local/source-specific Haar-constant control for the actual propagated registered forecast. No continuum mass-gap claim.

## 7. Improved square-root-in-cut-size degree via symmetric second-order Jackson smoothing

The previous n/K result can be improved without a covariance operator or product near marginal. Along any one near-link unit geodesic, write s=∂ log joint density (unnormalized Wilson exponent derivative), s'=its second derivative. Uniform |s|≤Cβ, |s'|≤Cβ. Differentiating the conditional ratio twice gives exactly
H''=Cov(G,s'+s²|Y)−2 E[s|Y] Cov(G,s|Y).
This follows from N''/Z−H Z''/Z−2(Z'/Z) H'. Therefore
||D_e² H||_{L²(μ_Y)} ≤ C(β+β²) (F_in−F)^1/2
for every fixed unit direction in right-invariant Lie algebra coordinates. Also the near marginal q satisfies |D_e² q|≤C(β+β²) q pointwise, by differentiating its integral (s'+s²). These are actual Wilson finite-incidence bounds, with arbitrary disjoint G as before.

The central kernel J_m is symmetric under ξ↔ξ^-1. Pairing shifts by ξ=exp(θ v) and inverse cancels first derivative exactly:
H(yξ)+H(yξ^-1)−2H(y)=∫_{−θ}^{θ}(θ−|t|) D_v² H(y exp(tv)) dt.
Weighted norm under shifted y is bounded by e^{Cβπ} times unshifted norm (one link only). The same identity for q, with pointwise density shift bound, gives pointwise
J_e q(y)≤[1+C_β E θ²] q(y).
For k≥3 in the explicit Jackson kernel, E θ²≤C/K²: numerator integral bounded by C m^{2k−5}, using θ^4 min(m^{2k},Cθ^−2k) and splitting at 1/m; denominator ≥c m^{2k−3}. Hence
||H−J_e H||₂≤C_β K^−2 (F_in−F)^1/2,
||J_e||_{L²(μ_Y)→L²(μ_Y)}²≤1+C_β/K²,
the latter by pointwise Jensen and Haar selfadjointness of symmetric convolution, ∫q (J_e f)²≤∫(J_e q) f². No near-coordinate independence needed.

Telescoping the commuting single-link convolutions and multiplying their weighted norm bounds yields the stronger cutoff
**||H−J_m^{⊗n}H||₂ ≤ C_β (n/K²) exp(C_β n/K²) (F_in−F)^1/2**.
The same for a subset of n designated coordinates, with other coefficients arbitrary. In the bounded adjacent-retention regime F/F_in≥c0, relative error δ now needs K of order C_β,c0 sqrt(n/δ) (and ≥C_β sqrt n to control exponential), rather than linear n. If F_in=F, conditional variance zero and these derivative bounds imply H independent of every smoothed link in its connected coordinate domain (up to automatically smooth version), so there is no hidden division by zero. Centering and gauge invariance as before. This still does not prove degree bounded independently of growing width, or support localization. It is a genuine improvement for finite PW numerical certification at fixed β_B.

### Support obstruction with source strictly separated from near boundary

Take T≥3 slabs instead of one, and choose a single interior plaquette between temporal slices 1 and 2. Full near boundary observation consists only of the spatial links on slices 0 and T, disjoint from source raw links. The same character expansion extends to arbitrary positive plaquette couplings β_p:
Z(A,B)=Σ_n [∏_{p=1}^{LT} c_n(β_p)] χ_n(A) χ_n(B).
Indeed each one-slab convolution multiplies its L individual character coefficients; integrating intermediate spatial slices reduces to integrating their holonomy with product Haar and character orthogonality, multiplying slab eigenvalues. Those intermediate slices carry no spatial plaquette action in this 1+1D model. Differentiating in the single chosen interior β_p and then setting all β_p=β gives precisely (LT)^−1 ∂β log Z, regardless of the plaquette chosen. The same character-index derivative argument shows nonconstant conditional mean at every finite β>0, and the same proper-subset Haar independence of the end holonomies holds after actual boundary density reweight. Thus the relative bounded-spatial-support obstruction belongs to a genuinely propagated, fixed-degree interior source disjoint from the observed boundary. It still has the explicit retained 2D winding scope, not a four-dimensional contractible source counterexample.
