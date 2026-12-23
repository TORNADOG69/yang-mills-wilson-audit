# Positive annealed Gaussian defect posterior: uniform history heatbath gap in centered reference
New exact uncertainty-control mechanism for distributed positive Bernoulli histories at Gaussian level. Not actual nonlinear Wilson conditional history theorem; passive nonzero means and extensive coarse observations remain limitations.

Let fine curvature F centered Gaussian supported on finite exact-form subspace H, covariance projection C=P_H (or 0≤C≤C0I uniformly). Blocks indexed plaquettes i, fixed color/orientation dimension d0 per block. Introduce independent prior Bernoulli h_i with parameter in (0,1), reweight by exp[−(ε/2)Σ h_i |F_i|²]. Conditional Gaussian covariance C(r) on H after r_i∈[0,ε] strengths is positive contraction (≤C0 I) uniformly. History marginal proportional prod priors × Z(r), Z(r)=E exp(−(1/2)Σ r_i |F_i|²). More generally Gaussian base may have mean g_0; finite coarse linear observation y with positive noise gives new Gaussian base conditional on y, so same formulas. Conditional means g(r) then may nonzero.

## 1. Exact Hessian and local update identities
∂_i log Z=−(1/2)E_r|F_i|²,
∂_i∂_q log Z=(1/4)Cov_r(|F_i|²,|F_q|²)
=(1/2)||C_{iq}(r)||HS²+g_i(r)^T C_{iq}(r) g_q(r).
For q=i variance version also holds, but influences use i≠q.

A signed change δ in strength at one block i, keeping total r nonnegative and |δ|≤ε, gives Gaussian update
C'=C−δ C_{·i}(I+δ C_{ii})^-1 C_{i·},
g'=g−δ C_{·i}(I+δ C_{ii})^-1 g_i.
If C0 ε<1/2, inverse norm ≤2 uniform. In particular cross C_{iq} when update at i multiplies LEFT by (I+δ C_{ii})^-1, update at q multiplies RIGHT by corresponding inverse. Under successive i,q updates from common base r, ||C'_{iq}||HS≤(1−C0 ε)^-2 ||C_{iq}||HS. All formulas valid singular ambient covariance via restriction to H/positive support, and δ may negative from removing one existing defect.

