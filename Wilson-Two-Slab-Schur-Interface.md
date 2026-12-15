# A sharp endpoint Schur estimate for two joined Wilson slabs under fixed cap restrictions

Dec 15, 2026. This makes a real two-slab integration step for the actual finite 4D SU(2) Wilson action **on fixed convex product caps with fixed exterior ends and holonomies**. It is not a justification of those caps in the unrestricted signed two-cut ensemble, nor a mass-gap proof.

## Parallel tangent frames avoid the Young loss on time bonds

For q,v∈S³, write θ for their angle. Compare their tangent vectors x,y by parallel transport along the short great circle, sending y to y' in T_q S³. The spherical geodesic second variation of E(q,v)=1−q·v is
    cos θ (||x||²+||y||²) − 2 x·y,
where the last pairing is their ambient R⁴ pairing. Decompose x,y' into the great-circle tangent and its orthogonal complement. The ambient mixed pairing is cosθ times the tangent pairing plus the orthogonal pairing. Therefore, exactly,
    Hess E[(x,y)] = ||x−y'||²
      − (1−cosθ)[(x_parallel−y'_parallel)² + ||x_perp||² + ||y'_perp||²].
In particular the lower bound is the **full unit Dirichlet bond** in the transported frame minus a diagonal loss of at most 2(1−cosθ) per incident endpoint. This avoids spending an arbitrary fraction of the unit bond to absorb an off-diagonal error. In each spatial link fiber compose the transports along time to choose all its frames simultaneously; one does not need to align these frames across spatial links. Where a fixed cap keeps angles away from π the transport is smooth; the pointwise comparison also holds by continuity in the bound.

Combining with the localized spatial Wilson estimate gives a pointwise comparison
    Hess S_int ≥ β ⊕_e (D_H − diag(w_(.,e))) ⊗ I_3,
in the fiber frames on an interior of H−1 layers with both ends fixed. Here D_H is the Dirichlet temporal chain, and w≥0 can be bounded by taking constant times the incident spatial plaquette angles plus 2 times the sum of the adjacent temporal 1−cosθ deficits. The constants and these nonnegative majorants are taken uniformly over the same product domain. This gives a new, slightly stronger linkwise budget: no loss η, and unit bond kept with sharp temporal loss. In the Witten form argument, this change of frames is pointwise orthogonal, the covariant diffusion remains nonnegative and layer diagonal, and scalar time weights still commute with the frame identification. Thus the Hardy exponent result also works with ρ=1−max_e S_e below. No temporal differentiation of those frames is used in the lower bound.

## Endpoint-resolved conditional score covariance

Let G_H=D_H^(-1), with G_H(i,j)=min(i,j)(H−max(i,j))/H. For each link,
    S_e = Σ_(j=1)^(H−1) G_H(j,j) w_(j,e),
    B_e = Σ_(j=1)^(H−1) (1−j/H)² w_(j,e).
Assume S_e<1 uniformly. Then the Dirichlet inverse at the first layer obeys
    [(D_H−diag(w))^(-1)]_(11)
       ≤ (1−1/H) + B_e/(1−S_e).
Indeed write the resolvent correction with W=diag(w) as G_H W^(1/2)(I−W^(1/2)G_H W^(1/2))^(-1)W^(1/2)G_H. The positive matrix being subtracted has norm at most its trace S_e, and the first-row numerator is ||W^(1/2)G_H e_1||²=B_e. For a single nonzero deficit the displayed bound is equality.

Vary an interface boundary point q along a tangent X=(X_e), with the opposite end pinned and the interior still kept on the same fixed caps. Let J_X be the derivative of the half action in X (sign immaterial). The conditional variance of J_X is bounded by weighted Brascamp–Lieb. Its gradient is supported on layer 1 and link e gradient norm ≤β|X_e|, by the ambient mixed derivative of the temporal bond. Applying the inverse comparison at that layer gives
    Var(J_X) ≤ β Σ_e |X_e|² [1−1/H+B_e/(1−S_e)].
These are actual conditional Wilson covariances on the specified caps. Deep in the slab, deficits can contribute to positivity budget S_e without comparably large impact in B_e: when j=H−k, first-row contribution is (k/H)².

## Two-slab interface law

Join two such slabs at a shared spatial layer with coordinates q, lengths H_− and H_+, each ≥2, integrating their interiors independently conditional on q. Keep q in its own fixed convex product cap. Assume the previous half estimates hold uniformly for all q in it. Write the interface action S_0(q) separately, accounting for the spatial plaquettes on that layer once. The effective interface action is
    F(q)=S_0(q)−log Z_−(q)−log Z_+(q).
The second derivative of −log Z along a geodesic equals the mean half-action second derivative minus the score variance. Since its explicit q dependence in a half is just the single temporal bond per link, the first term is at least β Σ_e (1−τ_(±,e)) |X_e|², where τ=upper bound on 1−cosθ for that interface bond. Allocate any negative spatial Hessian at the interface to local nonnegative w_(0,e). Therefore
    Hess F ≥ β Σ_e |X_e|² [
         1/H_− + 1/H_+
         − w_(0,e) − τ_(−,e) − τ_(+,e)
         − B_(−,e)/(1−S_(−,e)) − B_(+,e)/(1−S_(+,e)) ].

If the total bracket is at least c(1/H_−+1/H_+) for some c>0 uniformly, the interface marginal itself has Poincaré constant at most [c β(1/H_−+1/H_+)]^(-1) by product-cap convexity. Conditional independence plus the Hardy response from one slab boundary to its deepest layer now gives a cross-slab covariance estimate for observables F_L,F_R near the two *opposite pinned ends*. More explicitly, if their conditional L² gradient norms are uniformly ≤G_L,G_R, and the half form margins are ρ_i, any exponents a_i<sqrt(ρ_i) yield
    |Cov(F_L,F_R)| ≤ C G_L G_R H_−^(−a_−) H_+^(−a_+) /
                    [β(1/H_−+1/H_+)].
This uses Lipschitz bounds on the conditional means in q of C H_i^(−a_i) G_i and the marginal variance estimate. For comparable depths it decreases if a_−+a_+>1.

This is an explicit endpoint estimate rather than taking worst-case curvature across each complete half. It does not justify repeated replacement of the integrated interface by a new Wilson slab with unchanged hypotheses, and is still confined to fixed product caps. In particular the effective interface Hessian depends on the half responses, and these must be re-estimated under the actual fluctuating interfaces. Proving that discarded configurations have small effect relative to the signed shear remains essential.

## Full two-end form: keeping the effective temporal transport

The endpoint calculation has a two-end version. For both caps allowed to vary, write their joint tangent as z=(X,Y). At fixed interior field let H_ee,H_ei,H_ii be the endpoint/interior blocks of the actual action Hessian. Along endpoint geodesics, the effective Hessian is E[H_ee(z,z)]−Var(d_endpoint S[z]). Conditional Brascamp–Lieb gives the lower bound
    E[ H_ee(z,z)−z^T H_ei (H_ii+Ric)^(-1) H_ie z ].
Dropping nonnegative Ric in this inverse makes the lower bound weaker. For each fixed interior field the resulting Schur complement is the infimum of the full Hessian quadratic form over the interior vectors with endpoints z. It is therefore at least the Schur complement of the pointwise lower comparison form, with no sign claim about the mixed block itself.

In one time fiber, transport Y to the X frame along all successive link values, calling the resulting orthogonal map R, and interpolate h_j=(1−j/H)X+(j/H)RY. For W=diag(w_j), the infimum of the comparison over the interior is precisely
    ||X−RY||²/H − <h,Wh> − <Wh,(D_H−W)^(-1)Wh>,
apart from any separate endpoint deficits. To obtain this, write the fiber path as h+y with y zero at the two ends; the clean kinetic cross term vanishes, and minimize the remaining positive Dirichlet form in y. This is at least
    ||X−RY||²/H − (1−S)^(-1) Σ_j w_j ||h_j||².
Thus the full effective two-end Hessian retains a lower temporal coupling involving the average transport `E[R]` per link and explicit defect losses. In particular the expected kinetic term is β/H times
    ||X||² + ||Y||² − 2<X,E[R]Y>,
where ||E[R]||≤1. Even if this contraction is not orthogonal, an orthogonal extension of its polar factor R_0 gives the lower bound (β/2H)||X−R_0 Y||²: reduce by singular value decomposition to a+b−2λxy≥(x−y)²/2 for 0≤λ≤1, where a=x²,b=y². If one can prove near-unit singular values or a usable defect profile, the loss factor can be sharpened. This is a form comparison, not an identity for the actual effective Hessian; the actual mixed block separately needs the score-covariance estimate.

This gives concrete data for a further (restricted) gluing step: an effective bridge Hessian, separate momentum-dependent mixed-block control if available, and local geometry-aware defect losses. It does not justify indefinite iteration: projection to caps, endpoint Hessian lower bounds, and the mixed-block norms must still be verified uniformly for the resulting effective laws.
