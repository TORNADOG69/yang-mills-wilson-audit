# Sharp thermal derivatives of the exact adjoint two-cut forecast by translated marked tails

21 December 2026. Base 9179cb5. Actual isotropic finite SU(2) Wilson ring, fixed physical period P and spatial extents before cutoff removal, L=log(1/a), beta>=1 in accepted logarithmic band when needed. Uses same registered reflected source, fixed physical guards, compatible even repeated cells, calibration and translation hypotheses in Astra's Wilson-Translated-Marked-Tails-2026-12-21.md and #244/#290. No uniformity in later period limit or mass-gap claim.

Take n=P/a even, H=n/2, unmarked positive arc K=T^H, actual J=T^s A T^r, s+r+ell=H, s,r>=1, k=n/ell compatible even. Cut law mu_C=K² Haar/Z, Z=Tr T^n, h=J/K real. N=E h²=||J||HS²/Z and R=(Tr|A|^k/Z)^(2/k), N<=R by same-period Schatten Holder. If N=0 derivative statements vacuous. Full original ring measure mu. Ordinary joint deficit #36 for X_p=beta(1-ReTr U_p/2), deterministic distinct plaquettes B and 0<alpha<1:

    E_mu exp(alpha sum_B X_p) <= (1-alpha)^(-3|B|/2).

Actual normalized registered density w=h²/N has inherited fixed-period hypotheses E w=1, 0<=w<=exp(9L), ||w-tau_z w||_1<=C_P a |z|_1 for spatial shifts, on valid extracted aligned watchpoints. These are NOT general cut-mark properties. Cbar is adjoint image of both actual cuts and g=E_mu[h|Cbar]=E_mu[F|Cbar]. We prove sharp local ||Dg||²<=C_P beta R and ||D²g||²<=C_P beta² R for fixed invariant cut-link directions, relative to ORIGINAL N,R, not divided by possibly smaller g norm.

## 1. Translated marked tails inherited through conditioning

Let wbar=E[w|Cbar], lifted to full ring. It preserves unit mass and cap; projection commutes spatial shifts because Cbar is translation-covariant and mu invariant. L1 contraction gives the same modulus ||wbar-tau_z wbar||_1<=C_P a|z|. The translated-tail proof only uses these properties, not w being a square. For any such normalized density v, including w and wbar, θ=1/128, Y=exp(θ sum_B X), b=|B|<=L, Yc=min(Y,a^(-1/4)). Write R_alpha=(1-alpha)^(-3/2). Since 64θ=1/2, E v(Y-Yc)<=exp(9L) a^(63/4) R_(1/2)^b=o(1). Among shifts within a spatial cube side floor(a^-1/2), greedily choose M>=c a^-3/2/b² disjoint translated plaquette LABEL sets (each chosen shift rules out at most b²). No independence or disjoint link supports needed. Ordinary joint product moment bounds each j-subcollection of shifted Yc by R_θ^(bj). The translation modulus times cap bounds shifted truncated mean discrepancy by C_P a^1/4.

Set δ=a^1/4, Bcap=a^-1/4. Convexity e^(δ x)<=1+(e^δ-1)x on [0,1] and product expansion give log E exp[(δ/Bcap) sum_z tau_z Yc]<=M(e^δ-1) R_θ^b/Bcap. Since Ent(v|mu)<=9L, entropy inequality gives average translated expectation <=9L Bcap/(M δ)+[(e^δ-1)/δ] R_θ^b. First term O(a L³), second multiplier tends to one. Restore truncation and translation errors:

    E_mu v exp(θ sum_B X_p) <=(1+o_P(1)) R_θ^b.

In particular E v (1+sum_B X)^j<=C_{P,j} for fixed B,j. This is local O(1) marked deficit, not global entropy O(1). For v=w, weighted expectation of ordinary bridge conditional local temporal deficit equals its full-ring marked expectation because w C-measurable. Similarly v=wbar and Cbar. In particular for #282/#285 K_θ/K=E_bridge exp(θ X_p), Z^-1 int J² K_θ/K=N E_mu w exp(θ X_p)<=C_P N. This pays actual same-period contact-free denominator, not signed seam covariance or unequal-arc ratio.

