# Actual elementary pair shear: nonperturbative propagated amplitude response and finite conditional tilt

This is an actual full four-dimensional Wilson local source test at every finite β>0, not a strong-coupling expansion. It concerns an explicit elementary difference of two incident plaquettes, propagated through integration of one source link. It is NOT an identification of the abstract registered #64/#210 source or its fixed-physical cut.

## 1. Geometry, true conditional source and exact near forecast

Take a finite periodic four-dimensional SU(2) Wilson lattice with no local aliases (periods sufficiently large, e.g. ≥4) and isotropic coupling β. Fix a temporal link e from x to x+e_0, variable U. Choose the two forward temporal neighboring links at x+e_1 and x+e_2; denote their raw variables after parallel transport through their two fixed spatial connectors into the endpoint frame of e by A and B. The six staples incident e then have A,B, and four other unit quaternions with sum C (|C|≤4). The other raw links are fixed pins w. Transport of A and B is by fixed left/right SU2 multiplication for these pins, preserving independent Haar. There is no plaquette containing BOTH chosen neighboring temporal links (spatial separation graph distance two, no wrap alias). Each occurs jointly with U in exactly its chosen incident plaquette. Its other five staples are fixed when all remaining links pinned.

Write exponent of conditional Wilson density in the three variables, up to constant, as
β[⟨U,C+A+B⟩ + ⟨A,T_A⟩ + ⟨B,T_B⟩],
where T_A,T_B are transported sums of the other five fixed staples, norms≤5. Orientation conventions are chosen so inner product is normalized Re(V W†). Terms not containing U,A,B are constants; no omitted coupling between A and B is permitted, and the chosen geometry ensures absence. This is the actual conditional law in the FULL Wilson lattice, not a model deleting exterior faces.

Define the true local signed pair shear
P=Re(U A†)−Re(U B†)=⟨U,A−B⟩.
It is centered in the actual isotropic full-lattice law by interchange of spatial axes 1 and 2 (if unequal periods, choose symmetric axes or explicitly subtract global constant; the uncentered pair source here assumes that interchange symmetry). Each term is an elementary temporal plaquette trace. Observe near X=all raw links except U, so A,B and w known. Set W=A+B, D=A−B, S=C+W, r=|S|. Standard vMF S³ single-link conditional gives exact propagated forecast
H(X)=E[P|X]=[M(βr)/r] ⟨D,C⟩,
where M(κ)=E_κ t for t density proportional to e^{κt}√(1−t²). Indeed E U=M(βr)S/r, and ⟨A−B,A+B⟩=0. At r=0 define M(βr)/r by continuous limit β/4 (then S=0 and ⟨D,C⟩=0 anyway). M>0 for κ>0, derivative Var t>0. H is centered globally by source symmetry. F=E H²>0: with all other pins identity, C=4I, choose A=I,B=i (unit quaternion), giving ⟨D,C⟩=4 and r>0. By continuity nearby open configurations have H nonzero, and the actual finite Wilson marginal has strictly positive Haar density. Thus no division by an unverified signal.

Choose far observation Y=w, all near raw data except the two selected links. Exact nesting here is literal: Y⊂X. The target local loss for this finite test is L=E Var(H|w). We shall further condition on Bdata=(w,W) (W computable from near data in the transported frame), so L≥L_W=E Var(H|w,W). No density ratio of raw A conditional on W is assumed; that conditional law has a constrained sphere support, and the amplitude criterion only needs actual disintegration.

## 2. Exact constrained pair conditional law after propagating source link

After integrating U, the conditional near weight of A,B at w is proportional to
z_4(β|C+A+B|) exp β(⟨A,T_A⟩+⟨B,T_B⟩),
z_4 is the positive S³ vMF normalization. On fixed W, z_4 and common W-factor are constants. Under independent Haar A,B (uniform S³), conditioning W=A+B on 0<|W|<2 leaves
D=A−B=√(4−|W|²) n, n uniform unit S² in W^⊥⊂R⁴.
Indeed ⟨D,W⟩=0, |D|²=4−|W|², and the stabilizer O(3) of W acts transitively on the sphere and preserves product Haar; the conditional law is its unique invariant measure. Degenerate W=0 or |W|=2 has measure zero under the positively weighted full law; define expressions there arbitrarily. Thus under ACTUAL Wilson near conditional law at pins w,W, n has S² vMF weight
exp[ (β/2)√(4−|W|²) ⟨n, P_{W^⊥}(T_A−T_B)⟩ ].
Concentration κ≤10β since each external staple sum norm≤5 and sqrt factor≤2. No independence of pins, no arbitrary frozen-pin typicality, and no strong-coupling limit is used. Every step is conditional on actual raw remaining links with their actual marginal.

