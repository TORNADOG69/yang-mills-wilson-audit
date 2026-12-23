# Actual #210 antisymmetric source removes the independent one-cut bypass
December 23, 2026. Exact Wilson reflection/separator and positive transfer identities plus a conditional quantitative reduction. The pinned mixing input and remaining source-relative hybrid bound are not proved in actual Wilson.

## 1. Geometry and source parity

Work on a finite periodic time circle of circumference 2M with a compatible lattice and complete raw spatial-link cuts. Let A_s be the actual #64 real smeared registered bare source centered in a slab about s, obtained by translating the same radial bump and real gauge-invariant P_q. It is even under time reflection about its own center by #64's signed subgroup and radial bump. For #210 physical shift b, translate the two nearby source positions to ±b/2 and put H=A_{−b/2}−A_{+b/2}. Its sign under reflection about time zero is −1; in particular mean zero. The fixed original reflection separation is absorbed into the total reflected center distance t=2d (in #64, t includes the baseline physical separation 4). Use only grid-compatible cuts/reflections and valid buffers that contain the full source difference slab strictly in its intended interval.

Near antipodal cut pair A=(L0,R0) has times (−d,M−d). The next pair B=(L1,R1) has times (−d−h,M−d−h), h=b/2. The two-cut reflection norm gives F(t)=||g_A||² and F(t+b)=||g_B||², g_D=E[H|D], as in #210/D13 (if using n as in #64, translate t by baseline separation). Let hybrid pair C=(L0,R1). Write r=M−d−h so R1 is at +r. Assume t+b≤M, hence r≥d+h and mirror slice R1bar=−r is at least as far left as L1 and L0. Let D=(R1bar,R1). Both C and D enclose the source slab. The raw Wilson factor graph exactly separates H from L1 and R1bar given C: every plaquette uses either one spatial slice or two consecutive spatial slices plus temporal links strictly in their interval. Pinning complete spatial raw links on L0 and R1 splits private slab variables into independent parts. With R1 pinned, the remaining graph is a chain from one side of R1 around to the other; L0 separates H from either L1 or R1bar. Thus
g_B=E[g_C|B], g_D=E[g_C|D].
This raw separator is exact. Marginalizing hidden cuts, adding effective long factors that cross the cuts, or changing the source to a different stencil can invalidate the statement. No such approximation is made here.

## 2. Antisymmetry and positive transfer give half-norm one-cut bound

Write g_R=E[H|R1]. Reflection about zero swaps the variables of D=(R1bar,R1) and preserves their joint law; H changes sign. Consequently g_D is antisymmetric under that swap. For any centered real single-slice test f on R1, let same function f be evaluated at R1bar (time reflection preserves orientation of spatial links). Then
E[H f(R1)] = −E[H f(R1bar)] = (1/2) E[g_D (f(R1)−f(R1bar))].
The two slice marginals are identical by stationarity. Moreover, for centered real f the covariance of its identical values at distinct time slices is nonnegative under the finite-period Wilson positive self-adjoint transfer T:
E[f(R1)f(R1bar)] = Tr(T^s M_f T^(2M−s) M_f)/Tr T^(2M) ≥0,
where s is their separation in lattice steps (write all powers in compatible mesh units). For bounded f, cyclic trace is the squared Hilbert–Schmidt norm of T^(s/2) M_f T^((2M−s)/2); L² approximation by bounded functions extends. It suffices to use gauge-invariant f because the conditional source g_R is gauge invariant on the full cut, and its L² dual test may be chosen gauge invariant. Thus the usual physical gauge-projected Wilson transfer suffices. At coincidence the inequality is also immediate. No estimate on the transfer spectrum gap is used.

It follows that ||f(R1)−f(R1bar)||²≤2||f||². Duality and Cauchy in the preceding antisymmetry identity prove
||g_R||²≤(1/2)||g_D||².
This half-norm bound is exact. In particular a generic one-cut forecast is not zero merely from time-even individual source or signed shear: reflection swaps two distinct slices, not fixes each. A single cut on the source-center reflection plane or its antipodal plane IS fixed pointwise and then E[H|that cut]=0 exactly. Neither special plane is R1 in a general late reading.

## 3. Eliminate independent bypass using conditional orthogonal decomposition

