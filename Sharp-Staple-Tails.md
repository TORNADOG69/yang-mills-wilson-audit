# Matching lower bounds on the SU(2) single-link elimination error

December 6, 2026 UTC. For the same original Wilson model and anchored pair approximation as Fixed-Link-Staple-Errors.md, one cannot improve the fixed-link O(1/β) upper bound to o(1/β), or the fixed-threshold exp(-c sqrt(β)) tail to exp(-c β). Both lower bounds follow from an actual Wilson conditional law. This does not estimate the transfer-state form.

## 1. When the signed remainder is necessarily negative

Let k=6, D=Σ_{i<j}(1-a_i·a_j), a=|Σ_i a_i|, h=k-a and u=βD. Use Z_1(t)=exp(t)z(t), where z is normalized as in the fixed-link note. The signed error r whose absolute value is R is exactly

    r = -β h²/(2k) + log z(βa) - log z(βk).

Indeed D=(k²-a²)/2=kh-h²/2. For a≥k/2, the derivative bound |d(log z)/dt|≤C/t at t≥1 makes the log difference at most C log(k/a)≤(2C/k)h. If βh≥8C, this yields r≤-βh²/(4k). For a<k/2, use z(βa)≤1 and z(βk)≥c(βk)^(-3/2) to get the same conclusion for all sufficiently large β: the log difference grows only logarithmically, while βh²/(4k)≥βk/16. Since h≥D/k, there are constants β0,U0 such that

    R ≥ u²/(4 k³ β) whenever β≥β0 and u≥U0.

## 2. Keep one link random

Fix the target link e=(0,e1). Leave only the parallel link b=(e2,e1+e2) unconditioned. On a periodic torus L≥4, b occurs in exactly one of the six staples a_i of e. Given the remaining links, this single staple A is left/right multiplication of U_b or its inverse by fixed matrices, a Haar isometry. The other five staples are fixed. The exact Wilson conditional law of A is therefore proportional to exp(t m·A) times normalized Haar on S³, for some unit mode m and 0≤t≤kβ; the unconditioned link participates in just six plaquettes, and each contributes one unit quaternion to its source.

Choose any one fixed staple w. Then D≥1-w·A. For any angular radius 0<s≤π/4, P(angle(w,A)≥s | outside b) is minimized over w by choosing w=m. To see this, the cap centered at m is a top-density set of its Haar measure, hence maximizes probability among all equal-measure sets (compare the parts unique to each set). At w=m the complement probability decreases in t, as follows by tilting by a factor increasing in cos(angle). It is therefore bounded below by the centered complement at t=kβ.

Under that law, the angle density is (2/π) sin²(θ) exp[-t(1-cos θ)]/z(t) for 0≤θ≤π. Restrict to [s,2s], use sin θ≥2θ/π and 1-cos θ≤θ²/2 there, and z(t)≤C t^(-3/2). The uniform conditional lower bound becomes

    P(angle(w,A)≥s | outside b) ≥ c (kβ)^(3/2) s³ exp(-2kβ s²).

## 3. Two consequences

If s=B/√β with an absolute B large enough, 1-cos s≥2s²/π² means u exceeds U0 and R≥c*/β on that event. Its conditional probability stays above an absolute positive constant as β→∞, uniformly in the exterior. Hence for each fixed p in [1,∞), ||R||_p≥c_p/β. Combined with the previous upper estimate on eligible tori this proves rate Θ_p(1/β).

For fixed δ>0, choose s=B_δ β^(-1/4) with B_δ sufficiently large that u²/(4k³β)>δ on the angular event. For sufficiently large β the resulting lower bound is exp(-C_δ sqrt(β)), uniformly after conditioning on every link except b. Averaging preserves it. The previous upper bound makes log(1/P(R>δ)) order sqrt(β) for eligible tori, up to constants depending on δ. The absolute error tail has a genuinely slower scale than exp(-cβ). Neither bound says that clusters percolate, that conditional upper anti-concentration is available, or that energy-bounded wavefunctions can favor these events.

Next work: try an estimate on the actual ground-state-transformed transfer kernel (not spatial heat bath). The estimates here show what sort of rare events a state-dependent estimate has to contend with.

Reference: the original Wilson single-link law follows directly by holding the remaining plaquette factors fixed; see [Majumdar, Multilevel Algorithms, page 5](https://www.icts.res.in/sites/default/files/pushanmajumdar.pdf#page=5) for the standard heat-bath representation. The spherical-cap and sharp-rate deductions are local to this audit.
