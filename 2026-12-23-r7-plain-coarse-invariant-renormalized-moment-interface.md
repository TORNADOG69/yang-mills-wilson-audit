# Plain coarse gauge quotient preserves normalized source Gram and renormalized analytic moments

23 December 2026. Uses actual StepData predictor-framed clipped complex interface (fixed finite coarse patch, bounded-density smooth 4D marks, good conditional contour) as input, not latent-orientation Gaussian substitution. Plain gauge-invariant coarse observation is a measurable image of framed retained W. Uniform POINTWISE log analyticity may fail under averaging (root orientation diagnostic), but determinant-renormalized generating moments and normalized second connected contacts survive in L^p. No physical-scale claim.

## 1. Actual sigma algebras and first Gram
Let O passive shell, W predictor-framed noisy coarse output (defined by actual selected Q and noise); V unframed coarse output. Their full gauge orbits coincide exactly because W obtained from V by coarse gauge transform, even when Q tags fallback. Define C=(O,[V])=(O,[W]) gauge quotient observation, F=(O,W). Then σ(O)⊂σ(C)⊂σ(F). For actual normalized source S (smooth bounded-density mark, unsigned or translated temporal difference), conditional expectation variance monotone:
 Var(E[S|O])≤Var(E[S|C])≤Var(E[S|F]).
Prior matching raw shell Gram and framed posterior upper give constants c,C at normalized scale. Thus plain coarse gauge quotient plus shell RETAINS normalized source Gram, no latent orientation issue. Without shell, far coarse-only gauge-invariant quadratic witness of marked solver gives actual lower at microscopic separation (different geometry); upper by exterior tower if far footprint avoids active block. This note focuses C with shell. No claim raw ungauged V is function of W; only gauge orbit.

## 2. Remove deterministic self determinant before averaging
On framed good retained data G(O,W), holomorphic conditional contour gives normalized marks generating log
 L_W(J)=log E[e^(Σ J_a S_a)|F]
 = D(J)+g_W^T M_J(I−2 C' M_J)^−1 g_W+e_W(J),
 |e_W(J)|≤C δ, e_W(0)=0, uniform small complex polydisc, δ→0.
Here C' is deterministic Gaussian posterior curvature covariance (fixed geometry, bounded-density marks, finite coarse patch noise precisions); D(J)=−1/2 log det(I−2 C' M_J), analytic fixed radius, D(0)=0. This determinant includes extensive local UV self terms; subtract it exactly, not claim full L_W bounded. Mean g_W random posterior curvature in finite union of source-support entries, whose group ℓ² exp² on good data established by annulus moments and retained coarse scaled noise tail (posterior finite-rank update). Complex operator resolvent norm bounded, so
 |L_W(J)−D(J)|≤C |J| ||g_W||²+Cδ.
Constants fixed number marks and geometry.

Define analytic determinant-renormalized clipped generating function
 R_W(J)=1_G exp(L_W(J)−D(J))+1_{G^c}.
On bad define 1, no need actual log branch there. This is a renormalized generating proxy, not mgf of a single clipped source (D nonlinear and only removed on good). R_W(0)=1. For every fixed p≥1, choose smaller radius r_p=c/p so p C r_p below exp-square budget for g_W. Then E sup_{|J_a|≤r_p}|R_W(J)|^p≤C_p (indeed uniform constant bound possible; finite marks). Analytic in L^p by domination/Cauchy and pointwise analyticity. Define
 R_C(J)=E[R_W(J)|C].
Conditional expectation bounded linear map on L^p, hence R_C analytic L^p with same radius/norm. This is exact orientation averaging of renormalized proxy; no pointwise zero-free of R_C asserted. The Gaussian latent orientation counterexample showed such zeros can occur on rare but good data, so do not take pointwise log automatically.

## 3. First and second connected moment identities survive
Let m_a(W)=E[S_a|F], G_ab(W)=Cov(S_a,S_b|F), and d_a=D'_a(0), d_ab=D''_ab(0), deterministic. On good
 ∂_a R_W(0)=m_a−d_a,
 ∂_a∂_b R_W(0)=G_ab−d_ab+(m_a−d_a)(m_b−d_b);
on bad derivatives zero. Therefore derivatives of R_C are conditional expectations of these clipped formulas. True plain projected means m_a(C)=E[S_a|C]=E[m_a(W)|C]. True contacts satisfy exact law total covariance
 G_ab(C)=E[G_ab(W)|C]+Cov(m_a(W),m_b(W)|C).
Thus if N_a=∂_a R_C(0), N_ab=∂_a∂_b R_C(0),
 N_a = m_a(C)−d_a + small_bad,
 N_ab−N_a N_b = G_ab(C)−d_ab + small_bad,
with L² errors negligible (any prescribed inverse beta power by choosing good cutoff exponent M). Proof: normalized raw bounded-density marks sum O(L^4) local βP_x with raw L^r moments fixed per x, so ||S_a||_r≤C_r L^4. Conditional m similarly; G_ab(W) L^r≤C_r L^8 by Cauchy/Jensen, d_a,d_ab at most polynomial L (Gaussian op bounds/dimension). Products and terms supported G^c have arbitrarily small L^p via Hölder and P(G^c)≤beta^-M, including multiplication errors when replacing N_a by m_a(C)−d_a. Conditional Jensen preserves error. Exact untruncated conditional generating functions always have finite derivatives at 0 because original compact link source bounded for each beta,L; no claim uniform log radius needed.