Let δ_short bound the centered conditional L² operator from L0 to L1 given each R1 assignment; let δ_long similarly bound L0 to R1bar given R1. These are true pinned channel norms under the actual law, not assumed available on Wilson at physical scales. The means g_R are common to C,B,D by tower. Conditional orthogonality yields exactly
||g_B||²=||g_R||²+||E[g_C−g_R|B]||²≤||g_R||²+δ_short² ||g_C−g_R||²,
||g_D||²≤||g_R||²+δ_long² ||g_C−g_R||².
Combining the second with §2 gives
||g_R||²≤δ_long² ||g_C−g_R||².
Substituting into the first,
F(t+b) = ||g_B||² ≤ (δ_short²+δ_long²) ||g_C−g_R||².
Thus the prior separate one-cut bypass condition θ is unnecessary: only the hybrid residual ratio
K²=||g_C−g_R||² / F(t)
and pinned conditional mixing remain. If F(t)>0, a sufficient same-period watchpoint condition is (δ_short²+δ_long²)K²≤q<1, with correct ordered uniformities. No unconditional raw source variance occurs.

For instance in the proven restricted positive low-beta cap network, if the full separators are valid and the source/circle has the same parity and positive transfer, pinned direct influence bound gives δ_short≤C exp(−σ h), δ_long≤C exp(−σ(r−d)), where C=q_infl/(1−q_infl) and σ in that network's metric. The shortest circle distance is those indicated lengths as r<M, d≥0. Here r−d=M−2d−h increases with period at fixed t, so the right bypass is controlled by the much longer conditional channel. This is only a restricted model metric statement; the actual Wilson physical δ bounds are not known. The conditional inequality remains valid with actual δ norms even if they are close to one, but then gives no contraction by itself.

## 4. Transfer expression for remaining K and a sufficient weighted right-index bound

Use full raw slice transfer T, positive, normalize top eigenvalue to 1 (global scaling cancels normalized path law). Denote positive kernels of T^s by T^s(u,v). For time discretization all lengths are lattice steps. Choose a common central time slab of width w enclosing the two difference sources and complete their raw private integration into one signed kernel N between its boundary cuts. Reflection about center swaps slab boundaries and changes H sign, hence N* = −N for real kernels; no positive-definiteness of N. The near arc between L0,R0 has length M, with unmarked left width x=d−w/2 and right width y=M−d−w/2, both nonnegative with valid buffers. Its signed source kernel is N_A=T^x N T^y. Hybrid arc between L0,R1 has length M−h, signed N_C=T^x N T^(y−h). Assume buffer allows y≥h. Complementary arc lengths are respectively M and M+h. By exact conditional integration over source-containing and source-free slab interiors, the cut marginal density of A is T^M(u,v)T^M(v,u)/Z, the actual near forecast is N_A(u,v)/T^M(u,v), and by symmetry
F(t)=||N_A||_HS²/Z.
The analogous hybrid expressions give
||g_C||² = Z^−1 ∫ |N_C(u,v)|² [T^(M+h)(v,u)/T^(M−h)(u,v)] du dv.
These are full kernel identities (strictly positive transition kernels; if a gauge projection is used the equivalent raw gauge-averaged positive kernels can be used). In particular
K² = {∫ |N_C|² T^(M+h)/T^(M−h) − Z||g_R||²} / ||N_A||_HS².
This identifies the exact residual normalization that is still missing.

One sufficient but potentially too strong bound is a uniform scalar upper D on the endpoint likelihood ratio T^(M+h)(v,u)/T^(M−h)(u,v), together with uniform right spectral moment
L = [Σ_ij |N_ij|² λ_i^(2x) λ_j^(2y) λ_j^(−2h)] / [Σ_ij |N_ij|² λ_i^(2x) λ_j^(2y)].
Here eigenvalues are positive on the relevant gauge-invariant support and top normalized to one; use direct meaning Σ λ_j^(2y−2h) if zeros, with y>h in strict buffer. Then K²≤D L exactly by dropping the nonnegative one-cut subtraction. This source-relative moment concerns the absolute right-hand excitation energy (exp(2h E_j)), not the energy difference. The near F is itself a symmetric positive pair sum because N skew. It does not control common large energies: pairs with nearly equal excited energies can dominate a normalized reference while L is arbitrarily large. Likewise pointwise kernel ratio only compares source-free paths and need not capture the source weighting. The earlier positive cap thermal-pair obstruction is a direct warning. A promising actual Wilson target is instead the weighted integral in the exact K formula, or a genuine bound on its right-index energy moment for the registered source under the ordered thermal limits. Mere Sound or arbitrary slab insertion cannot provide it.

