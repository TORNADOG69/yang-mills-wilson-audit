# Quantitative polynomial first-order controls for actual Wilson link heatbaths and parallel circuits

Status: explicit Wilson-specific, cutoff/period-independent per-link control approximation, relative to ACTUAL conditional residual norm, with polynomial degree/error cost. Tensorizes across independent parallel masks without volume loss and converts any actual finite heatbath circuit to direct #210 ordinary-moment residual witness. Does not prove the required physical source circuit loss or continuum gap. Actual registered coefficient list still unavailable; applies to any concrete polynomial including actual source once supplied. No repo writes.

Uses exact two-cut certificate 2026-12-23-r7-actual-registered-filtered-two-cut-polynomial-control-certificate.md (independently verified): F(n)=||E[P_n^{diff}|two cut slices]||² on compatible same-period even b=2, and polynomial weighted-divergence controls have zero conditional mean for unobserved links.

## 1. Actual conditional one-link Wilson law and explicit polynomials

At nondegenerate finite 4D SU(2) periodic lattice, fix all raw links except e. In normalized fundamental trace convention actual conditional density on u∈SU(2)=S³ is w(u)/Z with
 x(u)=β h·u, w=e^x, Z=∫w dHaar, |x|≤K=6β, |∇x|≤K.
Each of six incident plaquettes contributes linear real quaternion staple, norm≤1; inverse orientation absorbed in conjugate/rotation. h exterior polynomial coefficients, no dependence on u. Actual β is the coefficient of normalized trace in Wilson action (adjust dimension if family calls β differently). Haar gradient uses left-invariant orthonormal imaginary quaternion fields D_a on round unit S³. ∫x=0, odd powers integrate zero, Z≥1 (Jensen), Z≤e^K. Conditional density between e^(−2K) and e^(2K) wrt Haar. All constants below uniform in arbitrary frozen exterior (including actual cut pins), lattice size and position.

For any real polynomial p(u,outer) (degrees arbitrary, block smears allowed), choose integers m≥1, ℓ≥0, and real M≥e^K (rational upper bound can be used). Define
 w_m(x)=Σ_{j=0}^m x^j/j!, v_m(x)=Σ_{j=0}^m (−x)^j/j!,
 Z_m=∫ w_m(x(u))du, N_m=∫ p(u) w_m(x(u))du,
 H_m(u)=w_m(x(u))[Z_m p(u)−N_m].
Z_m,N_m are actual polynomials in exterior links via exact finite Haar quaternion moments; Z_m∈[1,e^K] because odd powers vanish and even terms nonnegative (w_m pointwise could be negative at low m, irrelevant). H_m is polynomial and Haar-centered EXACTLY: ∫H_m=Z_m N_m−N_m Z_m=0. It vanishes for p independent of e.

Let φ_m be Haar-centered solution Δ φ_m=H_m, Δ=Σ_a D_a². This is an EXACT finite polynomial solution: e-variable band degree≤d_e(p)+m, Casimir eigen on SU2 harmonic rep n is −n(n+2), n≥1. Invert nonzero modes on finite band; can use rational Lagrange polynomial of Δ on known finite eigenvalues rather than symbolic representation matrices. Projection/Haar inversion preserves all exterior polynomial degree bounds and active degree. It obeys
 ||∇φ_m||_{2,Haar}²=−⟨φ_m,H_m⟩≤(1/3)||H_m||²_{2,Haar}.
No conditional Gibbs inverse needed (only ordinary Haar Casimir with known eigenvalues).

Define geometric polynomial inverse
 R_ℓ(z)=M^−1 Σ_{j=0}^ℓ (1−z/M)^j.
For z∈[1,M], 0≤R≤1, |R−1/z|≤s_ℓ=(1−1/M)^(ℓ+1).
Set weighted vector field V_a=R_ℓ(Z_m) v_m(x) D_a φ_m. The Wilson weighted divergence
 C_e[p]=Σ_a [D_a V_a+(D_a x)V_a]
