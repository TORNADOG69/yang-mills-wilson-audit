# Force-score Ward with coarse-channel response and kernel Fisher Gram

Status: exact finite-lattice integration-by-parts identity for smooth stochastic block kernel, quantitative positive Fisher upper, and specialization to pinned noise/branch architecture under explicitly additional differentiability assumptions. Pinned actual Kernel IsKernel supplies measurability not derivative control. This is an RG handoff, not a proved actual scale-normalized source estimate. No repo writes.

## 1. Conditional force-score identity when retained variables touch active source links

From actual registered local shear P (fixed polynomial when supplied) on active stencil I, Haar Casimir inverse φ=Δ_I^-1P (Haar mean zero by signed oddness), Q=Σ_{e,a}D_eE D_eφ, exact L_I^β φ=P−βQ. For retained field measurable outside I, conditional first derivative F_P=βF_Q (prior calibration note). An actual RG block variable may INSTEAD depend on those source links, so this identity need not survive unchanged.

At finite lattice let normalized stochastic coarse channel K(V|U)≥0, ∫ K(V|U)dV=1, actual joint law μ(dU)K(V|U)dV. Suppose K differentiable sufficiently in fine active directions and integrable derivatives to do Haar IBP (extra hypothesis). Write μ_V(V)=∫ K(V|U) μ(dU)>0 in chosen conditional domain and F_P(V)=E[P(U)|V]. Then
 ∫ K(V|U)(L_I^βφ)(U) μ(dU)=−∫ Σ_{e,a}(D_eK(V|U))(D_eφ(U)) μ(dU).
No derivative of coarse normalization separate; it is inside conditional quotient. Thus exact
 **F_P(V)=β F_Q(V)−C_K(V)**,
 C_K(V)=[∫ Γ_I(K(V|U),φ(U)) μ(dU)]/μ_V(V).
If K>0, C_K=E[Γ_I(log K,φ)|V]. Use numerator formula where division by K problematic; conditional μ_V only on support. This is the block-kernel response correcting force-score redundancy; vanishes if kernel independent active I (including exact integration retaining only outside raw variables). Deterministic singular block map would require distributional derivative of push; not assume smooth.

For conditional complex local source marks Y_α(U), law proportional K e^(−βE+Σ J_α Y_α), integration by parts now yields
 E_J[P−βQ|V]=−E_J[Γ_I(log K,φ)|V]−Σ_α J_α E_J[Γ_I(Y_α,φ)|V].
For real J near0 and positive K exact; analytic extension if integrals analytic and denominators nonzero. At J=0 differentiate:
 **Cov(P,Y|V)=β Cov(Q,Y|V)−Cov(Γ_I(log K,φ),Y|V)−E[Γ_I(Y,φ)|V].**
The last is explicit overlapping-source contact, vanishes for separated Y outside I; kernel response may remain for all marks. With U outside I and kernel independent, reduces to earlier separated cumulant Ward. This meshes with temporal agent's exact RG Cov+contact identity; dropping kernel score or overlap contact generally wrong.

## 2. Positive Fisher bound for actual kernel correction Gram

For smooth positive normalized channel define fine-direction Fisher quadratic
 I_K(U)[v,v]=∫ K(V|U) |D_v log K(V|U)|² dV,
with v vector of active left Lie coordinates (at fixed U, can depend on U). Source direction v=∇_I φ(U), so C_K(V) conditional mean of score along v. Jensen yields
 **||C_K||²_{μ_V}≤E_μ I_K(U)[∇φ,∇φ].**
For finite actual source basis φ_λ, Loewner matrix bound G_C≤G_Fisher, with entries E I_K[∇φ_λ,∇φ_κ] and conjugate complex extension appropriate. Apply actual coefficient direction only if raw dictionary contains redundant nulls. This is a quantitative sufficient bound, not automatic smallness. To neglect kernel correction in normalized source transport need sqrt of this actual Fisher quadratic small relative common source scale/near Gram (or exploit signed cancellation directly). Local force variance alone does not bound directional kernel response.

