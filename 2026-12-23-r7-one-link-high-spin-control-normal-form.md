# Exact one-link high-spin Wilson control normal form with uniform conditional attenuation

## Scope
Actual finite SU(2) Wilson polynomial source or observable, one selected raw link e unobserved by the target conditional cuts. Full exterior links arbitrary fixed. β bounded by β_* (in particular 2.5 wall). This is a local polynomial-control/representation cutoff construction; it does not assert actual registered P coefficients or nonzero relative source loss. It helps systematically enlarge finite control dictionaries when high entry/Peter-Weyl degree is present. No generic replacement of registered shear by elementary clover.

## 1. Exact local drift harmonic band coupling
Write unit quaternion u∈S³ for selected e. Conditional Wilson density proportional exp(β V(u)), where V(u)=s0·u, s0∈R⁴ sum of at most six unit staples and |s0|≤6 on ordinary nondegenerate lattice. Terms independent e cancel. Metric is unit round S³ matching orthonormal imaginary left generators. Δ spherical Laplace–Beltrami eigenvalue −k(k+2) on harmonic degree k≥0 (SU2 irreducible dimension k+1 Peter-Weyl sector). Let P_k project in conditional Haar L² onto this sector and Q_K=Σ_{k≥K}P_k. These conditional projections act only on e and preserve polynomial dependence on exterior coefficients.

Let Df=∇V·∇f and L=Δ+βD, the exact conditional Wilson symmetric generator. Since V is degree-one harmonic, ΔV=−3V and product V f_k has only harmonic degrees k−1,k+1 (for k=0 omit lower), by standard harmonic polynomial decomposition or SU2 fundamental tensor products. Product Laplacian identity gives
D f_k = (1/2)[Δ(V f_k)−VΔ f_k−f_kΔV]
      = (k+2) P_{k−1}(V f_k) − k P_{k+1}(V f_k).
Check upper coefficient [−(k+1)(k+3)+k(k+2)+3]/2=−k, lower [−(k−1)(k+1)+k(k+2)+3]/2=k+2. This is exact for arbitrary exterior staples. Since |V|≤|s0|≤6, each single degree projection of multiplication V has operator norm at most6.

## 2. High block inverse by uniformly convergent primitive polynomial controls
On Q_K, K≥1, inverse Δ^-1 acts by −1/[k(k+2)]. Set
T_K=β Q_K D Δ^-1 Q_K.
The degree-raising part maps k→k+1 with coefficient magnitude β/(k+2) times multiplication/projection V, and lowering k→k−1 with β/k. Images of different input degrees under either fixed shift are orthogonal, so each shift norm bounded by maximal coefficient times |s0|. Triangle gives uniform conditional Haar operator norm
||T_K|| ≤ q_K := β_*·6(1/K+1/(K+2)) ≤12β_*/K.
For β_*≤2.5 and K≥61, q_K<1/2. Unlike crude density ratios, this improves with high representation degree. No conditional curvature/convexity assumption.

For polynomial source P(u,exterior), fix exterior and solve
y=(I+T_K)^−1 Q_K P=Σ_{j≥0}(−T_K)^j Q_K P,
f=Δ^-1 y (high harmonics only).
Then Q_K L f=(I+T_K)y=Q_K P, so residual R=P−L f has exact e-harmonic degree <K. Lf has zero conditional Wilson expectation given all other links by weighted divergence. For infinite series this follows by L² limit (f in H², L at fixed smooth V maps H²→L²; equivalently finite approximants below and conditional density bounded). Therefore E[P|all except e]=E[R|all except e], and same for any cut observation excluding e. This is an exact normal form modulo conditional-zero controls, not a modification of physical source.

For m≥0 truncate y_m=Σ_{j=0}^m (−T_K)^j Q_K P, f_m=Δ^-1 y_m. Each f_m is literally finite polynomial in quaternion entries (equivalently fundamental matrix entries/conjugates), including exterior staples: harmonic projection and Δ^-1 are fixed linear maps on polynomial coefficients in e; multiplication by V, inner derivatives, and projection remain finite. Exterior support stays within original source support and neighboring plaquettes incident e, though exterior polynomial degree may grow by at most the staple degree per iteration. Exact L f_m is an admissible polynomial IBP control. Residual R_m=P−L f_m has high band
Q_K R_m=(-T_K)^{m+1} Q_K P,
so ||Q_K R_m||_{Haar,e} ≤ q_K^{m+1}||Q_K P||_{Haar,e} uniformly exterior.
The low residual approaches the limit; error in that low block is bounded by β_*6/K times ||y−y_m||. No conditional moment numerical inversion needed to build these control coefficients.

