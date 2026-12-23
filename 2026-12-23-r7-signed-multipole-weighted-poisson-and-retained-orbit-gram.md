**Corrected after independent audit:** active-only contact has squared scale S_contact=β^-2 L^-6 M_L² (temporal difference β^-2 b² L^-8 M_L²). The smaller calibrated projected source reference S_ref may be β^-2 L^-8 M_L² (difference β^-2 b² L^-10 M_L²); do not identify them. Full-gradient compensated component is separate and retains its outer baseline.
# Signed stencil multipole matching and exact retained-orbit Gram
Extends weighted-poisson-retained-contact-microscopic-running-gram.md. All actual bounds original Wilson first RG step under previous geometric/gauge assumptions; no concrete registered #64 coefficient specialization or physical continuum claim.

## 1. Signed finite-anchor smearing without an ℓ1 coefficient loss
Let fixed distinct translation anchors r_j∈Z⁴, j=1,…,m, and real signed coefficients c_j arbitrary, possibly mesh/β dependent. Shift all anchors by common integer vector if desired, placing coordinates nonnegative, and translate final weights back. Define
M_L(c)²=Σ_{|α|≤m−1} L^{−2|α|} |Σ_j c_j r_j^α|².
A common anchor shift changes this weighted norm by constants depending fixed shift and m, uniformly L≥1, by binomial expansion and triangular inverse. This is the same finite-anchor multipole norm used in prior signed-stencil low-band Gram note.

Take probability weights w_L on fine sites, compact support O(L), with discrete derivative ℓ1 bounds ||Δ^α w_L||₁≤C_α L^{−|α|} up to fixed order D=max_j |r_j|₁ after common shift. This holds for sampled smooth compact bump w_L(x)=g(x/L)/Σg on a sufficiently large nonwrapped lattice, g fixed nonnegative nonzero C^D: repeated finite-difference integral representation gives pointwise O(L^{−|α|}) before normalization; O(L⁴) sites and normalization ≥c L⁴. It also holds for J-fold uniform-box probability convolution if J≥D, by assigning each derivative to a separate uniform factor (||Δ_i u_L||₁=2/L). For fixed bump L small adjust constants. The condition is NOT guaranteed for arbitrary signed stencil with pinned J≥4 only.

Translation convention choose τ_r w(x)=w(x−r), Δ_i=τ_{e_i}−I. Exact finite polynomial identity
Σ_j c_j τ_{r_j} w_L = Σ_{α} b_α Δ^α w_L,
b_α=Σ_j c_j ∏_i binom(r_{ji},α_i).
For |α|≤m−1, the binomial product polynomial degree ≤|α|, so L^{−|α|}|b_α|≤C M_L(c). For |α|>m−1, the monomial evaluation matrix through degree m−1 spans R^m: at each anchor j construct Lagrange polynomial Π_{k≠j} ℓ_{jk}(r) with affine linear ℓ_{jk}(r_j)=1 and ℓ_{jk}(r_k)=0. Thus |c_j|≤C L^{m−1} M_L(c), and L^{−|α|}|b_α|≤C M_L. Sum finitely many α to obtain
||Σ c_j τ_{r_j} w_L||₁ ≤ C M_L(c).
Uniform in all signed coefficients, including exact cancellations at low moments. For an additional temporal difference b≤L of the same smeared family, derivative order one more gives ||(τ_{be0}−I)Δ^α w_L||₁ ≤ b||Δ_0Δ^α w_L||₁≤C (b/L)L^{−|α|}. Hence combined ℓ1 ≤C (b/L) M_L. Requires derivative bounds through D+1; b lattice steps, not fixed physical b when L microscopic.