Set C_perp=P_{W^⊥}C. On |C_perp|>0 define the bounded near neutral feature
φ = [⟨n,C_perp/|C_perp|⟩]² ∈[0,1].
Set φ=0 on C_perp=0. Because all A,B,C transform under common left/right SO(4) endpoint action, W,D,C_perp, n transform together and φ is gauge invariant. It is a local rational function of staple Grams (no need a global gauge choice): numerator ⟨D,C⟩², denominator (4−|W|²)(|C|²−⟨C,W⟩²/|W|²) with zero convention for vanishing denominator (additional |W|=0 null case). All involved staples are length-three paths in fixed local neighborhood. This is a genuine explicit neutral feature, not H² itself. It is normalized by the available geometric amplitude fixed by w,W, without any source expectation normalization.

Then EXACTLY
H²=Q(w,W) φ,
Q=[M(βr)/r]² (4−|W|²)|C_perp|² ≥0.
Q is Bdata-measurable, and Q=0 on degenerate geometric fibers with C_perp=0. In particular F=E[Q E(φ|Bdata)]≤E Q.

## 3. Uniform inverse-polynomial variance of a squared direction on S² vMF

For any κ≥0 and any unit test u on S², under vMF around axis v the squared observable φ=(n·u)² satisfies Var φ≥c/(1+κ)² with absolute c>0. To prove, write t=n·v, on [−1,1] density proportional e^{κt}; conditional azimuth ψ uniform independent. Decompose u=a v+b e_1, a²+b²=1, b≥0. Then
φ=(a t+b√(1−t²)cosψ)².
Its conditional mean is b²/2+(a²−b²/2)t². Conditional variance is 2a²b² t²(1−t²)+(b⁴/8)(1−t²)², since E cosψ=0, E cos²=1/2, E cos³=0, Var(cos²)=1/8. Total variance yields
Var φ≥(a²−b²/2)² Var(t²)+(b⁴/8)E(1−t²)².
If b²≥1/3 use second term; otherwise |a²−b²/2|=1−3b²/2≥1/2.

For κ≥1, V=κ(1−t) has density e^−v/(1−e^−2κ) on [0,2κ]. Any two fixed separated subintervals within [0,1/2], e.g. [1/16,1/8] and [3/8,1/2], both have probability≥absolute c. On these intervals t≥1/2, and t² values differ by at least c/κ across the two. The two-copy variance identity gives Var(t²)≥c κ^-2. On the second interval 1−t²≥c/κ, giving E(1−t²)²≥cκ^-2. For κ≤1, vMF density relative uniform sphere ≥e^-2, so Var(t²)≥e^-2 Var_uniform(t²)=e^-2·4/45 and E(1−t²)² also absolute positive. Uniform direction and κ bound follow. The axis-undefined κ=0 case is uniform and covered.

Consequently on every Q>0 fiber of actual Bdata,
Var(φ|Bdata)≥ c/(1+10β)².
This estimate is nonperturbative and polynomial even at large fixed β_B. No small-angle or typical bad-event assumptions enter.

## 4. Exact normalized paired-source amplitude and finite conditional tilt witness

The local amplitude response from the preceding general source-mark criterion is here explicit:
R := E[H² (φ−E[φ|Bdata])]
   = E[Q Var(φ|Bdata)]
   ≥ [c/(1+10β)²] E Q
   ≥ [c/(1+10β)²] F.
All terms use actual near/far law and actual conditional density; numerator can equivalently be computed using two independent draws of U from its actual conditional vMF with the same near pins, E[P^(1)P^(2)|X]=H². Hence no reconstruction of unknown propagated source is required for this benchmark. The bounded feature criterion gives
L/F ≥ L_W/F ≥ (R/(2F))² ≥ c'/(1+10β)^4.
This is an actual finite relative loss for the explicit elementary local pair shear after one-link integration.