For actual Wilson conditional L², density relative Haar has max/min ≤e^{2β|s0|}≤e^{12β_*}, so for any such bound measured relative to P (condition same exterior) conversion costs at most e^{6β_*} in L² norm. For example ||Q_K R_m||_{Wilson,e}≤e^{6β_*} q_K^{m+1}||Q_K P||_{Wilson,e}. Although Haar projection is not Wilson-orthogonal this bound compares the specified high component. Integrate exterior ordinary law for global norm bound. No relative bound to a possibly tiny cutoff forecast is inferred.

## 3. Quantitative low residue of a high-only source
If P has only degrees≥K on e, then residual R comes entirely from downshift k=K→K−1 in βD f; Δ f high, all other drift output high or absent. Therefore
||R||_{Haar,e} ≤ (6β_*/K) ||y_K|| ≤ (6β_*/K)/(1−q_K) ||P||_{Haar,e}.
If P initially has support only in degrees≥L≥K, the operator T_K changes degree by exactly ±1; the degree-K component of T_K^j P vanishes for j<L−K. Thus
||R||_{Haar,e} ≤ (6β_*/K) q_K^{L−K}/(1−q_K) ||P||_{Haar,e}.
Converting to conditional Wilson L² with e^{6β_*} and integrating exterior yields the same uniform geometric attenuation of the conditional expectation E[P|all except e] by Jensen via residual R. This is useful for high-label source/cap components carried on a genuinely private unobserved link, and for loss-relative polynomial control residuals if their absolute input norms are calibrated. Arbitrary high coefficients in abstract Sound still defeat a common fixed absolute dictionary guarantee; no uniform coefficient bound or private-link condition inferred from Taylor engineering order alone.

## 4. Sharper direct conditional high-spin mean bound (if control representation not needed)
For vMF density exp(s·u) with κ=|s|=β|s0|, S=s/κ (κ=0 arbitrary), central convolution acts on SU2 harmonic sector of dimension n=k+1 by r_n(κ)=I_n(κ)/I_1(κ), r_1=1, r_{n>1}(0)=0. Thus for any matrix-coefficient harmonic f_k, E[f_k(U)|exterior]=r_{k+1}(κ) f_k(S), using appropriate SU2 quaternion frame orientation. Haar reproducing diagonal of degree-k sector is (k+1)², so |f_k(S)|≤(k+1)||f_k||_Haar. From positive Bessel series, r_n(κ)≤(κ/2)^{n−1}/n! termwise (ratio factorial denominators); also ≤1. For P supported only k≥K,
|E[P|exterior]| ≤ τ_K ||P||_{Haar,e},
τ_K²=Σ_{n≥K+1} n² min(1,(3β_*)^{n−1}/n!)².
This factorial tail is often much stronger than the normal-form geometric residual for conditional mean alone. It does not provide finite polynomial control coefficients or polynomial low residual, which §§2–3 do in approximable form. Both depend on actual high-band/private link and input norm, not just engineering source order.

## 5. What does and does not compose
This is exact for one unobserved link. For multiple links with disjoint action plaquette incidence, conditional product law allows sequential integration or parallel one-link projections if staple coefficients of one do not depend on another selected link; one can handle a whole independent color class. For arbitrary adjacent links, eliminating one high band can create high degree in neighboring staples (but limited support per step); do not assume repeated elimination leaves all previously treated bands low or has a uniform total dictionary size. The actual polynomial source F_N and loss-relative residual may be very small compared with raw P, so relative calibration still required. This provides a concrete high-spin IBP construction with K~β_* independent transverse width, not a full scalar/neutral physical contraction or continuum gap.


## 6. Adjacent multi-link high total-degree normal form: no conditional product assumption

