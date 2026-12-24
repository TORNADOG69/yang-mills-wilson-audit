# Actual finite β=1 sixth score and all distinct elementary scalar multi-product tail
24 Dec 2026 11:53 UTC. New conditional finite result from independently audited archive-free 3D spectral/score inputs. Exact outward integer checker replay PASS (below). **E of entire scalar family of ALL unordered DISTINCT elementary plaquette products of order m≥3, including cross orders, <.0010. Triple m=3 refined E<.000061.** Actual disconnected elementary 4+4+4 (and higher all-elementary components) are covered by subset, before overlapping spin recoupling. Not a full D≥12 omitted tail, no fixed β1 seed or continuum proof.

## 1. Inputs and actual temporal sixth score
Use notation of integrated archive-free repeated-score note (2026-12-24-r7-integrated-archive-free-pair-aggregate.md) and mixed centered residual operator note. Actual 3D 4³ Wilson spatial law β=1. For one temporal choice, 32 elementary temporal plaquettes per time bond, 4 time bonds. Each fundamental trace χ∈[-2,2], r=r1∈[.24019,.24025] (verified Bessel; loose upper .24025 for this proof), c0=2r, g=χ−c0. Two independent actual replicas. Temporal overlap on bond s is X_s=Σ_e g_e^{(1)}(s)g_e^{(2)}(s), S_tem=Σ_s X_s. Two-replica normalized transfer R⊗R (call it M0), top vector Ψ=ψ⊗ψ, P=|Ψ><Ψ|, Q=M0−P. ||Q||op≤r_spec=.0145 and Tr Q³≤h'_3=.000023901. To avoid confusion r_spec is transfer spectral ratio, distinct from kinetic r1. C_j is actual j-th overlap insertion operator on one bond, kernel integrating X_s^j times positive two-replica transfer weight; equivalently Σ ordered score products B_{e1...ej}⊗B_{e1...ej}. Symmetric real self-adjoint by time reflection. Exact previous H_j≥||C_j||HS, K_j≥||C_j Ψ||, b_j≥|<Ψ,C_jΨ>|:
 H_1=.52,H_2=65,H_3=920,H_4=202000;
 K_1=.019613,K_2=29.1,K_3=920,K_4=202000;
 b_1=.000739741,b_2=30,b_3=16,b_4=2600.
The K_3,K_4 bounds merely use HS. Since pointwise |X_s|≤32(2+c0)^2<197=M and C4 kernel is nonnegative (even insertion in positive Wilson path integral), |C5 kernel|≤M C4 kernel, 0≤C6 kernel≤M² C4 kernel. Hence H5≤M H4,H6≤M²H4; K5≤M K4 since Ψ positive; b5≤M b4,b6≤M² b4. No operator PSD claim from pointwise kernel sign. This uses actual score, not a replacement source.

For ordered multiplicities k0,...,k3 summing to6, actual replica expectation is Tr(C_k0 C_k1 C_k2 C_k3)/(Tr R^4)^2, C_0=M0. Denominator≥1. Bound absolute traces by P+Q where blank bonds permit:
- Single active j=6: ≤b6+h'_3 H6.
- Two active a,d: adjacent (both blanks one gap) ≤K_a K_d+r_spec² H_a H_d; opposite (one blank each) ≤b_a b_d+2r_spec K_a K_d+r_spec² H_a H_d. Use max of these. Proof: ground chain/bilinear, mixed Q by spectral norm, Q/Q or Q² remainder by HS Hölder.
- Three active a,d,e, one blank: ≤max(K_a H_d K_e,K_a H_e K_d,K_d H_a K_e)+r_spec H_a H_d H_e. All Q trace by trace-norm Hölder; ground chain uses middle op≤HS.
- Four active: ≤product H's by HS Hölder (two HS and remaining operator norms).
Multinomial/time-placement pattern counts for sixth expansion:
 (6):4; (5,1):72; (4,2):180; (3,3):120; (4,1,1):360; (3,2,1):1440; (2,2,2):360; (3,1,1,1):480; (2,2,1,1):1080. Sum 4096=4^6. Applying preceding bounds yields exact outward E S_tem^6≤1665300884.717912. Every elementary spatial plaquette is temporal for exactly two of three temporal-axis choices, so full 192-plaquette score overlap S_P=½Σ_{axis} S_tem(axis). Minkowski L6 and cubic symmetry give E S_P^6≤(3/2)^6 E S_tem^6≤18968817889.989967 <19000000000. This improves naïve sup×fourth moment by factor >15. Previous audited E S_P^4<216250 retained, but not needed for deriving sixth itself.

