# Relative high-spin Galerkin compression of finite-active-set weighted Wilson Poisson response

## Scope
Actual finite Wilson conditional law on a fixed set I of s private active raw links, all other links frozen. In marked contact application I=I_x is the independent-link mask portion of one local source stencil, so conditional law is product vMF, but the theorem below also allows adjacent selected links. β may grow. Source is the actual fixed polynomial local observable when supplied; no substitute assumed. Target is relative accuracy of conditional weighted Poisson energy/covariance and retained smooth surrogate contact, not mass gap. This construction is stronger than absolute high-tail control: it approximates inverse response uniformly relative to its own possibly tiny energy with an explicit finite trial space, provided forcing has fixed finite active-word PW band. No global Poincare.

## 1. Conditional setting and weighted high block

Use product Haar H on active raw SU2 links. Let ρ be normalized strictly positive conditional Wilson density e^{βW}/Z, W sum of affected normalized Re plaquettes, each raw link force norm ≤6. Let positive weights w_e fixed under active-link variation (may depend on frozen exterior), 0<w_min≤w_e≤w_max finite; marked application w_e=1. Define Δ_w=Σ_e w_e Δ_e, Γ_w(u,v)=Σ_e w_e ∇_e u·∇_e v, D_w u=Γ_w(W,u), L_w=Δ_w+βD_w and A=−L_w. This is conditional symmetric positive generator in ρH, energy inner product E(u,v)=E_ρ Γ_w(u,v), constants kernel. Centered forcing f=p−E_ρ p with p polynomial in active variables finite PW degree; subtracting mean only adds constant harmonic. Let exact u solve A u=f conditional mean zero, or choose Haar-mean-zero representative (energy unchanged). Exists uniquely modulo constants by compact elliptic weighted problem at each frozen exterior. In marked sign convention φ=−u solves L φ=f.

Joint PW harmonic degree k=(k_e), Casimir Λ_w(k)=Σ_e w_e k_e(k_e+2). Let broad high projection Q be ||k||₂≥K, P_L=I−Q, low finite harmonics. Choose K above the actual forcing active-word degree norm, so Q f=0; this is possible for fixed polynomial source independent β. High eigenvalue Λ_w≥w_min K². Write B=6β√(Σ_e w_e), κ_K=√w_min K. Weighted Haar gradient identity gives
||sqrt(w)∇Δ_w^-1 y||_H ≤ κ_K^-1 ||y||_H for high y.
Pointwise |βD_w v| ≤ B ||sqrt(w)∇v||, hence high operator
T=β Q D_w Δ_w^-1 Q
has Haar L² norm ≤q=B/κ_K. Choose K≥2B/√w_min (strict if desired), so q≤1/2. All bounds uniform in actual frozen staples. Alternatively define Q by weighted Casimir threshold; using unweighted degree threshold keeps trial low dimension uniform if exterior weights vary.

## 2. Relative energy approximation using high-corrected low trial space

Split exact u=u_L+u_H by Haar degrees, low part Haar mean zero. Since Qf=0 and Δ_w diagonal,
y_H=Δ_w u_H solves (I+T)y_H=−β Q D_w u_L=:r.
Thus exact high part recovered by high Neumann inverse. For m≥0 define linear correction map on low:
S_m(v)=v+Δ_w^-1 Σ_{j=0}^m (−T)^j (−β Q D_w v).
For low polynomial v this is finite PW polynomial on active links. If weights fixed constants, coefficients are polynomial in exterior staple entries (harmonic projections finite linear maps, Δ eigenvalues constant, W polynomial); if weights depend on exterior, coefficients rational/continuous under uniform positive weight bounds. The correction lies purely high, so map injective on low modulo constants. Trial space V_m=range S_m on nonconstant low harmonics. For exact u_L,
||sqrt(w)∇(u−S_m u_L)||_H
≤κ_K^-1 q^{m+1}/(1−q) ||r||_H
≤q^{m+2}/(1−q) ||sqrt(w)∇u_L||_H
≤q^{m+2}/(1−q) ||sqrt(w)∇u||_H.
Last inequality uses Haar orthogonality of low/high gradients under Δ_w (not weighted orthogonality). Conditional density ratio ρ_max/ρ_min≤exp(12β s) by sequential variation of s raw links, so energy conversion gives
||u−S_m u_L||_E ≤ δ_m ||u||_E,
δ_m = sqrt(ρ_max/ρ_min) q^{m+2}/(1−q) ≤ e^{6βs} q^{m+2}/(1−q).
This is RELATIVE to exact inverse energy, with no lower source normalization, and valid simultaneously for all forcing polynomials in the chosen low active band. If f=0, u=0 and error zero. A conditional Galerkin solve u_m∈V_m defined by E(u_m,v)=⟨f,v⟩_ρ for all trial v is the energy-orthogonal projection of u; best approximation yields same relative error. All constants independent transverse width for fixed active s, though K=O(β√s) and m=O(βs+log(1/δ)) may grow, and trial dimension can be enormous. For q≤1/2 one may choose m≥ceil((6βs+log(1/δ))/log 2) (conservative) to guarantee prescribed δ.

