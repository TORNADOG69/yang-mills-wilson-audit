# R7 exact RG effective source/contact interface, weighted footprint Gram, and actual-transfer late ratio

23 December 2026. Public-safe conditional interface for Lane C crossover action and Lane D/marked source comparison. Full Wilson transfer itself positive/RP; an effective positive quasi-local hybrid law need NOT have positive transfer if it provides actual source covariance representation/upper and near Gram calibration. Time-crossing small logs allowed in effective law provided audited pin influence. No claim actual RG has these bounds.

## 1. Exact source-generating RG differentiation including mixed contacts

At finite lattice use actual bare registered local section P_q and compact smear (common terminal factors cancel same-period ratios as #64). Introduce source marks J_α coupled to actual local source placements P_α, α includes anchor/time/signed type. Let exact integration/block map retain effective variables U, positive unmarked law μ_eff, and source generating functional
 Z_act(J)/Z_act(0)=E_eff exp L(U;J), L(U;0)=0
with analytic L near J=0 at fixed lattice. Include ALL source-dependent normalizers/scalar UV terms in L (even if independent of U); otherwise loses contact derivatives. For exact conditional integration this is log of conditional moment generating function given effective variables, positive unmarked law. RG approximations require separately bounded derivative errors if not exact equality. Define F_α=∂_α L|0, G_αβ=∂_α∂_β L|0. For actual centered covariance of weighted source directions c,d,
 **B_act(c,d)=Cov_eff(F_c,F_d)+E_eff G_cd,**
 F_c=Σ c_α F_α, G_cd=Σ c_α d_β G_αβ.
Proof differentiate log Z twice at 0. For exact block conditioning, F_α=E[P_α|U], G_αβ=Cov(P_α,P_β|U), law total covariance. For actual RG source log cluster representation, same identities no interpretation of individual signed terms required. Mixed contact G is indispensable (integrated UV fluctuations connecting two source marks); scalar contact terms included. Can be signed for separated source, so bound absolute if needed. Source linear normalization scales F by κ, G by κ² for both marks; ratio invariant only if consistent. Actual fixed P_q includes signed stencil coefficients and temporal smear/filter; do not replace by elementary cap trace. Use raw B at separated t and actual transfer logconvex to derive filtered criterion as below.

## 2. Weighted effective footprint bound with no source-count loss

Assume exact positive effective law (e.g. normalized cap hybrid plus allowed small log interaction) has uniform symmetric pin-influence majorant I(v,w) including identity when v=w, weighted row/column sums
 sup_v Σ_w e^{σ d(v,w)} I(v,w)≤C0
after arbitrary pins (audited cap path theorem or separately established). No reflection positivity or Markov in time needed for this covariance bound. For effective source derivatives decompose F_α=Σ_C F_{αC}(U_{S_C}), absolutely uniform convergence appropriate finite geometry. Define nonnegative footprint matrix
 L_{vα}=Σ_{C:v∈S_C} e^{σ d(v,α)} ||F_{αC}||∞.
Distance includes actual relation native source anchor to effective cap sites in coarse graph; for general blocks choose representative and inflate radii. Constant pieces don't affect covariance. Suppose row and column sums L bounded L1 (or Schur operator norm ≤L1). For source direction c supported near one source slab, let a_v=Σ_α L_{vα}|c_α|. For shifted d similarly b_w. If min separation d(α,β)≥D between ALL source anchors in two directions (shorter than center time by slab widths), triangle gives e^{σD}≤e^{σ d(α,v)}e^{σ d(v,w)}e^{σd(w,β)}. Actual covariance bound per local term by pinning ≤4||F_{αC}||||F_{βD'}|| Σ_{v∈S_C,w∈S_D'} I(v,w). Sum and Schur:
 |Cov_eff(F_c,F_d)|≤4 e^{-σD}Σ_{v,w}a_v e^{σd(v,w)} I(v,w)b_w
 ≤4 C0 e^{-σD}||a||₂||b||₂
 ≤4 C0 L1² e^{-σD}||c||₂||d||₂.
No term count or transverse volume factor. Signed coefficient dependence via |c| in upper; cannot assert normalized lower on arbitrary c cancellations.

Contact decompose G_αβ=Σ_C G_{αβ,C}, including constant terms empty field scope. Define matrix M_αβ=e^{σd(α,β)}Σ_C||G_{αβ,C}||∞. If row/column sums≤L2, then |E G_cd|≤L2 e^{-σD}||c||₂||d||₂. Thus full actual covariance upper (4C0 L1²+L2)e^{-σD}||c||||d||. More relevant normalized form: for actual source direction c and shifts d, find common canonical source Gram W>0 (e.g. merged overlapping class polynomial Haar coefficient norm in effective reference), such that ||a||²,||b||²≤K1 W, |E G_cd|≤K2 e^{-σD}W. Then **|B_act(T)|≤(4C0 K1+K2)e^{-σD}W.** This relative W is actual required calibration. If mapping of bare signed stencil to canonical effective source coefficients Jc has cancellations (W=||Jc||² tiny), cannot replace W with raw ∥c∥². Require inequalities on actual coefficient direction (or quotient by J-null with same controls). Bare source renormalization not resolved by footprint bounds alone.

## 3. Marked analytic polymer budget sufficient for footprints (precise source-radius requirement)

Suppose RG source log decomposes connected polymer terms Φ_C(U_{S_C};J_{A_C}); mark dependence only α∈A_C, derivative mixed zero unless both marks in A_C. Terms may be actual signed analytically convergent log coefficients; unmarked exponential law positive. Let length L_C bound all pair distances among field scope sites and mark anchors, including translated support footprint. Site/mark rooted marked budget at analytic polydisc |J_α|≤r:
 sup_{v field site} Σ_{C:v∈S_C} e^{σ L_C} (1+|A_C|+|S_C|) sup|Φ_C| ≤δ_F,
 sup_{α mark anchor} Σ_{C:α∈A_C} e^{σ L_C} (1+|A_C|+|S_C|) sup|Φ_C| ≤δ_F.
Mark anchors may have bounded finite density per coarse site; then one combined root budget works with multiplicity. Need BOTH roots (constant G terms may have empty field scope). Cauchy yields ∥∂_α Φ_C(0)∥≤δ_C/r and ∥∂α∂β Φ_C(0)∥≤δ_C/r² for distinct marks (factor2 identical, not relevant separated sources). Thus L row/column ≤δ_F/r by counting opposite roots, M row/column ≤2δ_F/r². Exact weighted covariance then upper ∼(δ_F²/r²+δ_F/r²)e^{-σD}||c||². Main explicit local source terms can be added with own footprint budget. This is a useful mark propagation norm: source-source contact cluster MUST connect both marks and pay L_C; no extensive spectator partition term remains after log derivative.

However M37 complex local source Cauchy with arbitrarily tiny cutoff-dependent source radius only proves derivative existence. If r=r(a) shrinks with cutoff or normalized source Gram W tiny, constants δ_F/r,δ_F/r² may diverge after dividing actual W. Need uniform budget in source-normalized variables or proved ratios δ_F²∥c∥²/(r² W), δ_F∥c∥²/(r² W) bounded in required ordered limits. Small unmarked action residual δ at J=0 is not same as marked budget sup over source polydisc; can have huge derivative despite unmarked smallness. This is exact interface obligation for RG carrying observables and relative source normalization. No appeal to bare bounded polynomial before terminal renormalization. If effective coarse spacing ξ fixed physical, source support finite physical size may become finite number coarse anchors, but source coefficients/renormalization still need estimate.

## 4. Near Gram calibration via small effective source and law perturbation, no RP needed in comparison

Suppose reference cap law μ_ref with canonical actual matched local source f_c and Gram W, reference bounds at fixed valid separation t0 and one further coarse step:
 B_ref(t0+1)≥k W>0, |B_ref(t0)|≤K W.
For instantaneous or translated class polynomial overlap reference this is available in marked R7 with bounded band and small within-slice logs (or other independently checked source slab; do not extrapolate to arbitrary signed temporal source vacuum cancellation). Suppose exact μ_eff=μ_ref times positive arbitrary quasi-local log residual factors with small weighted incident budget δ accepted by pin influence stability. Even time-crossing logs allowed, RP not needed in μ_eff. Local expectation comparison from deleting/interpolating these logs gives local covariance entry difference O(δ)*product local norms. Combine independent exponential path covariance bounds in both μ_eff and μ_ref, take minimum of Oδ and geometric decay, sum support rows/columns over near/far ball (bounded source neighborhood and lattice density): Schur gives total normalized covariance error E(δ)W with E(δ)=O(δ log^d(1/δ)) for fixed geometry/norms. This is marked overlap proof's comparison part, independent of effective RP; requires actual canonical f source mapping with bounded degrees/local counts and δ sufficiently small vs k. If reference already exactly matches effective law no comparison needed.

Further effective derivative F_i=f_i+r_i: suppose weighted footprint ||a(f_i)||₂≤L√W and ||a(r_i)||₂≤η√W. Then covariance difference due source remainder at separation D,
 ≤4C0 e^{-σD}(2Lη+η²) W.
At reference t0,t0+1 use ≤same with exponential replaced1. Include actual contact |E G|≤η_G W at reference (short source marks), may have either sign; at long T contact bound exponential as §2. If E(δ)+4C0(2Lη+η²)+η_G≤k/2 then actual
 B_act(t0+1)≥kW/2, B_act(t0)≤(K+k/2)W.
Actual positivity and logconvexity imply B_act(t0)≥B_act(t0+1) before midpoint (same period symmetric), so B_act(t0)≍W and ratio lower c0=k/[2K+k]>0. Contact/source errors must actual normalized; arbitrary local algebraic source may annihilate reference vacuum Gram, so cannot apply with k derived from unrelated elementary source. At long T use direct weighted influence of μ_eff (including residual); no need compare long-distance covariance to reference by fixed absolute error. This is the benefit: small δ only for one-step Gram near calibration, not a fixed additive error at arbitrary late times. If actual effective law outside influence class and only error bound δW to hybrid all T, cannot use this mechanism.

## 5. Exact actual-transfer conversion to filtered ratio

Full original Wilson law has positive transfer, actual Hermitian slab source, so B_act(t)≥0 symmetric logconvex on valid period interval (rename coarse times compatible actual shifts; actual transfer powers remain positive). From calibrated B(t0+1)≥c0 B(t0)>0,
 B(u)≥B(t0) exp(−C1(u−t0)), C1=−log c0, u≥t0.
From §2 contact+covariance upper, B(T)≤C exp(−σ(T−d0)) B(t0) for later T before midpoint; d0 finite source slab/anchor offset. Choose t−b≥t0, t+2b≤T≤midpoint, and
 T≥(2/σ)[log C+σ d0+C1(t−t0)]
(or any stronger finite guard). Convexity of log B gives raw ratio slope
 [log B(t)−log B(t−b)]/b ≤ [log B(T)−log B(t−b)]/[T−(t−b)] ≤−σ/2
using upper/lower; choose d0≥0,C≥1 and t0≥0. Thus q0=e^{-σb/2}; by nonincreasing B before midpoint,
 F(t)≥(1−2q0)B(t−b), F(t+b)≤2B(t),
 so F(t+b)/F(t)≤2q0/(1−2q0) when q0<1/2, e.g. b≥2ln6/σ gives ≤1/2. This uses ACTUAL Wilson spectral/logconvex, NOT effective hybrid RP. Physical interpretation: if RG reaches a finite physical scale ξ and uniform coefficients in coarse lattice units, choose fixed physical step b sufficiently large vs ξ and sufficiently long compatible physical periods relative t; matching actual integer grids and accepted ordered limits separately needed. If ξ or constants deteriorate cutoff, no fixed physical exponent. Nothing here proves actual crossover representation.

If instead one only has hybrid bound B_H(T)≤Ce^-σT W and comparison |B_act(T)−B_H(T)|≤δ W fixed independent T, late guard cannot force desired slope as B_act(t) may be ≥c0^tW only exponentially small. Need δ on relevant source scale (e.g. δ≪c0^t) or decay of comparison with T, or actual μ_eff positive within influence class as above. Small fixed log norm alone not enough if used as absolute error at late readout.

## 6. Exact missing inputs for full Wilson/Lane C

1. Actual UV integration to physical crossover scale producing positive effective cap representation with weighted pin influence (unrestricted supports/branch/seam leakage still open) and source-generating analytic terms; not just unmarked leading Wilson coupling.
2. Uniform source derivative footprint/contact budget in normalized canonical Gram (including scalar source contacts), and actual signed P_q identification with reference first derivative f plus small remainder relative W. Radius dependence Cauchy must be quantified; cannot infer from unmarked stability.
3. Near actual Gram lower k at valid source slabs, avoiding source vacuum/temporal cancellation; signed spacetime smear Fourier/multipole or actual operator bounds required. Restricted time-local cap tests only.
4. Actual ordered physical scale and period guards. Full Wilson RP already available; no need prove RP of time-crossing effective logs if items 1–3 give actual covariance upper and near lower. This is a conditional quantitative interface, not continuum solution.

## 7. Fixed filter width repair (independent detail audit)

The large-b restriction in §5 is unnecessary. For any b>0 for which raw values and filter are valid, convexity of log B implies B(t+b)≥B(t)^2/B(t−b); hence F_b(t)=B(t−b)−2B(t)+B(t+b)≥[1−B(t)/B(t−b)]²B(t−b). Choose a compatible fixed reference r with r−b≥t0. Use the §5 long covariance guard T1≥r+b, before midpoint, sufficiently large relative to C1(r−t0), to obtain B(r)/B(r−b)≤e^(−σb/2). Then F_b(r)≥c_b W, where c_b=(k/2)e^(−C1(r−b−t0))(1−e^(−σb/2))²>0. Actual transfer spectral positivity implies F_b itself is symmetric logconvex: its nonnegative spectral coefficients are those of B multiplied by 2(cosh(b(E_i−E_j))−1). At later T2 with T2+b≤midpoint, F_b(T2)≤2B(T2−b)≤C2 e^(−σ(T2−b−d0)) W. If t≥r, t+b≤T2 and T2 is large enough to give [log F_b(T2)−log F_b(r)]/(T2−r)≤−σ/2, convexity alone controls *early* slopes, not all t≥r. To bound the late slope explicitly one also needs a lower on F_b(t), which follows from the actual raw ratio at t given a sufficiently long T1≥t+b and the raw lower B(t−b)≥(k/2)e^(−C1(t−b−t0))W. Then F_b(t)≥(k/2)(1−e^(−σb/2))²e^(−C1(t−b−t0))W. Choose T2 so that log C2+σ(b+d0)−log[k(1−e^(−σb/2))²/2]+C1(t−b−t0)≤σ(T2+t)/2. The logconvex secant from t to T2 bounds the desired early slope [log F_b(t+b)−log F_b(t)]/b≤−σ/2. Thus fixed positive b (including registered b=2 when measured on the calibrated grid) works, provided later finite compatible period guards T1,T2 exist. If physical b shrinks with cutoff, c_b~σ²b² requires additional guard log(1/b); must not interchange ordered limits. No effective RP needed.
