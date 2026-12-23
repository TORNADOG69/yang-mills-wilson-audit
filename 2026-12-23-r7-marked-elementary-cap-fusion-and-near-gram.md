# Exact marked elementary cap fusion, Wilson private-link positivity, and near-Gram admissibility

## Scope
Finite actual raw Wilson law μ when explicitly stated. Elementary shear prototype P_2 is a product of traceless quaternion curvature vectors of two plaquette holonomies based at same vertex. This is not automatically the registered #64 P_q: pinned Family.localSection 4 is abstract and engineering-order jet does not specify polynomial coefficients. The result gives exact marked fusion of elementary vector insertion, actual local Wilson sign retention, and a sufficient conditional Gram test for physical near/far comparison. No claim that registered source meets that test, or continuum gap.

## 1. Vector character fusion (not scalar fusion)
Write SU(2) unit quaternion Q=(t,b), t=Re Q, b∈R³, t²+|b|²=1. Character in dimension d is χ_d(Q)=U_{d−1}(t), Chebyshev polynomial of second kind, χ_1=1. Define vector harmonic V_d(Q)=b χ_d'(t), with V_1=0 (also V_0=0 by convention). V_2=2b. These vectors are covariant under conjugation. For orthonormal left generators whose quaternion derivative is multiplication by imaginary unit, D_a χ_d=−b_a χ_d'(t) up to common sign convention; Casimir eigenvalue d²−1. Haar orthogonality and integration by parts therefore give
∫ V_d^a V_e^b dQ = δ_de δ_ab (d²−1)/3.
This also follows from conjugation isotropy and sum over a. Define elementary shear P_d(Q,R)=V_d(Q)·V_2(R), scalar gauge-neutral under common basepoint conjugation; P_2=4 b_Q·b_R. For independent Haar Q,R, E[P_d P_e]=δ_de(d²−1). P_2 proportional to the actual elementary two-plaquette shear component; adding its second plane counterpart and time/filter translations is linear only once exact stencil known.

For j odd≥1, Gegenbauer identity U_{j−1}=(C_{j−1}^{(2)}−C_{j−3}^{(2)})/j and derivative U'_{d−1}=2 C_{d−2}^{(2)} (negative-index polynomial0) imply
V_2 χ_j = (V_{j+1}−V_{j−1})/j.
Since χ_n²=Σ_{j=1,3,...,2n−1}χ_j, telescope:
V_2 χ_n² = Σ_{d even=2..2n−2} [1/(d−1)−1/(d+1)] V_d + (1/(2n−1)) V_{2n}.
All coefficients positive and sum1 (telescoping). For n=3:
V_2 χ3² = (2/3)V_2 + (2/15)V_4 + (1/5)V_6.
Multiplying by V_2(R) dot product gives same identity for elementary marked P_d, regardless statistical dependence between Q and R. Scalar cap fusion χ2χ3²=2χ2+2χ4+χ6 must NOT be substituted for this marked vector identity.

Proof of Gegenbauer connection if needed: standard generating functions (1−2tx+x²)^−λ, differentiate in t for C_n derivative, and compare coefficients of derivative in x to obtain C_m^(1)=(C_m^(2)−C_{m−2}^(2))/(m+1). Both relations are polynomial identities.

For optional center-even cyclic object on cap Q, vacuum-normalized k(Q)=[1+Σ_{n odd≥3}z_n χ_n²]/(1+z), z=Σz_n, the marked transfer is exactly
k P_2 = a2 P_2 + Σ_{d even≥4} a_d P_d,
a2=(1+(2/3)z)/(1+z), a_d≥0 from above finite/summable coefficients, and total Σ a_d=1. In particular n3-only a4=(2/15)z/(1+z), a6=(1/5)z/(1+z). For multiple optional same-seam objects with normalized character expansion k=Σ_{j odd}b_j χ_j where b1=1, b_j≥0, vector fusion is a_d=b_{d−1}/(d−1)−b_{d+1}/(d+1), potentially signed because b_j need not monotone. Diagonal a2=1−b3/3, positive under previous small cap coefficient bounds. Always use actual coefficients, not scalar fusion multiplicities. Infinite label sums converge uniformly with derivatives (factorial z_n), and finite truncation valid with explicit universal tail; source-relative tail still required for tiny h norm.