The single-link construction extends to an arbitrary FIXED selected set I of s≥1 unobserved raw links, including adjacent links in common action plaquettes. Freeze all other links. On product S³ Haar of I let Δ_I=Σ_e Δ_e, and D_I f=Σ_e ∇_e W·∇_e f for the actual Wilson face sum W restricted to terms incident to I (conditional constants immaterial). Conditional generator L_I=Δ_I+βD_I; exact conditional-zero controls as before. Pointwise ||∇_e W||≤6 for each raw link, hence combined drift vector norm≤6√s, without any conditional independence. Let P_k now denote joint PW harmonic projection for degree vector k=(k_e)_{e∈I}, eigenvalue Λ(k)=Σ_e k_e(k_e+2) of −Δ_I. Define Q_K as sum of sectors with ||k||₂≥K (K>0). On this subspace,
||∇_I Δ_I^-1 y||²_Haar = Σ_k Λ(k)^(-1) ||y_k||² ≤ K^-2 ||y||²_Haar.
By pointwise gradient vector Cauchy and ordinary L²,
||T_K|| := ||β Q_K D_I Δ_I^-1 Q_K|| ≤ 6β_*√s/K = q.
Choose K>12β_*√s for q<1/2. This is conditional Haar product geometry only; interacting vMF joint law need not factor. The same Neumann construction y=(I+T_K)^−1 Q_K P, f=Δ_I^-1 y solves Q_K L_I f=Q_K P, so exact residual R=P−L_I f lies in finite total-degree ball ||k||₂<K on I. Conditional expectation equality holds w.r.t actual Wilson because L_I is weighted divergence. Finite trunc y_m yields polynomial L_I f_m and high residual ||Q_K R_m||≤q^{m+1}||Q_K P||. Every operation preserves polynomial dependence on exterior coefficients; support grows only by incident plaquette shell because derivatives are on I and W uses only those plaquettes. Exterior degree may grow with m; no bound claimed independent truncation order.

For conversion to actual conditional Gibbs L², log oscillation under changing all s selected links ≤12β_*s (sequential single-link variations), hence sqrt(max/min)≤e^{6β_*s}. Uniform exterior and width for fixed s. This may be crude for large s; the theorem is intended for one fixed local source stencil or other small block, not all growing temporal slice links.

High-distance improvement: each Δ_e drift term for one elementary plaquette containing e is polynomial multiplication/derivative involving its at most four distinct raw links. In selected e, the exact degree±1 property from §1 holds with other variables as coefficients. In each other selected link of that plaquette, the coefficient is degree-one harmonic multiplication, changing that degree by ±1 or annihilating an unavailable lower sector. Thus each term of D_I connects multiindices whose Euclidean distance ≤2 (at most four unit coordinate changes). Δ_I^-1 and Q_K preserve each sector. If P starts only at ||k||₂≥L≥K, then T_K^j P has degrees ||k||₂≥L−2j. To produce a low residual through the final D_I shift requires input norm<K+2, hence integer j≥j0=max(0,floor((L−K)/2)). The low projection of βD_IΔ_I^-1 has norm≤q by the same gradient bound, so
||R||_Haar ≤ q^(j0+1)/(1−q) ||P||_Haar
for high-only P. Transfer to conditional forecast by the actual density comparison and Jensen. This proof does not require a decomposition into disjoint plaquette supports or successive one-link inverses.

### Composition over translated actual source anchors
If the registered local source coefficients were concretely supplied, choose I_x all its used raw links at anchor x strictly inside observation cuts (finite s independent transverse width). Apply this multi-link control construction separately to each local source term, with same K and truncation prescription. Each resulting L_{I_x} f_{x,m} is exact conditional-zero given the cuts; their weighted sum with ACTUAL smear and filter coefficients remains exact zero even though stencils overlap (linearity, no factorization across anchors). Each term support lies within original stencil plus incident plaquette shell, so finite spatial interaction order per polynomial term independent volume, while high selected-link band is removed modulo explicit residual. This is a systematic ordinary polynomial-control dictionary generation once the actual P is known. A physical forecast may remain dependent on near links outside these local shells through further interactions; the low residual is not automatically a near-cut polynomial, and one must still match its conditional mean or construct additional controls. No claim that a raw L² high-tail bound is already small relative to actual tiny nested loss.
