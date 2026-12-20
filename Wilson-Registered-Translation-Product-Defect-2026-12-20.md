# Exact discrete translation product defect for the registered Wilson shear

20 December 2026. Follow-up to #64, #248, #261 and #268. This uses the actual fixed gauge-invariant polynomial P_q and does not choose a surrogate clover. Independent algebraic and ordinary Wilson moment audits. It proves a quadratic cancellation after smearing, not Ward matching or mass gap.

## 1. Covariant exact one-step translations

For a direction μ define T_+ on a configuration to translate all links one lattice step along μ, then transport both new endpoints back by the original μ-links:

(T_+ U)_i(x)=U_μ(x) U_i(x+e_μ) U_μ(x+e_i)^−1.

T_- is the corresponding backward formula with U_μ(x−e_μ)^−1 on the left and U_μ(x+e_i−e_μ) on the right. Both keep μ-oriented links fixed and are exact inverses (transport telescopes). They transform covariantly under the original site gauge action. For any gauge-invariant local scalar P, P∘T_+ is exactly P at the next placement, and similarly T_-. This is the full configuration translation, not a hard slab shift. At fixed profile value v=1, the smooth flow in #268 on each quaternion slot is exactly

V q=(1/(2a)) Π_(q perp)(q_+−q_-).

Here q denotes the finite vector of ALL quaternion link slots needed by P; q_± are those same slots evaluated at T_±U. The projection is componentwise onto the unit-quaternion tangent; μ-oriented slots are unchanged. If the profile is a common constant v on the whole stencil, multiply by v. A varying midpoint profile needs a separate finite-slot mismatch term and is not silently identified with a common shift coefficient.

Let p be an ambient globally smooth gauge-invariant extension of P_q to the finite product of quaternion vector spaces, with all radial derivatives zero at unit quaternions. One construction is to normalize each quaternion by its norm on a neighborhood of the unit spheres, evaluate the actual P_q there, and cut off smoothly in the radial variables away from zero. The gauge action by endpoint left/right multiplications is orthogonal, so this construction is equivariant/invariant as needed. Derivatives up to order four are bounded on the compact sets under consideration, even if the straight interpolation passes near zero. At a unit configuration, Dp sees only tangent directions. Consequently V P_q=(1/(2a)) Dp(q)(q_+−q_-).

## 2. Exact trapezoid decomposition

Write δ=q_+−q and let

R(q)=½[Dp(q_+)−Dp(q)]·δ,
S(q)=p(q_+)−p(q)−½[Dp(q_+)+Dp(q)]·δ.

They are actual scalar functions of a fixed finite enlarged stencil; gauge invariant by the orthogonal endpoint action. At q on unit spheres, gradients of the radial extension are componentwise tangential projected polynomial derivatives of P_q; these evaluations and the translated quaternion slots can alternatively be written by polynomial expressions. No assumption of a simple quadratic ambient P_q. The exact identities

R+S=p(q_+)−p(q)−Dp(q)δ,
T_-(S−R)=p(q)−p(q_-)−Dp(q)(q−q_-)

follow directly from the definitions and T_-T_+=Id. Thus

**(P_q∘T_+−P_q∘T_-)/(2a)−V P_q = [(I−T_-)R+(I+T_-)S]/(2a).**       (1)

This is a finite Wilson configuration identity for the original selected polynomial, without smooth-field or weak-coupling approximation. Taylor estimates give |R|≤C|δ|², |S|≤C|δ|³ globally; more locally S=−(1/12)D³p(q)[δ,δ,δ]+O(|δ|⁴). The symmetric trapezoid term can vanish for an exactly quadratic ambient function, but the actual nonzero quadratic gauge jet does not imply an exactly quadratic ambient expression or a vanishing cubic differential.

For each non-μ link, squared quaternion chord |q_+−q|²=2 d_{μi} of the corresponding elementary rooted parallel plaquette. Fixed-stencil #36 exponential deficit moment inequality implies all fixed ordinary L^p estimates

||R||_p≤C_p β^-1,     ||S||_p≤C_p β^-3/2.

These are ordinary Wilson estimates uniformly in compatible volume. They are NOT estimates with the actual late signed source normalization. Gauge invariance does not forbid higher color-invariant tensor terms or imply all relevant third differentials vanish. Even a stronger local O(β^-2) bound for S would not alone pay 1/a at logarithmic β.

## 3. The quadratic product error becomes a test derivative

Smear (1) with a fixed smooth test h of physical placement and the usual a⁴ lattice grid weight; take support strictly within a region where the common profile coefficient is constant on every underlying stencil (and on the required one-step translates). On a periodic finite grid, exact summation by parts gives

Σ_o h(o)(I−T_-)R(o)=Σ_o [h(o)−h(o+a e_μ)]R(o).

After division by a this bounded smooth test derivative costs no a^-1. Thus the quadratic part is improved from a putative O(a^-1 β^-1) local error to an ordinary smeared O(β^-1) error, while the symmetric cubic part still has ordinary upper estimate O(a^-1 β^-3/2). Multipliers from the actual registered field normalization must be reinstated if converting these into physical insertions. Even the improved quadratic bound is not source-relative smallness of the actual separated signed pairing. R may have a nonzero local quadratic tangent germ; the improvement follows from its exact divergence form, not from a pointwise zero theorem. In smooth classical scaling the behavior is better; that does not establish the needed measured Wilson limit.

For a μ-reflection-even P (e.g. the specified shear for a transversal axis reflection under the assumed orientation), forward/backward swap sends R to T_-R and S to −T_-S. Consequently the full difference is odd under that reflection. Pairing an odd term with a reflection-even spectator fixed by that same reflection yields an exact zero, but a shifted longitudinal source is not generally fixed by it. There is no automatic odd cancellation in the required displaced signed mixed readings.

Finally, #268 established actual ordinary convergence of the registered discrete translation quotient weakly against separated smooth tests by summation by parts and Fréchet equicontinuity at each fixed suitable period. Combining that with (1) identifies precisely the residual pairings that would have to be controlled to match the smooth flow derivative to the quantum Ward force. No such fixed-stencil residual bound on the registered separated, normalized late source is given by #265 or #268. The latter's raw-score bulk variance does not invalidate (1), since completed-link Gibbs divergences cancel against spectators independent of those links. The problem is the signed contact insertion, not the unconditioned raw-score norm.

**Open:** control the actual registered smears of R with the test derivative, and especially (I+T_-)S/a, on the same separated normalization and ordered volume/mesh/late-time limits, with any nonconstant profile mismatch handled separately. No mass-gap claim.
