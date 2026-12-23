# Real action interpolation, source-relative ratio defect and positive history uncertainty
Scope: exact finite-law identities plus explicit sufficient local/marked estimates for a positive regional-history effective representation. Does not assert actual Balaban history weights positive or mixing, or prove M53. Unlike global small oscillation comparison, extensive thermal background cancels in ratio derivative.

## 1. Exact real interpolation on one observation (possibly latent histories)
Let common joint law μ_t(U,h,V)∝e^{-tH(U,h,V)} μ_0, t∈[0,1], with fixed measurable observation V, real perturbation H (bounded finite initially; integrability/differentiability otherwise required). Can include changed fine action, positive history weight or kernel likelihood as long as absolute continuity and actual derivative represented. Source P_t possibly varies; centered p_t=P_t−E_t P_t, F_t(V)=E_t[p_t|V], N_t²=E_t F_t². Assume N_t>0 when taking logs. Conditional differentiation gives
∂_t F_t = E_t[dot P_t|V]−E_t dot P_t−Cov_t(P_t,H|V)+Cov_t(P_t,H).
Density derivative of V marginal is −E_t[H|V]+E_t H. Since E F_t=0, exact
dN_t²/dt = 2 E_t[F_t E_t(dot P_t|V)] −2 E_t[F_t Cov_t(P_t,H|V)] − Cov_t(F_t²,H).
Define square-marked probability μ_t^{F²}=F_t(V)² μ_t/N_t². Then
d log N_t²/dt = 2〈F_t,E_t dot P_t|V〉/N_t² −2〈F_t,Cov_t(P_t,H|V)〉/N_t² −(E_{μ_t^{F²}}H−E_t H).
This is exact actual source-relative normalization; if P_t overall scalar a_t, derivative first term 2 dot a/a. Common source scale cancels in ratio when both observations/readings same a_t.

