# Actual Chebyshev signed source: separated local controls cannot remove analytic l1 growth

Status: exact source-relative lower on real (hence analytic strip) sup norm for any control representative whose ACTIVE links lie only in disjoint local neighborhoods around the temporally separated actual smear placements. Applies to actual registered polynomial coefficients without knowing them, whenever reference F>0. This is a limitation of local-independent elimination, not a counterexample to arbitrary controls spanning half arc, spectral witness decay, full Wilson or continuum gap. No repo writes.

## 1. Actual same-cut Cheb source and separated smears

Use independently verified 2026-12-23-r7-chebyshev-square-single-cut-filter-certificate.md. Fix actual finite periodic Wilson law, compatible even physical filter shift b=2, opposite raw cut pair O, base reading n0 and all single-cut Cheb shifts valid with buffers. Actual bare registered P_q fixed local polynomial (coefficients abstract), gauge invariant real, spatial reflection R (coordinate1 about origin) odd, time-even. Smear with prescribed #64 radial bump radius1/4 physical, translates in time. In one half arc define ordinary smear placement A_k as polynomial source at consecutive centers separated by physical b, k=0,...,m+1. Actual filtered difference S_k=A_{k+1}−A_k (late minus early; reverse global sign immaterial). This is exact marked commutator assignment; n shift by 2kb moves source placement kb within same fixed half arc. Base cut forecast h_ref=E[S_0|O], ||h_ref||²=F(n0)>0 by actual reference. Cheb polynomial P_m(r)=Σ_{k=0}^m p_k r^k with real coefficients, actual combined source S_m^comb=Σ p_k S_k. Telescope raw temporally translated polynomials:
 S_m^comb=Σ_{k=0}^{m+1} d_k A_k,
 d_0=−p_0,
 d_k=p_{k−1}−p_k (1≤k≤m),
 d_{m+1}=p_m.
This identity uses exact same stencil/time profiles, not approximation.

At sufficiently fine mesh actual fixed stencil physical radius O(a); each smear temporal support width≤1/2+O(a), so b=2 leaves gap. Choose translated active raw link neighborhoods I_k around each A_k (reflection symmetric spatially, strictly inside half arc), containing its source support if desired, with sufficiently small physical temporal collar that different I_k are disjoint and NO plaquette touches two different I_k. Let J_k exterior links on which conditional A_k mean after integrating I_k can depend: outer links in A_k support (none if fully contained) plus exterior links of plaquettes incident to I_k. Require J_k pairwise disjoint, similarly feasible if time neighborhoods plus one plaquette layer remain separated across b. Need not be spatially small (can take whole slice slabs), but temporal disjointness essential; all I_k disjoint from observed cut O. These are explicit local-control geometry hypotheses; not asserted for arbitrary active sets. I_k exact time translates of same shape, R-invariant, each A_k reflected sign −.

Actual Wilson conditional law on union I=∪I_k given all remaining y is product over blocks: plaquette action local and no plaquette touches distinct blocks, so density factors depending on shared exterior only (here J disjoint stronger). Define
 h_k(y_{J_k}) = E[A_k | outside I_k] = E[A_k | outside I].