## 2. Exact single-discrepancy influence sum (avoids unjustified sum of sup configurations)
History heatbath at i has conditional log odds
ell_i(h_{≠i})=log(p_i/(1−p_i)) + log Z(r_i=ε,r_{≠i})−log Z(r_i=0,r_{≠i}).
Compare two configs h,h' differing only at q≠i. Logit difference is rectangle integral of ∂_i∂_q log Z over strengths r_i,r_q∈[0,ε] with all others fixed (orientation sign). For each i, use SAME base covariance C(r=εh) across i; rectangle changes at most blocks i,q, so rank-local cross bound applies. Logistic derivative ≤1/4. In centered case g=0 throughout, hence
|π_i(1|h)−π_i(1|h')| ≤ ε²/(8(1−C0ε)^4) ||C_{iq}(εh)||HS².
Sum i≠q:
Σ_i influences ≤ ε²/(8(1−C0ε)^4) Tr[(C²)_{qq}] ≤ C0² d0 ε²/(8(1−C0ε)^4)=:a<1 for ε small.
This is **single-discrepancy column sum at each base configuration**, enough path coupling. It is not claim conventional Dobrushin sum over i of independently worst-case h influences; no such interchange used.

Random-scan heatbath choose same block in both configurations, maximal Bernoulli coupling. At q resampling, other coordinates identical, hence both become same. At i≠q original discrepancy remains plus possible new i mismatch. Expected Hamming after one step ≤1−(1−a)/M, M total history sites. Extend along shortest Hamming paths by standard gluing/path coupling (triangle of W1), contract all pairs. For finite reversible heatbath, any nonconstant eigenfunction f Lipschitz w.r.t Hamming has Lip(P f) ≤ρ Lip(f), eigenvalue |λ|≤ρ, so random scan spectral gap≥(1−a)/M. Continuous-time generator Σ_i(P_i−I) gap≥1−a. Thus history variance tensorization with factor 1/(1−a). Degenerate priors p_i=0/1 fix coordinates and remove them. Actual fine Gaussian covariance need not decay spatially; global projection op bound plus rank-local influence sum sufficient.

## 3. Nonzero mean extension and posterior given FIXED finite noisy coarse observation
For common base mean g(r), under rectangle updates at i and q, denote c=||C_{iq}(r)||HS, a_i=|g_i(r)|, a_q=|g_q(r)|. Rank update at i gives |g_i'|≤C a_i, |g_q'|≤a_q+Cε c a_i; then q update gives |g_q''|≤C(a_q+ε c a_i), |g_i''|≤C(a_i+ε c a_q+ε²c²a_i), hence simplify ≤C(a_i+ε c a_q), since c≤C0√d0. Cross C'' bound as above. Therefore
|g_i''^T C''_{iq} g_q''| ≤C[c a_i a_q+ε c²(a_i²+a_q²)+ε² c³ a_i a_q].
Sum in i at fixed q using Σ_i c²≤C0² d0, sup c bounded and Cauchy:
Σ_i c a_i a_q≤C a_q ||g||₂≤C||g||₂²;
Σ_i c² a_i²≤C||g||₂², Σ_i c² a_q²≤C||g||₂²; last similarly. Thus same path coupling influence ≤C ε²(1+sup_h ||g(εh)||₂²). This is useful only if mean norm uniformly controlled independent volume.

Consider observing fixed finite centered Gaussian linear coarse patch y=B F+noise, noise independent N(0,Σ), B operator bounded, Σ positive with λ_min≥c>0 (or restrict supported observation and ensure uniform posterior covariance denominator). Under each h, posterior fine Gaussian mean
g_h(y)=C_h B* (B C_h B*+Σ)^−1 y,
||g_h(y)||₂≤C|y| uniform history/volume, posterior covariance≤C0 I. Equivalently fix y first in centered unperturbed model to get Gaussian base with mean/cov, then reweight histories; determinant/likelihood included correctly in history partition Z(r|y). Therefore history posterior π(h|y) has continuous-time heatbath gap ≥1−C ε²(1+|y|²) whenever positive. Under centered annealed joint law, y mixture of centered Gaussians with uniformly bounded covariance and fixed dimension, hence P(|y|>c/ε)≤C e^{-c'/ε²}, choosing c small enough for gap≥1/2 on complement and ε small. This gives actual conditional history mixing in this finite-dimensional linear Gaussian observation model, not just unobserved prior.

This does NOT immediately cover full coarse lattice y (norm grows with volume), or passive-conditioned chart mean g_0 large/inhomogeneous. For those, the mean Hessian term g_i^T C_iq g_q may have non-summable absolute column even if C offdiag decays borderline r^-4, so need source-local/marked mean control, different metric/coupling or cancellation. No arbitrary Balaban history posterior claim.

## 4. Link to source-relative uncertainty
When conditional history gap established on a model observation, one obtains Var_π(F_h)≤(1−a)^−1 Σ_i E Var_i(F_h), and covariance bounded by corresponding Dirichlet energies for F,G via PSD inverse. This provides concrete sufficient uncertainty budget in real-action-ratio-interpolation-history-uncertainty.md if external source history differences are localized and scaled to running N. Gap alone does not give localized derivative/ℓ1 energy, and action H extensive can still cause volume loss unless covariance localization or exact marked cancellation. Gaussian low-vertex retention and averaged Schur robustness suggest small external source changes under localized history updates; not derived here. Actual Wilson annealed marginal #36 bound from annealed-positive-defect-histories note is separate nonlinear result; transferring this Gaussian posterior path coupling requires uniform conditional history likelihood derivative errors at **per-site summed influence** scale, not merely full chart TV. No physical mass-gap claim.

## 5. Volume-free history mean covariance yields COARSE-ONLY lower in centered annealed Gaussian model
This is a new use of path-coupling gap avoiding augmented histories. Let F centered finite Gaussian exact curvature on H projection C (e.g. zero-mean pinned quadratic reference), and annealed independent prior defect labels with strength ε as above. Conditional h gives centered covariance C_h. Source Q=Σ_x w_x F_x^T M_x F_x (fixed local stencil, normalized smooth full FOUR-dimensional smear, or its translated time difference). Global quadratic matrix M_w satisfies ||M_w||op≤C sup|w_x| by bounded stencil overlap (for difference sup≤C b A^-5). Let far physical Gaussian coarse field Y=K*F+noise, fixed output dimension, thick kernels ℓ2≤1, independent Gaussian penalty noises, witness G=Y^T N Y with fixed ||N||HS=1 from unperturbed nonzero shear cross. Conditional on h, both fields centered, so covariance exactly 2Tr(T_h N)≥c A^-4 θ uniformly for ε small by averaged Schur note, θ=1 or b/A, no harmonic nuisance.

Conditional means A(h)=E[Q|h]=Tr(M_w C_h), B(h)=E[G|h]=Tr(N K* C_h K)+deterministic noise trace. Single history flip at plaquette p is rank-d0 update δ=±ε:
|Δ_p A(h)| ≤ C ε ||M_w||op ||C_{·p}||HS² ≤ C ε A^-4 θ.
For B,
|Δ_p B(h)| ≤ C ε ||C_{p,K}(h)||HS²,
and for EACH common configuration h,
Σ_p |Δ_p B(h)| ≤ C ε ||C_h K||HS² ≤ C ε.
These follow Woodbury with inverse (I+δ C_pp)^−1 norm bounded; N fixed bounded; no need sum of sup over h. Also Lip(B)≤C ε in Hamming metric, Lip(A)≤C ε A^-4 θ (finite cube connected by flips).

Use continuous-time history heatbath semigroup P_t with unit-rate per-site updates, reversible π, Hamming path coupling from §2, Lip(P_t f)≤e^{−(1−a)t}Lip(f). Covariance identity
Cov_π(A,B)=∫_0∞ ℰ(P_t A,B)dt,
where ℰ(f,g)=Σ_p Eπ Cov_p(f,g) (one-site heatbath conditional covariance). For binary coordinate, |Cov_p(f,g)|=p(1−p)|f(+)-f(-)||g(+)-g(-)|. Since flip differences independent of value of h_p, expected bound
|ℰ(P_t A,B)|≤(1/4) Lip(P_t A) EπΣ_p |Δ_p B(h)|≤C ε² A^-4 θ e^{−(1−a)t}.
Integrate: |Covπ(A,B)|≤C ε² A^-4 θ. Similarly Varπ(B)≤Cε² via replacing A by B. This uses expected sum of flip differences at common posterior config, not unjustified global Dobrushin coefficient sum or total action variance.

Law of total covariance under annealed centered Gaussian:
Cov(Q,G)=E_h Cov(Q,G|h)+Cov_h(A,B)≥(c−Cε²) A^-4 θ.
Variance of G ≤E Var(G|h)+Var_h(B)≤C because conditional coarse covariance op bounded, no mean. Thus Var(E[Q|Y])≥c' A^-8 θ² (scaled Gaussian units) with actual coarse-only Y, histories hidden. Bare β^-1 source/witness factors give β^-2 A^-8 θ² forecast. This is a genuine robust positive-history Gaussian result for distributed annealed strengthening, no raw-shell or history augmentation, centered whole reference law. Not an upper on forecast (would require full source conditional mean scale). It strengthens prior distributed-defect conditional Wick result by controlling the extra history mean covariance directly. Does NOT extend to passive-conditioned nonzero means, where conditional covariance includes linear source means, and heatbath gap/trace flip dominance need new localization. Nor to actual nonlinear Wilson on whole large volume; no physical crossover claim.

## 6. Common first-order scalar under homogeneous annealed defect prior; relative O(ε²) overlap drift
Assume now all prior h_p have same Bernoulli probability p (orientation labels permuted symmetrically), covariance base C=P exact projection (centered). Uniform small ε expansion of conditional history covariance via resolvent:
C_h=P−ε P D_h P+R_h, ||R_h||op≤C ε²,
D_h diagonal 0/1 on plaquette blocks. History posterior single-site logit differs from prior by log E exp(−ε|F_i|²/2) under other defects, between −C ε and 0 by Jensen and covariance trace bounded (centered); hence |Eπ h_i−p|≤C ε uniformly, so Eπ D_h=pI+Oop(ε).
Let Z=P K, Z_h=C_h K, far coarse fixed columns K with ℓ2/HS bounded. Then Z_h=Z−ε P D_h Z+error HS≤C ε²; average linear variation −pε Z+OHS(ε²). Source/coarse Wick matrix T_h=Z_h* M_w Z_h, global source M_w op≤C A^-4 θ. Expand quadratic and average:
Eπ T_h=(1−2pε) T_0+OHS(ε² A^-4 θ),
T_0=Z* M_w Z.
History conditional mean covariance of source/witness already bounded O(ε² A^-4 θ) by §5 using path coupling. Therefore full centered annealed Gaussian raw external source–coarse quadratic witness covariance
Cov_π(Q,G)=(1−2pε) Cov_0(Q,G)+O(ε² A^-4 θ).
For two near/far witness geometries each with unperturbed overlap nonzero comparable to its matched scale, common first-order scalar cancels in their ratio; relative defect O(ε²) uniformly in A/volume. If effective perturbation strength ε_j=O(β_j^-1), these overlap defects summable along β ladder even without extra L^-2. Same argument applies deterministic orientation-independent prior; if p varies by face/orientation, first-order P E D P need not scalar. Base nonprojection C gives first-order −pε C² not scalar C, so exact common factor uses normalized free projection.

**Crucial restriction:** raw cross overlap covariance is not same as normalized conditional forecast norm/ratio with independent fixed penalty noise. Counterexample centered scalar Gaussian X variance c, source P=X²−c, observation Y=X+η, independent noise variance σ². Cov(P,Y²)=2c² common scalar for all σ, but E[P|Y]=(c/(c+σ²))² (Y²−(c+σ²)), norm²=2 c⁴/(c+σ²)². Two observations with different σ have norm ratio whose derivative w.r.t c nonzero at first order; common cross scalar does not cancel that ratio. If noise scales with same c, norms common c², or in low-momentum exact curvature read noise is O(k²) and projective vertex criterion handles correction separately. Actual #210 ratio is raw transfer forecast on same Wilson law/cuts, not arbitrary noisy witness ratio; cannot claim this overlap estimate closes that target. Also this proof centered Gaussian, not passive nonzero means or actual nonlinear histories.
