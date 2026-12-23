# Signed finite-stencil multipole certificate for a nonseparable radial spacetime smear

Status: exact discrete Fourier/real-space Gram lower for any signed coefficient vector on fixed finite spatial shifts, uniform even mesh-dependent coefficients. Converts the previous independent-ring active thermal-tail theorem to genuine nonseparable positive radial bump multiplying a translated local class polynomial, including spatial multipole cancellations. Also gives a precise actual-transfer low spectral-window sufficient criterion for true registered slab insertion. Does NOT identify full #64 P_q with ring multiplication or prove its actual vacuum low-window mass. No full Wilson/continuum claim; no repo writes.

Uses actual #55/#64 source definitions reread earlier (fixed radial mass-one bump support radius1/4, q(B)=B10·B20+B13·B23, finite local SectionData polynomial abstract). Prior 2026-12-23-r7-active-ring-overlapping-polynomial-filtered-tail.md handled instantaneous and positive separable time smear, with explicit temporal vacuum coefficient Gram condition left for nonseparable case. Temporal agent handles complementary positive source/Gram stability, here signed finite stencil convolution.

## 1. Exact shape coefficient factorization (restricted translation covariant active cap model)

Consider periodic spatial array of independent identical Q_4 cap rings, same local transfer on each cap, as prior note. Physical spatial side p, lattice side L=p/a integer. Fix a local class polynomial source f at origin on finite cap offsets, with product-character expansion by finite nonempty labeled supports (constant filtered away). Group terms into TRANSLATION shapes: representative λ consists of fixed finite support offsets A_λ and nontrivial labels n_v≥1 on each; translated copy at anchor x denoted χ_{λ,x} (product chars). Original finite stencil f=Σ_λΣ_{r∈R_λ} c_{λ,r} χ_{λ,r}. Here R_λ finite distinct shifts after merging exact duplicates, c signed (real for real class polynomial), finite number of shapes. This representation is exact on sufficiently large torus, with no nontrivial period stabilizer of a fixed finite local shape (can take side >2 times max offsets × support count). Distinct labeled supports orthogonal in product Haar. Different labels on same geometric support distinguished. Translating f by y gives χ_{λ,y+r}; actual physical time-u weighted spatial source
 P_u=Σ_y b_0(a(u−center),ay) f_y
thus has exact coefficient
 c_λ(u,x)=Σ_{r∈R_λ} c_{λ,r} b_0(a(u−center),a(x−r))
with periodic spatial bump. No assumption positive c_r; overlap of translated stencils is precisely convolution, not independent source terms. Coefficients c may even depend on a,β,p (below bound uniform any vector on fixed shifts), but must be the SAME vector for each temporal placement u before bump weights. Source geometry must translation-identical; energy E_λ=Σ E_{n_v} independent x (uniform identical ring transfer). These are proved in this restricted model, NOT asserted for full registered spatio-temporal raw stencil. General transfer insertion formulation in §5.