Depends only J_k by locality, real continuous analytic (positive finite conditional partition), all translates same function norm M=||h_k||_∞. Reflection R of spatial coordinates sends exterior assignments y→Ry on J_k and block to itself, conditional weights invariant, A_k changes sign, so h_k R-odd and its range symmetric [−M,M] (extrema exist compact). No independence assumption on actual marginal of exterior variables required for a sup argument: any joint assignment of disjoint raw link sets J_k is permitted in first place (raw product group, actual finite Gibbs strictly positive; gauge invariance doesn't impose hard constraints).

## 2. Any conditional controls restricted to union of separated neighborhoods retain l1 in global sup

Let C be ANY polynomial sum of weighted divergences with active derivative links all in I (trial polynomials may depend globally, not required disjoint support; if used for RG mixed arc covariance still ensure own-half measurability separately). Exact Haar IBP gives E[C|outside I]=0 since each conditional-zero when its active link integrated. More generally ANY integrable C conditional-null with respect to outside I works. Thus representative R_m=S_m^comb−C satisfies
 E[R_m|outside I]=Σ_k d_k h_k(y_{J_k}).
Conditional expectation is average under positive real Wilson density, so
 ||R_m||_{sup,real} ≥ sup_{y} |Σ d_k h_k(y_{J_k})| = M Σ |d_k|.
Equality of RHS because J_k disjoint (raw assignments independent as admissible configurations, not actual probability independence) and each h_k attains ±M by R oddness. If superscript analytic strip norm includes real configurations, it is no smaller. Conditional identity a.e. can be upgraded continuous for polynomial reps because actual exterior law positive on compact raw group and conditional kernels continuous; essential sup same anyway.

Reference cut O subset outside I, tower:
 h_ref=E[S_0|O]=E[h_1−h_0|O], so sqrt F(n0)=||h_ref||₂≤2M.
Since F(n0)>0, local mean norm nonzero even though actual coefficients not provided. Consequently
 **||S_m^comb−C||_strip / sqrt(F(n0)) ≥ (1/2) Σ_{k=0}^{m+1}|d_k|.**
This is exact actual source-relative lower, no Haar/source-degree factor, cut geometry or volume dependence beyond disjoint-block hypotheses. It is a statement about GLOBAL sup/strip norm, not an arbitrary marked norm that treats translated source clusters separately. It is stronger than generic high-degree obstruction because source here IS the actual fixed registered evaluator with temporal Cheb shifts.

## 3. Cheb alternating coefficients give sharp raw l1 lower

For Cheb P_m(r)=T_m(2r/q−1)/T_m(1+2δ/q), all roots positive (in (0,q)), real coefficients strictly alternating (leading positive). Thus 
 Σ_{k=0}^{m+1}|d_k|=|p0|+Σ_{k=1}^m(|p_{k−1}|+|p_k|)+|p_m|=2||p||_1.
Hence any such local-active representative
 **||S_m^comb−C||_strip / sqrt(F(n0)) ≥ ||p||_1 = cosh(m Aq)/cosh(m Aδ) ≥(1/2) exp[m(Aq−Aδ)],**
Aq=arcosh(1+2/q), Aδ=arcosh(1+2δ/q), Aq>Aδ for 0<δ<1−q. This is precisely raw polynomial coefficient growth (square witness l1=||p||_1²); local eliminations within separated smear neighborhoods cannot eliminate it from global sup source norm even if each local conditional mean is small. If use generic real p not alternating, bound is total variation Σ|d|/2, may smaller; Cheb as specified exponential.

## 4. Implication and limits for M37

M37 Cauchy source premise charges analytic sup and source support. This proves that merely independent local conditional elimination around each temporal placement does NOT exploit Cheb spectral cancellation in global source sup relative to actual F(n0): local block outer configurations can align signs freely. The exact local holomorphic quotient theorem gives upper ≤local h strip but cannot overcome this lower in separated neighborhoods. To improve analytic representative norm one needs controls changing intervening temporal gap variables/common outer dependencies (so local h_k no longer freely assignable), a source norm that genuinely captures linked temporal cancellations rather than global sup, or a different filter design. Actual full-half-arc conditional forecast may still be tiny (target witness) — its outer variables shared across all shifts, unlike this restricted complement. This lower does NOT apply to controls spanning intervening links or larger blocks whose exterior supports overlap, nor prove uniform witness impossible.

For an RG source polymer norm that takes max local term rather than global sup, this exact lower is not automatically the same norm; if it dominates full sup divided by number of contributing slabs, would still see exponential up to polynomial, but general marked norms require separate proof. No assertion M37 cannot exploit more structured spectral/linked norm. The exact source covariance quotient with full active half arc remains valid. No full continuum gap claim; no repo writes.