## 2. Actual conditional source Gram comparison under dressing
Let μ be any finite positive probability law (in application actual raw Wilson), O observed two-cut sigma-field, P_d actual source basis, h_d=E_μ[P_d|O]. Let P=P_2 for elementary insertion, h=h_2, F=||h||²_{μ_O}. For positive cap weight k, define μ_k=k μ/Z, Z=E_μ k and g=E_μ[k|O]. Exact conditional forecast is h_k=E_μ[kP|O]/g. Its dressed near norm:
F_k=||h_k||²_{μ_{k,O}}=Z^{-1} E_μ[|E[kP|O]|²/g].
This equals norm under actual reweighted positive law, not a signed spin-foam coefficient norm. If 0<l≤k≤u, then Z,g∈[l,u], thus
u^-2 ||E[kP|O]||² ≤ F_k ≤ l^-2 ||E[kP|O]||².
For vector fusion, E[kP|O]=a2 h + R, R=Σ_{d≥4}a_d h_d. Let G_{de}=E[h_d h_e] be actual conditional high-source Gram at same cut/period. Sufficient quantitative admissibility is
a_high^T G_high a_high ≤ η² |a2|² F, 0≤η<1.
Then F>0 gives
[(1−η)|a2|/u]^2 ≤ F_k/F ≤ [(1+η)|a2|/l]^2.
A weaker sufficient test via ordinary source moments (since conditional projection contraction): bound ||Σ a_d P_d−Σ controls||² using exact conditional-zero polynomial generators from registered polynomial-control note, and compare to a certified positive near lower witness for F. No uniform claim. This explicitly targets the actual normalized conditional h Gram; a small coefficient l1 alone is insufficient if high-mode forecasts much larger than h or cancel its sign.

At near/far cuts n,n+b, if dressed ratios ≤q and comparison constants A_far≤F_k(far)/F(far), B_near≥F_k(near)/F(near), then bare ratio ≤q B_near/A_far. Need uniform margin <1 and actual same-period source/filter. If source means must be centered, require cap modification preserve appropriate reflection symmetry or explicitly subtract dressed mean (our elementary local examples below are centered); algebra above is for specified P, not automatically centered after arbitrary asymmetric dressing.

## 3. Actual Wilson private-link sign retention (one elementary shear component)
Let Q=A U_e B or A U_e^{-1} B be a plaquette holonomy depending on one private link e (other links frozen); companion holonomy R has no e. Under actual Wilson law conditional on all other links G, U_e has vMF SU(2) density proportional exp(Re staple·U_e), since every action plaquette incident e is linear in that link or inverse. The Haar isometry U_e→Q yields density exp(s0 t+s_vec·b) with fixed s∈R⁴. This is valid arbitrary actual frozen staples. For elementary P=V_2(Q)·V_2(R), cap k(t)>0 central on Q only, condition G.
The unweighted and k-weighted vector moments of b are parallel s_vec by rotations fixing s_vec. Their signed scalar components along e_s=s_vec/|s_vec|, before normalization, equal integrals over b_parallel>0 of b_parallel exp(s0 t) sinh(|s_vec| b_parallel) times a positive Haar factor; paired reflection b_parallel→−b_parallel leaves t and k unchanged. Thus multiplying by k(t) changes this nonnegative scalar integral by a ratio m(G)∈[l,u] whenever l≤k≤u. If s_vec=0 both vector means zero, choose any m in interval. Consequently EXACT
E_μ[kP|G]=m(G) E_μ[P|G], with l≤m≤u.
This holds despite possible sign of b_R·s_vec: same scalar multiple for the whole elementary shear, no pointwise sign flip. Dressed normalized conditional mean at G has additional division by E[k|G]∈[l,u], hence relative factor between l/u and u/l.