For several low-band forcings s_i, exact inverse covariance C_{ij}=⟨s_i,A^-1 s_j⟩_ρ=E(u_i,u_j). Galerkin C^m=E(u_{i,m},u_{j,m}) satisfies PSD error C−C^m=E(u_i−u_{i,m},u_j−u_{j,m}); relative inequality for every linear combo gives
(1−δ_m²) C ≼ C^m ≼ C.
In particular mixed error |C_ij−C^m_ij|≤δ_m²√(C_ii C_jj). These are conditional pointwise exterior estimates, so any positive exterior averaging preserves the matrix inequalities. No calibration lower on source needed to preserve its own covariance to relative precision. Actual covariance may still be zero or carry no physical signal.

## 3. Fully polynomial exterior coefficient approximation with relative source control

The conditional Galerkin inverse coefficients are generally not polynomial in exterior, though active trial functions are finite polynomial. For ordinary polynomial-control dictionaries one can additionally approximate them uniformly in exterior without losing relative energy, at finite β and fixed s. Here use fixed constant weights as in marked application.

Choose a finite orthonormal Haar nonconstant source band basis p_α containing all actual active harmonics of local p. Write p=c_0(exterior)+Σ c_α(exterior)p_α, coefficients polynomial for actual polynomial p. Then f=Σ c_α(p_α−E_ρp_α); constant term irrelevant. Choose orthonormal Haar nonconstant low harmonic basis l_i and trial ψ_i=S_m l_i. Their active/exterior dependence polynomial, finite stencil+staples. Conditional energy matrix M_ij=E(ψ_i,ψ_j), RHS B_iα=Cov_ρ(ψ_i,p_α); u_m=Σ (M^-1 B c)_i ψ_i. Because trial low component is Σ x_i l_i and high orthogonal in Haar gradients,
M≽ρ_min λ_1 I, λ_1=3 min w>0.
Also ||∇_w S_m v||_H ≤ (1−q)^−1 ||∇_w v||_H by summing high series norm and triangle; hence M≼ M_0 I for M_0=ρ_max Λ_L,max/(1−q)², finite uniform in exterior. Density bounds ρ_min≥e^{-12βs}, ρ_max≤e^{12βs} valid.

Energy lower of true solution in terms of nonconstant source coefficients c is uniform:
||f||²_ρ≥ρ_min||c||² (conditional variance ≥ density lower times Haar variance),
E(f,f)≤ρ_max Λ_src,max ||c||².
By energy Cauchy or spectral arithmetic,
||u||_E²=⟨f,A^-1 f⟩ ≥ ||f||_ρ^4/E(f,f) ≥ [ρ_min²/(ρ_max Λ_src,max)] ||c||².
For c=0 forcing zero and all constructions zero; source band nonconstant Λ_src,max>0 assumed in nontrivial case.

