# Actual cap vector / bilinear seam wave, relative Markov forecast, and exact signed cancellation
December 23, 2026. Restricted positive Wilson smooth-block networks and positive occupied-label polymer library. Explicit elementary and gauge-covariant/vector-bilinear sources, true conditional seam norms, and signed-source cancellation. The concrete #64 registered stencil remains unavailable; none of the sources below is identified with it or with a full continuum shear. No full Wilson continuum claim.

## 1. Geometry, coupling range and positivity

For the physical seam wave use genuine smooth cubical subcomplexes (not conditional signed dense interiors). A connected orientable disk of A unit Wilson plaquettes has simple elementary square boundary C, all private links valence≤2, private links disjoint from other blocks. Independent Haar integration of interior and normalized face weights k(g)=exp(β Re g)/zβ gives
D_A(u)=Σ_{d≥1} d r_{d−1}(β)^A χ_d(u), u oriented boundary holonomy,
where χ_d means character of DIMENSION d (χ_2 is fundamental, χ_3 adjoint), r_n=I_{n+1}/I_1. Thus D_A is central convolution of A normalized positive k's and ∫D_A=1. Marked plaquette p can lie anywhere in the disk for scalar source; for vector source choose p incident to a boundary edge with at least one private raw edge (ordinary disk A≥2, e.g. cube disk A=5). All marks use uniform β∈[1,1.12] for simplicity. The actual positive seam marginal μ may include other disjoint-private smooth blocks and the prior positive dense log perturbation depending only on seams (no effect on private disk conditionals).

Uniform density comparison: gauge-fix the chosen seam square so all but one boundary link equal identity, remaining one is its holonomy u. Each smooth block incident to seam has exactly one face incident to that boundary raw link. Changing u→u' therefore changes its unnormalized integrated factor by ratio at most exp(2β_max), because one plaquette weight changes by that bound pointwise; integrate positive private variables. At most six smooth blocks incident along a seam link. Other factors independent of u cancel in the comparison, and positive dense log terms contribute ratio bounded by exp(2 Σ_{C in scope u}||Φ_C||∞)≤e under earlier tiny root log bound. Integrating outside seam variables preserves these bounds. Consequently actual μ relative to Haar has density between κ=e^(−12β_max−1) and κ^(−1). If a specified source disk factor D_A is excluded from other factors, at most five remaining smooth incident blocks, so μ relative to ν_A=D_A Haar has density between κ_1=e^(−10β_max−1) and κ_1^(−1). If network has arbitrary externally imposed unary fields instead of the specified bounded Wilson factors/log perturbation, these uniform density lower bounds need not hold; the conditional channel contraction below is separately uniform even under arbitrary positive side fields.

## 2. Exact elementary scalar cap wave and nonzero near conditional norm

