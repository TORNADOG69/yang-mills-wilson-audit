# Full-gradient compensated weighted Poisson contact, with active-only Ward correction
New repair to independently identified blocker in weighted-poisson-retained-contact-microscopic-running-gram.md. Active-only conditional inverse gradient is NOT conserved; old matched L^-8 active mask claim withdrawn (safe L^-6). Here enlarge to FULL local gradient and retain exact outer generator compensator in baseline. Scope original Wilson first microscopic RG step, finite source neighborhood and mask, no continuum result.

## 1. Setup and exact corrected source split
Use fixed independent-link mask I and gauge-invariant fixed local smooth p_x, with ||p_x||∞, first/second local derivative sup finite, E p_x²≤Cβ^-2, E Σ_e |D_e p_x|²≤Cβ^-1. Actual fixed smooth polynomial with p(flat)=0 satisfies both moment bounds: tree gauge on fixed contractible box, link chords bounded by finite plaquette loops; p and its gradient vanish respectively quadratically and linearly at flat by gauge invariance (simultaneous SU2 conjugation forbids nonzero first derivative); compact Taylor and #36 bounds E E_p^j≤C_jβ^-j. For actual #64 coefficients unknown, constants depend on fixed dictionary.

Let I_x=I∩support(p_x), φ_x zero conditional mean solution
L_{I_x} φ_x=p_x−A_x, A_x=E_I p_x.
Its variable set J_x is active support plus local p_x outer variables and all incident staples; fixed cardinality/diameter. φ_x smooth globally on finite local link product (conditional elliptic inverse, see below), gauge invariant. Thus its FULL gradient w_x=∇_{J_x}φ_x extended zero obeys exact covariant Ward divergence. Define outer generator L_{J_x\I_x} based on ORIGINAL Wilson law (includes all incident plaquettes of these local links). Then identity
p_x = B_x + D_x,
B_x=A_x−L_{J_x\I_x}φ_x,
D_x=L_{J_x}φ_x.
This is just L_{J_x}=L_{I_x}+L_{J_x\I_x}. B_x differs from conditional mean A_x by outer compensator; it must be retained exactly. It may depend on enlarged local stars outside J_x through drift. No smallness assumed for B_x or compensator. For smeared P=Σ w_x^{smear} p_x, split P=B+D by linearity. Use smooth surrogate with derivative set union J_x, no longer merely mask active I. Source split exact under original law.

## 2. Full gradient L² energy: parameter differentiation including centering
For local conditional law ν_o on active I_x given inactive o, generator L_o negative symmetric. Prior vMF gap proof gives g(o)≥c(1+min κ_e), and rare bad exterior exceeding threshold |S_e|<3 has probability ≤C e^-cβ by #36. Good exterior g≥cβ. Let f=p−A, var v_p=Var_{ν_o}(p), all conditional moments below at fixed o. Then
||φ||₂²≤g^-2 v_p, ||∇_I φ||₂²≤g^-1 v_p.
Integrating yields active energy ≤Cβ^-3; bad exterior contribution ≤C||p||∞² e^-cβ due uniform g≥c.

For any inactive local left-invariant derivative T=D_{o,a}, derivative of conditional mean
T A=ν_o(Tp)−β Cov_o(p,TE).
Here TE includes only Wilson terms depending on active variables (outer-only terms constant cancel), active derivative ∇_I TE pointwise bounded C because local fixed faces. On good exterior Var_o(TE)≤C/g≤Cβ^-1 by conditional Poincare. Therefore
E_o[|T A|²;good] ≤2 E|Tp|² + Cβ E v_p ≤Cβ^-1,
and same E||Tf||₂²≤Cβ^-1 on good. The derivative of generator is
(T L_o)φ=−βΣ_{e,a} (T D_{e,a}E)D_{e,a}φ,
all cross coefficients uniformly bounded. (Active and inactive derivatives commute.) Its integrated squared norm on good ≤Cβ² E||∇_I φ||² ≤Cβ^-1. Differentiating conditional Poisson equation gives
L_o(Tφ)=F_T:=Tf−(T L_o)φ,
mean-zero forcing (follows from differentiated identity / stationarity, not an extra premise). Hence
||Tφ−ν_o(Tφ)||₂²≤g^-2||F_T||₂².
Integrate good exterior ≤Cβ^-3. Conditional centering derivative exactly
ν_o(Tφ)=β Cov_o(φ,TE)
from differentiating ν_o φ=0. Its square good ≤β² g^-2 v_p·Cβ^-1 ≤ Cβ^-1 v_p, integrated ≤Cβ^-3. Thus all inactive first derivative mean and centered parts both have correct order.

Bad exterior: g≥c, ||p||∞,||Tp||∞,||TE||∞ and cross coefficients bounded (outer-only constant terms can be omitted). Conditional ||φ||₂,||∇_I φ||₂≤C; ||Tf||₂≤C(1+β); ||F_T||₂≤C(1+β); mean derivative ≤Cβ. Therefore conditional ||Tφ||₂²≤C(1+β)². Multiply rare exterior probability. For fixed J_x, conclude
E||∇_{J_x}φ_x||_1²≤Cβ^-3.
No use of pointwise inactive staple curvature, only conditional product gap.

