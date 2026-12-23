# Stability of normalized filtered contraction under small within-slice RP cap log interactions

Status: rigorous stability route for extensive overlapping finite-band instantaneous local sources in interacting positive cap rings when perturbation preserves time translation and a positive transfer (e.g. within-slice positive multiplication). Uses local comparison + actual one-step lower + logconvex raw B, not global vacuum dominance/thermal spectral perturbation. Explicit constants in restricted bounded-coupling hybrid-sized log regime. Arbitrary long dense log factors need not reflection-positive and are NOT covered. Not full Wilson or registered #64 source identification, no continuum claim.

## 1. Model and input

Start with N independent actual smooth square-cap Wilson rings, one time step Q_4, as in 2026-12-23-r7-active-ring-overlapping-polynomial-filtered-tail.md. On each slice spatial cap variables X=(X_v), independent Haar reference; unmarked transfer T_0=⊗_v Q_4 positive self-adjoint injective on class Hilbert space, pointwise positive, β∈[1,2.5]. Add real spatial log potential V(X)=exp(Σ_j Φ_j(X_{S_j})) inside EACH time slice, same potentials on every slice, with signed reflection R of coordinate1 preserving V and old action. Arbitrarily many local or long spatial scopes allowed subject to weighted incident budget
 δ≥sup_v Σ_{j∋v} max(1,|S_j|−1) e^{σL_j} ||Φ_j||∞,
where L_j bounds spatial lattice diameter, include unary, δ<.001. (Using actual hybrid values δ<2^-979, σ=1/(10·8192), if potentials meet these budgets.) This is compatible with audited positive hybrid cap log influence theorem; we do NOT assert original signed dense expansion gives only within-slice scopes. For finite volume positive V bounded, T=V^1/2 T_0 V^1/2 positive self-adjoint injective on class space, trace path integral equals exact interacting cap network with product Q_4 time edges and V at each slice. Thus RP and transfer logconvex guaranteed here; arbitrary time-crossing log Φ would not imply this. Could extend to other independently certified positive transfer, but proof here uses this sufficient model.

All cap representatives distinct lattice sites (vertex-disjoint raw seam loops), number of sites within lattice graph distance R of any one ≤(2⌈R⌉+1)^4, including periodic torus (overcount). Old ring time edges factor scope two adjacent slices, small influence; audited hybrid bounds weighted symmetric nonbacktracking path P(v,t), sup_v Σ_t exp(σ d(v,t)) P(v,t)≤C0=400; valid for all subsets/interpolations of small log factors and additional/factorwise pins. Source P is instantaneous real multiplication by arbitrary overlapping local class polynomial sum on a slice, R-odd (so mean exactly zero both base and perturbed periodic laws), canonical Haar ANOVA P=Σ_{A≠∅}P_A aggregated equal supports, nontrivial character in each variable. Max source neighborhood |∪_{A∋v}A|≤s, total character degree per term≤D, M_s=2^(s−1), K=[Σ_{n≤D}(n+1)^2]^(s/2), W=Σ_A||P_A||²_Haar>0. Source sites/coefficients arbitrary extensive and signed; same polynomial P on each slice by time translation. Not assuming register stencil or positive separable time smear; instantaneous model.

Use actual covariance B(t)=E_δ[P(X_0)P(X_t)] (normalized periodic law, length M lattice steps), base covariance B_0(t) under V=1. Do not confuse B_0(t) notation with B(0). Since P odd, both zero means. Positive transfer gives B(t)=Tr(T^{M-t}P T^t P)/Tr T^M≥0 for t∈[0,M], symmetric, logconvex. It is positive whenever source nonzero and finite t (injective class transfer and nonzero multiplication, spectral pair expansion nonnegative). Same argument works centered by mean; R gives exact zero here. Strict trace positivity also follows from one-step lower below plus spectral expansion. Time buffers only instantaneous insertions t≥0; filtered differences valid when separation steps positive.

## 2. Uniform local expectation change from removing all small log factors

For any bounded J depending on finite scope C, compare μ_δ to μ_0 by telescoping log factors exp Φ_j (or interpolation adding one at a time). At each step conditional law given S_j unaffected, marginal on S_j tilted by exp Φ_j. TV change ≤||Φ_j||∞ by likelihood-range estimate. Difference of expectations ≤||Φ_j||∞ osc_{S_j} E[J|S_j] in that intermediate measure. Factor-deletion pin sensitivity lemma (proved in 2026-12-23-r7-overlapping-polynomial-frame-and-relative-hybrid-projection.md) gives, after telescoping individual S_j pins,
 osc_{S_j} E[J|S_j] ≤Σ_{v∈S_j,t∈C}(1_{v=t}+P(v,t)) osc_t J.
