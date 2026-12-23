# Distance-weighted marked source norm for exact Cheb-square witnesses, and its limitation

Status: precise sufficient RG covariance/footprint estimate exploiting temporal separation of signed source translates, instead of paying global strip sup l1. Exact polynomial evaluations and image guard, plus weighted degree obstruction and hybrid filter design. This is a CONDITIONAL norm interface, not a proof actual marked polymer bound, actual source ratio, or continuum gap. No repo writes.

## 1. Distinct mark radius and distance weighting

Actual #210 filtered D source width fixed physical b=2 (or compatible even), reference reading n0 and cut forecast as in 2026-12-23-r7-chebyshev-square-single-cut-filter-certificate.md. The polynomial spectral witness can use sampling step s0>0 an even integer physical multiple, independent of FILTER width b. Define r=exp(−s0 d), q candidate threshold exp(−s0 m_*), polynomial P_m(r)=Σ p_j r^j with |P_m(r)|≥1 for r≥r0=q+δ<1 and low-band small, W=P_m². Actual combined source shifts by j s0 inside same half arc; exact kernel inner products F(n0+(j+k)s0) still use original D, positive buffers/parity. Previous finite-circle identity holds with b in the moment kernel replaced by s0; support/polynomial witness gap would be −log q/(2s0) full selected. Reference h_ref norm²=F(n0)>0, same period. Need 2m s0≤L where L physical margin pre-midpoint.

Suppose actual RG/local source marked footprint estimates deliver for EVERY pair of the translated source differences with valid guards (same actual coefficients and smear) the normalized covariance bound
 |F(n0+(j+k)s0)| ≤ C W_ref [exp(−τ(j+k)s0)+exp(−τ[2L−(j+k)s0])],
where earlier source distance and slab offsets absorbed in C W_ref (same actual source scale), τ>0 uniform physical rate, C W_ref/F(n0)≤C_ref uniform. This is two temporal arc exponential locality on the ACTUAL mixed-source response including all integrated contact terms. It can follow from marked influence/connected polymer budget with both source anchors charged, as temporal's exact RG effective source/contact note; not from unmarked log smallness alone. One may assign each translated local source its own identical complex mark radius quantified on W_ref, rather than coupling one λ to whole l1 source. M37 termwise absolute estimates give this only if their Cauchy radii and prefactors are already source-normalized; shrinking r(F,a) without such control is insufficient.

Then actual nonnegative square-certificate K=Σ_{j,k} p_j p_k F(n0+(j+k)s0)/F(n0) obeys
 **K ≤ C_ref [||P_m||_{ρ,1}² + exp(−2τL)||P_m||_{ρ^-1,1}²]**,
where ρ=exp(−τs0)∈(0,1), weighted coefficient norm ||P||_{x,1}=Σ |p_j| x^j. This is exact algebra of two arcs: exp(−τ(j+k)s0) factorizes both marks; opposite arc grows but is paid by long period. If source covariance has only shorter-arc bound before midpoint, second term unnecessary; keeping both safe. Interpretation: true spatial/temporal locality can charge shifted source marks by their distance from opposite marks rather than global sup over disjoint slab values. The separated local-control strip obstruction does not preclude this linked norm route.

## 2. Cheb weight evaluations and long-period image cost

For Cheb P_m(r)=T_m(2r/q−1)/T_m(1+2δ/q), coefficient signs alternate (positive roots), so for ANY x≥0
 ||P_m||_{x,1}=|P_m(−x)|=cosh(m A_x)/cosh(m A_δ),
 A_x=arcosh(1+2x/q).
Thus
 K ≤ C_ref [cosh²(m A_ρ)/cosh²(m A_δ)+e^(−2τL) cosh²(m A_{ρ^-1})/cosh²(m A_δ)].
If ρ<δ, first term≤4 exp[−2m(A_δ−A_ρ)]→0 (m→∞). Second ≤4 exp[−2τL+2m(A_{ρ^-1}−A_δ)]; choose sufficiently late compatible periods with L≥2m s0 and τL≥m(A_{ρ^-1}−A_δ)+desired margin. This is a linear-in-degree period guard at fixed s0,q,δ,τ, not exponentially large global l1 estimate. Then K small gives exact finite-circle tail η([q+δ,1])≤2K as previous witness note. For fixed target δ>0, choose s0 sufficiently large physical so e^−τs0<δ; actual #210 original filter b remains fixed even, only moment sampling step extends. Need consistent physical τ and reference normalization; increasing s0 does not fix a divergent C_ref(a) because for each fixed m the cutoff limit comes first, and period/source-span constraints prohibit simply m(a)→∞ at fixed p.

## 3. Fundamental limitation of absolute distance-weighted estimates; optional hybrid design

For any degree≤m polynomial normalized |P(r0)|≥1 at r0>0, triangle bound
 if ρ<r0: 1≤|P(r0)|≤(r0/ρ)^m ||P||_{ρ,1}, hence ||P||_{ρ,1}≥(ρ/r0)^m;
 if ρ≥r0: ||P||_{ρ,1}≥|P(r0)|≥1.
Monomial P=(r/r0)^m attains first lower. Thus if using only termwise ABSOLUTE exponential pair decay rate τ, weighted source cancellation cannot certify tail threshold r0≤ρ (m_*≥τ); cannot manufacture stronger physical exponent than locality input. Even r0>ρ, optimal weighted norm alone is monomial, equivalent to late ratio. Full normalized covariance exponential upper with uniform C_ref already implies corresponding threshold directly by accepted phase-averaged moments. Weighted-square route is valuable as a norm interface/finite witness, not a new proof if those strong inputs already assumed. Need truly signed connected cancellations or actual source-conditioned estimate to go beyond available ordinary upper.

Optional mixed monomial-Cheb filter for q<r0 and ρ<r0 when δ≤ρ makes pure Cheb weighted norm grow:
 P_{k,l}(r)=(r/r0)^k · [T_l(2r/q−1)/T_l(1+2δ/q)], degree k+l.
For r≥r0, |P|≥1 (monomial and Cheb monotone positive there). Low r≤q sup ≤2 exp(−k A−l B), A=ln(r0/q)>0, B=A_δ>0. Coefficient signs alternating on nonzero range (roots at0 plus positive), exact weighted norm
 ||P||_{ρ,1}=(ρ/r0)^k cosh(l A_ρ)/cosh(l A_δ)
 ≤2 exp(−k C+l D), C=ln(r0/ρ)>0, D=A_ρ−A_δ.
Choose k C−l D→+∞ (if D>0, k/l>D/C; if D≤0 no compensation needed); low suppression also improves as kA+lB. This gives explicit tradeoff between degree/physical span and weighted marked norm, square preserves finite-circle nonnegative image. In some q,δ,ρ regimes pure monomial has smaller condition or shorter effective span, so no universal preference. Image weighted norm at ρ^-1 explicit same formula, long-period guard accordingly. Any rational filter would need a separate resolvent/majorant evaluation in ordinary moments; not directly free here.

## 4. Actual M37 next requirement

Local separated-controls obstruction shows global strip sup cannot be cheaply reduced for Cheb temporal source. Distance-weighted marked source pairing can legitimately bypass that sup if RG provides exact local marker estimates incl source contact terms, on actual reference source scale, and source supports translated with certified footprint. The present theorem gives algebra and filter design once those estimates known, and explicit reason unnormalized Cauchy radius or absolute locality not enough. It does not prove such actual full Wilson source relative bound, no #64 coefficient substitution, no continuum-gap claim. No repo writes.