## 3. Polynomial higher moments needed for rare surrogate comparison
For finite β o↦φ is smooth: conditional coefficients/density smooth, L_o elliptic with one-dimensional constant kernel, augmented operator L_o−Π_o invertible from smooth functions, local parameter inverse differentiable (standard elliptic regularity and implicit inverse); equivalently follow resolvent with smooth param derivatives. At κ=0 no singularity since conditional density smooth in staple quaternion, not chosen direction.

Uniform centered L4 inverse follows Riesz-Thorin for P_t−Π: L² norm≤e^-gt, L∞ norm≤2, so L4 norm≤√2 e^-gt/2. Integrate ≤C/g. Active gradient inverse L4 ≤C√(1+β)/g' with g' bounded below uniformly: reverse Poincare at t≤1/(1+6β) and long-time spectral interpolation exactly previous note, valid for all centered L4 forcing (approximate by smooth). In particular ||φ||₄≤C, ||∇_I φ||₄≤C√(1+β)||p||∞; all conditional, uniform o.

First inactive derivative forcing F_T has ||F_T||₄≤C(1+β)^{3/2} since Tf sup polynomial and β||∇_Iφ||₄. Centered inverse and mean-centering formula yield ||Tφ||₄≤C(1+β)^{3/2}, ||∇_I Tφ||₄≤C(1+β)^2. For second inactive derivative S,T (may act on same link, order fixed), differentiate once more:
L_o STφ=STf−(S L_o)Tφ−(T L_o)Sφ−(ST L_o)φ.
S,T commute with active derivatives; they need not commute with each other on same outer link, and formula is written in their order. Conditional STf sup ≤C(1+β)² by differentiating normalized expectation twice (local TE,STE bounded), coefficient operator derivatives Oβ. Hence RHS L4 ≤C(1+β)^3. To center STφ differentiate ν_o(Tφ)=β Cov_o(φ,TE) once more. Terms include first derivative Tφ and Sφ covariance, φ·STE, and density-score covariance terms with at most β² and bounded TE. Their conditional L1 estimates by previous L4 bounds are polynomial. Therefore ||STφ||₄≤poly(β), uniform o. Combined inactive drift L_{J_x\I_x}φ consists of inactive second derivatives and β times inactive first derivatives with local bounded coefficients (additional surrounding variables permitted), so ∥D_x∥₄=∥f_x+L_outer φ∥₄≤poly(β). Also E||∇_{J_x}φ||_1⁴≤poly(β). Exact powers not needed since #36 rare-shell tails superpolynomial. These estimates use fixed local support, not arbitrary growing source subdomains.

If p_x is smooth but not polynomial, same proof applies with fixed local moment scale and derivative sup polynomial, not merely raw boundedness. A fixed sequence of conditional mask projections p_{x,k}=E_{I_k}p_{x,k−1} preserves gauge invariance/local support and L² by contraction; first derivative integrated scale ≤Cβ^-1 by the same conditional mean derivative calculation (inside mask derivatives zero, outside good staples; bad bounded polynomial times exp-small), first/second derivative sup polynomial by normalized expectation differentiation. Thus compensation construction extends to each stage of fixed sweep if desired; adjusted baselines include all corresponding outer generator terms, no automatic simplification.

## 4. Actual matched full-divergence contact
Use previous smooth localized surrogate with active region now union J_x (full gradient, no need independent mask for surrogate smoothness). For smear support diameter O(L), # affected coarse sites/bonds constant. z_a~L^-3 strict usesMin and predictor thresholds => #36 local B superpolynomial small for L≤β^{1/10−ε}. FULL gauge Ward tangent w_x satisfies zero-sum in flat axial chart up to E-dependent error already established; fixed local diameter and good chart therefore quotient |ξ|≤C L^-4||w_x||_1. Peripheral path support fits full local J_x as before. Good directional Fisher ≤Cβ L^-8 ||w_x||_1², integrate §2 yields Cβ^-2 L^-8. Bad part polynomial global derivative cost times E||w_x||_1²1_B, negligible by §3 higher moments and μB. For sum gradients Minkowski with smear coefficient ℓ1 W1, exact smooth-in-J IBP
E_{K'}[D|V]=−E Γ_J(log K',Σw_x^{smear}φ_x)|V,
norm≤C W1 β^-1 L^-4. Original K comparison using signed source D, its L4 polynomial bound and localized B, gives extra o(any fixed polynomial scale) times W1 (scale by homogeneity for arbitrary coefficients). Thus
**||E_K[D|V]||² ≤ C W1² β^-2 L^-8**,
where D=Σw_x^{smear} L_{J_x}φ_x, NOT the old active-only f=P−E_I P. For translated normalized bump time difference b≤L, W1≤Cb/L. For finite signed stencil M_L via previous discrete Newton envelope, W1≤C M_L (sufficient smearing order). Bare scalar units multiply both sides quadratically. Exact retained effective source is E_K P=E_K B+E_K D with B containing explicit outer compensator. This restores matched contact as a bounded component only, not full source upper/lower or a claim that active mask residual is small. The outer compensator may cancel part of B or dominate raw scale; source-specific coarse baseline analysis remains open. No low-window, later effective RG law or physical continuum conclusion.
