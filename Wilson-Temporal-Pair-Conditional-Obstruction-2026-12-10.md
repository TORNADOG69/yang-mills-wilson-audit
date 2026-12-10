# Isotropic Wilson link: the temporal-pair transverse obstruction

This is a pointwise statement about the ordinary one-link conditional Wilson law, not a mass-gap result. It continues [the single-face covariance note](Wilson-Isotropic-Conditional-Covariance-2026-12-10.md), whose example canceled when the two temporal faces were added.

## The response actually tested

For a spatial link, let V be the sum of its two temporal oriented unit-quaternion staples and W the sum of its four spatial staples, with S=V+W, r=|S|>0, and a=S/r. At isotropic coupling beta the conditional link law on the unit 3-sphere is proportional to exp(beta u·S). Scale both marked temporal couplings by (1+t), holding the other links fixed. Differentiating the log conditional normalizing integral twice at t=0 gives beta² Var(u·V). Writing V_parallel=V·a, V_perp=V−(V·a)a, h=beta r and A(h)=I₂(h)/I₁(h), the prior note gives

    beta² Var(u·V) = beta² A'(h) V_parallel² + (beta/r) A(h)|V_perp|².

This is a joint response, including the mixed covariance; it is not the sum of two separate variances. If the coupling parameter instead enters additively without beta, omit the two beta factors on the variance.

## Sharp transverse envelope

Write V=x a+y with y perpendicular to a. Since |V|≤2 and |W|≤4, y² (meaning |y|²) is bounded by both 4−x² and 16−(r−x)². These are also sufficient: in four real dimensions any vector of length at most m, for m=2 or 4, is a sum of m unit vectors (use identical symmetric pairs). For r≤sqrt(12), x=0 and |y|=2 are feasible and give the maximum. For sqrt(12)≤r≤6, the two bounding parabolas meet at x=(r²−12)/(2r), lying in [0,2] and not exceeding r. To the left of this x, the second parabola is no larger than its intersection value; to the right, the first is no larger. Therefore

    max |V_perp|² = 4                                      if 0<r≤sqrt(12),
                   (36−r²)(r²−4)/(4r²)                    if sqrt(12)≤r≤6.

A useful simpler bound valid for every r>0 is |V_perp|²≤(8/3)(6−r). In fact the transverse projections of the two staple groups sum to y and −y, so Cauchy–Schwarz gives |y|²/2+|y|²/4≤sum_i |s_i−a|²=2(6−r). The exact envelope divided by 6−r tends to 8/3 at r=6 from below, so this constant is sharp. On r≥r₀>0, the prior bounds A≤1 and A'≤15/(4h²) give the explicit consequence

    beta² Var(u·V) ≤ 15/r₀² + (8/(3r₀)) beta(6−r).

Here |V_parallel|≤2. No volume or spin truncation enters. The displayed sufficient defect bound is not a necessary condition in every geometry: the pair can have zero transverse projection even when 6−r is large.

## An admissible example with no pair cancellation

Take both temporal staples equal to the same unit imaginary quaternion i, and all four spatial staples equal to 1. These can be realized by setting the six distinct shifted parallel links to the prescribed products (or their inverses for orientation), and the crossing links to the identity; use periods large enough for these links to be distinct. This is the same local realization as in the single-face note but with both temporal staples pointing the same way. Then V=2i, S=4+2i, r=√20, V_parallel²=4/5, and |V_perp|²=16/5. In fact this attains the envelope at r=√20. The longitudinal term stays bounded, while A(beta r)→1, so

    lim_(beta→∞) beta² Var(u·V) / beta = (16/5)/√20 = 8/(5√5)>0.

Consequently a non-small r alone cannot bound the temporal-pair conditional curvature uniformly in beta. Nor does a threshold r≥r₀ with any fixed r₀<6 suffice: take r strictly between max(r₀,sqrt(12)) and 6 and use the attainable envelope to get a positive transverse coefficient. Such configurations do not quantify the probability of defects at weak coupling.

## What remains

A uniform bound on the appropriate low-energy, state-weighted transverse form on r≥r₀, and a separate small-r estimate, remain to be proved. Even those would control this particular conditional curvature, not automatically the signed, vacuum-subtracted insertion in the physical Wilson transfer. The dependence of a transfer-state weight on the eliminated link and the signed cancellations have not been handled. No continuum positivity or mass gap follows.