By analytic R_C L^p and Cauchy, N_a uniformly L^p (fixed p) and N_ab uniformly L^p. Hence
 **||m_a(C)−d_a||₂≤C, ||G_ab(C)−d_ab||₂≤C**,
and higher fixed p likewise. This includes separated marks (d_ab=O1 by deterministic Gaussian cross HS), and even coincident marks AFTER subtracting deterministic UV self determinant contact d_ab potentially O(L^4). No claim coincident raw contact O1. For actual signed shear, d_a=O1 (original periodic full Gaussian trace zero; conditional complement harmonic and finite-rank observation correction), so normalized projected Gram upper also immediate. Orientation averaging adds covariance of framed means, but each normalized mean has bounded moments; no dangerous extensive contact new term. This is an invariant source-specific second moment statement for actual plain coarse quotient. It does not require retaining predictor frame for moment outputs, only using it as auxiliary proof device.

## 4. Higher fixed derivatives and limitation vs uniform analytic log
For each fixed order k, differentiate determinant-renormalized exact generating R_true,C=e^(-D)E[e^Σ J S|C] at0. By tower, derivatives are conditional expectations of true untruncated R_true,W derivatives (derivatives finite). Clipped proxy derivatives coincide on good and vanish on bad, except zeroth1; on bad derivatives are finite polynomials in conditional source moments and D derivatives, L^p polynomial in L for fixed k. Good cutoff M chosen sufficiently large makes discrepancy negligible. Since R_C analytic L^p, these fixed k moments uniformly bounded. Connected derivatives of actual plain log minus D at0 are cumulant polynomials in the resulting moments (R(0)=1), so each fixed order uniformly bounded by choosing p large enough. This is not uniform convergent log series in L²: radius r_p shrinks with p and cumulant products require p~k, constants can grow like k!(Ck)^k even for clipped analytic R. Also cutoffs M may depend k for true residual. Latent orientation counterexample still excludes pointwise good-data zero-free from this reasoning. A source-derivative RG interface requiring fixed finite connected contacts can use this invariant proof; full marked polymer analytic class needing single uniform complex log polydisc after quotient still needs more (e.g. uniform sector orientation control or direct connected expansion).

All results microscopic and conditional on audited framed contour for fixed finite bounded-density patch. No sharp local/slice mark extension, no arbitrary many-block quotient interactions or physical crossover.

## 5. Optional orientation-good conditional log, not uniform all good data

Define Z(C)=E[1_G exp(c||g_W||²)+1_Gc | C], with c from framed posterior exp-square. E Z≤C. For small complex J, |exp(L_W−D)−1|≤C(|J|||g_W||²+δ|J|)exp(C|J|||g_W||²+Cδ) (analytic error vanishes at 0, Cauchy makes O(δ|J|)), hence on C-data with Z(C)≤M fixed, |R_C(J)−1|≤C|J| Z(C)≤C M|J|. Thus determinant-renormalized CLIPPED proxy R_C has pointwise zero-free log on radius c/M on this orientation-good set. P(Z>M)≤C/M by Markov; using smaller c and Jensen yields any fixed polynomial tail power for Z if framed exp² constant adjusted. This is arbitrarily small FIXED single-block bad probability at fixed radius, not automatically beta-superpoly small residual (M growing with beta shrinks radius). Could be useful if actual RG has large-field polymer/percolation control for these orientation-bad blocks as well, but joint tail/compatibility not proved. Latent orientation zeros need not occur on orientation-good set; they prohibit uniform bound across all previously good data, not this stronger conditional cutoff.

## 6. Drop passive shell from moment target if desired

The conditional averaging argument uses only target sigma algebra C⊂F=(O,W) and deterministic D independent of all retained data. Thus one may take C=[V] alone, or any gauge-invariant finite coarse observation measurable in W, without conditioning on O. Renormalized derivative/contact moment bounds, bad residual and orientation-good log proxy all transfer verbatim. Projected mean upper by contraction to C; lower no longer by O filtration, but actual marked far-coarse gauge-invariant witness provides it when C contains the audited far observation (microscopic central source, separated ancestor geometry, positive normalized smear or first temporal difference). Hence auxiliary raw shell/predictor orientation can be used solely in proof for finite actual coarse moment interface, not kept in target law. This is useful for plain coarse source handover at first microscopic step, though uniform complex log after averaging/all many-block action stability remain unproved.

Mandatory alignment premise: framed W is as clarified in predictor-framed noisy-block note §5: predictor-Q coarse tree frame additionally transported along a deterministic short actual fine path O(L) from original passive-root vertex to chosen coarse root, so W color frame relative to conditional fine Gaussian mean is retained. All framed contour/Gram/exp² inputs require this alignment. Gauge orbit identity [W]=[V] unaffected by added common conjugation; hence every plain-quotient conditional averaging step remains valid and does not require retaining that alignment in target observation. It is auxiliary proof information only. If W merely root-free coarse tree gauge without relative fine alignment, do not invoke framed pointwise complex contour theorem (latent orientation counterexample).