All intermediate factors subset of original; pinned influence dominated by original path overcount. Summing j and incident sup≤δ with symmetric path row ≤C0 yields
 **|E_δ J−E_0 J|≤δ(1+C0) Σ_{t∈C} osc_t J.**
No total log norm (extensive) appears. Countably many logs through uniform finite-volume convergence, same bound. This is absolute local expectation perturbation, not a direct long-distance relative claim.

For two local terms P_A on slice0, P_B on slice1, |A|,|B|≤s, apply to J=P_A P_B, P_A and P_B separately and subtract means:
 |Cov_δ(P_A,P_B)−Cov_0(P_A,P_B)|≤8s(1+C0)δ ||P_A||∞||P_B||∞.
Indeed osc sum product≤2(|A|+|B|)||P_A||||P_B||≤4s product, each individual ≤2s norm, mean multiplication bounded sup. Independently by exact cap pin influence in both laws, covariance magnitude ≤osc(P_A)osc(P_B) Σ_{v∈A,u∈B}P(v,u)≤4||P_A||||P_B|| P_AB, so difference≤8 product P_AB. Here P_AB sum symmetric original path bounds across supports. Therefore Gram entries in absolute value bounded by
 K² sqrt(w_A w_B) min(8s(1+C0)δ,8P_AB), w_A=||P_A||²_Haar.
This combines uniform small local perturbation and genuine geometric decay.

## 3. Schur perturbation of actual one-step source covariance, no source-count loss

For any R≥1, split support pairs with min geometric distance d(A,B)≤R vs >R. Near row: each site in A has at most (2⌈R⌉+1)^4 cap representatives within R, each belongs to ≤M_s source supports in other slice. Thus number near B≤s M_s(2⌈R⌉+1)^4 (no assumption neighborhood diameter bound beyond count; each A has ≤s). Far row Σ_{B:d>R}P_AB≤s M_s C0 e^(-σR) using weighted row, since every v,u in such supports has distance>R. Symmetric column identical. Schur over actual source coefficients gives
 **|B(1)−B_0(1)| ≤ E_δ(R) W,**
 E_δ(R)=8 K² s M_s [s(1+C0)δ(2⌈R⌉+1)^4 + C0 exp(−σR)].
This is the required global relative-to-canonical-frame perturbation without extensive product-of-amplitudes. Choose R∼σ^-1 ln(1/δ), error O(δ log(1/δ)^4) for fixed geometry σ,s,D. If δ=0 exact base, trivial. Both waves use actual normalized periodic marginal; no global partition comparison factors.

Independent ring baseline one-step lower by same local vacuum transition selection as filtered note, now WITHOUT filter: for each supporting A, U_A=∪_{B⊇A}B⊂N_v for any v∈A, |U_A|≤s. Long j vacuum on U_A, short i differs exactly on A with nontrivial character labels, arbitrary spectator outside; any other B not containing A cannot create these changes, strict superset diagonal on vacuum kills. Distinct A disjoint transitions, actual entry canonical coefficient. Sum spectator states cancels full Z outside U_A. At one-step t=1, all such energies Λ≤Λ_D=−4log r_D(1). Thus
 **B_0(1)≥ Z_1(M)^−s exp(−Λ_D) W.**
This selects off-diagonal terms, no problem even if source mean centered differently; R odd here. No global vacuum probability required. β≤2.5, r1<.508 ⇒ Z_1(M)≤(1−.508^4)^−1, M≥1. Let c1=(1−.508^4)^s exp(−Λ_D)−E_δ(R)>0. Then B(1)≥c1 W.

Actual overlap frame and bounded-difference lemma in referenced note: full local conditional Haar density boundaries uniform (δ small, old factors ≤6 range), L_* uniform, so B(0)=Var(P)≥c_* W and B(0)≤C_bd² (2K sqrt(s M_s))² W=:C_up W. Thus
 **B(1)/B(0)≥c0:=min(1,c1/C_up)>0.**
No unknown actual near norm used in this one-step calibration. Sign cancellations already folded into W canonical support before comparison.

## 4. Weighted covariance + logconvexity converts one-step calibration to late raw ratio

For actual P on slices separated by t≤M/2, minimum lattice distance t between any cross-slice caps. Weighted path sum Gram covariance bound and Schur as above gives
 B(t)≤4K² s M_s C0 exp(−σ t) W ≤ C_B exp(−σ t) B(0),
 C_B=4K² s M_s C0/c_* (can enlarge ≥1).
This uses arbitrary overlapping local sources; no transverse count. Because log B(t) convex, the one-step lower gives
 B(t)≥ B(0) c0^t = B(0)e^(−C_1 t), C_1=−ln c0≥0,
