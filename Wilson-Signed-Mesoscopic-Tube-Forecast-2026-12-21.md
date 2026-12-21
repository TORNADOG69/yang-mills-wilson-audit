# Source-relative signed innovations on mesoscopic Wilson tubes

21 December 2026. Original actual periodic four-dimensional isotropic SU(2) Wilson law mu, fixed physical period and spatial extents before refinement. h real actual registered reflected two-cut forecast lifted to full ring, N=E h²>0, H=h/sqrt(N). Use actual registered normalized second spatial translation-difference estimate of #244/#290:

    L_a=a^-2 sum_{i=1}^3 (2−tau_ei−tau_-ei), ||(1+L_a)H||₂<=C_P.

Applies at stated aligned watchpoints and fixed physical periods; no uniform late-time assertion. If only a bound with separated source scale R rather than N is available, express all resulting squared error bounds with R instead of N. Same adjoint projection of h allowed since simultaneous translation commutes with that projection. This proof needs neither a polynomial density cap nor a uniform fourth moment of h.

Let B deterministic active link block, C its disjoint complete interaction collar (all Wilson plaquettes meeting B lie in B∪C); combined spatial diameter d lattice sites, d<<a^-1. Temporal extent arbitrary, including whole periodic time, crossing both cuts.

## 1. Exact Hilbert projection and signed resolvent bound

Closed subspace V(B,C)={G(B,C):E[G|C]=0}; orthogonal projection Pi H=E[H|B,C]−E[H|C]. For translations z,w with no direct active plaquette interaction and each collar outside the other's active variables, tau_z G and tau_w G orthogonal. Freeze complete exterior of two active blocks: original finite-range Wilson conditional law product with each factor depending only on its collar, both means zero. Collars need not be independent. Conflict graph of all shifts on spatial torus max degree O(d³) irrespective temporal length, so color into Q<=C d³ classes pairwise orthogonal within color.

Positive resolvent R_a=(1+L_a)^-1=sum_z k_z tau_z, k_z≥0, sum=1 by heat kernel integral. Spatial torus Fourier/Parseval:

    sum_z k_z²=(1/V_a) sum_p (1+lambda_a(p))^-2 <= C_P a³,
    lambda_a(p)=4a^-2 sum_i sin²(ap_i/2).

For Brillouin-zone representatives lambda_a(p)≥c|p|²; fixed-volume momentum sum of (1+c|p|²)^-2 bounded uniformly in spatial dimension3. For any unit G in V, orthogonality within colors and Cauchy across colors imply ||R_a G||²≤Q sum k_z²≤C_P (ad)³. Selfadjointness of L_a in L²(mu) gives |<H,G>|=|<(1+L_a)H,R_a G>|≤C_P(ad)^(3/2). Supremum yields actual signed local innovation

    E_mu |E[h|B,C]−E[h|C]|² ≤ C_P N (ad)³.

No clipping, source substitution, or vacuum comparison. Holds also for d≤a^-α with fixed α<1 and arbitrarily long time extent. If only first difference ||tau_z H−H||₂≤C_P a|z| available: pack M≥c(R/d)^3 orthogonal shifts radius R; sum squared projection norms≤1. Shift comparison then ||Pi H||²≤2/M+C_P(aR)²; optimize R~d^(3/5)a^(-2/5), giving C_P(ad)^(6/5).

## 2. Common inactive exterior in a compatible periodic packing

Pack identical tubes B_i separated spatially, translation subgroup of index Q=O(d³) acts transitively on compatible packing. E=ENTIRE inactive exterior of their UNION (may include arbitrarily long time histories), invariant under subgroup. mu_{union|E} product. Subspaces V_i={G(B_i,E): E[G|E]=0} mutually orthogonal. For any unit G∈V_i, split full translation resolvent into subgroup cosets; translated G's within each coset are orthogonal by translated packing. Same argument gives

    E |E[h|B_i,E]−E[h|E]|² ≤ C_P N(ad)³.

This is first-order conditional ANOVA around arbitrary inactive pins. Not conditional on full exterior of single tube, which would include OTHER active tubes. High-order collective components may survive. Periodic subgroup compatibility required only for this version, not section1.

For an additive actual registered source F=F0(E)+sum_i F_i(B_i,E) (each finite stencil meets at most one active separated tube), C_raw two-cut data splits into E-measurable portion and local C_i. Exact conditional product implies tilde h=E[F|C_raw,E]=E[F|E]+sum_i f_i with f_i=E[F_i|C_i,E]−E[F_i|E]. Let h=E[F|C_raw], G_i=E[h|B_i,E]−E[h|E]=E[h|C_i,E]−E[h|E]. Then N=E[hF]=E[h tilde h]=E[E[h|E]E[F|E]]+sum_i E[G_i f_i]. High-order conditional ANOVA of h orthogonal to tilde h. But neither ||tilde h||²≤C N nor decay of inactive E posterior follows: hidden common variable Z contained in E and observed in raw cuts, F_i=Z/m+independent centered tube noise, gives h=Z, all G_i=0, full exterior overlap. Abstract obstruction, not Wilson. Thus source-specific additivity alone still leaves E posterior/contact scale.