With source w_p=Re U_p, differentiate the disk's integrated normalized face weight at plaquette p holding other β fixed. The normalized character derivative gives
E[w_p | u] = r_1(β)+f_A(u),
f_A=G_A/D_A,
G_A(u)=Σ_{d≥2} d r'_{d−1}(β) r_{d−1}(β)^{A−1} χ_d(u).
No finite representation truncation. Under reference ν_A=D_A Haar, E f_A=∫G_A=0. Orthogonality gives E_{ν_A}(f_A χ_2)=2 r'_1 r_1^{A−1}. Since |χ_2|≤2, Cauchy–Schwarz implies
Var_{ν_A}(f_A) ≥ (r'_1 r_1^{A−1})².
For actual seam law μ≥κ_1 ν_A, variance is min over constant c of E|f_A−c|², hence the centered near forecast h(u)=E[w_p−E w_p|u] satisfies
||h||²_{L²μ} ≥ κ_1 (r'_1 r_1^{A−1})².
This is the true conditional forecast on raw seam sigma algebra reduced to its holonomy by gauge invariance, not just source variance. It remains strictly nonzero even if A large and cap signal exponentially tiny.

Uniform upper scale is also easy. Let ρ=.267 bound r1; r_n≤r1^n, |r_n'|≤2. For A≥2,
||G_A||∞ ≤2 r1^{A−1} Σ_{d≥2} d² ρ^(d−2) <18 r1^{A−1}.
D_A≥e^(−2β_max) because convolution of positive normalized k cannot lower last factor's minimum. Also r1'=Var_{kβ}(Re u)≥e^(−2β_max)/4 by Haar density lower and Haar variance1/4. Hence f_A sup, and therefore centered norm, ≤72e^(4β_max) r1' r1^{A−1}. At A=1 source directly w_p, bounded f_A=w−r1, giving the same loose upper scale. These constants are independent of A and volume, at stated β. General inhomogeneous disk has product of the other r1 factors instead of r1^{A−1}; not needed here.

## 3. Actual vector cap wave by boundary derivative and gauge root

Represent SU(2) by unit quaternions u=w+b with b=Im u∈R³, unit tangent generators e_a (imaginary coordinate units). Choose a seam edge and its initial vertex as the common root. Orient boundary loop C and marked adjacent plaquette p so they both START at this root and traverse that oriented raw boundary edge first. The orientation of individual face may be chosen independently because Wilson Re invariant under inversion; for vector b_p use this specified orientation. Vary only that boundary raw link by left multiplication exp(t e_a), leaving all other raw boundary links fixed. Then BOTH based loop holonomies U_C,u_p are left-multiplied by exp(t e_a); derivative of Re U_p is −(b_p)_a. This boundary link belongs to exactly one face in the disk, p, because it is a smooth boundary edge. Differentiating the integrated positive normalized disk factor yields the exact vector identity
v_A(u):=E[b_p | raw boundary] = −β^{-1} ∇_L log D_A(u).
Here ∇_L component X_a is the derivative along exp(t e_a)u; no sign ambiguity under our orientation. Arbitrary raw boundary gauge transformations at root conjugate both based loop holonomies and vector transforms adjointly, so identity gauge-covariant. Gauge-fixing the other boundary edges is not needed for this derivative; it merely exhibits D_A as function of u. The seam law μ is class-invariant (all surrounding factors gauge invariant), hence vector mean zero by conjugation. This is a covariant vector forecast, not itself a gauge-invariant scalar observable.

Under ν_A=D_A Haar, integration by parts for Haar left derivatives gives exact nonzero vector detector overlap:
E_{ν_A}[v_A·b_C] = −β^{-1} Σ_a ∫(X_a D_A)(Im u)_a 
= β^{-1} Σ_a ∫D_A X_a (Im u)_a
= (3/β) E_{ν_A} Re u = 3 r1^A/β.
Indeed X_a(Im u)_a=Re u by quaternion multiplication; r1^A follows from character orthogonality. Since ||b_C||≤1, ||v_A||_{L²ν_A}≥3 r1^A/β, and actual μ≥κ_1ν_A transfers lower bound with sqrt κ_1. Exact scale, no assumption of an independent near detector. This is nonzero overlap, not solely nonzero numerator after a vacuous normalization.

## 4. Gauge-invariant offdiagonal-style bilinear cap source and quantitative centered norm

Take two smooth disks of areas A,B sharing exactly the SAME raw boundary seam links, disjoint private interiors, both marked adjacent to same oriented seam edge with above root convention. This is actual feasible geometry e.g. two cubical disks obtained by extruding an elementary square along distinct normal directions; each A=B=5 for one-cell cube cap. Given all seams, private interiors conditionally independent even if seam network has other interactions, because only seam factors couple them. Source S=b_p·b_q is gauge invariant at common root. Its near conditional mean
g(u)=v_A(u)·v_B(u)= β^{-2}∇_L log D_A · ∇_L log D_B
(or β_Aβ_B inverse if distinct uniform disk couplings). This is a genuine bilinear color flux source, not #64's actual sum of registered clover products.

Quantify uniformly for A,B≥5, β∈[1,1.12]. Put x=r1^A≤ρ^A. Fundamental χ_2=2 Re u, left gradient −2 Im u. Character gradient norm ||∇χ_d||≤d(d−1): any unit infinitesimal generator in irrep dimension d has operator norm d−1, trace bound d times op norm, and supremum over unit directions gives gradient norm. Thus
D_A=1+4x Re u+R_0,  ||D_A−1||∞≤5x,
∇D_A=−4x Im u+R_1, ||R_1||∞≤22 x²,
for A≥3 (x≤.267³<.0191). Proof by geometric tails: Σ_{d≥3} d² x^{d−2} ≤9x/(1−(4/3)²x)<1, and Σ_{d≥3}d²(d−1)x^{d−3}≤18/(1−(8/3)x)<22; use r_{d−1}^A≤x^{d−1}. All constants safe rational. Define z_A=β v_A/(4x). Then
||z_A−Im u||∞ ≤ (5+22/4)x/(1−5x) <12x.
For A,B≥5, x_A,x_B≤.267^5, so
|| z_A·z_B−|Im u|² ||∞ ≤12(x_A+x_B)+144x_Ax_B<.034.
Under Haar S³, E w²=1/4,E w⁴=1/8, so centered L² norm of |Im u|²=1/4. Centering projection is contractive in L²(Haar), hence centered norm of normalized bilinear z_A·z_B is at least .25−.034>.2. Its leading term is (3−χ_3(u))/4 (χ_3 ADJOINT dimension3, or highest-weight-index χ_2 in the alternative convention). In particular the exact overlap with centered adjoint character under Haar is nonzero: E_Haar |b|² χ_3=−1/4 by character orthogonality, and error ≤.034 E|χ_3|≤.034, since ||χ_3||₂=1. The actual seam law need not be Haar; we use uniform lower density rather than claiming exact orthogonality there.

Thus the actual centered near forecast of S satisfies
||E[S−E S|u]||_{L²μ} ≥ .2 sqrt(κ) · 16 r1^{A+B}/β²,
and upper norm ≤(1+12ρ^5)^2 ·16r1^{A+B}/β². This is a quantitative scale for a real gauge-invariant bilinear cap signal after centering, with a detector that cannot vanish by pure spectral rarity in this explicit geometry. All constants uniform in A,B and volume under stated positive surrounding factors. It does not identify registered shear or extend to arbitrary mixed signed combinations.

## 5. True relative near/far norm loss at an actual Markov separator

Suppose the source disk or pair of disks attaches at seam u_0, and the next seams u_1,…,u_n form a smooth annular chain that is an ACTUAL separator: all other interactions lie in branches attached at individual chain seams (integrate to unary side fields), or other components that do not bypass the indicated cuts. No long-range dense log factor crosses the separator behind the chain. Then chain law is product of positive unary fields and pair kernels K_{A_i}(u_{i−1},u_i)=Σ_d r_{d−1}^{A_i}χ_d(u_{i−1})χ_d(u_i), with full genuine normalization. Off-chain/private variables on source side are conditionally independent of later seams given near u_0. Hence for centered source h=E[S−E S|u_0], far forecast equals the successive conditional expectation of h along this chain; no extra initial normalization prefactor.

Uniform one-step L² contraction follows from actual normalized joint marginal of adjacent seams. Integrate past/future sides into positive reference probabilities p(dx),q(dy); joint has density K(x,y)/Z relative to p×q. If |K−1|≤ε, its density relative to product of its OWN marginals is ≥α=((1−ε)/(1+ε))², because K,Z≥1−ε and its two unnormalized marginal factors ≤1+ε. Therefore each conditional channel decomposes as α independent redraw from the correct target marginal plus (1−α) another Markov channel having those same source/target marginals. On centered L², independent redraw vanishes and the residual channel norm≤1 by Jensen. Both directions satisfy contraction≤1−α, independently of all side fields and source amplitude. At β≤1.12 and annulus area≥4,
ε≤Σ_{d≥2}d² ρ^{4(d−1)}<.021
(first term4ρ⁴, ratio≤(3/2)²ρ⁴; exact geometric comparison). Thus 1−α<.081. Consecutive steps yield true source-relative forecast contraction
||E[S−E S|u_n]||² / ||E[S−E S|u_0]||² ≤ (.081)^{2n}
whenever near norm nonzero (as established for scalar and bilinear cap sources). This is a genuine restricted physical source-relative decay statement, not merely an absolute covariance bound. Yet it depends on ACTUAL separator/no bypass geometry. Prior dense hybrid seam influence alone does not guarantee this Markov property when long log factors cross cuts. And β bounded here, no weak-coupling refinement or physical continuum claim.

## 6. Exact signed source capture obstruction on actual Wilson seam geometry

Four identical five-face cube disks sharing one elementary square seam are feasible in 4D by extruding that square along ±e3,±e4 and omitting common cap. Their private interiors independent given raw seam; choose marked faces p_i adjacent to same oriented seam edge, with common root as above. Let
S_− = b_1·b_2 − b_3·b_4.
Both conditional bilinear means equal |v_5(u)|², so E[S_−|raw seam]=0 IDENTICALLY for every seam data and any surrounding seam-only weighting. This is exact signed cancellation, despite nonzero local norm.

Indeed in each disk choose a private raw link belonging to its marked face. Given all other links of that disk and seams, its conditional positive Wilson density relative Haar is ≥e^(−4β), since it affects at most two plaquettes and each action variation range≤2β. Under Haar, imaginary part of the marked based plaquette holonomy has covariance I_3/4: multiplication/inversion of the chosen Haar link by fixed quaternions preserves Haar. By variance-as-minimum-over-constant, conditional covariance matrix of b_i is ≥c I_3, c=(1/4)e^(−4β). Taking conditional mixture given seam preserves this lower bound by variance decomposition. For conditionally independent vectors X,Y in a pair, Var(X·Y | seam)≥E[Y^T Cov(X|seam)Y | seam]≥c E|Y|²≥3c². Both pairs conditionally independent, hence Var(S_−|seam)≥6c² and unconditional norm²≥6c². Likewise scalar difference of equal-area identical disk plaquette w_p−w_q has zero seam forecast yet variance≥2c. This falsifies universal transfer/capture claims based on merely nonzero microscopic norm or elementary cap waves, even for a gauge-invariant signed bilinear. It is NOT a proof the registered #64 source has this cancellation: its concrete stencil coefficients remain unavailable, and reflection/shear structure must be analyzed directly. This diagnostic is why a scalar source test or absolute covariance decay cannot automatically establish the intended signed source contraction.

## 7. Distinct positive occupied-label polymer score (not physical field)

For completeness, the audited positive all-label smooth/branched rod polymer library also has exact label-score formulas. On a compatible labeled-polymer configuration, let X_p=1_{p occupied} (r'_{d_p−1}/r_{d_p−1})(β_p). Label weights include actual nonnegative seam invariant multiplicities, independent of coupling. Then ∂_p log Z_lib=E X_p, and for distinct p,q, ∂_p∂_q log Z_lib=Cov(X_p,X_q) exactly, since logarithmic spectral weight factorizes by face; same-face includes contact derivative of the score. This is an observable of the positive occupied-label gas, not a microscopic Wilson plaquette variable. The earlier area-tilted marked linked bounds control this covariance.

If p lies on an admitted unit-cube rod surface, its score variance is uniformly nonzero at β≥1. Occupancy probability π_p≤Σ_{γ contains p}wγ<.034 by positive hard-core deletion ratio and rooted activity bound. For a particular such cube γ, P(γ present)=wγ Z_compatible/Z≥wγ exp(−Σ_{η incompatible γ}wη) by sequential inclusion and positivity, ≥4(.24)^6 exp(−.07·6) using the fundamental sphere term and area criterion. Occupied score≥1/1.12−.267>.6 from r'_n/r_n≥n/β−r1. Thus Var(X_p)≥.36 π_p(1−π_p)>10^(-4). This provides a relative-to-local-variance normalization for elementary score covariance at such physical positions, but is NOT a lower bound on a seam forecast of that score and has no direct microscopic-source interpretation. No assertion for p orientation where no small admitted motif exists unless separately supply it.

## 8. Remaining source gap

Elementary scalar and actual gauge-covariant/bilinear cap sources now have explicit lower/upper near norms and source-relative Markov separator contraction in a genuine restricted Wilson network. The symmetric signed-pair counterexample shows precisely why those results cannot be substituted for the full registered shear without a source matching/capture theorem. The positive occupied-label score response is a distinct exact observable and must not be conflated with microscopic plaquette or cut covariance. Arbitrary long-range dense hyperedges can bypass separators, and β≤1.12 lattice-unit estimates do not address weak-coupling continuum refinement. No #64 identification, no full Wilson gap, no PR.
