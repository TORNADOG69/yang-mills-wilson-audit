# Adaptive relative-noise Gaussian forecast: exact common scalar with O(ε²) source-relative annealed history defect
Centered finite Gaussian annealed histories, finite observed dimensions, smooth smeared quadratic source. No actual interacting effective-law or physical #210 transfer claim.

## 1. Model
Fine F centered Gaussian with covariance P orthogonal projection onto physical exact curvature subspace. Independent prior Bernoulli histories h_i, homogeneous prior p, reweighted by exp(−εΣ h_i |F_i|²/2). Conditional C_h=P(I+εPD_hP)^−1P. Centered history path-coupling gap and Hamming Lip contraction ≥1−a, a=Oε², previously audited. Source Q=F^T M F, real symmetric M, m0=||M||op (actual normalized full 4D smear m0≤C A^-4θ, θ=1 or b/A; no trace norm assumption). Observation Y=B F+η, fixed finite dimension d_Y, B op≤C, independent Gaussian noise. Reference Σ0≥0 with S0=B P B*+Σ0 uniformly positive in observed coordinate subspace and eigenvalues within [c*,C*]. Compare ε law with ADAPTIVE noise covariance Σε=cΣ0, c=1−pε, same c for each reading. Unperturbed noise Σ0. Constants independent #fine variables/histories but may depend fixed observed dimensions.

C_h=P−εPD_hP+Oopε². Δ_h=C_h−cP, ||Δ_h||≤Cε. Centered local Gaussian E|F_i|²≤d0. Prior-posterior conditional logit shift of h_i relative p between −Cε and 0 by Jensen, so |Eπ h_i−p|≤Cε and EπΔ_h=Oopε². Let S_h=B C_h B*+cΣ0=cS0+BΔ_hB*, H_h=C_h B*S_h^-1. Uniform covariance/denominator bounds. Ideal reference C=cP,S=cS0 has H0=P B*S0^-1 EXACT unchanged. A_h=H_h* M H_h, A0=H0*M H0, μ_h=Tr(M C_h) (raw mean may much larger than m0).

Reference centered forecast F_c^ref(y)=y^T A0 y−c Tr(A0 S0)=c F_0(y/√c). Its norm squared under N(0,cS0) exactly c² N_0². Common factor cancels any two reading ratios. Fixed observation noise NOT invariant: scalar example Var X=c, Q=X²−c, Y=X+noise σ² gives forecast norm²=2c⁴/(c+σ²)².

## 2. Posterior mixture coefficient estimate
Given Y=y and all other histories, toggling h_i tilts conditional fine Gaussian by exp(−ε|F_i|²/2). Conditional covariance≤I, mean g=C B*S^-1 y has norm≤C|y| uniformly. Thus conditional logit shift from prior between −Cε(1+|y|²) and 0, and |E[h_i|y]−p|≤Cε(1+|y|²) via logistic Lipschitz and tower. Hence ||E[Δ_h|y]||≤Cε²(1+|y|²). No posterior mixing assumption needed here.
H(C,S) smooth with uniform finite S inverse; Taylor about cP,cS0 linear term in Δ and remainder op≤Cε². A_h and Tr(A_h S_h) similarly remainder≤Cm0 ε² (trace over FIXED observation dimensions). Therefore
||E[A_h|y]−A0|| + |E[Tr(A_h S_h)|y]−c Tr(A0 S0)| ≤C m0 ε²(1+|y|²).
Exact E[Q|h,y]=μ_h+y^T A_h y−Tr(A_h S_h). Remaining posterior drift of μ_h cannot be bounded via raw Tr-norm M; need source-relative history covariance.