## 2. Raw and adjoint score identities and marked moments

Let p positive smooth raw-cut density and fixed unit invariant Haar D, or bounded combination on FIXED finite set of links. l=Dp/p, r=D²p/p. Finite SU2→SO3 cover has uniform Haar fibers, weights E_s=p_s/sum_t p_t on local lifts; D lifts corresponding invariant direction, commutes deck center transformations. For pbar adjoint marginal,

    lbar=Dpbar/pbar=E_s l, rbar=D²pbar/pbar=E_s r, D lbar=rbar-lbar².

For full-ring density rho, S=D log rho, S'=D² log rho, differentiate positive marginal integrals: l=E[S|C], r=E[S'+S²|C], lbar=E[S|Cbar], rbar=E[S'+S²|Cbar]. Fixed local Wilson action derivatives give |S|²<=C beta Y, |S'|<=C beta, Y=1+sum_B X of fixed incident faces. First deficit derivatives O(sqrt(d)), second bounded. Conditional Jensen gives l²<=C beta E[Y|C], r²<=C beta² E[Y²|C], and analogous adjoint bounds. All fixed marked moments then follow section 1, because v cut measurable:

    E h² l²<=C_P beta N, E h²(l^4+r²)<=C_P beta² N,
    E_Cbar g² lbar²<=C_P beta N,
    E_Cbar g²(lbar^4+rbar²)<=C_P beta² N,

where g²<=E_s h²=N wbar. No number of center lifts enters. No two-cut uniform higher Lp claimed.

## 3. First derivative

Exact #282 integration by parts Z||Dh||²=||DJ||HS²+int J² D²K/K. Fixed incident action budget gives D²K/K<=C beta E_bridge[Y|C] including temporal integration and spatial half weights. Section 1 pays marked expectation O(beta N); #255/#290 differentiated numerator <=C beta R using even cyclic trace and Schatten, hence ||Dh||²<=C_P beta R. Also directly #290. Finite-lift quotient derivative

    Dg=E_s Dh+E_s(h l)-g lbar.

Jensen and marked score moments give ||Dg||²<=C_P beta(R+N)<=C_P beta R. This removes logarithmic entropy-only loss without coincident source square.

## 4. Second derivative, no cross-lift derivative-tail assumption

Use actual #290 raw fixed-order estimate ||D²h||²<=C beta² R for fixed combinations of directions. That proof controls numerator D^jJ through order4 by adjacent action derivative polynomial beta^(j/2) in fixed local X; absorb into small tilt #36 in even cyclic trace/Schatten. Ratios D^qK/K are conditional slab score polynomials; marked w Jensen controls coefficient derivatives of K D^(j-i)(K^-1). Integration by parts moves derivatives from J to coefficient and D^(2i-l)J, giving beta^j sqrt(NR) squared norm. No full-growing-support derivatives are assumed.

Define I_h=E_muC l² |Dh|². Haar-divergence-free D and smooth positive p yield exactly by ordinary compact-group IBP:

    I_h=-E h l² D²h-E h l(2 D l+l²)Dh.

D l=r-l². Section 2 gives ||h l²||², ||h(2D l+l²)||²<=C beta² N, hence Cauchy I_h<=C beta sqrt(N)||D²h||+C beta sqrt(N) sqrt(I_h). Use raw L2 estimate and absorb to obtain I_h<=C_P beta² R. No normalized density or translated mark assumption on |Dh|².

Ordered quotient second derivative:

    D²g+2 lbar Dg=A_g,
    A_g=E_s[D²h+2l Dh+r h]-g rbar.

All terms have L2 norm <=C beta sqrt(R) by Jensen, raw second derivative and I_h plus marked r,rbar. To bound remaining score product set I_g=E_muCbar lbar² |Dg|². Same Haar IBP under smooth positive pbar:

    I_g=-E g lbar² D²g-E g lbar(2 D lbar+lbar²)Dg
        <=C beta sqrt(N)||D²g||+C beta sqrt(N)sqrt(I_g).

Weighted coefficients controlled because g²<=N wbar and 2D lbar+lbar²=2rbar-lbar². Absorb sqrt(I_g) to get I_g<=C beta sqrt(N)||D²g||+C beta² N. Quotient equation now gives ||D²g||²<=2||A_g||²+8 I_g<=C beta² R+C beta sqrt(N)||D²g||. Absorb final term, N<=R. Thus ||D²g||²<=C_P beta² R, without assuming any small unknown constant. Finite-cutoff smoothness justifies IBP and finite unknown norms before the ordered limit. Mixed fixed directions follow from polarization for D1,D2,D1+D2, commutator is bounded first derivative on same link or zero on different links. This covers fixed local combinations only.

## 5. Local SO(3) representative of actual source under repaired restriction (#301)

For an actual registered contractible finite stencil O_x with polynomial coefficients/norms and first derivatives, the repaired good matched ensemble nu and grouped small center gas of #301 give a bounded local approximation to E_nu[O_x|full adjoint Ubar]. Use complete inner reference polymer patch radius R0 fixed in lattice units with bounded outer repair/fill/island margin, empty exterior. Dobrushin comparison error <=C ||O_x||inf epsilon^-1/2 q_c^(cR0-C)/(1-q_c); beta≥cL allows fixed R0 large enough for any prescribed a^N, paying all polynomial smear coefficients and amplitudes. Local base sign solution on contractible patch is unique modulo center gauge, hence reference mean is gauge invariant and local; may set invalid data zero via local invariant checks. Physical range aR0→0. No actual nonlocal continuous marginal mixing proved.

On fixed repair/sign/combinatorial strata its local derivative is E D O_x + beta Cov(O_x,sum_inc eta* zeta_p D u_p), bounded C(||O_x||C1+beta||O_x||inf). For finitely many flag threshold strips of width δ (rough threshold, trace zero, principal lift-section cut), probability <=C(1+beta)^(3/2) δ: freeze one private link, ordinary conditional vMF density sup/Haar <=C(1+beta)^(3/2), Haar trace density bounded. Same under nu by high-probability restriction. Smooth with nonnegative normalized central bump on finite product SO3 at radius δ=a^K, commuting local gauge left/right action. Off crossing strata Lipschitz error, on crossings bounded sup. Lp error <=C[(||O_x||C1+beta||O_x||inf)δ+||O_x||inf((1+beta)^(3/2)δ)^(1/p)], derivative order j cost O(||O_x||inf δ^-j). Choose K fixed for arbitrary polynomial precision. These local smooth representatives G reproduce actual separated source means and mixed pair covariance to arbitrary polynomial error via total covariance and #301; equivalently first and separated mixed derivatives of log normalization of nu_adjoint exp(sum lambda_i G_i) at λ=0. No finite nonzero λ, physical derivative uniformity, or same-slab covariance equality inferred.

For fixed bare stencil thermal variance lower c beta^-2 with coefficient shape ratio polynomial beta (#248), center residual E Var(O_x|Ubar)<=C||O_x||inf² exp(-c beta): nearby rough event is rare and otherwise all affecting small polymers low with rare occupation. For dense smear sum f_x O_x, near pairs controlled by Cauchy from residual variances, far pairs by uniform center Dobrushin with lattice-distance decay. Summing polynomial shell counts yields kernel l1<=C||O_x||inf² exp(-c' beta); hence E Var(sum f_x O_x|Ubar)<=C||O_x||inf² exp(-c' beta) sum f_x². Thus #249's dense bare lower c beta^-2 sum f² survives conditional center integration in this polynomial-beta ratio regime, not a propagated lower response.

Exact adjoint g is smooth stand-in for repaired nu forecast of local equivalent source: variational TV gap ||E_nu[F|Cbar]-g||²_{L²(nu)}<=12F_a² TV(mu,nu), arbitrary polynomial error under source bound, then local approximation by contraction. Derivative norms of exact g under nu dominated by mu/(1-TV). Do not differentiate truncated nu itself or claim convergence of its forecast derivatives.

## 6. The remaining signed seam term

For same-period reflected seam tilting #285, inward martingale refinement M_j with E[M_j|old cuts]=h yields Γθ=-Re E[h(M_j-h)(exp(θX)-1)] because the martingale increment has mean zero conditional on old cuts. Cauchy and section 1 for θ sufficiently small give |Γθ|<=C θ sqrt(N (E M_j²-N)). This is source-relative small if inward short-arc gain o(N); precisely the unresolved unequal-arc comparison. It is NOT supplied by the positive thermal score bounds. No actual signed seam decay inferred.

Independent audits checked cap/modulus pushforward, entropy truncation, weighted score local moments, raw #290 prerequisite including order-four numerator, both compact IBPs, polarization, and local source approximation. Fixed physical period/volume and actual registered hypotheses only. Collective full-cut lower response, unequal-arc relative comparison and uniform physical D(u+b)<=qD(u) with q<1 remain open. No continuum mass gap. Keep draft, do not merge.

## 7. Audited extension to every fixed-order locally weighted adjoint derivative

The quotient admits a direct all-order argument avoiding recursion in unknown g derivatives. Let P be uniform finite-cover averaging (not ordinary conditional weights), so g=P(ph)/pbar and pbar=Pp. For fixed repeated Haar D,

    D^j g = E_s sum_{i=0}^j c_i D^i h,
    c_i = sum_{k=i}^j binom(j,k)binom(k,i) [pbar D^{j-k}(pbar^-1)] [D^{k-i}p/p].

Ratios r_m=D^m p/p and their barred versions are conditional local action derivative polynomials of thermal degree m (a factor beta^(m/2) times fixed polynomial of X); D r_m=r_{m+1}-r_1 r_m, and similarly for barred ratios. Derivatives of reciprocal-density coefficients are polynomials in these ratios. Every D^l c_i has thermal degree j-i+l. Mixed raw/adjoint marked score moments are controlled by Holder with w on raw factors and E_w f(Cbar)=E_wbar f on adjoint factors, using section 1. No derivative-mark translation is required.

For fixed local weight W=(1+sum_B X)^m define Wbar=E_mu[W|Cbar]. Then E_mu W |D^j g|²=E_Cbar Wbar |D^j g|². Each fixed-order D^l Wbar is obtained by differentiating the positive weighted marginal integral and its denominator: numerator conditional expectations of rho^-1 D^k(rho W) and combinations with barred score ratios. Local D^r X has thermal bound beta^(r/2) poly(X) (r=1 gives sqrt(beta X), r>=2 O(beta)); all coefficient moments under wbar therefore cost beta^(l/2) with constants depending on fixed orders, by section 1. This argument does not claim weighted derivative estimates for any growing B.

Jensen gives E W|D^j g|² <=(j+1) sum_i E_raw Wbar |c_i|² |D^i h|². Integrate by parts i times on compact raw-cut Haar with weight p*Wbar*|c_i|²:

    E Wbar |c_i|² |D^i h|²
       = (-1)^i Re sum_{l=0}^i binom(i,l) E h p^-1 D^l(p Wbar |c_i|²) D^{2i-l} h.

By the fixed mixed marked coefficient moments just established, the norm of h p^-1 D^l(p Wbar |c_i|²) is <=C beta^(j-i+l/2) sqrt(N). Pair with #290 fixed raw derivative bound at order 2i-l. Its initial squared norm <=C beta^(2i-l) sqrt(NR) gives E W|D^j g|²<=C_j beta^j N^(3/4) R^(1/4); its iterated near-N form gives, for every fixed q>=2,

    E_mu W |D^j g|² <= C_{P,j,m,q} beta^j N^(1-2^(-q-1)) R^(2^(-q-1)).

Indices q are fixed before refinement; no uniform q→infinity or growing collection of directions is justified. Applied to the angular Laplacian estimate of #255/#290 for an eligible free off-cut spectator, the same weighted gradient/Hessian control and angular ellipticity give the per-link bound

    E Var_ang,e(g) >= c_q (1+beta)^(-2) (E |grad_e g|²)^2/[N^(1-2^(-q-1)) R^(2^(-q-1))].

Two independent derivations audited the quotient coefficients, marked weighted marginal differentiation and all-order compact integration by parts, including the exponents. This sharpens the local upper-bound result, including weighted derivatives and angular criterion, but does not supply a positive collective actual propagated gradient or the missing physical decay. No additional mass-gap claim.