No continuum mass-gap claim. This theorem removes one independent bypass unknown using actual source antisymmetry and transfer positivity, but does not establish pinned physical Wilson mixing or the remaining relative hybrid residual. No new source stencil or continuum limit assumed.

## 5. Optional inner-symmetric-cut residual split

Let E=(L0,mirror L0 at +d). It is the symmetric INNER pair about the difference-source center; valid buffers ensure H lies strictly inside. The pre-midpoint relation r≥d+h makes E a complete separator of H from C (shared L0), by the same Wilson factor graph. Write g_L=E[H|L0]. If δ_R,long bounds the centered conditional L² channel from +d to R1 given L0, orthogonal conditioning gives
||g_C||² = ||g_L||²+||g_C−g_L||² ≤ ||g_L||²+δ_R,long²||g_E−g_L||².
Since L0 is part of near A, ||g_L||²≤F(t). Dropping the nonnegative g_R term in K numerator yields
K² ≤ 1 + δ_R,long² ||g_E−g_L||²/F(t).
The new remainder is a strictly source-relative comparison between the actual symmetric short-bridge forecast and the antipodal reference, not the raw source variance. In restricted cap direct mixing, δ_R,long decays with separation r−d (same long distance as δ_long). A period-uniform bound on the remaining relative short-bridge residual would therefore make K² approach at most one as the period grows at fixed t, and the short-channel δ_short would be the only surviving contraction. This relative bound is not automatic: the prior thermal-pair insertion can have a large joint short-bridge normalized source while its antipodal reference is much smaller. One-sided positivity of a gauge-invariant source or its Taylor calibration does not imply this quantitative estimate. The exact raw separator in this section again requires complete spatial cuts, not marginal stochastic observations.

## 6. Exact limiting sharpness on the positive cap thermal-pair model

Use the two independent annular cap chains of the prior positive thermal-pair note. Product normalized transfer T has two chosen orthonormal excited modes φ,ψ with eigenvalues α and α exp(−ε), respectively; α is the largest nontrivial eigenvalue (choose the first chain's fundamental at larger β). The Hermitian bond insertion A=|φ><ψ|+|ψ><φ| realized by bounded A/T has zero vacuum component. Its centered two-position difference H yields central skew kernel N with only the two off-diagonal entries N_{φψ}=c, N_{ψφ}=−c, c≠0 for b>0, ε>0 (the two placements have opposite unequal λ powers). Fix compatible d,b and let M→∞. Near reference ||T^x N T^y||² is dominated by the term right index φ, left ψ because y→∞ and α>α exp(−ε). Thus
||T^x N T^(y−h)||²/||T^x N T^y||² → α^(−2h).
For normalized cap transfer, T^s(u,v)→1 uniformly as s→∞, directly from character expansion and geometric eigenvalue decay, so the endpoint ratio T^(M+h)/T^(M−h) tends uniformly to one. Consequently ||g_C||²/F(t)→α^(−2h). By §3 and uniform long-distance pinned influence in the cap law, ||g_R||²/||g_C||²≤δ_long²→0; therefore K²→α^(−2h).

For the conditional short channel L0→L1 given R1, the joint density is proportional to T^h(u,v) times two source-free long corridor kernels connecting to the pinned R1. Both long lengths diverge as M→∞ at fixed d, so the joint density and its marginals converge uniformly in the pin to the stationary joint Haar density T^h(u,v) and uniform Haar marginals. The optimal centered maximal correlation tends to α^h: this is the first nontrivial eigenvalue of stationary T^h, and convergence follows by writing the conditional operator on fixed Haar L² via multiplication by square roots of the marginal densities; its kernel and centered projections converge in operator norm (uniform kernel convergence implies Hilbert–Schmidt convergence on probability Haar domain). Thus δ_short² K² tends to 1, even using optimal generic conditional norm, while the true F(t+b)/F(t) tends to exp(−ε b), by the same two-entry dominance with left index ψ gaining h and right φ losing h. This exposes exactly why the generic norm comparison cannot prove a strict uniform q even after the long-cut bypass has been eliminated. The actual signed source might contract on a faster subspace, but that speed must be proved relative to the right-index energy; as ε→0 the example gives no uniform strict gap. This is the explicit artificial cap model only, not the actual Wilson registered source.