For coarser observed cut O⊂G (which must exclude private link e), let H=E[P|G], h=E[H|O], h_G^abs=E[|H||O]. Set m0=(l+u)/2, δ=(u−l)/(u+l). Then
E[kP|O]=m0 h+E[(m−m0)H|O],
||E[(m−m0)H|O]||₂ ≤m0 δ ||h_G^abs||₂.
Thus explicit actual signed-source cancellation index C=||E[|H||O]||₂/||h||₂ (F>0). If δ C<1, exact dressed/bare near norm comparison:
[(1−δC)/(1+δ)]² ≤ F_k/F ≤[(1+δC)/(1−δ)]².
Sign coherence of H conditional on O implies C=1; otherwise C can be huge. This is the local Wilson mechanism beyond generic cap positivity: actual link conditional distribution and elementary vector shear make fine sign stable, but coarser conditional cancellation still needs a quantitative bound. For optional one-cap K, l,u from vacuum normalization satisfy δ≤δ_cap/(2+δ_cap), where δ_cap bounds unnormalized K−1 (e.g .0037 for closed even-spin A≥6). If several disjoint caps are applied sequentially and all prior cap weights are G-measurable (do not involve e), the private-link vMF conditional remains unchanged; sequential source-relative C under current laws must still be controlled, not assumed uniformly. A time-filtered sum of many elementary terms can suffer further cancellations, and arbitrary registered polynomial may not have this private-link vector form.

## 4. Exact positive gauge-neutral counterexample to generic near Gram comparison
Use three SU(2) variables Q,R,W with Haar reference independent, y=Re W=t(W). Define positive probability density
dμ= [1+ε y(P_2(Q,R)+c P_4(Q,R))] dHaar^3.
For fixed finite c choose ε>0 small enough that |ε y(P2+c P4)|≤1/2 everywhere. Density normalized since each P_d Haar-centered. It is gauge-neutral under common conjugation Q,R and conjugation W (can interpret plaquette loops); simultaneous y→−y and Q→Q^{-1} preserves density, source centered. This is NOT actual Wilson action, but uses the actual elementary vector shear and a legitimate smooth positive finite law. Observe O=W. Orthogonality gives exact bare h2(W)=3ε y, h4(W)=15 ε c y, h_d=0 for d≥6. Bare F=9 ε²/4>0.
Take k(Q)=(1+z χ3(Q)^2)/(1+z), any z>0 arbitrarily small. Its marked fusion coefficients are as above a2,a4,a6. Set c=−a2/(5 a4), finite negative for each z. Then E[k P2|W]=a2 h2+a4 h4+a6 h6=0 exactly. Also g(W)=E[k|W]=1 because ∫k Haar=1 and integrating each P_d over R gives0, so Z=1. Hence F_k=0 while F>0. Positivity and even center-neutrality of small cap dressing do not by themselves compare signed conditional source forecasts. This is specifically an actual elementary shear counterexample in a positive polynomial model, not a disproof for Wilson Gibbs or the registered source. It explains why the conditional high Gram or Wilson cancellation index is indispensable.

## Next test
Compute or bound the actual conditional Gram ratios for fused elementary directions P4/P6 and the local cancellation index C under the full Wilson cut measure, at the physically scaled near/far geometry. For abstract registered P_q, obtain the exact finite polynomial stencil before claiming applicability: multiply its cap dependence by character factors and re-express through Peter-Weyl (matrix-coefficient Clebsch-Gordan), then use ordinary moment controls for actual fused forecasts. No claim that engineering order alone yields the elementary basis. This note supplies exact admissibility and a sharp generic obstruction, not the required uniform response.