for all integer t (successive log slopes nondecreasing). B symmetric and positive implies nonincreasing before midpoint.

Fix desired reading t≥b (lattice shift b integer>0), choose a later integer T with t+2b≤T≤M/2. If
 T ≥ (2/σ)[ln C_B+C_1 t],
then for u=t−b (or any u≤t), convex secant inequality gives
 [ln B(u+b)−ln B(u)]/b ≤ [ln B(T)−ln B(u)]/(T−u)
 ≤ [ln C_B−σ T+C_1 u]/(T−u) ≤−σ/2.
Last follows chosen bound and u≥0 (extra −σu/2 helps). Thus **B(t)/B(t−b)≤q0=exp(−σ b/2)** at this late reading. Same argument for starts≤t, but only t−b needed.

Actual filtered F(t)=B(t−b)+B(t+b)−2B(t), within exact positive periodic transfer and valid buffers. Since B≥0, monotone through t+2b,
 F(t)≥B(t−b)−2B(t)≥(1−2q0) B(t−b),
 F(t+b)≤B(t)+B(t+2b)≤2B(t).
Therefore if q0<1/2, F(t)>0 and
 **F(t+b)/F(t)≤2q0/(1−2q0).**
In particular b≥(2 ln6)/σ ⇒q0≤1/6 ⇒ filtered ratio≤1/2. This is a relative actual periodic contraction, no global thermal trace/vacuum dominance, no direct perturbation of energy differences. Period guard T sufficiently large relative t is exactly available in sufficiently long periods; we state ordered regime explicitly below. Could improve numerator with bound for later raw ratios but unnecessary.

## 5. Explicit hybrid-sized δ example with overlapping source count unbounded

Assume σ=1/81920, δ<2^-979, s≤4, total character degree D≤32, β∈[1,2.5], old unary bounded log osc≤ln2 (base ring no unary, small perturb included δ). From previous overlap note m0≥2^-8, L_*≤5, C_*≤2^31, c_*≥2^-63, C_bd<2^8; K<2^36, sqrt(s M_s)<2^3. Haar Bessel lower degree argument 33!≤2^135, I_1(1)<1 gives r_D(1)≥2^-168, so exp(−Λ_D)≥2^-672; Z_1(M)^−s≥(1−.508^4)^4>1/2. Baseline B_0(1)≥2^-673 W.
Take R=ceil[(979 ln2)/σ]<2^28, so (2R+1)^4<2^120, exp(−σR)≤2^-979. Eδ(R) near term <2^(72+19+120−979)=2^-768, far term <2^(72+3+2+3+9−979)=2^-890; combined <2^-767. Hence actual B(1)≥2^-674 W. Also C_up≤2^96, so c0≥2^-770 and C_1≤770 ln2. C_B≤2^151. These very crude constants still suffice. Pick T integer satisfying T≥max(t+2b,(2/σ)(151 ln2+770 ln2·t)) and T≤M/2. With b≥2 ln6/σ, actual filtered ratio≤1/2. No source count, arbitrary overlapping polynomial placements within fixed neighborhood and degree.

In physical mesh notation a, fixed physical desired reading t_phys and shift b_phys>0 correspond lattice t=t_phys/a and b=b_phys/a (compatible grid). At fixed bounded β restricted family, eventually b≥threshold. Choose physical period length p=a M sufficiently large relative t_phys,b_phys using same fixed constants; then for sufficiently fine meshes T exists with above guard (integer adjustment negligible). This fits ordered long-period-after-mesh quantifiers for this restricted model, not the actual accepted weak-coupling gauge theory; its physical gap scale diverges at bounded β. For Hermitian smeared source slabs of nonzero width, one-step lower needed here is not yet proved (equal-time variance replaced by slab trace), so do NOT use this proof for actual #64 nonseparable physical time smear. It is instantaneous spatially extensive class source comparison.

## 6. Scope and limitation for audited general dense logs

This gives actual relative stability under weak spatial log interaction preserving positive transfer, without needing each active ring spectral selection after perturbation. It relies on geometric locality of cap placement to sum small local comparison, finite band and bounded source-neighborhood for near Gram, and time translation/RP to turn raw B upper + one-step lower into late ratio. Arbitrary positive log interactions involving long temporal scopes (such as general signed dense cluster logs in audited hybrid) may not preserve positive transfer/logconvex. The influence estimate alone does not imply such logconvex or relative ratio (hidden bypass counterexamples earlier). Need certify an actual time-RP decomposition or separately prove actual filtered logconvex for the restricted effective law. Full Wilson itself has positive transfer, but not proved equal/comparable to this cap network. No actual registered coefficients or full continuum proof. No repo writes.
