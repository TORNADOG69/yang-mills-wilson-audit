# R7 exact source-paired private-staple star reduction (full finite Wilson)

## Actual conditional star geometry
Fix a raw link U_e in nondegenerate 4D lattice, with six incident plaquettes p_i. For each p_i choose its unique opposite edge e_i parallel to e (displaced by ± one transverse coordinate), six distinct raw links. No elementary plaquette contains two different e_i because parallel opposite links in one plaquette must be displaced by one unit in a perpendicular coordinate, whereas any two selected offsets differ in Manhattan distance two (periods≥6). Condition on every other raw link except central U and e_i. Each normalized staple S_i (unit quaternion, oriented so w(p_i)=<U,S_i>) is fixed orthogonal Haar-preserving transformation of its private link e_i (possibly inversion). Hence full exact conditional action
 β Σ_{i=1}^6 <U,S_i> + β Σ_i <h_i,S_i>,
with h_i sum of at most five fixed external unit staples transformed into same coordinates. No other coupling among leaves; no omitted S_i-dependent terms. Thus given U the S_i independent vMF with parameter β(U+h_i), |h_i|≤5. Central U marginal proportional ∏_i z0(β|U+h_i|) (normalized actual star, no independent U assumption).

## Signed adjacent-plaquette source
For selected pair i,j, source f=<U,S_i−S_j>=w(p_i)−w(p_j). Let m_β(v)=r(β|v|)v/|v| conditional mean quaternion (continuous at0). Exact reduced source under integration of all private opposite links:
 E[f | U, frozen outside] = <U, m_β(U+h_i)−m_β(U+h_j)>.
This keeps a DIFFERENCE, not sum of six branches. If h_i=h_j, zero exactly for arbitrary other four backgrounds and central U, and hence every exterior covariance zero. More generally monotonic ratio r(s)/s≤1/4 and decreasing by Bessel series, so Jacobian of m_β has perpendicular eigenvalue βr(s)/s≤β/4 and radial βr'(s)≤βr(s)/s≤β/4. Therefore
 |E[f|U,outside]| ≤ (β/4)|h_i−h_j|.
This is exact source-relative conditional replacement into a paired external staple difference; no absolute representation support sum. It does not establish recursion contraction: h_i,h_j each contain up to5 distinct external plaquettes; naive triangle propagation costs ≥5β/4. Actual Wilson-specific signed cancellation of paired mismatch across scales remains missing.

## Exact antisymmetric interpolation in frozen backgrounds
Write average h=(h_i+h_j)/2, Δ=(h_i−h_j)/2. Conditional star law at t∈[−1,1] with pair h±tΔ (other four unchanged) has partition Z(t) even by leaf exchange, E_t f odd. Differentiation gives
 E_1 f = β∫_0^1 Cov_t(f, <Δ,S_i−S_j>) dt,
using E_0 f=0. This is fully normalized connected susceptibility, not unnormalized Taylor series. It is exact with arbitrary frozen exterior fields and works when those data come from actual Wilson marginal. The derivative pair mode is exchange-odd, so spectator scalar terms cancel rather than require absolute sum.

The direct full-link identity from previous page note,
 E[f|all other raw links]=r(β|ΣS|)/|ΣS| <S_i−S_j,Σ_{k≠i,j}S_k>,
is complementary: integrate central link first emphasizes third-staple projection; integrate private leaves first emphasizes paired external-staple mismatch. Both exact, useful as dual source propagation equations. Neither alone proves bounded-β gap.

## Scope / next test
Choose adjacent plaquette pair in different directions so matching external staple lists may share local cube paths; investigate exact Bianchi/commutator cancellation between corresponding h_i−h_j terms rather than triangle bound. Conditional finite-energy alone cannot make h_i−h_j small, arbitrary external fields allowed. No source-specific continuum proof, no PR.