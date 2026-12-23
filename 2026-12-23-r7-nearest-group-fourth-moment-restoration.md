# Stronger nearest-group restoration from conditional covariance/fourth moments

## Setup and claim
Use prior nearest-transition group on selected raw C edge, with common C-link matrix A and sum B of outside-path quaternions. Under actual retained Wilson R+C+Q law, condition on all raw fields except two outgoing w± links at one endpoint of raw C degree d≥4. Their conditionals independent vMF on S³ with parameter t≤(6−d)β; each contributes exactly one group term after fixed orthogonal quaternion transformation. Other terms fixed. For β=28/25 this proves
 E log z0(β|B|) > .223 if d≥4, >.270 if d≥5, >.292 if d=6,
regardless of group size≤4 and fixed other terms. This extends to selected nearest groups sharing endpoints in an acyclic gauge forest, since conditional gauge normalization multiplies individual z0 factors by leaf integration, and Jensen sums logs without original field independence.

## Moment inequalities
For S³ vMF U with parameter t aligned to unit a, mean μ=r(t)a, r=I2/I1. Hessian of radial log-partition gives perpendicular centered covariance eigenvalue r(t)/t ≤1/4 (positive-series ratio) and axial r'(t)=1−3r/t−r² by Bessel recurrence. Lower r/t≥1/(4+t²/6), as previously. Writing x=t², implies r'≤1−3/A−x/A² ≤1/4 if x≤24, A=4+x/6, since (3/4)A²−3A−x=x²/48−x/2≤0. Here t≤2β<sqrt24. Thus Cov≤I/4. Mean norm ≤r(2β)<.471. E[(a·U)²]=r'+r²≤.25+.471²<.5. For X=U−μ, with q=|μ|²,
 E|X|⁴=1−2q−3q²+4 μ^T E[UU^T] μ≤1.
Also E[X|X|²]=−2Cov(U)μ, norm≤.5|μ|≤.2355. Orthogonal quaternion multiplication/ inversion preserves all bounds.

Let X,Y independent centered versions of the two contributing w± terms and Z=X+Y. σ²=E|Z|²≥2(1−r((6−d)β)²), ≤2. Cov Z≤I/2. Independence yields
 E|Z|⁴=E|X|⁴+E|Y|⁴+2E|X|² E|Y|²+4tr(CovX CovY)≤2+2+1=5
using trCovY≤1, CovX≤I/4. Also |E Z|Z|²|≤.471, because mixed terms vanish by centered independence.

Write full sum B=m+Z, fixed conditional mean m. For |m|≤2:
 E|B|²=σ²+|m|²,
 E|B|⁴≤5+1.884|m|+6|m|²+|m|⁴ ≤5+1.884|m|+10|m|².

## Log restoration
From r(t) lower integrate log z0(t)≥3 log(1+t²/24)≥t²/8−t⁴/384. Put A=β²/8, Bcoef=β⁴/384. If |m|≤2,
 E log z0(β|B|)≥ Aσ²−5Bcoef +(A−10Bcoef)|m|²−1.884 Bcoef |m|
 ≥ Aσ²−5Bcoef−(1.884Bcoef)^2/[4(A−10Bcoef)].
A−10Bcoef>0. At d≥4 use r≤.471, degree5 r≤.267, degree6 r=0. Exact rational bounds give lower .223413485...,.270626592...,.292982822..., respectively. If |m|≥2, log z0(β|b|) as log MGF of linear pairing with uniform quaternion is convex in vector b and increasing in norm; Jensen gives ≥log z0(2β)>.56, larger than all claimed. Thus uniform lower holds across arbitrary conditional other terms. Averaging original retained fields preserves. Under normalized local class/polymer perturbations, same actual conditional density comparison applies directly to this nonnegative log integrand, with factor e^−8s when d≥4; not claiming unchanged original gains.

These sharpen prior .185/.204/.265 constants and do not require favorable mean alignment. Exact checker check_r7_nearest_group_fourth_moment_constants.js.