## Exact private-link harmonic relation and coarse variation criterion
In §3 write staple s=κ S, κ=|s|, S∈SU(2) unit quaternion when κ>0. Then conditional density of Q is proportional to exp(κ Re(S^{-1}Q)). With Q=S U the conditional U is central vMF. Schur's lemma and the usual character coefficient give E[π_d(U)]=r_d(κ)I, r_d=I_d/I1. Since V_d is left character derivative (trace of generator times representation), linearity gives
E[V_d(Q)|G]=r_d(κ)V_d(S).
Therefore for elementary companion R independent of private e,
H_d:=E[P_d(Q,R)|G] = ρ_d(G) H_2,
ρ_d=(r_d(κ)/r2(κ))·χ_d'(Re S)/2.
If κ=0 all H_d vanish (set ratio0 there). This holds pointwise for actual arbitrary frozen Wilson staples, without alignment or harmonic approximation. At β≤2.5 one may use κ≤6β≤15 (six incident plaquettes, normalization as exp β Re). The derivative bound
|χ_d'(t)|≤d(d²−1)/3, t∈[−1,1],
follows from U_{d−1}(cosθ)=Σ_{j=0}^{d−1}e^{i(d−1−2j)θ} and |sin(kθ)|≤k|sinθ|, pairing opposite Fourier frequencies. Equality at t=1. Also r_d/r2≤1 for d≥2: adjacent I_{ν+1}/I_ν starts0 at κ0 and cannot cross1 since its Riccati derivative at1 is −(2ν+1)/κ. Thus |ρ_d|≤C_d=d(d²−1)/6. Tighter numerical adjacent Bessel bounds can be used at κ≤15 if needed.
For single χ_n² vector fusion, weighted sum of its coefficients times C_d equals n² exactly: take t→1 and divide vector identity by V2, since V_d/V2→C_d and χ_n(1)=n. Therefore for optional all-even-label cap k, the high fused part satisfies pointwise
|Σ_{d≥4} a_d H_d| ≤ [(Σ z_n(n²−2/3))/(1+z)] |H_2|,
which is small at the private-link level (≤δ_cap/(1+z)|H_2|). Coarse cut projection only yields
||Σ a_d h_d||₂ ≤ [(Σ z_n(n²−2/3))/(1+z)] · ||E[|H_2||O]||₂,
so the same actual cancellation index C appears. This gives an explicit Wilson-specific upper on the fused high conditional Gram in terms of C, not a generic polynomial norm.

One can avoid requiring C itself modest if local harmonic ratios are sufficiently deterministic in the relevant mark. For any scalar constants c_d, h_d = c_d h_2 + E[(ρ_d−c_d)H_2|O]. Thus the dressed numerator =
[a2+Σ a_d c_d] h_2 + E[(Σ a_d(ρ_d−c_d)) H_2|O].
A sufficient near comparison is that this last actual conditional residual has norm small relative to the displayed leading coefficient times ||h_2||. Ordinary Wilson moment upper bounds (or conditional-zero controls) can bound its norm, though ρ_d is nonlinear staple function; equivalently replace by polynomial approximation with error controlled under H_2² mark. This pin/staple-specific residual criterion could be better than bounding all high Gram directions separately. No proof of such concentration or actual registered-source applicability supplied.

## Actual Wilson counterexample for an artificial coarse observation (stronger scope)
The generic polynomial-density example can be strengthened to a product of two actual finite Wilson systems with an elementary difference source, if the observation sigma-field is allowed to be artificially chosen rather than the physical two-cut. This does not refute the physical registered-cut estimate. It demonstrates why even exact private-link sign retention cannot imply arbitrary coarse forecast comparison.

Choose elementary plaquettes Q in plane(1,0), R in plane(2,0) based at same site, and private link e the direction1 edge of Q opposite its base direction1 edge; R has no direction1 link. Condition all links except e. In the variable Q, its own Wilson plaquette contributes staple βI; each of five other incident plaquette contributions can be varied through any unit quaternion independently by varying that plaquette's opposite parallel direction1 link. Those five opposite links are distinct, not in R, and not among Q's three fixed boundary links (the opposite link for Q itself is fixed instead). They cannot enter another incident face as a perpendicular side link because they have direction1; that neighbor geometry is nondegenerate in sufficiently large lattice. Varying any fixed R-links may affect side factors of these other staples, but each opposite link still independently compensates. Thus accessible staple s ranges over βI plus the sum of five unit quaternions times β, covering open ball of radius5β centered βI, at every β>0; R holonomy can be separately chosen. (Sum of two unit vectors fills ball of radius2; adding further spheres fills corresponding larger balls.) Keep vector staple along a fixed direction with magnitude>0.