## 3. Posterior trace mean drift via summed likelihood flips
ρ_h(y)=N(0,S_h) density. Then E[μ_h|y]−Eπ μ_h=Covπ(μ_h,ρ_h(y))/mε(y), mε=Eπρ_h. Rank-local flip i covariance C_{h'}−C_h=−δ C_{·i}(I+δ C_{ii})^-1 C_{i·}, δ=±ε. Thus |Δ_i μ_h|≤Cε m0 ||C_{·i}||HS²≤Cεm0, Lip_Ham μ≤Cεm0. Observation covariance flip trace norm ≤Cε||C_{i,B*}(h)||HS² (C_{i,B*}=block row C_h B*). Differentiating log Gaussian density along positive covariance segment gives
|Δ_i logρ_h(y)|≤Cε(1+|y|²)||C_{i,B*}(h)||HS².
Sum i at EACH common h ≤Cε(1+|y|²)||C_hB*||HS²≤Cε(1+|y|²), observed dimension fixed. No sum of independent worst configurations.

Reversible history heatbath semigroup P_t on UNobserved π, gap and Lip contraction exp[-(1−a)t]. Covπ(μ,ρ)=∫₀∞ ℰ(P_t μ,ρ)dt. Binary Dirichlet term conditional on h_{≠i} has q_i(1−q_i) Δ_i(P_t μ) Δ_iρ. Use |ρ+−ρ−|≤(ρ++ρ−)|Δlogρ| and q_i(1−q_i)(ρ++ρ−)≤q_iρ++(1−q_i)ρ−. Flip log difference independent of selected value of h_i. Thus
|ℰ(P_t μ,ρ_y)|≤Lip(P_t μ) Eπ[ρ_h(y) Σ_i |Δ_i logρ_h(y)|]≤Cε(1+|y|²)mε(y) · εm0 exp[-(1−a)t].
Integrate and divide:
**|E[μ_h|y]−Eπ μ_h|≤Cε²m0(1+|y|²).**
Exact volume-free posterior trace drift via unobserved centered history path coupling, not full posterior mixing. Combining §2, centered actual Fε(y)=E[Q|Y=y]−E Q satisfies
|Fε(y)−F_c^ref(y)|≤Cε²m0(1+|y|²)^2.
Mixture Y covariance uniformly bounded finite dimensions, all fixed moments uniform, so L²(mε) error≤Cε²m0.

## 4. Marginal density and actual conditional norm ratio
S_h=cS0+ΔS_h, ||ΔS_h||≤Cε, Eπ ΔS_h=Oε². Taylor Gaussian density around cS0; first/second derivatives relative to ρ_c bounded by polynomial (1+|y|²)^2 exp[Cε(1+|y|²)] along segment (uniform inverse, fixed dim). Average first-order ΔS cancels up to Oε². Thus
|mε(y)/ρ_c(y)−1|≤Cε²(1+|y|²)^2 exp[Cε(1+|y|²)].
Integrable against any fixed polynomial under ρ_c for ε small. |F_c^ref(y)|≤Cm0(1+|y|²) ⇒ squared norm change from marginal ≤Cε²m0². Combine forecast L² error and norm bounds:
**||Fε||²_{mε}=c² N_0²+O(ε²m0²).**
For near/far readings s whose reference N_{0,s}²≥c_s m_{0,s}², or lower comparable running scale S_s and m_{0,s}²≤CS_s, each relative error Oε². Common c² cancels:
(Nε,f²/Nε,n²)/(N0,f²/N0,n²)=1+Oε².
This is actual conditional forecast norm ratio in specified finite Gaussian positive-history model, not merely witness covariance. Constants independent fine variables/histories, fixed observed dimensions/B op/S0 essential. If ε_j~β_j^-1 and each stage admits such Gaussian relative comparison/source norm, log defects Oβ_j^-2 summable; effective non-Gaussian law, passive means and growing observations not covered.

## 5. Pinned registration and physical distinction
Pinned History.lean Calendar has ONE kernel field shared Calendar.op m p; KernelChoices.penalty fixed, not free stage retune. History.Transfer uses push with actual β(N,p,m+1)=Rep.beta of represented fine law; penalty κ=β_actual penalty. Relative noise covariance Σ→cΣ compatible with unchanged fixed penalty IF two valid represented histories' canonical beta reading rescales β_actual→β_actual/c. Need proof actual common curvature factor absorbed in represented beta and all transfer/history gates, not automatic from covariance or arbitrary perturbation. If reference β unchanged and only action changed, StepData noise doesn't adapt automatically. No changes to registered kernels made. Physical #64/#210 bare transfer has NO artificial Gaussian/coarse noise in cut forecasts. Auxiliary ratio transport needs exact source/contact and physical reconstruction; this theorem alone is not physical decay. Positive history, centered Gaussian, finite observed dimension critical. 