A finite conditional tilt gives an additional direct witness. For t>0 fixed set
r_t(n,Bdata)=exp(tφ)/E[exp(tφ)|Bdata].
It changes only the actual constrained pair conditional distribution and leaves the actual Bdata marginal unchanged; it is near measurable, so conditional source forecast H unchanged. Let F_t=E[r_t H²]. On Q>0, d/dt E_tφ=Var_t φ≥e^−2t Var_0 φ, using min normalized tilt density≥e^-2t and variance minimization. Integrate from 0 to t:
(F_t−F)/F = E_B Q(E_tφ−E_0φ)/F
≥ c t e^−2t/(1+10β)².
This is a verified NONPERTURBATIVE relative Gram change under a concrete bounded conditional tilt, with Bdata-dependent normalization exactly as required. It is not a global β tilt. It gives the same order polynomial relative-loss certificate via the finite-tilt TV inequality.

There is even a stronger direct signed loss for this special benchmark. Since H=√Q (n·u) with positive coefficient (defined u=C_perp/|C_perp|), Var(H|Bdata)=Q Var(n·u). In S² vMF, Var(n·u)=a² Var t+(b²/2)E(1−t²)≥c/(1+κ)² by the same truncated exponential intervals (Var t≥cκ^-2 and E(1−t²)≥cκ^-1). Thus L_W/F≥c/(1+10β)² directly. The amplitude calculation is still useful as an explicit positive test of the more general paired-source criterion when direct forecast representation is unavailable.

## 5. Scope and next route

All constants uniform in lattice volume and all actual pins for this specific finite source/near/far geometry, at every β>0 (F→0 at β→0 but positive for finite β, and normalized estimate remains valid). The proof depends crucially on two isolated neighboring staple variables, conditional disintegration of their sum, and the elementary signed difference with no additive term. A general registered polynomial can include other plaquettes/loops, spectator terms, or coefficients whose Haar contrast cancels; the forecast after many layers need not be linear in the difference D or have H²=Bdata-measurable amplitude times φ. The abstract Sound section alone cannot identify P with this pair. The actual far observation here deletes two neighboring raw links from the near pins, not the physical separated near/far cuts. Thus this is a real nonperturbative local test family demonstrating the amplitude method has content beyond tautological identities, but not a continuum mass-gap proof or verified registered source relative contraction.

Next concrete test: if an explicit pinned registered local stencil contains a certified nonzero component of this elementary pair response after conditioning other terms, use an actual relative Gram decomposition/control to prevent cancellation or additive spectator domination. Or search for a multi-link near aggregate direction with a corresponding constrained group orbit on which the propagated source has a controlled odd component. Do not simply assume that the local pair component captures a fixed fraction of the propagated global source.

## 6. Stronger signed-loss extension to any single-link incident signed combination

Let m=6, and use all six parallel neighbor temporal links of the central source link U, at spatial x±e_i, as staple variables S_i transported into U frame. On a sufficiently large local torus periods≥4 these six sites pairwise have spatial graph distance≥2, so no plaquette contains two of their parallel temporal links (with period 4, the opposite sites are still distance2). Each has exactly one plaquette containing U, other five staples fixed upon pinning all remaining links. Take
P=Σ_{i=1}^m c_i Re(U S_i†), Σ_i c_i=0,
with fixed real coefficients (or coefficients depending only on pins outside all these staple variables and U, subject to that sum identity). No extra passive source term. Near observes all except U. Exact forecast before global centering is
H_raw=k(r) Σ_i c_i u_i, k(r)=M(βr)/r, u_i=⟨S_i,S⟩, S=Σ_i S_i, r=|S|.
For a pair i<j let π_ij swap S_i,S_j IN their common transported frame, leaving spatial connectors and other pins fixed. This preserves S, k(r) and swaps u_i,u_j; it is a Haar-preserving raw variable transformation via fixed left/right translations. Therefore
Δ_ij:=H_raw−H_raw∘π_ij=k(r)(c_i−c_j)(u_i−u_j).
The exact algebraic identity Σ_{i<j}(c_i−c_j)(u_i−u_j)=mΣ_i c_i u_i−(Σ c_i)(Σ u_i)=mΣ_i c_i u_i implies pointwise
H_raw² ≤ [binom(m,2)/m²] Σ_{i<j} Δ_ij².
This does not assume statistical independence of staple directions or source sign coherence across pins.