For k(t)=(1+zχ3(t)^2)/(1+z), z>0, define m(s0,v) from the unnormalized vector mean ratio in §3 (v=|s_vec|>0). It is real analytic on R×(0,∞) by compact integrals and positive denominator. It is not globally constant: for fixed v>0 and s0→+∞, its positive paired-integral weight concentrates t→1, so m→k(1); for s0=0 and v→∞, weight concentrates b_parallel→1 (t→0), so m→k(0)≠k(1). Concentration follows comparing any outside closed set away from maximizer against a fixed positive-measure patch with larger exponent and nonzero b_parallel sinh(v b_parallel); in scalar limit take patch close to t=1 but not exactly maximum, in vector limit patch b_parallel close1. Thus by analytic identity principle m is nonconstant on any nonempty open staple slice of the accessible ball. Select two accessible staples s^lo,s^hi with m_lo<m_hi, and R vectors chosen parallel to vector staple so elementary H=E[P|G]>0 in both configs.

Take two independent identical finite actual Wilson systems, source P^{diff}=P_1−P_2, dress by K=k(Q_1)k(Q_2). Observe initially G all links except the two private links. Let H_i=E[P_i|G_i], g_i=E[k_i|G_i], m_i local scalar ratio, so
H=E[P^{diff}|G]=H_1−H_2,
J=E[K P^{diff}|G]=m_1 H_1 g_2−m_2 H_2 g_1.
Fix a second-copy outer configuration with H_2=0 (choose R_2 vector orthogonal to staple or R_2=I), so g_2 fixed positive. First-copy choices s^lo/hi above give configurations with H,J>0 but J/H=m_lo g_2 versus m_hi g_2. Swapping copies in the higher-ratio configuration gives H,J<0 at that ratio. By continuity choose disjoint measurable gauge-neutral open-condition sets A0,B0 in G with H,J positive in A0, negative in B0, and 0<J/H≤r_lo on A0, J/H≥r_hi>r_lo on B0. They have positive actual outer μ_G probability because actual finite Wilson density is smooth strictly positive. Gauge neutrality of sets follows from H,J gauge-invariant conditional functions (G stable as raw link sigma-field).
Choose measurable subsets A⊂A0,B⊂B0 with equal nonzero ∫_A J=−∫_B J=t. Existence follows from nonatomicity of positive weighted outer measures. If requiring gauge-neutral subsets, threshold H: H is a nonconstant real analytic function of outer compact connected group coordinates (positive analytic conditional denominators, elementary Wilson integral) and hence every level set has measure zero; thresholds preserve neutrality and their weighted cumulative masses are continuous. Nonconstancy follows the above configurations and swap. Then for E=A∪B, ∫_E J=0 while ∫_E H≥t/r_lo−t/r_hi>0. Replica swap symmetry gives global means E[P^{diff}]=E[K P^{diff}]=0. Let the artificial coarse observation O=σ(E); dressed conditional numerator vanishes on E and its complement, positive denominator E[K|O], so dressed forecast norm0. Bare forecast nonzero on E and complement, so bare near norm>0. The dressing can be arbitrarily close to identity (any z>0). This is an actual product Wilson counterexample to universally comparing arbitrary coarse conditional signed forecasts under small central cap reweight, while retaining exact local vMF sign preservation.

Limitation: O=σ(E) is engineered to balance the dressed signed mean and is not a raw two-cut sigma-field. Source is a replica elementary difference, not registered filtered P_q. Thus this falsifies only a general conditional-comparison principle; it does not show failure of physical near-cut norm in pure Wilson theory. Actual physical-cut source-specific admissibility from §§2–3 still needed.

## Physical two-cut geometry: exact safe cap placements and ordinary-moment admissibility