## 2. Centered distinct scalar residuals of arbitrary order
N=192 elementary plaquettes, actual g_p as above. For each k≥1 let U_k be centered feature map from L²(actual spatial measure) to unordered k-element subsets T of distinct plaquette indices, row function
   r^{2k}( Π_{p∈T}g_p − E Π_{p∈T}g_p ).
Its row covariance Gram is U_k U_k*, E_k=||U_k U_k*||HS²=||U_k||S4^4. Centering subtracts PSD mean outer product from uncentered Gram; HS norm of PSD matrix monotone under PSD order. Uncentered Gram squared is sum of squares of feature pair moments. The ordered ALL-k-tuple version (including repetitions) has uncentered weighted HS² exactly
   r^{8k} E_{two independent replicas} (Σ_p g_p(U)g_p(V))^{2k} = r^{8k} E S_P^{2k}.
In this full tuple sum, unordered distinct subsets each repeat k! times, so their pair-pair squared covariance bound gains (k!)²; repeated tuples contribute other nonnegative terms to uncentered Gram sum and are not assumed small. Hence
   E_k≤ r^{8k} E S_P^{2k}/(k!)².
Use E_1<.00236 (actual elementary centered linear covariance), E_2<.00000665 (already audited unordered distinct g-pair residual, integrated note §2). For k≥3, pointwise |S_P|≤N(2+c0)^2<1182=A, so
   E_k≤r^{8k} A^{2k−6}·19000000000/(k!)².
k=3 raw residual <.000000722. Stable outward recurrence cap E_{k+1}=E_k·r^8 A²/(k+1)² for k≥3, useful avoiding under/overflow in exact checker.

## 3. All raw elementary products including cross-order covariance
For each m∈[3,N], let F_m have rows r^{2m}(Π_{p∈S}χ_p−EΠχ), unordered distinct index subsets S of size m. Expand χ=g+c0 exactly:
   F_m=Σ_{k=1}^m (r² c0)^{m−k} I_{m,k} U_k,
where I_{m,k}(S,T)=1 when T⊂S, else0. This includes all nonzero g means without approximation: each product centered, k=0 cancels. The inclusion matrix has constant row sum choose(m,k), column sum choose(N−k,m−k), hence squared op norm exactly their product (upper via row/column Schur, equality constant singular vectors). Set p=r^4 c0² and
   d_{m,k}=choose(m,k)choose(N−k,m−k) p^{m−k}.
Then Schatten4 ideal+triangle give ||F_m||S4≤v_m=Σ_k sqrt(d_{m,k}) E_k^{1/4}. Stable exact recurrence d_{k,k}=1,
 d_{m+1,k}/d_{m,k} = (m+1)(N−m)p/(m−k+1)².
Stack ALL m≥3 feature maps. Sample Gram F*F=Σ_m F_m*F_m, so HS triangle gives
   E_all=||F*F||HS² ≤ (Σ_{m=3}^N v_m²)^2.
This automatically includes all cross degrees, no assuming orthogonality or independence. Exact outward replay gives Σ v_m²<.031085 and E_all<.000966233<.0010, using loose r≤.24025. Generic triple alone v_3^4<.000109641. For any subset of these feature rows sample Gram is PSD ≤ full sample Gram, so same squared HS cap applies. In particular all actual edge-disjoint elementary spin-network scalar products (including geometrically touching vertices with separate scalar intertwiners) at all m≥3 are controlled by subset. If overlapping plaquette products represent recoupled lower/higher irreps, this proof is only of the raw product family; adding true orthogonal higher-label modes requires correct recoupling frame factors and lower-loop corrections separately. Do not count raw overlapping products as additional known modes if already counted through lower degree.