The finite moment entries M,B are continuous functions of finitely many exterior raw staples on compact sets; polynomial approximants can be constructed explicitly. Expand shifted exp βW in active Haar integral by Taylor with uniform remainder, each polynomial Haar integral exact; normalize by Z, approximate its reciprocal by geometric series on its uniform positive compact interval; this also handles covariance product of means. For M^-1, first approximate M polynomially to spectral error <(ρ_min λ_1)/2, then use finite matrix Neumann series with fixed upper scale C≥2M_0; I−M_approx/C has norm strictly <1 uniformly. Thus M^-1 B has arbitrarily accurate uniform polynomial matrix approximants A_poly in exterior raw components. This is constructive, though degree/precision may be large and no efficiency claim. If ||A_poly−M^-1B||op≤ε_mat uniformly, set u_poly=Σ (A_poly c)_i ψ_i. Then
||u_poly−u_m||_E ≤√M_0 ε_mat ||c|| ≤ ε_mat√(M_0 ρ_max Λ_src,max)/ρ_min ||u||_E.
So choose ε_mat≤δ'ρ_min/√(M_0 ρ_max Λ_src,max) to achieve extra relative energy δ'. In particular no division by the actual possibly tiny f or u values. The resulting u_poly is fully polynomial in all raw active/exterior local variables, and L_w u_poly is an exact conditional-zero polynomial control. Gauge/source symmetry can be restored by Haar/finite symmetry averaging of the construction, provided active mask family and trial subspace transformed accordingly; since exact u transforms covariantly and energy invariant, averaging does not increase error. No gauge averaging assumed to fix a coefficient not proved invariant.

