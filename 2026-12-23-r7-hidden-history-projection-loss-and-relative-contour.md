# Hidden regional-history projection loss: a quadratic, summable label-width criterion

23 December 2026. Conditional interface for positive local coupling histories, designed to distinguish genuinely lost information upon forgetting labels from ordinary source calibration. No assertion that Bałaban's actual regional decomposition satisfies these hypotheses. Prior narrow-mixture actual contour and rough Gaussian mean estimates are ingredients, but this specific relative contour comparison needs verification.

## 1. Exact conditional projection identity

Let P be a centered or uncentered real actual calibrated smooth local source, possibly normalized by deterministic scale u (use X=P/u below). Let C be the SAME observed data (passive raw shell alone, or passive shell plus compatible retained predictor-framed finite noisy variables), and h positive hidden label. Define m_h(C)=E[X|C,h], m(C)=E[X|C]. Let
  D_aug=Var(E[X|C,h]), D_hide=Var(E[X|C]).
Orthogonal conditional projections give
  D_aug−D_hide=E Var(m_h(C)|C) ≤ E |m_h(C)−r(C)|²
for ANY h-independent reference r(C). This is an exact quadratic information-loss formula; no independence of labels or histories required. It does not control the first-order change of the source due to changing the entire law, or a different observation projector.

If reference m0(C) satisfies E|m_h−m0|²≤δ² and D_aug≥c0>0 in normalized units, then D_hide≥(1−δ²/c0)D_aug. If matching near/far augmented read norms are positive c0 at both, the near/far ratio changes by at most exp(Cδ²) when hiding labels at those same observations. Deterministic common source amplitude u cancels. This is a potentially stronger statement than using triangle error Oδ; total variance eliminates the common reference component exactly.

## 2. Local relative contour condition avoiding common chart approximation error

Assume conditional on h and common local data C the interior action consists of Wilson plaquette deficits with couplings b_p(h)∈[β,β(1+ε)], and a common observed likelihood independent of h (or separately controlled in difference). Choose a canonical reference h0 with b_p=β0 in same interval. Outside constants cancel after conditional normalization; only O(L⁴) incident plaquettes in the given microscopic enlarged region affect the interior conditional density.

For the normalized smooth bounded-density four-volume source X, introduce complex mark J in a fixed disk (the earlier relative Gaussian contour construction). Let conditional partition Z_{h,t}(J;C) interpolate the local action linearly from reference h0 at t=0 to actual h at t=1. Assume the prior conditional contour analysis can be used UNIFORMLY in t∈[0,1], h and good C, with relative complex partition denominators nonzero, and the following absolute normalized insertion estimate for the local action difference:
  |(∂_t Z_{h,t})/Z_{h,t}| ≤ C ε L⁴ K + β^{-A}
on a fixed disk J, K=C_A(log β) (or suitable variable good thresholds).
One concrete sufficient way to establish it: use a common holomorphic Gaussian energy contour (or each t's stable contour with the exact insertion invariant), where Σ_incident |β E_p(z)|≤C L⁴K and |S_h−S_h0|≤C ε L⁴K. The complex integrals on the main contour have uniformly bounded absolute normalized mass relative to their nonzero partition functions, with a superpolynomial normalized insertion tail for the omitted part. A bounded absolute contour mass can result from completing the complex quadratic to a positive-real Gaussian and bounding relative errors as in prior contour. Merely pointwise closeness of each h's log to a Gaussian with error O(β^-1/2 L^k) does NOT automatically give this width-proportional bound; the insertion or shared ratio estimate is essential.

Integrate the exact identity ∂_t log Z=−E_{h,t,J}[S_h−S_h0]. Subtract the J=0 constant conditional normalization; by Cauchy at a smaller fixed mark disk,
  |m_h(C)−m0(C)|≤C ε L⁴ K + C β^{-A}
uniformly on joint good data (h,C). This uses a relative derivative of the ACTUAL action and cancels the common Wilson-vs-Gaussian numerical/chart error from the comparison. It applies to normalized smooth marks only, with their explicit prior trace and geometry assumptions. The reference m0(C) is the actual reference conditional first derivative at same C, independent of h. If reference is not canonically defined on bad data, use zero or any fixed extension with a polynomial bound in normalized units; actual X must also be polynomially bounded there (as for finite registered polynomials and microscopic weights).

If probability joint bad data is ≤β^{-M} for arbitrarily large M via the previously reviewed annealed joint tails and compatible good prescription, then
  E |m_h−m0|² ≤C ε² L⁸ (log β)² + C β^{-A'}
for chosen large A′ (absorb normalized raw polynomial bounds). This does not require posterior path-coupling or independence of histories. It does require positivity of the history disintegration and the SAME observed data regardless of h. For noisy observations with h-dependent canonical coupling or noncommon likelihood, explicitly estimate the additional derivative; no kernel retuning.

## 3. Summable label-erasure loss vs physical gap

Take ε_j=O(1/β_j), L_j≤β_j^(1/60) and the conditional ladder decreasing β by at least c log3 until fixed β_B. Then ε_j² L_j⁸(log β_j)²=O(β_j^(-2+8/60)(log β_j)²), whose sum over the large-β ladder is uniformly finite, and tends to zero if the lower cutoff β_B→∞. Therefore if each actual microscopic stage has the matched augmented source norm lower and the relative contour condition, one gets a summable error for *hiding the labels at fixed current data*, not merely an O(ε L⁴) triangle bound. The larger near/far normalization/shape drift, actual effective-law resets, dropping passive shells or predictor frames, period and infinite-volume limits remain open. A per-history upper bound alone isn't a lower; a common reference lower or actual augmented lower is still needed.

This is not a proof that current label model has physical positive gap or that actual RG labels are plain bounded-inhomogeneous Wilson couplings. It isolates a concrete, potentially achievable source-weighted history-loss mechanism with stronger scaling than blind microscopic errors. No continuum claim.