For source P_c=Σ_x (Σ_j c_j τ_{r_j}w_L)(x) p_x, prior actual masked weighted-Poisson theorem yields
|| E_K[P_c−E_I P_c |V] ||² ≤ C β^-2 L^-6 M_L(c)²,
or C β^-2 b² L^-8 M_L(c)² with additional translated difference. Finite-color retained sum also bounded with m_masks fixed. The signed multipole factors match, but the active-contact bound is L² larger than the smaller microscopic Gram. Multiple fixed local invariant shapes p_{λ,x} each with fixed coefficients across their translation orbits: use W_λ bound and finite-dimensional Cauchy, replacing M_L² by Σ_λ M_L(c_λ)² with constant number shapes. An arbitrary fixed local gauge-invariant polynomial can be expressed as finite sum of individually invariant local terms by gauge-Haar projection of original basis terms; subtract each flat value (constant contributes zero to conditional correction), ensuring local L² β^-2. However a mesh-dependent family requires uniform fixed dictionaries and supports and actual translation/temporal weight mapping; abstract #64 field names do not establish these.

### Limitation with too few box smoothings
Derivative order beyond J of J-box convolution need not have L^{-k} ℓ1. In one dimension, Δ^J u_L^{*J}=(δ_0−δ_L)^{*J}/L^J up to translation/sign (centered box immaterial). For any fixed k>J and L>k, applying Δ^{k−J} gives disjoint clusters at multiples of L and exact ℓ1=2^k L^{-J}. Take anchor coefficients of Δ^k, m=k+1, moments through k−1 zero and moment k fixed; M_L≈L^{-k}. Thus requested ℓ1 bound C M_L fails for this bump, ratio L^{k−J}. Higher smoothness or actual cancellation mechanism needed. This is a sharp weight-envelope obstruction, not failure of physical forecast itself.

## 2. Loewner contact frame and no automatic lower
For a finite coefficient dictionary, c↦r_c=E_K[P_c−E_I P_c|V] linear. Above is matrix quadratic-form estimate R*R≤C β^-2 L^-6 M (where c^T M c=M_L(c)², with temporal difference factor if applicable). Finite color sum likewise. The exact effective source is h_c=a_c+r_c with a_c=E_K[E_I P_c|V]; covariance Gram =A*A+R*R+A*R+R*A. Bounded R at the corrected contact scale does NOT prove h_c lower even if baseline A has lower (could cancel). The following retained-orbit structure gives a precise sufficient alternative.

## 3. Physical inactive-orbit joint forecast: orthogonal retention
Let O be the gauge orbit of the entire inactive edge configuration U_{I^c}, a compact quotient of that graph's link coordinates under vertex gauge transformations. Let A=E[P|U_{I^c}]=E_I P, f=P−A. Gauge invariance of P and conditional Wilson law gives A an invariant function of U_{I^c}, hence measurable w.r.t O. E[f|O]=0 by tower. Let V denote coarse physical gauge orbit. Joint observations (O,V) use separately invariant orbit data, NOT relative open gauge matching. The exact joint forecast H=E[P|O,V] splits as
H=A+R, R=E[f|O,V], E[R|O]=0.
Therefore ||H||²=||A||²+||R||² exactly, including cross-covariance Gram for source families.

The same weighted Poisson surrogate bound for R holds: use output kernel (O(U), coarse physical V). O is deterministic and independent of active variations, so conditional integration by parts in I still works for test functions of O,V (regular conditional outer variables or bounded cylinder tests). Coarse gauge-averaged noise score derivative still annihilates endpoint gauge tangents because O orbit invariant. Original K equivariance ensures conditioning on O orbit and raw coarse V gives a coarse-gauge-invariant scalar forecast: for arbitrary coarse site gauge, realize it by a fine site gauge at coarse embedding; O orbit unchanged, joint law covariant. Thus gauge quotient loses no scalar signal. Surrogate modifies only coarse law, and TV over joint output ≤previous conditional TV, allowing same square-root-marginal comparison. Consequently ||R||²≤C β^-2 L^-6 M_L(c)² (and signed temporal factor). One cannot simply replace O orbit by raw outer links and use this proof: coarse endpoint gauge motion can become observable relative to fixed outer gauge frame, invalidating Fisher quotient.