Let b0 nonnegative smooth radial mass-one compactly supported in radius R_b=1/4 in R^4 (as #55); center integer temporal lattice site with padded slab duration w integer, all nonzero time placements inside. Symmetric h gives Hermitian source slab when same f time shifts. Define temporal vacuum amplitude for λ,x,
 v_λ(x)=Σ_u exp(−τ_u E_λ) c_λ(u,x), 0≤τ_u≤w,
where τ_u is propagation on excited side of slab (orientation irrelevant for estimates). Need lower Σ_x |v_λ(x)|² relative to exact signed temporal coefficient budget Σ_x(Σ_u |c_λ(u,x)|)². E_λ≥0 may grow without bound in lattice or physical units; explicitly retain e^−2wE_λ.

## 2. Uniform scaled finite-anchor moment Gram (handles mesh-dependent near cancellations)

Fix any finite distinct spatial anchor shifts r_1,...,r_J in Z³ (one shape); c∈C^J arbitrary. For multi-index α with |α|≤J−1 define M_α(c)=Σ_j c_j r_j^α and scaled norm
 ||M_a(c)||²=Σ_{|α|≤J−1} a^(2|α|) |M_α(c)|².
Moment map c→(M_α) injective: choose real direction v with distinct v·r_j (avoid finite hyperplanes), then moments of (v·r_j)^k for k=0,...,J−1 are linear combinations of these moments and give invertible ordinary Vandermonde. Hence ||M(c)||≥c_R||c|| for fixed shifts, c_R>0. For 0<a≤1,
 ||M_a(c)||≥c_R a^(J−1)||c||.
No assumption of stable first nonzero moment/cutoff-invariant coefficients. If fixed c has first nonzero order r, this naturally entails scale a^r; if moments nearly cancel depending a, weighted norm retains all orders up to J−1.

Define C(k)=Σ_j c_j exp(−ik·r_j). At physical momentum ξ=k/a in fixed compact low cube 𝔅 (choose ||ξ||≤p_* with R_b p_*<1/2), Taylor to order J−1 gives uniformly
 C(aξ)=L_c,a(ξ)+O_R(a^J||c||)=L_c,a(ξ)+O_R(a||M_a(c)||),
 L_c,a(ξ)=Σ_|α|≤J−1 [(-i)^|α| a^|α| M_α(c)/α!] ξ^α.
Polynomial coefficient norm comparable to ||M_a(c)|| with fixed factorial constants. The continuum monomial Gram on any cube with nonempty interior is positive definite (polynomial zero a.e. implies identically zero). Discrete physical momentum grid ξ=(2π/p) m for m∈Z³ in 𝔅, with lattice k=aξ; for sufficiently small a all selected modes inside Brillouin torus. Matrix
 p^−3 Σ_{ξ∈𝔅∩(2π/p)Z³} ξ^α ξ^γ
converges to (2π)^−3 ∫_𝔅 ξ^(α+γ) dξ as p→∞ by ordinary Riemann sums (boundary measure zero). Finite dimension ⇒ min eigenvalue bounded below for ALL sufficiently large physical periods p≥p0, independent a,c. Grid count/p³ uniformly bounded. Taking discrete L² triangle with Taylor error O(a)||M_a||, choose a≤a0 uniform small enough. Result
 **Σ_{ξ∈low grid} |C(aξ)|² ≥ c_1 p³ ||M_a(c)||²**, uniform all c (including mesh-dependent), all p≥p0, a≤a0. This explicitly avoids assuming a single chosen nonzero Fourier mode appears in every period; physical window has positive-volume polynomial Gram. DFT uses all actual allowed discrete modes, no continuous approximation to source coefficients. Finite number of shapes take common thresholds/constants.

Upper real-space coefficient budget: Taylor spatial bump at ax through J−1, with all lower signed moments collected exactly:
 c(u,x)=Σ_|α|≤J−1 (-a)^|α| M_α(c)/α! ∂_x^α b_0(a(u−center),ax)+O(a^J||c||).
Derivatives bounded uniformly time slice (fixed smooth compact bump), remainder ≤C a ||M_a||. Thus |c(u,x)|≤C||M_a|| pointwise. Use smooth periodic extension on spatial torus (p large enough compact supports not self-overlap; Taylor across seam valid); support x contained in finite union of shifted bump supports, O(a^-3) points independent p; nonzero u count O(a^-1), no dependence on extra slab padding w. Hence
 **Σ_x (Σ_u |c(u,x)|)^2 ≤ C_2 a^-5 ||M_a(c)||².**
If c fixed first nonzero moment r, both expected scales a^(2r−5); proof uniform even if multiple moment orders compete. Constants depend only fixed shift set and fixed bump derivatives, not amplitudes or period.

## 3. Discrete radial temporal Fourier lower and exact coefficient budget ratio

Use normalized spatial DFT on L³ sites, hat  f(k)=L^−3/2 Σ_x f(x)e^(−ik·x), Parseval Σ|f|²=Σ|hat  f|². For b_u(x)=b0(a(u−center),ax), convolution gives hat  c(u,k)=C(k)hat  b_u(k) EXACT on torus. For low ξ=k/a in chosen cube, every nonzero spatial bump point satisfies |ξ·ax|≤R_b p_*<1/2. Therefore
 Re hat  b_u(k)≥cos(1/2) L^−3/2 Σ_x b_u(x).
No time factorization needed, positive weights each time. For integer-centered radial spatial slices imaginary part cancels as well, but real-part lower sufficient. Since e^(−τ_u E) positive≥e^(−wE),
 |hat  v(k)|=|C(k)| |Σ_u e^(−τ_u E)hat  b_u(k)|
 ≥ c e^(−wE) L^−3/2 (Σ_{u,x} b_u(x)) |C(k)|.
All mesh bump support included and p sufficiently large, ordinary four-dimensional Riemann sums give a^4 Σ b0≥1/2 for sufficiently small a (mass1), independent p. Thus summing low modes and using §2,
 Σ_x|v(x)|² ≥ c e^(−2wE) a^−8 L^−3 · p³ ||M_a||²
 =c e^(−2wE) a^−5 ||M_a||²,
because L=p/a. This exact a^-5 scaling matches upper budget and covers all signed stencil cancellations. Therefore
 **Σ_x |v_λ(x)|² ≥ η_λ² exp(−2w E_λ) Σ_x(Σ_u |c_λ(u,x)|)²**
for η_λ>0 depending only fixed shifts/bump (not c,a,p,E). If c=0 both vanish. Any scalar normalization of bump samples (e.g. a^4) cancels in ratio, same as registered scalar source normalization. The positivity here is of spatial Fourier real part on a fixed physical low band at EVERY time slice, not assumption of separability or positivity of signed source coefficients.

Aggregate finite shapes and canonical geometric supports A. Let P_{A,u} with nontrivial label expansion, and S=Σ_A (Σ_u ||P_{A,u}||_Haar)². For each A, number distinct label assignments ≤L_D,s fixed (e.g. (D+1)^s), then triangle+Cauchy give S≤L_D,s Σ_{λ,x}(Σ_u |c_λ(u,x)|)². If total character degree per term≤D, E_λ≤Λ_D(β) in product rings, common η=min η_λ /sqrt(L_D,s)>0. Thus exact requested temporal vacuum Gram:
 **Σ_{λ,x}|v_λ(x)|² ≥ η² exp(−2wΛ_D) S.**
This is coefficient-uniform for fixed finite stencil shapes even when actual coefficients vary mesh, provided spatial shifts fixed and time-independent before bump and exact translation-energy factorization. No lower bound on bare source coefficient amplitude. If source vanishes identically S=0, no positive ratio claim.

## 4. Genuine nonseparable radial time smear in independent ring thermal-tail theorem

Within restricted active product rings of previous note, suppose at each time u exact P_u has local canonical coefficients above, bounded support neighborhoods s and total class degree D, source slab
 A=Σ_u T^u M_{P_u} T^(w−u)
with integer padding center w/2 and symmetric bump, so Hermitian A; nonnegative bump but P_u signed. R-odd if original source/reflection-smear symmetry, though thermal bound below only needs filter and nonzero S. Total period of two source slabs and blanks M is P_tot=M+2w; thermal Z=Z_1(P_tot)^N. Filter in blank reading t with shift b and valid guards, same #209 identity. For actual matrix element each source term affects only its geometric support, free spectator labels outside unchanged (even though T powers act all caps). On such labels spectator factor exp(−w E_j,out) in A, squared plus blank weight gives exp(−P_tot E_j,out), so exact cancellation after thermal normalization.

High lower selects same local vacuum pattern U_A=∪_{B⊇A}B, |U_A|≤s, long j vacuum there, short i differs exactly A with nontrivial labels. Strict superset terms vanish on extra diagonal vacua for EACH u, smaller/noncontaining supports cannot make transition. Actual selected A matrix element v_{λ,x} times spectator factor. Distinct supports A transitions disjoint, sum spectator labels. Thus
 F_high(t)≥ Z_1(P_tot)^−s f_b(m_β) exp(−tΛ_D) Σ|v|²
 ≥η² Z_1(P_tot)^−s f_b(m_β) exp(−tΛ_D−2wΛ_D) S.
All source amplitudes exact, no global vacuum dominance. Low d>0<mβ/2 cross terms bounded multiplicity M_s by changed-site support as before. Single A active amplitude ≤Σ_u ||P_{A,u}||∞≤K Σ_u||P_{A,u}||_Haar (active evolution contractions; spectator factor separately accounted). Finite neighbor count (2D+1)^s. Low states both active nonvacuum, weight ≤f_b(mβ/2) exp(t mβ/2)exp(−M E_j,active). Normalize by Z_1(P_tot)^|A|, conservatively ≥1. Hence total
 F_low≤ C_D,s f_b(mβ/2) exp(t mβ/2) [Z_1(M)^s−1] S,
 C_D,s=M_s (2D+1)^s K².
Divide and use Z_1(L)≤(1−exp(−mβ L))^−1. If mβ M≥ln2, Z_1(P_tot)^s≤2^s and Z_1(M)^s−1≤s 2^(s+1) exp(−mβ M). Thus
 **F_low/F_high ≤ η^−2 C_D,s s 2^(2s+1) exp[−mβ M+t(Λ_D+mβ/2)+2wΛ_D].**
This is source-relative, no source-count or spectator volume. Sufficient late-period guard
 mβ M≥max{ln2, t(Λ_D+mβ/2)+2wΛ_D+ln(η^−2 C_D,s s 2^(2s+1))}
and pre-midpoint t+b≤M/2. Then high fraction≥1/2, exact pair ratio yields F(t+b)/F(t)≤(1+sech(mβ b/2))/2<1. For β∈[1,2.5] use m0≤mβ≤m1 and Λ_D≤E_D(1); period must be chosen sufficiently large multiple of physical t and smear width, including wΛ_D (w grows ~fixed physical width/a). No assumption wΛ_D cutoff-bounded: explicit guard retains it. In matched fixed bounded-β ring model physical side p=a(M+2w) can be chosen sufficiently large for each fixed reading, then refined; physical gap scale diverges here, not accepted continuum. For variable β use actual mβ,Λ_D and require mβ b bounded below and guard along sequence. Constant η from fixed shape sets/bump independent a/period/coefficient vector. Actual #64 nonseparable radial bump is indeed of required weight type; missing is exact identification of its raw spatio-temporal P_q insertion with this instantaneous translation-covariant cap class source. This proof doesn't extend arbitrary actual coupled cap transfer energies; temporal agent handles separate interaction/tail estimates.

## 5. Exact actual transfer spectral window criterion (not ring identification)

For full actual raw Wilson finite spatial lattice, take normalized positive transfer T=e^{-aH} and Perron vacuum Ω; spatial translations U_x commute T and act unitarily. Let A0 fixed Hermitian local slab insertion from actual registered P_q at anchor, with fixed-width lattice padding fitting stencil, no spacetime profile yet. Its spatial translates U_x A0 U_x^*. Actual positive radial time/space smear can be represented exactly as sum over placements T^{τ_u} U_x A0 U_x^* T^{w−w0−τ_u} with weights b0 samples (w0 local slab width, total w with padding), same actual raw insertion and buffers. This holds for genuinely spatio-temporal polynomial including temporal links, by path kernel composition and time translation, not a multiplication assumption. On Ω, because TΩ=Ω and U_xΩ=Ω for unique symmetric Perron, smeared vector
 ψ_h=Σ_{u,x} b_u(x) T^{τ_u} U_x ψ,
 ψ=A0Ω.
Joint spectral calculus of H and finite spatial momentum characters gives multiplier Σ b_u(x) exp(−τ_u E_lattice) exp(i k·x). On same low PHYSICAL momentum window as §3, Re multiplier≥c exp(−w E_lattice)Σ b, by pointwise cos positivity independently each time slice. For any energy cutoff Λ (lattice energy units, or use actual physical units consistently),
 **||ψ_h||² ≥ c² (Σ b)^2 exp(−2wΛ) ||Π_{|p|≤p_*, E≤Λ} ψ||².**
Here translations direct sum (no normalized DFT factor because multiplying spectral vector, correct distinction from §3 coordinate coefficient Parseval). Does not assume continuum cone at finite lattice. Actual source can have high momentum and small low spectral weight; lower is conditional on its actual window mass. For concrete registered source-basis slab insertions A_λ, low-window vacuum Gram G_low,λκ=⟨Π ψ_λ,Π ψ_κ⟩ with ψ_λ=A_λΩ provides falsifiable relative overlap requirement. A finite-time lower check avoiding sharp energy projector:
 ||Π_{p low,E≤Λ}ψ||² ≥ ⟨ψ,P_low T^k ψ⟩ −exp(−kΛ)||ψ||²,
for integer k in lattice steps (E_lattice); because spectral multiplier e^(−kE)≤1 on low region and ≤e^(−kΛ) outside. Momentum projection P_low finite Fourier sum of unitary spatial translations. Can evaluate from actual vacuum transfer correlations/Gram once concrete coefficients and spectral comparison available. Finite vacuum moments not same as actual finite-period trace; need exact vacuum/Perron computation or independently controlled limit, no uniform dominance assumed. For full actual #64 no supplied low-window mass estimate nor comparison to local coefficient budget. #55 radial continuum multiplier ≥1 on forward cone ensures selected continuum nonvanishing after ordered limits, not this finite-cutoff relative estimate. Our discrete positivity removes one potential smear cancellation *given* actual source spectral window mass. Uniform signed stencil multipole proof §§1–4 establishes that type of mass in special translation-energy shape model, not generic interacting transfer.

## 6. Scope

Actual registered raw section P_q remains abstract fixed polynomial; Taylor soundness determines only radial jets, not finite cap character shape decomposition. Full Wilson time and spatial interactions prevent direct independent ring transport and may alter actual vacuum window. This note gives precise sufficient coefficient requirements and avoids prior unjustified assumption of separable time profile or nonvanishing zero-momentum coefficient. No full Wilson comparison, cutoff-uniform continuum gap or between-period normalization claimed. No repo writes.

## 7. Synthesis with temporal agent: interacting time-RP cap vacuum Fourier frame, arbitrary signed stencil including W(0)=0

Uses overdrawing-free overlapping one-step covariance frame 2026-12-23-r7-rp-cap-log-stability-overlap-raw-filtered-contraction.md and temporal low-band/periodic tail 2026-12-23-r7-radial-spacetime-smear-relative-window-tail.md. This extends interacting cap model to fixed nonseparable radial spacetime smear with signed internal spatial stencil, even if zero-momentum symbol vanishes and coefficients vary mesh. Still restricted time-local positive spatial cap interactions, not arbitrary dense temporal logs/full Wilson, not actual #64 transport.

**Exact shape Fourier symbol.** Let f_x be translations of fixed finite local class polynomial f_0 with canonical labeled shape decomposition §1, subtract Haar constant for canonical weight. For normalized spatial Fourier coefficient e^(−ik·x)/sqrt(N) where N=L³, expansion ∑_x e^(−ik·x) f_x/sqrt(N) has coefficient for translated shape λ at position y equal e^(−ik·y) C_λ(−k)/sqrt(N) (sign convention irrelevant to absolute square; C=Σ c_r e^(−ik r)). Distinct λ and y yield distinct nontrivial labeled supports on sufficiently large torus (no stabilizers), mutually product-Haar orthogonal. Thus exact canonical overlap weight
 **W(k)=Σ_λ |C_λ(k)|² ≥0**
for real source coefficients (or W(−k) consistently for complex), with no L factor. It may vanish at k=0 or elsewhere. Uniform finite-anchor lemma §2 gives
 Σ_{k∈physical low band} W(k) ≥ c p³ S_M,
 S_M=Σ_λ ||M_{a,λ}(c_λ)||²,
for all sufficiently large physical periods and fine mesh, all coefficient vectors. This is stronger than requiring W(0)>0. It also yields ||f_0−Haar constant||∞²≤C Σ||c_λ||²≤C a^(−2r_max) S_M, r_max=max_λ(J_λ−1), using finite character eval and no hidden sum count (f_0 fixed local shape). Constants independent amplitudes; any Haar constant can be dropped for filtered source and actual vacuum centered vector.

**Actual ground spectral frame.** In interacting time-local translation-invariant RP cap network of prior stability note (within-slice small positive logs, β bounded [1,2.5]), T normalized Perron1, vacuum ψ. Actual periodic one-step covariance frame extends to arbitrary real centered source not necessarily R-odd: local baseline lower selects offdiagonal transitions unaffected by subtracting constants, perturb comparison was explicitly covariance, and equal-time lower/upper actual variance already centered. Complex modes use real+imag parts with real symmetric T, add quadratic forms. At fixed spatial width take temporal period→∞ (compact positive Perron transfer, no uniform trace prefactor being claimed) to obtain same uniform inequalities for vacuum vectors v_x=(f_x−E_vac f_0)ψ, v_k=N^-1/2 ∑_x e^-ikx v_x:
 c_1 W(k)≤〈v_k,Tv_k〉, ||v_k||²≤C_1 W(k).
Thus ||v_k||²≥c_1 W(k), normalized Rayleigh≥c_*=c_1/C_1>0 when W(k)>0 (if zero, actual vector zero). The prior normalized weighted covariance upper for any local f_x ensures 〈v_x,T^n v_x〉≤C_f exp(−σ n) for all n by same fixed-width long-period limit. Positive spectral measure implies each v_x has support λ≤q0=exp(−σ)<1 (even if amplitude small, any λ>q0 would contradict n→∞); finite sums v_k same support. Constants uniform width/mesh at bounded β from actual overlap frame/influence; source coefficients variable allowed since canonical frame quadratic. This is a source subspace spectral upper, not global transfer gap. Vacuum existence and period limit used only per fixed finite width. Final relative period comparison below supplies uniform window, avoiding assumption of vacuum dominance.

**Nonseparable radial vacuum lower.** Take reflected spacetime bump around positive physical height (e.g. 2), actual samples w_j(x)≥0, supported spatial radius R_b=1/4, time heights s_j positive integer steps, s_max=O(1/a), W_h=Σ w_j(x)≥c a^-4. Vacuum smeared vector V=Σ_{j,x} w_j(x) T^{s_j}v_x=Σ_k M_k(T) v_k, M_k(λ)=Σ_j hat w_j(k) λ^{s_j} with hat w=N^-1/2 spatial DFT. Operators preserve orthogonal momentum spaces. Low physical band as §3, all hat w_j real/nonnegative by spatial evenness, ≥cos(1/2) Σ_x w_j(x)/sqrt(N); hence M_k(λ)≥c W_h λ^s_max/sqrt(N). For additional lattice blank n≥b_step and actual filter, vacuum F_∞(n)=〈V,T^(n−b_step)(I−T^b_step)^2 V〉. Spectral support λ≤q0, Jensen for positive spectral probability of v_k using mean≥c_*, gives lower (λ^(n−b+2smax)≥λ^(n+2smax) on [0,1]):
 F_∞(n)≥c [W_h²/N] (1−q0^b_step)² c_*^(n+2smax) c_1 Σ_{k low}W(k)
 ≥ **c' a^−5 S_M (1−q0^b_step)² c_*^(n+2smax).**
Indeed W_h²/N≥c a^-8 (a/p)^3 and low sum≥c p³ S_M, so exact a^-5 cancellation. Actual adjacent vacuum filter ratio ≤q0^b_step by source spectral support. No assumption W(0)>0 or positive internal f coefficients. If S_M=0 then all nonconstant c zero by injectivity, filtered source zero; otherwise vacuum lower strict. Any source scalar normalization cancels.

**Relative periodic window tail with signed spatial multipoles.** In time-local RP cap network, periodic law and infinite-time Perron Markov ground law share exact conditional interior law at fixed pair of temporal window boundary slices (Perron endpoint ψ factors only depend boundary and cancel conditionally). For any two translated local source factors inside window at distance≥g lattice steps from boundaries, weighted pin influence joint TV/oscillation yields expectation difference ≤C ||f_0−Haar constant||∞² exp(−σg), uniform locations and width (fixed support count; entire boundary size harmless via path row). Averaging over two arbitrary boundary measures proves comparison, no global trace. Expand actual two smeared insertions and all three filtered readings into local pair products first, with positive profile weights, so error≤3C W_h² ||f_0−Haar constant||∞² exp(−σg). Need window include all reflected shifted placements, positive guards; choose same large window for n and n+b_step. Constants in f_0 may be dropped because filtered constant/one-point terms cancel by translation; or use centered pair covariance comparison. Uniform W_h≤C a^-4 by Riemann sum, and signed Vandermonde coefficient norm bound above, hence
 |F_P−F_∞|≤C a^(-8−2r_max) S_M exp(−σg).
Divide actual vacuum lower:
 **|F_P−F_∞|/F_∞ ≤ C a^(-3−2r_max) exp(−σg) c_*^(-(n+2smax)) /(1−q0^b_step)^2.**
Uniform arbitrary coefficient amplitudes and mesh-dependent cancellations. To make relative correction ≤ε require
 σg≥(n+2smax)|ln c_*| +(3+2r_max)ln(1/a)+2ln[1/(1−q0^b_step)]+ln(C/ε).
Same for n+b_step guard. Fixed physical n,b and support heights, n,smax,bstep=O(1/a), bounded-coupling frame c_*,q0 constants; choose fixed physical remote guard sufficiently larger than linear term, the polynomial cancellation penalty is only logarithmic and absorbed as a→0. Take sufficiently large compatible physical period for each n to include entire window and g on each side (ordered period quantifier). No assuming fixed-width vacuum dominance uniform; comparison via local conditional law. Then actual periodic filtered ratio ≤q0^b_step (1+ε)/(1−ε) for both readings with positive reference. For b physical>0 and fine a this <q<1 uniformly, in exact restricted RP cap model. This synthesizes actual small-spatial-log interactions with nonseparable time smear, but source remains translated finite local class multiplication on cap slices. Actual spatio-temporal #64 P_q insertion and full Wilson comparison, weak-coupling constants and ordered physical theory still unresolved.

Independent audit: finite-anchor product-ring result and Section 7 interacting time-local cap synthesis passed, including mesh-dependent coefficients, Fourier normalization, and polynomial error guard. Actual full Wilson low-window overlap remains an open hypothesis.