Use the exact actual registered #210 b=2 same-period conditional norm construction in 2026-12-23-r7-actual-registered-filtered-two-cut-polynomial-control-certificate.md. The two opposite spatial cuts O split the periodic lattice into two private arcs, conditionally independent given O under actual raw Wilson law μ (boundary spatial plaquette factors split equally/held fixed). The filtered source P is its actual late-minus-early polynomial inside ONE source arc, with adequate buffers; reflected other arc does not enter P. F=E_μ h², h=E_μ[P|O]. This geometry is essential, unlike arbitrary engineered observation above.

Let a positive cyclic cap dressing factor separate as
k=k_cut(O) · k_other(U_other,O) · k_local(U_source,O).
Here k_other depends only on source-free half arc and boundary, k_local on source half and boundary. This includes elementary cap holonomies entirely contained in one of these regions; caps crossing both arcs are excluded unless factorization separately shown. Define
m(O)=k_cut(O) E_μ[k_other|O], g(O)=E_μ[k_local|O], Z=E_μ k=E_μ[m g].
Conditional independence gives EXACT
E[kP|O]=m E[k_local P|O], E[k|O]=m g,
h_k=E_{μ_k}[P|O]=E[k_local P|O]/g,
μ_{k,O}=(m g/Z) μ_O,
F_k=Z^−1 E_μ[m |E[k_local P|O]|²/g].
Thus cut-measurable and source-free-arc cap weights CANCEL EXACTLY in the signed conditional forecast, not just approximately; they can still change its norm by changing the cut law. In particular if k_local=1, h_k=h and
F_k/F = E_{ν_h}[m]/E_μ[m], ν_h=(h²/F)μ_O.
This is an actual marked/unmarked pressure ratio, not assumed uniformly bounded merely because h unchanged. If cap weights multiply both arcs in a reflection-symmetric dressed action, only source-side factors remain in h; source-free counterparts still contribute cut density m. If an asymmetric law no longer matches a reflected transfer correlation, these conditional norm identities remain true as norms but no automatic dressed spectral reconstruction claim.

For nontrivial source-side cap define signed conditional covariance
d(O)=E[k_local P|O]−g h.
Then exact h_k=h+d/g. In L²(m μ_O) let
D=||h√g||, E=||d/√g||.
The normalizing pressure denominator is Z above. Triangle gives
(max(0,D−E))²/Z ≤ F_k ≤ (D+E)²/Z.
Thus sufficient signed-source admissibility is E≤ηD, η<1, and separately control weighted-bare marked ratio D²/(ZF)=E_{ν_h}[m g]/E_μ[m g]. Source-side perturbations do not destroy near norm when these actual quantities bounded. This condition exploits physical arc separation but does not assume the unresolved marked-density estimate.

### Ordinary moment sufficient certificate with shared boundary polynomial
Suppose 0<l≤k_local≤u. Let G(O) be any real boundary polynomial. Choose controls C0,C1 depending only on source arc and cuts, with E_μ[C_i|O]=0 exactly (private-link Wilson generator integration by parts, see actual registered source note). Define nonnegative ordinary residual moments
U0=E_μ[m |P−G−C0|²],
U1=E_μ[m |k_local(P−G)−C1|²],
V=E_μ[k G²].
All m-weighted moments of source-half functions f equal E_μ[k_cut k_other f] by conditional arc independence, so these are actual full Wilson moments of specified insertions, without evaluating m itself. If cap series finite polynomial they are ordinary polynomial moments; infinite label weights can be uniformly truncated with propagated source-relative error. C_i centered conditional on O remain centered after multiplying m(O); no generator invariance under dressed law assumed.
Conditional Jensen gives ||h−G||_{L²(m μ_O)}≤√U0. Decompose d=E[k_local(P−G)|O]+g(G−h). Then
E ≤ sqrt(U1/l)+sqrt(u U0).
Since ||G√g||_m²=V, triangle also gives
max(0,√V−√(u U0)) ≤ D ≤ √V+√(u U0).
Thus explicit sufficient near intervals are
F_k ≥ [max(0,√V−2√(u U0)−√(U1/l))]^2/Z,
F_k ≤ [√V+2√(u U0)+√(U1/l)]²/Z.
These can be improved by using the exact D/E intervals separately or finding better common G. Bare F has its own ordinary lower/upper witnesses from the earlier polynomial-control certificate, with same-period normalization. For a far/near ratio under either law, use certified farther upper and nearby lower; comparison transfers from dressed to bare only with uniform distortion margin. No near reference lower from raw source amplitude asserted. When k_local=1, d=0 exactly and one should use the sharper D interval only.

