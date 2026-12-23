# Exact thermal energy-difference spectral window from accepted #64 moments, and nonnegative Bernstein-square certificate

Status: actual same-period Wilson source trace using exact #209/#210 filter and accepted ordered phase-averaged #64 moment limits. No vacuum identification, no concrete section coefficients needed for conditional theorem (actual source fixed by accepted family). Exact finite-circle low-energy window polynomial witness with ordinary polynomial-control upper/lower certificates. Necessary/sufficient in principle for phase-averaged positive spectral edge (strong enough for selected gap); no uniform witness inequality proved. No continuum claim. Public-safe proof; no repo writes.

## 1. Actual source-weighted energy-DIFFERENCE probability at fixed reference

Use accepted #64 bare source polynomial P_q and actual radial spacetime smear. At finite a, period p, Hermitian smeared slab A, actual normalized positive transfer (Perron1), #209 filtered F(n)=B(n−b)+B(n+b)−2B(n) has nonnegative spectral sum of pairs
 |A_ij|² f_b(d) exp(−t E_i−(M−t) E_j),
 d=|E_i−E_j|, f_b(d)=2(cosh(bd)−1),
up to common same-period positive factors. Here physical total blank M=p−2w, short blank t=4+n−w (source centers separated by 4+n, slab width w), b fixed physical shift. Equivalently source center midpoint margin L=p/2−(4+n), independent of slab width. Symmetric pair grouping i,j by Hermitian A gives dependence on reading via cosh[d L]; equal energy pairs removed exactly by f_b, including degeneracies. Strict positive buffers mean zero transfer eigenvalues contribute zero (nonzero pairs have finite E); no assertion this source measure is vacuum or a physical single-particle spectral measure.

Choose b=2 even physical from outset (parity works all accepted meshes; exact two-cut polynomial-control norm note) and fixed physical reference n0>b on b-grid. For accepted extraction p_k, #64 normalized R(n)=lim_k lim_N B(n)/B(0)=∫λ^n dν(λ) phase-averaged spectral probability. #210 G(n)=lim F(n)/B(0)=∫λ^(n−b)(1−λ^b)² dν. Selected shear has nonzero finite positive-energy weight, phase continuity/full support gives G(n0)>0. Thus on sufficiently late p_k and sufficiently fine meshes at each such period F(n0)>0 (B(0)>0 eventually, fixed-period mesh limits eventually positive). Group actual finite spectral source pairs into probability μ_{N,p}^{n0} on d≥0 by their NONNEGATIVE filtered weights at n0, normalized by actual F(n0) (common period/source scalar cancels). Let L=p/2−(4+n0)>0. For physical shift s≥0 with s≤L and valid guards,
 **F(n0+s)/F(n0)=∫ cosh[d(L−s)]/cosh(d L) dμ_{N,p}^{n0}(d).**
This is exact actual finite trace, no cut nesting or vacuum dominance. Denote r=exp(−b d)∈(0,1] and pushforward η_{N,p}. For integer j≥0 with jb≤L, the kernel is
 **k_j(r)=(r^j+r^(2L/b−j))/(1+r^(2L/b)).**
If r=0 considered as limiting cutoff mode, define continuous extension for positive exponents; actual nonzero pairs finite d with strict buffers. At r=1, k_j=1 (filter means d=0 actual mass zero, but limit accumulation can occur).

## 2. Uniform finite-circle kernel error, ordered weak limit without vacuum

For L≥s≥0, subtract pure Laplace:
 cosh[d(L−s)]/cosh(dL)−exp(−sd)
 = (exp(sd)−exp(−sd)) exp(−2dL)/(1+exp(−2dL)).
It is nonnegative and ≤2 s d exp[−d(2L−s)]≤2s/[e(2L−s)] uniformly all d≥0 (if s=0 exact zero). This uses x e^(−cx)≤1/(ec), no source mass assumption. Thus
 |∫ r^j dη_{N,p}−F(n0+jb)/F(n0)|≤2jb/[e(2L−jb)].
For each fixed j, p sufficiently late valid, accepted full mesh limits for F/B(0) at fixed readings and outer extraction give F(n0+jb)/F(n0)→G(n0+jb)/G(n0) in ordered sense. Finite-circle error independent mesh and →0 as p→∞. Consequently
 lim_{k→∞} limsup_{N→∞} |∫r^j dη_{N,p_k}−G(n0+jb)/G(n0)|=0.