For each pair separately, fix other near links and W=S_i+S_j as in §2. The constrained difference D=S_i−S_j is the same S² vMF (concentration≤10β). With other staple sum C, write H_raw=h_0+h_1(n·u) on the fiber, h_0 and h_1 fixed by conditioned data, u determined by C_perp (when h_1=0 choose arbitrary). Swapping corresponds to n→−n, so Δ_ij=2h_1(n·u). The directional variance bound at end §4 gives
Var(H_raw | other pins,W)=h_1² Var(n·u) ≥ [c/(4(1+10β)²)] E[Δ_ij² | other pins,W],
since E(n·u)²≤1. Integrating and using total variance, the pair-mask loss L_ij=E Var(H_raw | all near except S_i,S_j) has this lower bound with unconditional E Δ². No assumption swap preserves the conditional density is needed; asymmetric external fields are already included in vMF concentration.

Summing finite pairs and using pointwise inequality shows
max_{i<j} L_ij ≥ [c_m/(1+10β)²] E H_raw² .
The loss when all six staple raw links removed from near observation is at least that maximum by nesting; constants independent of pins and overall volume. Centering H_raw globally does not affect conditional variances, and its centered norm≤E H_raw², so the bound remains valid in normalized centered forecast if nonzero, without needing axis-swap symmetry in this extension. Pair choice may depend on coefficient choice/actual law globally (one of 15 pairs suffices); no claim any fixed pair captures all signed combinations.

This is strictly broader than the pair-pure amplitude witness: any zero-sum signed incident combination through one source-link integration has a positive local signed conditional loss at every fixed β, independently of coefficient magnitudes and other pin histories. The amplitude identity H²=Qφ generally fails for arbitrary combination because of h_0; use signed swap contrast here, not the pair amplitude formula. A passive additive source term depending on the active staple variables, or a coherent sum over many source links, does not automatically obey the swap-sum identity. For separated many-site sources, simultaneous pair swaps yield corresponding algebra but conditional means of distinct odd components may add coherently; conditional independence of the pair fibers alone is not sufficient to control the square of their sum by their local variance sum. A new source-relative cancellation/control bound is needed for that macroscopic extension.

## 7. Nonperturbative amplitude/finite tilt extension also for general signed incident combination

In §6 the actual globally centered H on a selected pair fiber is h_0+h_1 z, z=n·u∈[−1,1] (global centering only changes conditioned constant h_0). Let M_z be the 2×2 covariance of the bounded feature vector v=(z,z²) under its actual S² vMF fiber. There is a uniform bound M_z≽c(1+κ)^−4 I, independent pole and test axis. One proof uses the finite-degree spherical cap argument: for degree≤2 polynomial f on S², jets through order4 at any pole are injective (restrict to all great circles, trig polynomial degree≤2 cannot vanish to order5). In local coordinates v∈R², finite-dimensional Taylor norm equivalence through degree4 gives ∫_{cap radius h} f² dHaar ≥ c h^(2+8)||f||²_Haar for small fixed h. Explicitly rescale Taylor to unit disk: coefficient norm ≥c h^8 ||f||², disk polynomial norm controls coefficient norm, remainder O(h^5)||f|| absorbed. On cap h=c0(1+κ)^−1/2 about the vMF pole, normalized S² density ≥c(1+κ): normalizer z=(sinhκ)/κ≤C e^κ/(1+κ), and κ(1−cos h) bounded. Thus E_κ f²≥c(1+κ)^−4||f||²_Haar. Apply to f=a z+b z²−E_κ(a z+b z²); its Haar norm²≥Var_Haar(a z+b z²)=a²/3+4b²/45 because uniform S² projection z is uniform [−1,1]. This gives the stated matrix lower bound. For κ=0 same reasoning or direct covariance. When h_1=0 we can choose u arbitrary; the response below vanishes regardless.