## 4. Exact lower criterion from retention of baseline, without small contact
Actual coarse forecast h=E[P|V]=E[H|V] by tower. Set a=E[A|V], r=E[R|V], losses D_A=E Var(A|V), D_R=E Var(R|V). Orthogonality above gives
〈a,r〉=−〈A−a,R−r〉, so |〈a,r〉|≤√(D_A D_R).
Hence
||h||²≥||a||²+||r||²−2√(D_A D_R)
≥||A||²−D_A−2√(D_A D_R).
Since D_R≤||R||²≤C S_contact, S_contact=β^-2 L^-6 M_L(c)², the exact lower is ||h||²≥||A||²−D_A−2√(C S_contact D_A). If ||A||²≥c0 S_ref, D_A≤ε² S_ref and S_contact≤C_r S_ref uniformly, then h²≥(c0−ε²−2ε√(CC_r))S_ref. For the smaller matched Gram S_ref, C_r can grow like L²; then require correspondingly sharper D_A, not merely O(ε² S_ref). Matrix version holds coefficient-wise. D_A=inf_{g(V)} E[(A−g(V))²], any concrete invariant coarse polynomial approximant gives upper. When A is on genuinely retained physical cut, D_A=0 exact, no cancellation. General pinned coarse block does not retain all O orbit.

A finite toy demonstrates why bounded contact alone insufficient: independent fair bits A,R with V=A−R, O=A. E[R|O]=0 and joint (O,V) reveals R. E[A|V]=V/2, E[R|V]=−V/2, so h=E[A+R|V]=0 despite positive baseline and bounded R. This is only information geometry, not a Wilson counterexample. It shows the new D_A requirement cannot be removed by orthogonality prior to projection.

Next real target: identify concrete actual coarse polynomial approximant to masked mean A for local signed shear and certify D_A relative to microscopic signed running scale. Ordinary X2 mixing and full source L² bound do not establish D_A; later effective-law claims remain open.

## 5. Stronger concrete witness condition: retain the witness, not the whole masked baseline
The raw D_A condition in §4 may be too strong: raw smeared source variance can be ultraviolet O(β^-2 L^-4), while the smaller running reference S_ref is β^-2 L^-8 (the corrected active-contact upper is β^-2 L^-6). Example independent centered Gaussians X_x,Y_x variance β^-1 over N=L⁴ sites; A=N^-1ΣX_xY_x unaffected by mask, V=(mean X,mean Y). Then E[A|V]=mean X·mean Y, variance β^-2/N², but D_A=β^-2(1/N−1/N²), much larger than S_ref even though coarse forecast has correct scale (simple benchmark, not Wilson). Instead use a concrete gauge-invariant coarse witness g(V). With f=P−A and joint forecast R from §3,
E[f g]=E[R(g−E[g|O])],
hence |E[f g]|≤||R||·√D_g, D_g=E Var(g|O).
Thus for centered g,
||E[P|V]|| ≥ [|E[A g]|−√(C S_contact D_g)]_+ / ||g||.
If |E[A g]|≥c√S_ref||g|| and D_g≤ε²(S_ref/S_contact)||g||², retained correction lower survives whenever ε<c/√C. With the active-only bound S_contact/S_ref=O(L²) one needs D_g/||g||² smaller by that ratio; no matched claim. This is stronger than demanding small raw D_A in the appropriate regime. Also for a=E[A|V], R orthogonal to O implies cross ≤||R||√(EVar(a|O)) rather than √(D_A D_R).

## 6. Actual coarse witness conditional variance at the first microscopic step
Let g be a smooth bounded gauge-invariant function of a fixed number of coarse links in a compact coarse region (hence all relevant fine patches size O(L)). Use same independent fine mask I as source correction, bounded active union O(L⁴) fine links in g/source neighborhoods. Set κ=β penalty, z_a∼L^-3, z_b=2z_a, L≤β^{1/10−ε}, fixed J. Surrogate as preceding note, include all g-link endpoint patches in good event B^c, so all g-relevant predictions deterministic min/best there (even those unchanged because independent of active I). #36 gives μ(B) superpoly small. All active staples exterior good except B_staple probability O(L⁴e^-cβ), measured as before. Gauge equivariance makes E[g(V)|U_{I^c}] invariant under the outer graph gauge orbit, so EVar(g|O)=EVar(g|U_{I^c}) (same second moments too).