(The inner actual moment itself need not have exact limit; limsup is enough.) Define probability η∞ as pushforward r=λ^b of
 dν_filtered(λ)=λ^(n0−b)(1−λ^b)^2 dν(λ)/G(n0).
It has exactly these moments, and since n0>b, both endpoints λ=0,1 removed even if ν had atoms there. Thus η∞ supported (0,1) as a probability (support closure may include endpoints). Polynomial approximation on [0,1] and normalization prove for EVERY continuous f
 **lim_k limsup_N |∫f dη_{N,p_k}−∫f dη∞|=0.**
This is actual finite thermal source ENERGY-DIFFERENCE measure converging in ordered weak sense, not vacuum energy measure. In particular at any FIXED reference n0, any ε>0 choose continuous test 0≤f≤1 supported in compact interval [l,u]⊂(0,1) with η∞ expectation≥1−ε; then eventually actual source transition d∈[−log u/b,−log l/b] has mass≥1−2ε. Does not require actual source coefficients, fixed-period heat trace or vacuum overlap beyond accepted #64. It gives a real finite physical energy-difference window nondegenerate at each fixed reference. But lower difference threshold l/u may change with n0 and shrink toward zero as n0 becomes late, exactly the gap issue; no uniform q follows. Do not confuse such window with spatial momentum or vacuum E_i window.

## 3. Exact finite-circle NONNEGATIVE polynomial spectral witness for low differences

Fix candidate q∈(0,1) for r=exp(−b d), δ>0 with q+δ<1, θ=q+δ/2. For integer m with mδ²>1, define Bernstein step polynomial
 B_m(r)=Σ_{k=ceil(mθ)}^m binom(m,k) r^k (1−r)^(m−k).
For r∈[0,1], it is Binomial(m,r) probability empirical successes ≥ceil(mθ)/m, hence 0≤B_m≤1. If r≤q, successful event K≥ceil(mθ) implies K/m≥θ, deviation≥δ/2. If r≥q+δ, failure K<ceil(mθ) implies K/m≤(ceil(mθ)−1)/m<θ, deviation≥δ/2. Ceil correction therefore harmless in BOTH directions (strict inequality on failure), not requiring approximate threshold. Chebyshev Var(K/m)≤1/(4m) gives
 B_m(r)≤ε_m:=1/(mδ²) on r≤q,
 B_m(r)≥1−ε_m on r≥q+δ.
(Sharper Chernoff optional; Chebyshev sufficient.) Each term power-expansion l¹ coefficient norm≤binom(m,k)2^(m−k); sum ≤3^m. Define SQUARE polynomial W_m=B_m²=Σ_{j=0}^{2m} a_j r^j, real degree≤2m, l¹ coeff≤9^m, nonnegative on ALL real r including r^−1≥1. On [0,q] W≤ε_m², on [q+δ,1] W≥(1−ε_m)².

Require maximum shifted reading valid pre-midpoint: 2mb≤L (and original positive guards); p sufficiently large for each fixed m. Use exact k_j identity from §1:
 K_m:=Σ_{j=0}^{2m} a_j F(n0+jb)/F(n0)
 =∫ [W_m(r)+r^(2L/b) W_m(r^−1)]/[1+r^(2L/b)] dη_{N,p}(r).
At r→0, polynomial degree≤2m and exponent2L/b≥4m, image term tends0 (m≥1), continuous interpretation; r=1 harmless. Both terms numerator nonnegative (square), hence exact integrand ≥W_m(r)/2 even finite circle. Thus
 **K_m≥0,
 η_{N,p}([q+δ,1]) ≤ 2 K_m/(1−ε_m)^2.**
No finite-circle error or asymptotic subtraction required in this SUFFICIENT direction. This is why square (not merely positive Bernstein on [0,1]) matters: image evaluates at r^−1 outside unit interval where signs could otherwise invalidate lower. K_m linear combination signed actual filtered measurements, all same period, coefficient norm reference F(n0); no external normalization.

## 4. Necessary/sufficient family of actual low-weight certificates (phase average)

For every δ∈(0,1−q), suppose unbounded integers m→∞ and numbers ζ_m→0 such that for all sufficiently late accepted periods p (depending m,δ) and sufficiently fine meshes at each p, valid above and
 **Σ a_j F(n0+jb) ≤ ζ_m F(n0).**