The vector covariance of the actual squared centered forecast with v is exactly
w_b=Cov(H²,v|Bdata)=M_z (2h_0 h_1,h_1²)^T.
Thus ||w_b||≥c (1+10β)^−4 h_1². Choose the explicit bounded local feature
φ_b = (w_b/||w_b||)·(z,z²)/√2
if w_b≠0, and 0 otherwise. Its coefficients depend only on other fixed near data and W through h_0,h_1 and the conditional S² vMF 1D/azimuth moments; no unknown global forecast remains in this elementary model. The known scalar global centering constant is included in h_0. The two raw features are the normalized signed staple-difference projection and its square; they are neutral under the common endpoint action. |φ_b|≤1 by Cauchy. Then actual amplitude response with this pair mask, retaining W, is
E[H²(φ_b−E[φ_b|Bdata])] = E ||w_b||/√2 ≥ c(1+10β)^−4 E h_1².
By the exact swap-sum identity in §6, some pair satisfies E Δ_ij²≥c_m E H_raw²≥c_m F; since Δ=2h_1 z, E h_1²≥E Δ²/4. Choose that pair (or test all 15 finite possibilities). It yields normalized response ≥c_m(1+10β)^−4, and hence amplitude criterion L/F≥c_m'(1+10β)^−8. The direct signed result of §6 is stronger in β but this verifies amplitude method also for the whole signed incident class with actual conditional constant terms h_0.

A finite relative conditional tilt also follows: with |φ_b|≤1, r_t=e^{tφ_b}/E[e^{tφ_b}|Bdata], derivative at0 of F_t/F is the positive normalized response d≥c(1+10β)^−4. The second derivative of r_t at every bounded |t| is pointwise bounded uniformly (differentiate normalized bounded exponential; |φ_b−E_tφ_b|≤2, Var_tφ_b≤1), so |F_t/F−1−t d|≤C t² for |t|≤1. Choose fixed t=c' (1+10β)^−4 with constant small enough, obtaining a certified finite positive relative change ≥c''(1+10β)^−8. This is a finite normalized conditional tilt at fixed β_B, though less efficient than the pair-pure tilt of §4. No unknown source norm enters its choice after zero-sum coefficient class and m fixed.

The extension is still only a single source-link integration of a signed incident combination, not arbitrary local shear polynomial or the registered physical source. It explicitly handles the conditional additive h_0 from other incident terms; an arbitrary spectator source not represented by that sum can invalidate the swap-sum normalization.

## 8. Actual conditional coherent-sum obstruction (not an annealed counterexample)

The inability to sum single-link relative loss floors over many coherent sources is realized by actual Wilson pins, not just an algebraic possibility. Take N copies of the pair-pure source geometry at disjoint widely separated spatial locations (local neighborhoods disjoint; periods≥6 and enough width). In each copy set all passive pins identity except the extra forward temporal link at x+2e_1 to −I. It appears as one external staple of A (the link at x+e_1), but not of B or of central U. Thus, in the common frame, C=4I, T_A=3I, T_B=5I. Condition additionally in each pair on W=j, a pure imaginary quaternion of norm 1 (any small neighborhood also works by continuity). Then C_perp=4I, D=√3 n and actual constrained S² tilt is exp(−β√3 n_I). Hence the pair forecast H_i=4√3 k(|4I+j|) n_I has strictly negative conditional mean m_β<0 and finite positive conditional variance v_β. These are exact regular conditional fibers; sufficiently small open pin/sum neighborhoods preserve the same nonzero mean sign. Separation ensures no active plaquette couples variables from different copies, so given all remaining pins and all W_i these n_i are independent with the same specified law at the exact pin choices. Source U_i integrations likewise factor given full near.

For H_total=Σ_i H_i on these actual conditional fibers,
Var(H_total|pins,W)=N v_β,
E[H_total²|pins,W]=N v_β+N² m_β².
Their ratio tends to 0 as N→∞ at any fixed β>0 despite each component's strictly positive relative variance and conditional independence. The overall isotropic pair-sum source before conditioning is signed-centered (assuming symmetric periods), but that global centering does not zero each pin-fiber mean. Thus there is no uniform pointwise-in-pins relative loss for this coherent sum on this specific collective constrained-pair redraw, obtained merely by summing the per-site estimates. This does not rule out a different mask that also changes W or more pins, and crucially is not an ordinary annealed counterexample: the selected coherent histories may be rare and integrated source variance can behave differently. It precisely identifies the missing actual conditional-mean cancellation/calibration needed in a many-site extension.
