# Source-linked exterior-power propagation and exact central annealed private-star identities

## Conditional ℓ² branch channel and actual pointwise obstruction
On exact full Wilson private-staple star (seven raw links), select 3 leaf groups i,j,k. Each transported external field h_i=sum of FIVE external unit staple quaternions T_{ir}. For fixed central U, f=det(U,S_i,S_j,S_k), forecast exact ∏α_i det(U,h_i,h_j,h_k), α_i=r(β|U+h_i|)/|U+h_i|≤β/4. Let
 G(U)=Σ_{r,s,t=1}^5 det(U,T_{ir},T_{js},T_{kt})²
 = mixed discriminant of Q_i=Σ_r (P_{U⊥}T_{ir})(...)^T in U⊥.
This is a positive norm of all exterior triplet channels. Multilinearity and Cauchy-Schwarz (or exterior power of block incidence matrix with singular values√5) gives
 |E[f|U,outside]|² ≤125 ∏ α_i² G(U) ≤125(β/4)^6 G(U).
Thus an ℓ² rather than absolute branch factor: contraction coefficient <1 for β<4/√5≈1.789 (β1.12,1.5 pass). This is a **local source-to-exterior-channel norm**; not closed repeated propagation because exterior triplet sources overlap and may not be the same private-star family.

Pointwise bound sharp above threshold. Fix U=1, select three orthogonal imaginary unit directions e_i. For each group choose two plus and three minus
 T_{ir}=±sqrt(1−ε²)U+ε e_i.
Then h_i=−sqrt(1−ε²)U+5ε e_i, |U+h_i|→0, α_i→β/4. All projected triplets ε³, so G(U)=125ε^6 and forecast²=15625ε^6∏α_i², ratio→125(β/4)^6. This background realizable by actual finite lattice links: central μ-link at x→x+μ; six private opposite μ-links at v=±e_j displaced transverse. Set all central radial transverse connectors identity and all second-neighbor μ-links at v+δ (δ≠−v transverse) identity. Set right-layer transverse connectors at x+μ+v identity. For each selected leaf v and each nonbacktrack transverse δ, left-layer connector x+v→x+v+δ uniquely belongs to that external staple (distinct leaf coordinates distance2, no shared left edge, radial excluded). Set it or inverse to prescribed T_{vδ}. Shared opposite μ-links identity consistent; other frozen factors irrelevant. Full Wilson positive density, so strict β threshold violation persists in open backgrounds and U neighborhoods. This refutes uniform pointwise channel contraction above threshold, NOT annealed estimate or Yang-Mills gap.

## Central annealed ratio exact target
Condition only exterior of whole seven-link star. U marginal π_h ∝∏_{a=1}^6 z4(β|U+h_a|), normalized positive. Define H=* (h_i∧h_j∧h_k)∈R4 (oriented so det(U,h_i,h_j,h_k)=U·H), Q=Σ n_{rst}n_{rst}ᵀ where n=*(T_ir∧T_js∧T_kt). Then exact candidate ℓ² ratio after central integration:
 E_{π_h}[(U·H)² ∏ α_a(U)²] / E_{π_h}[Uᵀ Q U].