## 4. Refined triple linear incidence
For m=3, k=1, I_{3,1}^*I_{3,1} diagonal choose(N−1,2), offdiag N−2, hence exactly [(N−2)(N−3)/2]I+(N−2)N P_v, v normalized uniform vector. Weight γ=(r² c0)^4=r^8 c0^4. Prior audited actual Var(v^T U_1)<.005045 (integrated note §5). Sample Gram HS of linear term ≤γ[((N−2)(N−3)/2) sqrt(E_1)+(N−2)N·.005045]. Quadratic incidence squared op d_{3,2}=3(N−2)p; cubic residual E_3. Thus triple self ≤[E_3^1/4+sqrt(d_{3,2} sqrt(E_2))+sqrt(linear-HS bound)]^4. Exact replay .000059349295<.000061. This sharper triple number is separate; whole union already counted m3 by generic cap and should not add refined triple again.

## 5. Replay and scope
Saved exact integer checker check_r7_elementary_multi_product_sixth_tail.js, all calculations nonnegative outward ceil arithmetic at 10^80 scale, exact square-root ceil. Uses stable recurrences for small residuals/incidence instead of unstable tiny r powers multiplied by huge combinatorial factors. Direct replay JSON:
 M6tem=1665300884.71791200000000000000
 M6P=18968817889.98996637500000000000
 E3res=.00000072172643445218 (display truncated)
 triple=.00010964038332182765
 tripleRef=.00005934929418448413
 allTail=.00096623267551327587
 sumHS=.03108428341643532048
Assertions are on full outward integers, not displayed truncation. 
Inputs remain independently audited previous actual finite β1 score/Gram bounds; request independent audit of new sixth pattern and exact inclusion recurrence. No assumptions of all disconnected loops behaving independently, no generic density sup. Substantial partial omitted-tail improvement for elementary scalar multicomponent sector; still missing mixed 4+8, 6+6, non-elementary winding products, high-spin recouplings, connected D≥12 and outer total residual. Fixed isotropic seed and AF crossover unresolved.
## 6. STRONGER sixth bound using actual one-bond conditional score second moment (supersedes sixth cap and all numerical outputs of §§1,3–5)
Independent reviewer PASS analytic tower. From mixed centered residual operator note §1, actual normalized vacuum one-bond score raw second matrix M(X)=E[g g^T|prior slice X] has op<1.88 uniformly. Under stationary positive vacuum path for each replica, conditional on the pair of intermediate spatial slices, the two replicas' future bond scores independent. Hence conditional overlap second E[X_future² |slice pair]=Tr(M_1 M_2)≤32·1.88² using PSD raw second matrices. Previous adjacent (4,2) ground chain is stationary vacuum two-bond expectation E X_past^4 X_future² (or reverse by time symmetry), so tower gives ≤32·1.88²·b4=294062.08, instead of crude K4 K2=5,878,200. Adjacent thermal Q² remainder unchanged ≤r_spec² H4 H2, total≤296822.6625. Opposite remains old spectral cap≤251228.3825. Replace pattern (4,2) with 180×max(these)=53428079.25; all other pattern bounds unchanged. Updated outward M6tem=660156059.117912, M6P=(3/2)^6 M6tem=7519590110.889966375<7.52e9. Use this improved actual sixth cap in §§2–4 residual recurrence; exact updated checker now outputs:
 E3res=.00000028565172563581,
 triple generic=.00008599806953396737,
 tripleRef=.00004464824452746973<.000045,
 all elementary m≥3 E=.00052782632617859990<.000528,
 sumHS=.02297447118387276180<.022975.
All earlier looser bounds remain valid but do NOT add to new results. New all-basic4 mixed tail companion replays with these improved inputs. Assumes already audited uniform actual vacuum conditional score M(X) bound; no full D≥12 claim.