## 2. Near/far ratio and exact extensive background subtraction
Take two readings s=n,f (actual #210 same-period near/far cut forecast norms, or another source observation pair), with possibly different P_s,V_s but joint COMMON μ_t perturbation. Let N_s²>0, R_t=N_f²/N_n². Subtract:
d log R_t/dt =
2[〈F_f,E(dot P_f|V_f)〉/N_f²−〈F_n,E(dot P_n|V_n)〉/N_n²]
−2[〈F_f,Cov(P_f,H|V_f)〉/N_f²−〈F_n,Cov(P_n,H|V_n)〉/N_n²]
−(E_{μ_t^{F_f²}}H−E_{μ_t^{F_n²}}H).
Unmarked thermal expectation E_t H cancels exactly, even if H=Σ_z H_z extensive. The last term is **difference of two actual square-source marked action expectations**, not separate bulk pressure estimates. If different laws/periods, cancellation only for common perturbation on common law; no compare period partition functions casually.

Sufficient integrated defect bounds:
C_s(t)=||Cov_t(P_s,H|V_s)||₂/N_s,
L_s(t)=||E_t[dot P_s−E_t dot P_s|V_s]||₂/N_s,
M(t)=|E_{μ_t^{F_f²}}H−E_{μ_t^{F_n²}}H|.
Then |log(R_1/R_0)| ≤∫[2(C_f+C_n+L_f+L_n)+M]dt.
One may use signed cancellation of bracketed terms directly for sharper estimate. For sequential effective-law comparisons j with common source-normalization factors canceling each stage, log errors add. A bounded sum preserves any strict uniform contraction margin if total less than log margin; in late physical separation t_phys, defect ≤C+ε t_phys preserves reference exponential rate reduced by ε. This does NOT supply a reference gap or show errors small. If N_s could vanish along t, need explicit lower/calibration or continuation bootstrap to license division; displayed differential criterion is conditional until that established. The benefit is no volume factor from raw action norm.

## 3. Local gradient rather than volume criterion for fiber covariance
Suppose positive histories h, posterior π_t(h|V), fine conditional fiber ν_{t,V,h}. Write F_h=E_ν P, G_{z,h}=E_ν H_z. Then exact
Cov_t(P,H|V)=Σ_z [ E_{π} Cov_ν(P,H_z)+Cov_{π}(F_h,G_{z,h})].
First term: if each physical fiber admits weighted self-adjoint generator L_{t,V,h} with local directions e,a and Dirichlet form Γ, solve centered L φ=P−F_h. Then Cov_ν(P,H_z)=−E_ν Γ(φ,H_z). Requires actual fiber measure and allowed tangent controls (constrained kernels may need projected directions/Jacobian); cannot replace arbitrarily with original Wilson mask. Suppose derivative sup envelope a_{z,e}≥||D_e H_z||∞ on fibers and define
u_e=[E_{μ_t} |D_e φ_{V,h}|²]^{1/2}
(sum Lie components). Jensen/Cauchy conditional on V,h and outer L² give
||Σ_z E_π Cov_ν(P,H_z)||_{L²(V)} ≤ Σ_{z,e} a_{z,e} u_e.
If local perturbation obeys sup_e Σ_z a_{z,e}≤η and source inverse gradients satisfy ℓ1 running-scale budget Σ_e u_e ≤ C N_s, then normalized fiber defect ≤Cη independent volume. Sufficient spatial localization u_e≤C N_s e^{-m dist(e,S)} times fixed support normalization; for smeared source need normalized weighted envelope rather than growing source count (signed multipole if available). A global Poincare gap controls Σ u_e², NOT ℓ1 localization; not enough for this volume-free condition. This expresses real local action derivative in the source Poisson norm. At original weak-link block we proved weighted inverse local moment and compensated full divergence for a particular mask; arbitrary effective fiber not established.

## 4. Explicit conditional history uncertainty budget via martingale, no independence
For fixed V, enumerate positive history labels/regions h_i in any chosen order (finite or limiting with summability). Let conditional history martingale projections Π_i onto first i. For U_h=F_h, W_{z,h}=G_{z,h}, differences Δ_i=Π_i−Π_{i−1}. Exact covariance by orthogonal martingale differences
Cov_π(F_h,G_{z,h})=Σ_i E_π[(Δ_i F_h)(Δ_i G_{z,h})].
Set f_i(V)=||Δ_i F_h||_{L²(π)}, g_{z,i}(V)=||Δ_i G_{z,h}||_{L²(π)}. Then
||Σ_z Cov_π(F_h,G_{z,h})||_{L²(V)}≤Σ_{i,z}||f_i g_{z,i}||_{L²(V)}≤Σ_{i,z}||f_i||_{L4(V)} ||g_{z,i}||_{L4(V)}.
This measures actual posterior uncertainty; independent histories are not assumed. Sufficient source-local history envelope ||f_i||_4≤C N_s w_i(S), with Σ_i w_i(S) bounded, and ||g_{z,i}||_4≤η v_{z,i}, sup_iΣ_z v_{z,i} bounded. Then normalized history defect Oη. For concrete exponential localization on history cells, choose w_i decaying away from source and v_{z,i} from local action support to cell; sums finite in fixed dimension. Source-relative lower and positive posterior needed. A conditional Dobrushin/influence proof could establish envelopes, but this lemma by itself does not bound them; ordering/region choice matters and must reflect actual history geometry. If histories are regional and globally coupled, local support of H_z alone does NOT imply local uncertainty increments.

One alternative direct conditional variance criterion: ||Cov_π(F_h,G_h)||₂≤||Var_π(F_h)^{1/2} Var_π(G_h)^{1/2}||₂. If leading calibrated source coefficient is history-independent and history source residual small, Var_π F_h can be small. But extensive G_h uncertainty can still amplify it; martingale budget resolves where amplification arises. Mixed source contact similarly decomposes within-history and Cov_π(F_{P,h},F_{Q,h}), not removed by background-current estimates.

## 5. Marked last-term coupling norm
For H=Σ_z H_z with local coordinate Lipschitz a_{z,e}, and any coupling Γ_t of square-marked positive laws μ_t^{F_f²}, μ_t^{F_n²}, telescoping product-coordinate differences yields
M(t)≤Σ_{z,e} a_{z,e} E_{Γ_t}[d(U_e^f,U_e^n)]
(+ discrete history coordinate oscillation times mismatch probability if H depends histories; include V variables if needed).
Thus local action derivative sum sup_eΣ_z a_{z,e}≤η combined with summable marked displacement budget Σ_e E d≤C gives Oη independent volume. Could also use direct marked expectation profile Σ_z differences (possibly signed cancellation). This is a **source-square marked** law comparison, not coupling ordinary fine Wilson law to itself or generic history TV. At physical separated reads, profile may extend over a long slab; requirement for preserving exponential rate is bound growth ≤ε t_phys. This condition is explicitly what remains to prove, not consequence of generic mixing assumed without justification. It can be evaluated on finite positive reference structures or marked polymers, and retains background cancellation even if individual E H extensive.

## 6. Sharp correlated-history obstruction, and what positive calibration does save
Toy positive history model: h_i=h all equal global fair bit ±1, i=1,…,M, independent coarse sign q=±1 fair. Local source P=q 1{h_1=+1}. Observe q only. Perturb H=εΣ h_i=ε M h with arbitrarily small per-site ε. Then posterior plus probability p_t=(1+e^{2t ε M})^-1 and F_t=p_t q, mean zero, norm²=p_t². All individual H_i local amplitude ε and source local in h_1; yet for M≫1/ε source forecast suppressed arbitrarily. History covariance term at t=0 order εM, and relative log derivative order εM. No physical Wilson counterexample, but exact obstruction to using per-site perturbation smallness + local source + positive histories without a posterior locality/marked criterion. Changing source to P=q(1+1{h=+1}) leaves all history coefficients ≥1, so lower persists under any posterior (earlier positive calibration lemma), but relative norm can still vary by O(1). Thus uniform positive source coefficient enough for lower, not small action-transport defect.

Parent's M53 robustness needs actual effective history law, external shear source transport (not background current), fiber derivative/origin localization, history uncertainty profile, and square-marked action coupling or derivative bound. Existing Gaussian low-vertex coefficient and first-block actual overlap provide partial source calibration, but none of these nonperturbative posterior/marked estimates follows automatically. No continuum gap claimed.