## 3. Dimension-free conditional signed score and derivative

Fix direction X=sum_e c_e(C)D_e over B (unit invariant Haar derivatives, or 3 orthonormal directions/link), coefficients collar measurable, sum |c|²≤1, frozen under active differentiation. In periodic packing replace C by E. Haar divergence-free; ordinary Gibbs score S=X log p_{B|C} has E[S|C]=0. Bounded plaquette Hessians with finite incidence and ℓ² norm give |X² log p|≤C beta independent block volume. Conditional Haar IBP E[S²|C]=−E[XS|C]≤C beta. Cauchy and section1 yield

    E |E[h S|C]|² ≤ C beta E |E[h|B,C]−E[h|C]|² ≤ C_P beta N(ad)³.

IBP equals E[hS|C]=−E[Xh|C] for smooth h (finite cutoff positive smooth kernel). Also true for E-adaptive frozen directions under compatible packing from section2. This is a signed conditional MEAN derivative, not conditional gradient-norm or desired late-response lower bound. Directions must not depend on active variables.

## 4. Cap-free nonlinear signed information

Auxiliary Gaussian channel Y_lam=lam H+Z independent standard normal, ordinary field marginal unchanged. I(Y:field)≤lam²/2 by relative entropy to independent Gaussian reference. Given exterior of separated active blocks, conditional product implies sum_i I(Y:B_i|E)<=I(Y:all active|E)≤I(Y:field); conditional B_i independent exterior beyond C_i given C_i, so I(Y:B_i|C_i)<=I(Y:B_i|E). Therefore packed conditional infos sum≤lam²/2. For shift δH=tau_z H−H and H_t=H+tδH, conditional Gaussian channel density flow ∂_t ρ=−lam ∂_y[ρ E(δH|Y_t,C)], score −E[Z|Y_t,C]. Integration by parts and E δH Z=0 give exact

    d_t h_diff(Y_t|C)=lam² E[δH(H_t−E[H_t|Y_t,C])].

By Cauchy ≤lam²||δH||₂||H_t||₂≤C_P lam² a|z|. Same for (B,C), average over packed shifts radius R, optimize R~d^(3/4)a^(-1/4),

    I(Y_lam:B|C)≤ C_P lam²[(d/R)^3+aR]≤C_P lam²(ad)^(3/4).

Possible same common E with compatible subgroup. This is whole noise-smoothed distribution local conditional information, not just clipping. At each finite cutoff H bounded, sufficient for differentiation; no uniform bound used. Direct Hilbert proof sharper for signed linear projection. A finite local information bound does not control total joint-cut information.

## 5. Marked conditional entropy and mean force (additional squared-mark hypotheses)

For actual normalized v=h²/N (or adjoint pushforward), cap v≤exp(9L), L=log(1/a), spatial translation L1 modulus O(a|z|) as #290/#304. Let nu=v mu. Conditional DLR entropy E_DLR(B)=D(nu_BC||nu_C mu_B|C)=D(nu_BC||mu_BC)-D(nu_C||mu_C). For M separated translated blocks, freeze exterior E; product conditional, chain/subadditivity and data processing give sum E_DLR(B_i)≤D(nu||mu)≤9L. Translated marginal densities bounded by exp(9L) and L1 shift ≤C aR. Standard scalar x log x continuity on [0,M0] and Jensen: entropy difference ≤C δ(1+log M0+|log δ|). Thus local conditional entropy ≤C_P L[(d/R)^3+aR] optimized to C_P L(ad)^(3/4), also arbitrary temporal extent. Hellinger inequality gives E (sqrt(E[h²|BC])−sqrt(E[h²|C]))²≤N E_DLR(B). Controls local RMS, not full exterior.

For frozen-collar direction X in section3, ordinary score S has conditional subGaussian mgf exp(C beta t²/2): Haar flow preserves volume and log p(Phi_t u)−log p(u)=tS(u)+O(C beta t²). Variational relative entropy gives |E_nu[S|C]|²≤2 C beta D(nu_B|C||mu_B|C); integrate to get

    E_nu |E_nu[S|C]|²≤C_P beta L(ad)^(3/4).

Conditional ordinary IBP identifies E_nu[S|C]=−2E_mu[h Xh|C]/E_mu[h²|C] when denominator positive. This controls mean drift, not local marked score variance or entire temporal seam denominator. Cannot multiply by arbitrary active-variable-dependent signed terms.

Independently audited orthogonal projection, torus resolvent and conflict coloring, subgroup packing, signed score, Gaussian information and entropy chain. Bounds are actual fixed-period source-relative local estimates under existing normalized spatial difference hypotheses; if only R-scale, retain R. No full-cut first-order completeness, no uniform late-time physical contraction, no continuum mass gap. Keep draft; do not merge main.