is polynomial, exact conditional mean zero by Haar integration of D_a(w V_a). Explicitly (Z_m independent active link)
 C_e[p]=R_ℓ(Z_m)[v_m(x) H_m +(v_m'(x)+v_m(x)) ⟨∇x,∇φ_m⟩].
Since v_m'+v_m=(−x)^m/m!, its drift mismatch has exact small Taylor remainder. In full law C_e is sum of first-order conditional controls in §9 previous note; E[C_e[p]|all other links]=0 exactly for every finite m,ℓ, no numerical approximation to identity. E[C_e[p]|cut]=0 whenever e unobserved by cut. C_e linear in p and annihilates e-independent functions (centering exact).

## 2. Explicit RELATIVE error estimate independent source degree/amplitude

Write E_e p=∫p w/Z, q=p−E_ep. Subtract Haar mean of p for estimates (C_e and q unchanged); set A=||p−Haar mean||_2,Haar. Let N=∫p w, H=w(Z p−N), a0=w^−1/Z. Then a0 H=q. Define
 t_m=e^K K^(m+1)/(m+1)!, u_m=K^m/m!.
Taylor uniform |w_m−w|, |v_m−w^−1|≤t_m, |v_m'+v_m|≤u_m, |w_m|,|v_m|≤e^K. Also |Z_m−Z|≤t_m, |N_m−N|≤t_m A, |N|,|N_m|≤e^K A, so
 ||H_m||_2≤2e^(2K) A,
 ||H_m−H||_2≤4e^K t_m A
by expanding (w_m−w)(Z_m p−N_m)+w[(Z_m−Z)p−(N_m−N)]. Both Z,Z_m≥1, hence |R(Z_m)−1/Z|≤s_ℓ+t_m. For a=R(Z_m)v_m(x),
 ||a−a0||∞≤e^K(s_ℓ+2t_m), ||a0||∞≤e^K.
Use explicit divergence formula and Haar gradient inverse bound:
 ||C_e[p]−q||_{2,Haar}
 ≤||a−a0||∞||H_m||_2 +||a0||∞||H_m−H||_2
   + u_m K ||∇φ_m||_2
 ≤ e^(3K) [2 s_ℓ+8 t_m+2K u_m] A.
Conditional actual density ≤e^(2K) converts norm by at most e^K; conditional target ||q||_{2,μ_e}≥e^−K A since variance minimizes over constants and Haar-density lower≥e^−2K. Therefore
 **||C_e[p]−(I−E_e)p||_{2,μ_e} ≤ ε_{m,ℓ}(K) ||(I−E_e)p||_{2,μ_e},
 ε_{m,ℓ}(K)=e^(5K)(2s_ℓ+8t_m+2K u_m).**
Uniform in every exterior, no source sup or degree factor (polynomial only needed for finite representation). If q zero, control zero.

Explicit parameter choice for any 0<ε≤1: Stirling elementary m!≥(m/e)^m gives for m≥2e K, u_m≤2^−m, t_m≤e^K 2^(−m−1). Since K≤e^K, remaining terms ≤6e^(6K)2^−m. s_ℓ≤exp(−(ℓ+1)/M). Thus choose
 m≥max{1, 2e K, [6K+ln(12/ε)]/ln2},
 ℓ+1≥M[5K+ln(4/ε)],
integers rounded up. Then ε_{m,ℓ}≤ε. For K=0 use natural zero remainders (m≥1). M=ceil(e^K) or any certified rational upper. Cost scales explicitly with β and log(1/ε), inverse polynomial degree O(e^(6β)[β+ln(1/ε)]). This is a quantitative finite construction at arbitrary β, NOT a uniform physical error independent of actual target ratio (ε may need cutoff-dependent choice). Exact arithmetic if β and M rational, coefficients real intervals otherwise. No global conditional gap presumed.

## 3. Contracting polynomial substitute Q_e for exact E_e

Set Q_e=I−C_e. Conditional E_e Q_e=E_e and Q_e E_e=E_e (control conditional centered and annihilates constants). On conditional centered subspace, Q_e norm≤ε by §2, on constants identity. Thus Q_e overall contraction ≤1 for ε≤1, and
 ||(Q_e−E_e)p||≤ε||(I−E_e)p||
in actual full L² by integrating conditional bound. This extends as bounded linear operator beyond polynomials: all formula operations in e use bounded multiplication, Haar projection, bounded inverse/gradient on centered Haar L², positive density equivalence. Explicit divergence formula defines it on L²; conditional mean zero follows by approximation from polynomials or weak integration by parts. Exterior coefficients merely parameters. In polynomial domain Q_e maps polynomials to polynomials exactly and I−Q_e is actual first-order control.

## 4. Parallel independent heatbath mask: tensorized relative approximation without count loss

Take a set Msk of raw active links with NO common plaquette between any two (ordinary independent conditional update color). Conditional on complement, link laws independent products w_e/Z_e, each staple depends only exterior and its own active link. Thus exact conditional projections E_e and polynomial Q_e act on separate tensor factors and commute (fixed exterior). Their orthogonal decomposition into constant vs centered per coordinate gives ANOVA tensor sectors indexed by subset J⊂Msk of centered factors. Product Q_Msk=∏ Q_e acts identically on J empty, norm≤ε^|J|≤ε on any nonempty sector. Therefore exact
 **||Q_Msk p−E_Msk p|| ≤ ε ||p−E_Msk p||, ||Q_Msk||≤1, E_Msk Q_Msk=E_Msk.**
No active-count factor, even arbitrary nonlinear p coupling all active variables. This is conditional proof then actual full norm by averaging. Finite polynomials remain polynomials. Telescoping
 p−Q_Msk p=Σ_{e∈ordered Msk} (I−Q_e) (∏_{preceding} Q_f)p
(up to equivalent reverse composition; they commute), each term EXACT polynomial first-order control at that e. For e outside observed cut, total conditional mean zero. Use as direct residual witness at #210 far cut instead of abstract optimal controls. No claim independent masks themselves capture collective source.

Degree bookkeeping per raw link l: x polynomial total plaquette degree≤4, each participating neighbor link degree≤1. For l=e, H_m degree≤d_e(p)+m, v_m adds m, R(Z_m) independent e, drift Dx adds ≤1, so Q_e output degree≤d_e+2m+1. For exterior l sharing any plaquette with e, w_m,Z_m add at most m each, N_m at most d_l+m; H_m ≤d_l+2m, v_m adds m, inverse R adds mℓ, Dx adds1. Thus d_l'≤d_l+m(3+ℓ)+1. Other link degrees unchanged (Haar inverse finite band linear in exterior coefficients). In independent mask, an exterior l belongs to at most six plaquettes and each contains at most one active link, so at most six distinct active e can increase its degree. Any active l unaffected by other mask Q_f (no shared plaquette). Accordingly max per-link degree growth per mask≤max{2m+1,6[m(3+ℓ)+1]}, independent mask size. For k masks multiplies by k additive growth. The source's initial fixed-stencil entry degree remains bounded even under sum over all translated weighted physical anchors (sum doesn't increase per-variable degree beyond max). Number of monomials/coefficients can still be huge; no tractable enumeration promise.

## 5. Actual circuit residual approximation for two-cut moment certificate

For fixed observed raw cut O (e.g. §3 exact #210 two-cut norm at n+b), choose finite sequence of independent masks Msk_1,...,Msk_k, every active link not in O. Let exact orthogonal heatbath projections E_j=E_Msk_j and polynomial contractions Q_j as above, accuracies ε_j≤ε. Let P actual (possibly signed) source polynomial and h=E[P|O]. Define exact sweep iterates p_0=P, p_j=E_j p_{j−1}, H=p_k; polynomial residual Ĥ=Q_k...Q_1 P. Each E_j,Q_j preserves conditional mean h (controls conditional mean zero under O), fixes h because h depends only O. All contractions. Telescoping operator difference and §4:
 ||Ĥ−H|| ≤ Σ_j ε_j ||p_{j−1}−E_j p_{j−1}||
 ≤ (Σ_j ε_j²)^1/2 (||P||²−||H||²)^1/2
 ≤ ε √k (||P−h||²−||H−h||²)^1/2.
Last identity by h orthogonality, E_j Pythagoras. This is stronger than k ε||P|| and independent active-mask/site count. Difference P−Ĥ exact sum of polynomial first-order controls by telescoping masks and §4. Thus actual forecast upper ||h||²≤||Ĥ||² is an ordinary polynomial moment witness. If exact circuit analysis gives ||H||²≤q' L with near lower witness L>0 and 0≤q'<q<1, then choosing ε≤(√q−√q')√L/(√k||P||) (or sharper dissipated norm bound above) guarantees ||Ĥ||²≤q L. All quantities actual same period; L,P norm ordinary moments, no conditional density division. The explicit m,ℓ ensure finite-degree certificate with known cost. Can also directly choose these polynomial controls and evaluate Ĥ without knowing exact H beyond search objective.

This removes one implementation obstacle: exact conditional heatbath sweeps can be converted to certified polynomials even if source variance is tiny or masks hugely extensive, with explicit relative local accuracy. It does NOT give an estimate for ||H|| relative to actual near source. A useful next dynamical bound must show actual physical-collar circuit eliminates enough of signed registered forecast, or approximate its true conditional mean to the required source-relative tolerance. Local controls derived here are Wilson-specific but do not themselves imply a uniform scalar gap or continuum contraction. #64 coefficients remain abstract; apply after concrete registered evaluator provided. No repo writes.

## 6. Explicit finite-volume quantitative completion by random color polynomial sweeps

This adds a genuinely computable worst-case convergence bound to the finite-volume certificate, although it is exponentially bad in active volume and provides NO physical-uniform gap. Let O observed raw cut, I complement; at fixed O=y let μ_y positive active Gibbs. Denote N_{p,I} number of Wilson plaquettes with at least one active raw link. All other plaquettes contribute constant given y. Haar product active density ratio max/min of μ_y at most exp(2β N_{p,I}) (normalized real trace ∈[-1,1]); let m_y,M_y its extrema, M_y/m_y≤that. Partition active raw links into C≤19 independent masks by greedy coloring shared-plaquette graph (each link incident six faces, each has at most three other links, max degree18). Product Haar tensorization over these disjoint masks gives
 Var_H f≤Σ_c inf_{g(outside mask c)}||f−g||²_H.
By density comparison, Var_{μ_y} f ≤M_y Var_H f, and each actual mask conditional variance integral =inf_g||f−g||²_{μ_y}≥m_y inf_g||f−g||²_H. Thus
 **Var_{μ_y} f ≤ exp(2β N_{p,I}) Σ_c ||f−E_c f||²_{μ_y}.**
This is a crude finite-volume Poincaré/approximate tensorization derived directly from positivity, not a claimed uniform scalar gap. β and N_{p,I} explicit; independent frozen boundary. Mask E_c exact conditional heatbath on its independent links, given other active+observed.

For polynomial substitute Q_c of §4 with ε<1, orthogonal decomposition by E_c and conditional preservation yields ||Q_c f||²≤||f||²−(1−ε²)||f−E_c f||² (actual conditional μ_y). Let Qbar=(1/C)Σ_c Q_c, linear polynomial map. Jensen and last inequality give on μ_y-centered space
 ||Qbar f||²≤[1−g]||f||²,
 g=(1−ε²) exp(−2β N_{p,I})/C>0.
All Q_c preserve constant and actual conditional mean given O, so same contraction each fixed y, then integrate. For actual source P, h=E[P|O],
 **||Qbar^k P−h||²≤(1−g)^k ||P−h||²≤e^(−gk)||P||².**
Polynomial residual Qbar^k P has exact conditional mean h; P−Qbar^kP=Σ_{j=0}^{k−1}(I−Qbar)Qbar^j P, each average of exact mask polynomial first-order controls. Per-link degree grows at most k times §4 bound. Orthogonality gives ordinary moment upper certificate
 ||h||²≤||Qbar^k P||²=||h||²+||Qbar^k P−h||²≤||h||²+e^(−gk)||P||².
Thus if a given true finite far forecast norm satisfies strict margin ||h_far||²≤q' L with q'<q, L positive near witness, the explicit k≥g^-1 ln[||P_far||²/((q−q')L)] rounded up (or k=0 if RHS negative) suffices to construct direct F-ratio polynomial upper witness. In searching with unknown true far norm, computed rigorous uppers converge with this error bound, so eventual certification of strict cases. Density comparison gives exponentially tiny g in active volume and likely impractical k; accepted continuum sequence active volume grows, so no uniform physical control inferred. A nontrivial replacement of this g by a cutoff-scaled actual source-sensitive loss/functional inequality would immediately transfer to polynomial controls via the same proof.
