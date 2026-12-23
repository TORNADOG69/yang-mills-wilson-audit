# Weak-Gaussian shear calibration of non-Abelian wedge ANOVA source

## Scope
Exact Haar harmonic source g from triple-ribbon proof:
 g(X,Y,Z)=det(U,X,Y,Z)^2−¼Σ|x_i∧x_j|²+⅛Σ|x_i|²−3/32,
with x_i projections to U⊥. To compare based curvature holonomies, take U=identity quaternion, x_i imaginary vectors. g is gauge-conjugation invariant, separately center-even, even under inversion each variable, pure degree-two harmonic (spin1, dimension3) in each SU2 variable by Haar ANOVA. We compute its Hermite degree-two projection in **independent isotropic weak-field Gaussian reference**. This does not identify actual #64 stencil, Wilson measure, continuum renormalization or physical-scale overlap.

## Tangent Gaussian polynomial
Let A,B,C independent R³ centered Gaussian, covariance σ_A² I etc. Substitute x_A=ε A (tangent expansion). D=det(A,B,C), Q(A,B)=|A∧B|². Conditional means
 E[D²|A]=2σ_B²σ_C²|A|²,
 E[Q(A,B)|A]=2σ_B²|A|²
by isotropic second moments, and all mixed quadratic chaos terms vanish because each leaf enters even powers. Thus Pi2(g_poly)=Σ K_i (|A_i|²−3σ_i²), with
 K_A=2ε^6σ_B²σ_C²−½ε^4(σ_B²+σ_C²)+⅛ε²
     =⅛ε²(1−4ε²σ_B²)(1−4ε²σ_C²).
Pure Haar ANOVA does NOT kill weak Gaussian quadratic overlap: K leading ε²/8. The cancellation would occur for spectator covariances at Haar value λ=1/4, not weak field. Gaussian-specific ANOVA of determinant² would instead kill degree2 entirely when leaves independent.

## Exact independent Gaussian exponential-quaternion model
Let X_A=exp(ε A), imaginary vector a=sin(ε||A||)A/||A||. Its covariance λ_A I, with u_A=ε²σ_A² and
 E cos(t||A||)=(1−σ_A²t²)e^(−σ_A²t²/2),
 λ_A=⅙[1−(1−4u_A)e^(−2u_A)].
First formula direct Maxwell radial integral (differentiate 1D Gaussian integral). Exact conditional mean of g given A has coefficient on |a|²:
 K0_A=2λ_Bλ_C−½(λ_B+λ_C)+⅛=⅛(1−4λ_B)(1−4λ_C).
Degree-two Hermite projection of |a|² is γ_A (|A|²−3σ_A²), where Gaussian variance derivative Cov(f,|A|²)=2σ_A^4 ∂_{σ²} E f gives
 γ_A=⅓∂_{σ_A²} E sin²(ε||A||)=ε²(1−4u_A/3)e^(−2u_A).
Thus exact Pi2(g)=Σ K0_i γ_i centered radial quadratic. In weak u_i small, coefficient ε²/8+O(ε⁴). Mixed quadratics across leaves zero by each leaf inversion symmetry.

## Diagonal shear difference
For independent equally distributed A_i,A_j and common independent spectators B,C, source H_diag=g(X_i,Y,Z)−g(X_j,Y,Z) is odd under exchanging spatial i,j, even under axis reflections, gauge-conjugation invariant. Degree2 projection exactly K0 γ (|A_i|²−|A_j|²); spectator projections cancel by identical A_i/A_j distributions. This has diagonal stress difference symmetry and nonzero weak Gaussian coefficient. In triple-ribbon model both terms have pure spin1 on each of their three physical variables, conditional forecast multiplies r3^{3L}, but actual Wilson overlapping ribbons not established.

## Offdiagonal source with exact physical-leaf harmonics and inversion parity
Let X_A=(a0,a),X_B=(b0,b) based SU2 loop holonomies, spectators Y,Z. Define
 H_off=(1/8) Σ_{ε,η=±1} εη [g(X_A^ε X_B^η,Y,Z)+g(X_B^η X_A^ε,Y,Z)].
This source is conjugation invariant, symmetric A↔B, odd under inversion of either A or B, even spectator inversions/center signs, and separately center-even all four leaves. It thus has an exact offdiagonal sign symmetry at loop-factor level (to translate lattice reflections to these inversions may require appropriate oriented loop choices). Because g in first argument is pure spin1 matrix coefficient, D^1(X_AX_B)=D^1(X_A)D^1(X_B), inversion also preserves that irrep; hence H_off pure spin1 separately in each of FOUR physical leaves A,B,Y,Z. Exact four-ribbon Markov propagation coefficient r3^{4L} for independent channels with arbitrary joint far cap. No assertion actual full Wilson source lies in this subspace.

Write g(x,Y,Z)=x^T K(y,z)x+C(y,z) with
 K=(y×z)(y×z)^T−¼[(|y|²+|z|²)I−yy^T−zz^T]+⅛I.
Unit quaternion product imaginary part is ε b0 a+η a0 b ± εη(a×b) for the two orders. Averaging orders cancels cross terms with commutator; signed εη sum cancels diagonal and commutator-square terms, retaining exact
 H_off = 2 a0 b0 a^T K(y,z) b.
For independent Gaussian exp holonomies, E_{Y,Z}K=⅛(1−4λ_Y)(1−4λ_Z)I=K0 I. First degree-one Hermite projection of a0 a=(1/2)sin(2ε||A||) A/||A|| is δ_A A where
 δ_A=E[(1/2)||A|| sin(2ε||A||)]/(3σ_A²)=ε(1−4u_A/3)e^(−2u_A),
by differentiating Maxwell cos integral. H_off odd in A and B individually, even in spectators, so only total degree2 component uses degree1 in each A,B and spectator means. Therefore EXACT
 Pi2(H_off)=2K0 δ_A δ_B A·B,
nonzero leading ε²/4 A·B. No BCH approximation needed for this projection. In isotropic independent color-vector/bivector Gaussian reference for curvature, choose A=F_{iα},B=F_{jα} for α excluding i,j and choose two other independent bivector components as spectators (e.g. F_ij and complementary pair); sum over α to match offdiagonal stress contraction up to common coefficient. Hypercubic symmetrization of spectator choices can enforce spatial tensor parity if needed. This only establishes weak-Gaussian overlap and candidate source symmetry; actual registered polynomial coefficients, correlated Wilson fields, operator renormalization and continuum normalization remain open.

Exact quaternion sign/order checker check_r7_wedge_gaussian_shear_calibration.js.