This is a falsifiable route specific to the actual two physical cuts: place cyclic caps on observed cuts or source-free arc when possible to avoid signed forecast cancellation, then test actual source-marked cut-density pressure; for source-side caps test shared-G conditional residual instead of coefficient l1. It supplies explicit near/far certificate inputs but does not prove their uniform inequality.

## Actual source-free arc private-link cap pressure estimate and reduced exterior target

Let cap weights k_p on a collection of spatial/temporal plaquette holonomies Q_p all lie in the source-free half arc (and no source cuts). Select one private link e_p in each cap, with all e_p distinct, no ordinary Wilson plaquette containing two selected links, and each cap depending only on its own selected link plus unselected exterior. Let E denote sigma-field of all other raw links, including observed cuts O. Conditional on E, selected link variables are independent exact SU(2) vMF Laws; in each cap Q_p coordinate density exp(κ_p Re(S_p^{-1}Q_p)), with κ_p≤6β at isotropic Wilson normalization, S_p staple direction when κ_p>0. Because h² cutoff mark ν_h=(h²/F)μ depends only on O⊂E, the conditional selected-link laws are exactly the same under μ and ν_h. Thus actual cap pressure integrates out these private links exactly:
m(O)=E_μ[∏_p k_p|O]=E_μ[∏_p A_p(E)|O],
E_{ν_h}∏k_p / E_μ∏k_p = E_{ν_h}∏A_p / E_μ∏A_p,
A_p=E[k_p|E].
For optional fixed closed even-spin object normalized cap
k_p(Q)=[1+Σ_{n odd≥3} z_{p,n} χ_n(Q)^2]/(1+Σ z_{p,n}),
exact scalar character convolution gives
A_p(E)=[1+Σ_n z_{p,n} Σ_{j=1,3,...,2n−1}r_j(κ_p)χ_j(S_p)]/(1+Σ z_{p,n}),
where r_1=1, r_{j>1}(0)=0, so at κ=0 arbitrary S direction is harmless (A=1). Here indices n,j are representation DIMENSIONS. Derivation: χ_n² fusion and E[π_j(Q)|E]=r_j π_j(S). A_p is strictly positive and actual staple function, not a signed coefficient estimate.

For n3-only cap with activity z, χ3²=χ1+χ3+χ5 gives
A_p=[1+z(1+r3(κ)U2(t_S)+r5(κ)U4(t_S))]/(1+z).
The bracket expectation of χ3² nonnegative; upper ≤1+3r3(κ)+5r5(κ). Through β≤2.5, κ≤15, positive adjacent Bessel ratio monotonicity gives r3(κ)<.76,r5(κ)<.441. Exact rational certificate at κ=15: Bessel series term (15/2)^{n+2j}/[j!(n+j)!], partial j=0..30 lower I1, upper I3/I5 by first omitted j31 term times d/(d−225), d=4·32·(n+32); both rational comparisons pass. Therefore
1/(1+z) ≤ A_p ≤ (1+5.485 z)/(1+z),
and universal per-cap marked/unmarked ratio distortion ≤1+5.485z, sharper than pointwise χ3² sup9. Numerical 5.485=1+3*.76+5*.441 exact. For all-label object retain other labels with crude n² cap expectation upper, using 5.485 only for n3. Under any exterior marks, ratios of expectations of product A_p lie between product of lower/upper ratios, so source-free F_k/F lies in [∏(1+5.485 z_p)^−1,∏(1+5.485 z_p)] for n3 caps. This is actual Wilson, uniform in exterior staples and finite count, and no signed forecast loss because all caps in source-free arc. If total activity Σz_p uniformly bounded, pressure ratio uniformly bounded; if total→0, ratio→1. For a catalog of N private n3 caps with each optional closed object area A_p≥L≥6, z_p≤9(.189)^L, so log distortion≤5.485·9 N(.189)^L. In particular area growing faster than log N suppresses this actual pressure effect at bounded β≤2.5, even under arbitrary cut-local square source marks. It does not control an extensive collection of small caps with total activity diverging, and does not extend this β range to continuum weak coupling.