For non-Galerkin polynomial approximation v_i=u_poly,i, use variational covariance
C^poly_ij=⟨s_i,v_j⟩_ρ+⟨s_j,v_i⟩_ρ−E(v_i,v_j)
(real sources; complex use Hermitian conjugates).
Exact C−C^poly=E(u_i−v_i,u_j−v_j) by weak equation. Since linear approximation map works simultaneously for all source combos, (1−(δ_m+δ')²)C≼C^poly≼C. The raw energy E(v_i,v_j) itself does not necessarily have this one-sided PSD ordering; variational form is the right squared relative error statement.

## 4. Application to retained microscopic contact in original Wilson law

Marked weighted Poisson contact result: I_x independent mask portion of fixed local source p_x, conditional f_x=p_x−E_I p_x, φ_x solves L φ_x=f_x. Source p_x abstract actual registered coefficients if supplied, local fixed polynomial with bounded sup and E p_x²≤Cβ^-2. Marked theorem proves E||v_x||_1²≤Cβ^-3 for v_x=∇φ_x by actual good-staple event and conditional vMF gap; near/source physical scale not established. Smooth localized surrogate K' of actual coarse block kernel has a global Fisher bound poly_J(L,β)||v||_1² on every chart, and on good charts the corrected active-only β/L^6 bound (full-gradient compensated case separately gives β/L^8). For smeared weights w_x, W1=Σ|w_x|, exact retained contact identity on K' is E_{K'}[P−E_I P|V]=−E_{μK'} Γ_I(log K',Σ w_x φ_x)|V. Actual K comparison for original bounded f via bad-chart mass established separately in marked note.

Apply relative energy approximant φ̃_x=−u_poly,x (or Galerkin if exterior analytic coefficients allowed) with δ_total=δ_m+δ'. Conditional per-exterior energy error ≤δ_total² true, hence
E||∇(φ_x−φ̃_x)||_1² ≤ s δ_total² E||∇φ_x||_2² ≤ C δ_total² β^-3
for fixed local s. Conditional Jensen and Fisher Minkowski on surrogate give L²(V) norm contact approximation error
|| E_{μK'} Γ_I(log K',Σ w_x(φ_x−φ̃_x)) |V ||_2
≤ C W1 δ_total β^-3/2 [poly_J(L,β)]^{1/2}.
Here tangent block fields extended zero outside I_x. This uses GLOBAL Fisher bound and integrated relative energy, so no separate fourth-moment approximation error or bad-chart division required. In microscopic window L≤β^{1/220}, poly degree fixed, choose δ_total=β^-M with M sufficiently large to make error negligible against retained running scale W1 β^-1 L^-4. For translated difference same W1≤C b/L when b≤L, carries through exactly by linearity. No implicit extrapolation to fixed physical separation b~a^-1.

Equivalently the surrogate conditional norm of residual f_x−L φ̃_x is controlled by same score, by exact weighted IBP. Energy approximation alone does NOT guarantee small raw L² residual or small sup of L φ̃_x. Thus one must not use old bad-chart TV comparison to replace f by this possibly huge polynomial control directly under nonsmooth actual K without additional sup norm bound. Instead compare actual E_K[f] with E_K'[f] using original bounded f as in marked theorem, then approximate the exact surrogate contact via relative gradient as above. This preserves running scale and small source-relative inverse covariance with explicit finite polynomial trial. It does not prove sign/matching of entire effective source E_I P, actual physical low-window lower, or arbitrary accepted registered coefficients.

## Next test
Actual accepted source coefficient vector still abstract. For supplied p_x, instantiate finite active harmonic basis, polynomial trial and exact conditional local Gram inverse; couple with marked block Fisher and temporal calibrated microscopic projection to check the source-relative running margin. The high-spin approximation can be made arbitrarily small relative to local inverse energy, but the genuine collective infrared source remains unresolved. No continuum mass gap.


## 5. Extension to the corrected FULL-gradient contact: C¹ exterior compression

The preceding relative energy theorem controls active gradient only. Independent audit identified that active gradient extended zero is not generally a covariant Ward tangent. Marked's corrected decomposition retains inactive generator compensator and bounds full local gradient contact D=L_Jφ (J all local support incl inactive staple shell). To approximate that FULL contact one needs an additional exterior derivative estimate. Here is a fixed-active-set constructive approximation; it supplies absolute superpolynomial full-gradient precision at β≥1, not a relative full-energy theorem. Use constant weights w_e=1 as in corrected contact, fixed local source polynomial with bounded derivatives. Take K=O_s(1+β) above source band and ≥12β√s, q≤1/2; all spaces and harmonic projections independent of exterior at each β. Marked's verified parameter differentiation gives uniform conditional active gradient L4 of u and T_o u (inactive left derivative) at most polynomial β (their bounds C√β and C(1+β)^2 respectively). Use conditional density lower to convert to Haar L², at cost ≤exp(Cβs). For this section u initially Haar-mean-zero representative; active gradients and their outer derivatives unaffected by changing exterior-dependent constants.

### Tail derivatives for exact low part and Galerkin correction

Let o exterior local variables, T(o)=β Q D_o Δ^-1 Q, N_m(o)=Σ_{j=0}^m (−T)^j, N∞ inverse. For any inactive unit Lie derivative ∂, force derivative coefficients ∇_I(∂W) uniformly bounded C_s (finite local smooth plaquettes), so
||∂T||op ≤ C_s β/K.
Uniform ||T||≤q gives
||∂N_m||≤||∂T||/(1−q)²,
||N∞−N_m||≤q^{m+1}/(1−q),
||∂(N∞−N_m)||≤||∂T|| Σ_{j≥m+1}j q^{j−1}≤C_s(1+m)q^m
(with K≥const β and q≤1/2). Product rule for noncommuting powers uses sum of j terms; exterior derivative need not commute with T.

For low v, r(v)=−β Q D_o v, ||r(v)||≤6β√s ||∇v||_H. At fixed v, derivative ||∂r(v)||≤C_s β||∇v||. Thus trial map S_m(v)=v+Δ^-1 N_m r(v) satisfies uniform operator estimates
||∇ S_m v||_H ≤C||∇v||_H, ||∇(∂S_m)v||_H≤C_s||∇v||_H,
using high inverse gradient norm≤1/K. The corresponding value norms follow using high Δ^-1 value bound≤K^-2 and low Haar Poincare (nonconstant representative). Constants independent m and β after K choice, up to fixed s.

For exact u_L(o), r(o)=r(u_L(o)) has Haar norm and first exterior derivatives bounded by poly(β)exp(Cβs), since ||∇u_L||≤||∇u|| and ∂ projection commutes, and the uniform conditional active gradient of ∂u is polynomial as above. Exact high tail error
e0=u−S_m u_L = Δ^-1 (N∞−N_m) r(o).
Therefore its Haar L² value, active gradient, and first outer derivative value AND active gradient are bounded by poly(β,m) exp(Cβs) q^m. Same conditional Gibbs norm bound after density conversion, with different fixed C. This controls candidate approximation using exact low coefficients; we must also justify COMPUTABLE Galerkin coefficients have same derivative accuracy.

Take Haar-orthonormal low nonconstant basis l_i and ψ_i=S_m l_i, let M_m conditional energy Gram. λ_low,max≤K²+2√s K, hence Haar trial operator norms (values/gradients and exterior derivatives) polynomial in K in Euclidean coefficient norm, independent number of basis vectors in these operator bounds. Conditional density derivative ∂ρ/ρ=β(∂W−Eρ∂W) bounded C_s β. Consequently M_m and ∂M_m operator norms ≤poly(β,K)exp(Cβs); inverse ||M_m^-1||≤(3ρ_min)^-1≤poly exp(Cβs) by fixed low component coercivity. Let d be difference between computed Galerkin low coefficients and exact u_L low coefficients. Its equation is
M_m d = b_err,   (b_err)_i=E(e0,ψ_i).
Bound vector norm by supremum over Euclidean unit coefficient x using trial gradient operator bounds, obtaining ||b_err||≤poly exp(Cβs) q^m. Differentiate: ∂b_err has three types of terms, energy(∂e0,ψ), energy(e0,∂ψ), and an ordinary density score bounded Cβ times original integrand; all obey poly(β,m,K)exp(Cβs) q^m using previous uniform derivative tail. Thus
∂d=M_m^-1(∂b_err−(∂M_m)d)
has the same type of bound. The Galerkin error u−u_m=e0−S_m d and its active gradient/outer derivative values therefore satisfy
||u−u_m||_H + ||∇_I(u−u_m)||_H + Σ_{outer ∂}||∂(u−u_m)||_H
≤ poly(β,m,K) exp(C_s βs) q^m,
uniform frozen exterior. Conditional Gibbs conversion is absorbed in C_s. Number of relevant outer derivatives fixed by local stencil+staples. Choosing m linear in βs plus sufficiently many logβ terms makes this smaller than any prescribed β^-N, since q≤1/2, K polynomial β, and m itself polynomial β. No source-relative full gradient claim required; this absolute precision is negligible compared with the verified typical full gradient β^-3 energy.

### Restore the correct conditional mean zero and fully polynomial exterior approximation

Full contact decomposition uses φ with conditional WILSON mean zero as in marked proof, not arbitrary Haar mean. This matters: adding a constant depending on exterior alters inactive gradient. Restore centering on the approximate function: for error e between Haar-mean-zero representatives, true centered error is e−Eρ e. Inactive derivative formula
∂(e−Eρe)=∂e−Eρ∂e−Covρ(e,β∂W)
has L²ρ bound ≤2||∂e||ρ+Cβ||e||ρ, since ∂W uniformly bounded. Thus outer derivative smallness survives, and active gradient unchanged. Sign change if action convention E replaces W, bound identical.

The conditional Galerkin coefficient matrix A(o)=M_m^-1 B and its first exterior derivatives can be approximated uniformly in C¹ on compact exterior raw-link product by fully polynomial functions. For constructive approximation use differentiated exp Taylor for local moment integrals (uniform derivative bounds, finite β and stencil), differentiated scalar geometric reciprocal on Z's positive interval, and differentiated finite matrix Neumann on uniformly positive M_m (the same power derivative estimate above). Conditional centering function likewise C¹ approximable polynomially, linear in source coefficient vector c(o). Equivalently standard compact-group polynomial Fourier approximation in C¹ applies to these smooth functions. Coefficient errors and first derivatives arbitrarily small, source coefficients/derivatives fixed polynomial; finite trial basis operator norms control full-gradient error from multiplication/product rule. Hence obtain fully polynomial φ̃_x approximating exact conditionally centered φ_x in integrated FULL gradient norm to any β^-N, by choosing sufficient polynomial coefficient precision. Gauge symmetry can be restored by averaging over the finite local gauge action on stencil vertices, which commutes with exact inverse covariance under its action and does not increase L² gradient error (bi-invariant metric). No assertion of efficient exterior polynomial degree or cutoff-invariant total number of coefficients.

### Full-divergence surrogate contact replacement, not actual nonsmooth polynomial source replacement
For corrected exact D_x=L_{J_x}φ_x, marked proof gives ∥D_x∥₄ polynomial and actual K approximation by K' using rare chart comparison on D itself. Then exact surrogate IBP E_K'[D|V]=−E Γ_J(log K',Σ w_x φ_x)|V. Replace full gradient by φ̃_x with the above C¹ error; global Fisher bound on all charts gives contact approximation norm ≤poly(L,β)^{1/2} W1 β^-N for arbitrarily large N. Thus one can approximate the exact compensated full-divergence contact by polynomial inverse controls while retaining matched running scale, without requiring a relative full-energy lower. This does NOT automatically compare actual nonsmooth K forecast of D̃=L_full φ̃ to exact D; D̃ may have enormous outer derivative/sup norm, and old bad-chart TV bound may fail. Compare original exact D to surrogate first, then replace gradient within surrogate. The effective baseline E_I p−L_outer φ remains exact and may carry full signal; controlling it with these approximants or constructing actual accepted near-source margin remains open.