Then actual low-energy-difference tail η_{N,p}([q+δ,1])≤2ζ_m/(1−ε_m)^2. Ordered weak convergence §2 implies limiting measure has no mass on (q+δ,1] (use continuous functions supported in that open relative interval or portmanteau via continuous approximants), and δ arbitrary gives η∞((q,1])=0. Because filtered density λ^(n0−b)(1−λ^b)² strictly positive on (0,1), original phase-averaged positive-energy spectral measure has no weight for λ∈(q^(1/b),1). By #64 phase-continuity/full-support argument, selected shear cannot have positive weight there; full selected spectral gap≥−ln(q)/(2b) by #55/#64. This is a spectral-window criterion at a FIXED reference n0, not a requirement of late adjacent ratios; m grows to resolve low energy and temporal span of finite polynomial witness grows accordingly. Still a substantial actual dynamical estimate to prove.

Conversely if η∞ supported [0,q] (averaged threshold, possibly stronger than selected-only claim), then for every δ W_m expectation≤ε_m². For each fixed m, exact accepted moments or uniform kernel error give K_m ordered→∫ W_m dη∞; explicitly discrepancy from ∫W_m dη_actual bounded by 9^m·4mb/[e(2L−2mb)] if desired, which tends0 outer p. Thus eventual K_m≤ζ_m for any ζ_m>ε_m² (e.g.2ε_m²), all large periods/fine meshes depending m. Hence family of signed window inequalities is necessary and sufficient for PHASE-AVERAGED threshold, with quantifiers m after geometry-dependent witnesses; selected gap alone need not imply it if other phases low energy. This equivalence is not a new proof that such ζ_m exist.

## 5. Actual ordinary-moment control certificates for these signed combinations

Use independently verified 2026-12-23-r7-actual-registered-filtered-two-cut-polynomial-control-certificate.md. Choose even physical b,n0 on compatible grid, so each F_j=F(n0+jb) equals actual same-period two-cut conditional norm squared of real source difference P_j^{diff}; cut spaces may differ, no nesting needed. Same actual polynomial evaluator and physical profile. For each j use ordinary moment witnesses L_j≤F_j≤U_j:
 L_j=2E[P_j^{diff} G_j]−E[G_j²], G_j polynomial in observed raw cuts;
 U_j=E[(P_j^{diff}−Σ active polynomial weighted-divergence controls)^2].
Controls appropriate to that actual cut, exact conditional mean zero. L_ref=L_0>0. For a_j≥0 use U_j, for a_j<0 use L_j; then
 C_upper=Σ_{a_j≥0} a_j U_j +Σ_{a_j<0} a_j L_j ≥Σ a_j F_j.
Therefore direct finite certificate
 **L_ref>0, C_upper≤ζ_m L_ref**
implies actual K_m≤ζ_m (ζ_m≥0), hence exact low-difference mass bound in §3. No pseudoinverse or conditional density integration needed, just ordinary full Wilson polynomial moments. Controls/dictionaries can share translation symmetry but no requirement all cuts nested or same basis; each actual norm certified separately. First-order control/dictionary completeness at fixed finite lattice ensures if strict signed inequality true there, finite witnesses exist (approximate finitely many F_j with sufficient accuracy charging coefficient l¹≤9^m and positive reference). Uniform construction/degree not established; quantitative per-link controls prior note only aid implementation. Can also combine joint Gram upper/lower in actual common source basis to preserve coefficients.

## 6. M37/linked expansion interpretation and remaining target

Unnormalized signed combo Σ a_j F_j (same period) equals exact mixed connected derivative of log Z with fixed actual left smear and one signed right SOURCE polynomial
 Σ_j a_j [S_right(n0+jb−b)+S_right(n0+jb+b)−2 S_right(n0+jb)],
using actual #64 P_q and radial translated weights. Source support finite physical extent O(mb) for fixed m, R-odd entire smear means one-point zero, so connected derivative equals raw terms. This gives a direct source-rooted M37 observable-carrying RG target: bound the TOTAL signed mixed derivative on actual reference scale F(n0) by ζ_m→0, with cutoff/period ordered as §4. Termwise absolute Cauchy estimates lose coefficient l¹ up to 9^m and smallest physical separation is fixed n0, so no automatic smallness as m→∞. Need preserve temporal polynomial cancellation in connected expansion, or use direct ordinary-moment controls above. This spectral-window certificate can be tried without any vacuum extraction/low-momentum hypothesis, and is logically equivalent to averaged gap when quantified; its required actual small mixed-source estimate still OPEN. No proof full continuum mass gap; no repo writes.