Exact further separation: multiply each k_p by A_p(E)^−1, leaving L=∏ k_p/A_p. Conditional expectation E[L|E]=1 under both μ and ν_h by independent private-link laws. Thus L invisible to cut marginal and marked pressure; actual k product = L∏ A_p, so all remaining distortion is EXTERIOR staple pressure ∏A_p. Directly replacing k by L changes original cyclic-object factor and is NOT a normalization identity for actual object vacuum denominator; only a conditional factorization/reduction. To progress for many small caps one must bound source-marked exterior response to these positive staple functions, e.g. connected correlations under actual μ, not claim private-link independence of the staples themselves. Their overlap and dependence on cut remain.

### Actual exterior staple log-score and linked-response target
For any positive cap k on SU(2), with ratio of pointwise max/min ≤1+δ_cap, define A(s)=E_{vMF,s}[k(Q)]. Differentiate the finite compact integral in staple vector s∈R⁴:
∇_s log A=E_{vMF tilted by k}[q]−E_{base vMF}[q], with q=(t,b) unit quaternion vector.
The optimal bounded-likelihood-tilt TV bound is (sqrt(1+δ_cap)−1)/(sqrt(1+δ_cap)+1)≤δ_cap/4 (can derive by maximizing two-point mass at likelihood endpoints). Hence norm of difference of expectations of a unit vector ≤2 TV≤δ_cap/2. This is uniform over all actual frozen staples, including zero.
In a nondegenerate Wilson lattice the staple in cap Q coordinates is βI plus five transported incident-plaquette staples. If an exterior raw link belongs to the other three cap boundary links, its unit-speed Lie derivative changes each of those five transformed staples by norm at most β, total≤5β. It cannot also occur with e in another ordinary plaquette (two distinct cube-geometry links cofacial at most once). If it occurs instead in one of the other incident plaquettes, only that staple changes, norm≤β. Otherwise derivative zero. Thus actual log A_p is local Lipschitz with derivative bounds 5βδ_cap/2 on cap boundary and βδ_cap/2 on other incident staple links. This is not a uniform mixing estimate for collective exterior response.

Assume as above all cap factors and all their selected-link incident ordinary Wilson plaquettes lie in source-free arc plus observed boundary (private selected links strictly exterior to source arc), so the integrated A_p exterior functions remain source-free. h=E[P|O] fixed. Let L=Σ_p log A_p and define interpolation μ_t proportional to e^{tL} μ, 0≤t≤1. At t=1 its cut marginal agrees exactly with reduction of actual original cap product, by private-link conditional integration; for intermediate t this is an auxiliary tilted law. Since L source-free, h unchanged for every t by arc independence. F_t=E_{μ_t} h². For F_0>0, finite compact positivity gives
d/dt log F_t = Cov_{μ_t}(h²,L)/F_t,
log(F_1/F_0)=∫_0^1 Cov_{μ_t}(h²,Σ log A_p)/F_t dt.
Equivalently marked minus unmarked expectation of actual exterior log-staple score. A sufficient linked bound is control of this integrated covariance sum uniformly through physical geometry and cutoff, not merely each local derivative small. At ordinary high-temperature Dobrushin scales this may follow from spatial mixing, but the target β≈1.5–2.5 / physical shear is precisely the difficult neutral response; no such bound supplied. This reduction keeps actual pressure normalization and explicit sign, avoiding an unjustified finite-energy independence step.