Example smooth Gaussian noisy averaging kernel in real chart K(V|U)∝exp(−λ||V−B U||²/2), normalized full V Euclidean, derivative score λ B*(V−BU), exact Fisher λ B*B. Then ||C_K||²≤λ E||B ∇φ||². A source-specific small block-average derivative could help (e.g. normalized B on large block); this is not a claim pinned actual kernel equals Gaussian.

## 3. Pinned branch/noise architecture and quantitative Fisher decomposition (extra smoothness)

Reread actual pinned ref 319ecd5274241200b27bb5b143a59133fd670ea6, YM/RG/Block.lean lines 50–75: likelihood(U,t)=product of normalized site frame masses and bond predictor masses conditional on site choices; noise(β,Q,V)=∏ coarse bonds b [penaltyZ(β)]^-1 exp(−β·penalty·G.price(V_b Q_b^-1)); density K(U,V)=Σ_t likelihood(U,t)·noise(β,prediction(U,t),V). YM/Gauge/MatrixGroup.lean price=1−Re tr(mat u)/repDim. For SU2 each coarse noise is exact shifted vMF/Wilson single-link density. IsKernel in Block.lean asserts nonnegative, measurable, bounded, integrable, total1, not differentiability of branch weights or predictors. Therefore apply next bound ONLY if Lane C supplies derivative control for actual smooth branch subcase or a justified weak derivative treatment; pinned definitions alone do not suffice.

Let π_t(U)=likelihood, Q_b(U,t)=prediction. Assume smooth positive probabilities (zeros require controlled limiting score (Dπ)^2/π) and smooth group-valued Q along source directions. Let κ=β penalty. For fixed branch, noise law product independent coarse links. Posterior branch weights π_t noise_t/K give
 D_v log K=E_{t posterior}[D_v log π_t + D_v log noise_t].
Jensen and integrate V:
 I_K[v]≤Σ_t π_t [(D_v logπ_t)² + I_noise,t[v]],
because each branch noise normalized, its conditional score mean zero, cross term with tag score vanishes. Product noise independent centered scores gives sum over coarse links. For link b, predictor left tangent ξ_b=(D_v Q_b)Q_b^-1, score derivative of shifted noise is Haar-invariant directional derivative of log density in v variable (right shift Q^-1, sign irrelevant). SU2 normalized trace scalar along exp(s ξ) has second derivative −||ξ||² times trace scalar, so exact Haar integration by parts
 E[(D_ξ log noise)^2]=−E[D_ξ² log noise]
 = κ ||ξ||² E[Re tr(V_b Q_b^-1)/2] ≤κ||ξ||².
Normalization constant independent predictor. Hence
 **I_K(U)[v,v] ≤ Σ_t π_t (D_v logπ_t)^2 + κ Σ_t π_t Σ_b ||(D_v Q_b)Q_b^-1||².**
No exponential β² loss for the noise factor; exact thermal Fisher upper linear κ. Branch tag score itself decomposes into site frame and conditional bond predictor contributions by normalized sequential draws: each score conditional mean zero given previous branch choices, so cross expectations vanish. Thus only source-direction derivatives of actual frame/predictor probabilities and actual predictor group motion charged. If branch choices discontinuous/zero, this estimate can fail to apply or yield infinite Fisher; no inference from measurable kernel.

For a predictor product of raw path links/inverses, directional left tangent norm ≤Σ occurrences ||v_e|| by product rule and adjoint orthogonality. Squaring ≤number touched occurrences times Σ||v_e||². Aggregate over coarse predictors depends actual path congestion/history, and may be too crude (β times local gradient variance need not small vs source projection). For smooth normalized averaged predictor one hopes derivative suppressed by block volume; must prove along ACTUAL v=∇φ_q or summed/smeared source directions, not generic local norm. Exact branch/noise formulas identify what to bound, not prove those bounds.

## 4. Source-only RG conclusion

The deterministic retained-cut case has zero kernel response; arbitrary coarse-variable push has this additional Ward term. A source-normalized marked footprint/low Gram theorem must either retain active-cut variables appropriately, or include derivative/contact response of the actual block kernel (and subsequent kernels under composition) on common source scale. Fisher upper is a useful positive sufficient check but generic path congruence/local bare variance not enough for actual physical low-window. No actual registered coefficient list supplied, no uniform derivative estimates on pinned stochastic branches, no continuum mass gap proof. No repo writes.