Write gbar(U)=E_{K'}[g(V)|U]. Law of total conditional variance:
D'_g=E Var_{K'}(g|U)+ E Var_μ(gbar(U)|U_{I^c}).
First term: on B^c output g-links independent translated vMF penalty noises around deterministic Q_e, gap ≥c(1+κ) by previous lemma. So conditional variance ≤C/(1+κ) E_{K'}[Σ_e |∇_{V_e}g|²|U]; on B bound by ||g||∞². This controls mixture branch randomness only by rare event, not by pretending deterministic.

Second term: conditional product mask gap ≥cβ on exterior B_staple^c gives ≤Cβ^-1 E Σ_{fine active e}|∇_e gbar|², and bad exterior term ≤||g||∞² μ(B_staple). On B^c gbar is deterministic predictor followed by noise averaging. As a function of centers Q, this convolution of g is coarse-gauge invariant by noise equivariance. Thus its derivative annihilates common endpoint gauge directions, exactly as predictor quotient in prior note. Derivative in any single fine link unit tangent on B^c needs no Ward zero-sum: path average ≤L^-3 (weighted starts count ≤L, w∞≤L^-4), route Hessian/variance remainder ≤C z_a L^-3/2≤C L^-9/2. Hence physical predictor ξ per affected coarse edge ≤C L^-3. Only O(L⁴) relevant fine links, fixed number coarse edges and 3 tangent directions per link. The operator Hilbert-Schmidt bound gives
Σ_{fine active e} |∇_e gbar|² ≤ C L^-2 Σ_{g coarse b} |∇_{Q_b} gbar|².
Differentiating the noise expectation with centers (fixed independent left noise Z, V_e=Z_e Q_e), isometries on each link and Jensen show Σ|∇_Q gbar|²≤E_{K'} Σ|∇_V g|². Gauge subtraction is applied to the expectation gbar, not to each fixed-noise realization; the latter need not annihilate center gauge directions.

On B use Cauchy-Schwarz score derivative |D_v gbar|²≤||g||∞² I_{K'}[v] up to harmless factor, previous uniform polynomial Fisher for single-link directions. Summing O(L⁴) directions yields poly(β,L,cutoffs) ||g||∞² μ(B), negligible in regime. If some active links outside relevant g patches, their derivative zero; no volume factor. Thus
D'_g ≤ C[(1+κ)^−1+(β L²)^−1] E_{μK'} Σ |∇_V g|² + poly(β,L) ||g||∞² [μ(B)+μ(B_staple)].
Original K vs surrogate differ only local B. Compare D_g=inf_{q(O)} E(g(V)−q(O))² with optimal bounded surrogate q (|q|≤||g||∞): conditional TV error ≤4||g||∞² μ(B), so D_g≤D'_g+4||g||∞² μ(B). Likewise replace gradient-moment under K' by K at cost ||Σ|∇g|²||∞ μ(B). Obtain actual first-step estimate
D_g ≤ C[(1+κ)^−1+(β L²)^−1] E_{μK} Σ |∇_V g|² + superpolynomial tail polynomial in ||g||∞,||∇g||∞,
for fixed support smooth g with polynomially bounded norms (can vary β). Not a derivative identity for discontinuous K. Constants depend J, fixed witness geometry and fixed kernel choices; no later effective law.

Combined witness test: If centered g has variance ≥inverse polynomial and normalized energy EΣ|∇g|²/(β||g||²) ≤C_g independent of L,β, then D_g/||g||²≤C C_g (penalty^-1 +L^-2)+negligible. Large enough penalty if allowed by the already chosen kernel and growing microscopic L make this small; no authority to change a registered kernel. Actual source overlap |E[A g]|≥c√S_ref||g|| and the normalized witness energy bound still need proof. For the smaller calibrated S_ref the noise bound must pay S_contact/S_ref=O(L²); fixed penalty alone need not suffice. A universal inequality E∇g²/(β Var g) independent of penalty isn't automatic when g variance is mostly penalty noise. This is a concrete actual first-step lower-certificate interface, avoiding an unrealistic raw baseline retention condition, not a continuum or even full low-window lower result.