By conditional Jensen this bounds exterior forecast squared divided by actual integrated exterior triplet norm. Need uniform <1 at β≤2.5. Central averaging may suppress the pointwise counterexample (anti-aligned U with chosen h's) and denominator includes triplet components suppressed by fixing U. Algebraic constraints Q_i=Σ T_ir T_irᵀ ≥ h_i h_iᵀ/5, tr Q_i=5. No proof yet of annealed <1.

Numeric diagnostic only: 2500 deterministic pseudo-Haar samples of U, Bessel lookup t∈[0,15], normalized weighted ratio. Near-cancel family above with other three h vectors aligned +U at norm0,1,3,5 gave max ~.0894 around ε=.1, limit ~.0834 for ε=.001 and other norm5. Local hill-climb 4000 perturbations of 15 staple directions plus other 3 fields reached ratio ~.204, selected h norms ~1.07–1.08. No certified integral, global optimization, or upper bound. This merely suggests central averaging may matter substantially; not evidence sufficient for theorem.

## Exact signed central integration via sphere dimension shift
z_d(t)=Γ(d/2)(2/t)^(d/2−1) I_{d/2−1}(t), normalized sphere S^(d−1) partition. z4 is Wilson one-link normalization at parameter t. Identity α(t) z4(t)=(β/4) z6(t), and z6≤z4 (positive moment series). Thus full frozen-exterior determinant forecast
 E[f|outside]=(β/4)^3 (Z_tilde/Z) E_{π_tilde}[U·H],
where π_tilde replaces selected three factors z4→z6, others z4; Ztilde/Z≤1. Reflection R of U across plane orthogonal to H preserves all selected-factor weights (h selected perpendicular H). Let n=H/|H|, s=U·n, define mixture of π_tilde and R-pushforward. Log likelihood ratio only spectators:
 a(U)=Σ_{b outside I}[log z4(β|U+h_b|)−log z4(β|RU+h_b|)]
     = s Σ_b (n·h_b) b_b(U),
with 0≤b_b≤β²/2 by difference of squared radii 4β² s(n·h_b) and derivative log z4(t)/d(t²)=r(t)/(2t)≤1/8. Coefficients nonnegative even when difference zero (continuous derivative).
Exact Eπtilde s = E_mixture[s tanh(a/2)] = Σ_b(n·h_b) E_mixture[s² b_b/2 · tanh(a/2)/(a/2)].
Hence E[f|outside]=Σ_b (H·h_b) C_b(h) with C_b≥0, ≤(β/4)^3 β²/4. This is an exact signed combination of FOUR-field determinants, not absolute 5³ branch sum; vanishes on rank≤3 exterior fields. Spherical IBP independently: using ∆_{S³}(U·H)=−3 U·H,
 E_tilde[(U·H)(3+Σ a_j U·h_j)] = E_tilde Σ_{spect} a_j H·h_j,
a_j=β² r_d(t_j)/t_j≤β²/d_j. Coefficient on left not guaranteed positive at adversarial anti-alignment. No inversion estimate asserted.

Four-leaf determinant source det(S_i,S_j,S_k,S_l) similarly maps after private conditioning to determinant of U+h_i,etc; expand direct four-exterior determinant plus four terms linear U. Tilt replaces all four selected z4→z6; each U-oriented term reflection yields signed combination of 4-exterior determinants with same selected/spare slots, coefficients ≤β²/d of remaining factors (d6 selected, d4 spectators). This is algebraic closure on oriented four-minors, but worst current coefficient norm >1 at β2.5 and external h are staple sums. No actual transfer contraction yet.

## Adaptive affine five-leaf source (exact translation cancellation)
For five distinct private leaves, conditional α_i=r(β|U+h_i|)/|U+h_i|>0 (β>0). Define augmented row (1,S_i/α_i) in R5, source affine determinant F. It is alternating under leaf permutation, simultaneous SO4 gauge invariant, Abelian subgroup rank≤2 gives zero. It depends on frozen h,U via weights (adaptive, not fixed registered source). Conditional independent leaves and multilinearity give exact forecast
 E[F|U,h]=det[(1,U+h_i)]_{5×5}=det[(1,h_i)].
Common central U cancels by column addition; equivalently determinant of four paired external differences h_i−h_0 (covariant derivative/curvature identity in prior note).

Uniform scaled covariance lower >.28 I for β≤2.5: radial Cov(S)/α² = r'(t)/(β² (r/t)²), transverse at least radial since r/t≥r'. t≤15. r''<0 and r/t decreasing from preceding proof. On each t interval[j/10,(j+1)/10], lower bound radial using r' at upper endpoint (Bessel interval) and r/t at lower (limit1/4 at0), β²≤6.25. Exact 150-interval checker PASS .28, including t15. For conditional affine mean determinant D, coefficient vector n_i for perturbation of leaf i obeys D=n_i·(h_i−h_j) for any j≠i by row subtraction, |h_i−h_j|≤10. Hence |n_i|≥|D|/10. Expand actual F into independent centered leaf ANOVA; single-row terms orthogonal, each variance ≥.28|n_i|². Thus E F²≥D²(1+5*.28/100), giving |E F|²≤.987 E F² (exact checker). This is positive relative conditional norm and exact paired-difference exterior map. Not recursively closed because sums/weights geometry, nor actual shear.

Checker check_r7_affine_private_star_covariance.js. No uniform β1.5–2.5 annealed branch contraction or continuum gap proven.