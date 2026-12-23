# Fourth coupled exterior channel: exact block algebra, Haar relative base and monotonicity countercriterion

## Exact repair of mean factorization
After a shared diagonal opposite μ-link M coarsening, two previous row means A(M),B(M) depend on same M. Remaining three row means C,D,E may be fixed, or independent blocks conditional on exterior. Do not replace A,B by separate means. Form coupled augmented bivector
 U_AB(M)=(1,A(M)) wedge (1,B(M)).
Then conditional E U_AB=(1,bar A) wedge (1,bar B)+Omega_AB, Omega_AB=E[(0,A−bar A) wedge (0,B−bar B)].
The affine determinant is exact pairing of this bivector with remaining row wedge. Independent blocks can factor their exterior tensor expectations only at block level. The verified skew transport fourth-shell example has nonzero Omega contributing ±5beta/8 at leading order, so it cannot be discarded. No absolute branch norm sum is taken.

## Actual direct-collision variant
For a shared diagonal destination z=v_i+v_j of perpendicular leaves, alter previous selected outer connector set by omitting connectors of this shared external staple in BOTH groups (if previously selected). Thus T_A=O_A M,T_B=O_B M are fixed transported copies of raw M in previous F3, with O_i fixed orthogonal left/right quaternion rotations (orientation conventions). Omit only one additional chosen connector per affected leaf; at least one prior random T remains per group, so previous local relative variance positive with weaker constant. Outward μ-links remain integrated independently as before. Removing shared M now joins exactly these two group blocks, and M action involving them depends only on S_A and S_B through their own μ-plaquettes; no other prior selected connector reaches z by construction. Each row mean as function of its own transported T has exact map
 hbar_i(T)=T+C_i+E_T H_i(S_i),
 H_i(S)=sum_{r=1}^{k_i+1} m_beta(S+b_r),
where the additional +1 is its already integrated outward μ-link. Given S, prior selected links and outward μ-link independent by checked third-shell geometry, fields b_r fixed and independent of M. The earlier pair covariance estimate applies verbatim with k_i+1≤5:
 w^T D_T hbar_i w ≥1−(k_i+1)beta²/32≥3/128 for beta≤2.5.
This is actual individual strong monotonicity even at shared direct collision. It alone does NOT prove the joint bivector's conditional variance relative to its mean.

## Strong monotonicity alone cannot prove fourth coupled loss
Explicit analytic countermodel for abstract strongly monotone row maps, NOT claimed realized Wilson. Let P be projection to fixed oriented R² plane, a=(3,0) in plane; u=a+P M for |M|≤1, so |u|≥2. Let J rotate R² by +90°. Define
 A(M)=M+a, B(M)=M+a+c J u/|u|²
with c=1, embedding correction in plane. Both are gradients of strictly convex smooth potentials on this unit ball: A from |M+a|²/2, B from |M+a|²/2+c Angle(u) (smooth angle branch u_1≥2), whose angle Hessian operator norm 1/|u|²≤1/4. Thus symmetric Jacobian B≥3/4 I, A=I, norms bounded≤4.5. Yet determinant of their projected rows det(u,u+cJu/|u|²)=c identically for all M. Choose other three fixed affine rows with differences spanning complementary plane; full affine determinant constant nonzero. Under any full-support law of shared M, its variance is ZERO despite individual positive covariance and strong monotonicity, even convex-gradient structure. Hence a proof of joint contraction must exploit actual Wilson row map form, not merely marginal covariance and derivative bounds.

## Exact Haar linear base relative loss
At beta=0 for the actual direct collision variant, previous integrated old/outward links Haar independent and mean zero, so hbar_A(M)=C_A+O_A M,hbar_B(M)=C_B+O_B M. The scaled affine channel (remove common beta^4 factor, though original conditional F forecast trivial at beta0) has two variable rows and remaining three fixed. If the latter differences have rank<2 then determinant zero. Otherwise subtract one fixed row from other rows and project variable vector differences to orthogonal complement of span of two remaining fixed differences. Up to fixed oriented area multiplier, determinant is planar quadratic
 f(M)=det(a+A M,b+B M), M Haar S³,
 where A,B are 2×4 matrices with orthonormal rows (fixed orthogonal transports followed by projection), and a,b offsets. Assume |a|≤R, choose R=10 always (means/offsets built from at most five units); in example A=eδ, B=eη with shared d=η/eδ and omitted B connector, A has only one other residual frozen staple, and other fixed rows means norm≤2 at beta0, so R=3.

Choose orthogonal coordinates M=(x,z) with A=[I_2,0], B=[C,D], J planar antisymmetric determinant matrix (sign choice immaterial). Write f=d0+l·M+M^T Q M with Q symmetric, Q bottom-right 2×2 block zero. Here d0=a^T J b, l_x=J b−C^T J a. Therefore d0=a·l_x−Q[(a,0),(a,0)]. Let q=tr Q/4, Q0=Q−q I. Haar E f=d0+q, Var f=||l||²/4+||Q0||_F²/12 by exact S³ moments and odd/even orthogonality. Because Q bottom block zero, q=−tr(P_z Q0)/2. Thus
 E f=a·l_x+<W,Q0>, W=−(a,0)(a,0)^T−(1−|a|²)P_z/2.
Trace W=−1; removing scalar trace part (Q0 traceless) leaves Frobenius norm²=3s²/2−s+1/4, s=|a|². Combined weighted Cauchy gives
 |E f|² ≤ K(s) Var f, K(s)=4s+12(3s²/2−s+1/4)=18s²−8s+3.
For s≤R² with R≥1, K(s)≤K(R²) by convex endpoint check. Therefore nonzero relative Haar loss
 Var_H f/E_H f² ≥1/(1+K(R²)).
Exact K(9)=1389 (R=3), K(100)=179203 (R=10). This establishes actual coupled base polynomial cannot have nonzero constant mean and zero variance, independent of noncommuting transport orientation. It uses cross terms rather than crude branch norm. No uniform beta>0 extension proved.

## Actual marginal and nonlinear error interface (not closed crossover)
For unit shared M under actual fourth conditional pin, its conditional law given integrated variables is vMF with parameter≤6beta≤15. Marginal is a convex mixture of such densities, each with ratio p(M)/p(M')∈[e^-30,e^30], so marginal min/max≥e^-30. Thus same fixed Haar reference polynomial f_0 evaluated on actual shared marginal has relative variance fraction δ≥e^-30/(1+K). This applies also at finite beta to the reference polynomial with actual retained other row means and fixed offsets C_i, not to nonlinear true f unless controlled.

Let f=f_0+R(M) denote actual coupled row determinant after prior integration; use actual conditional L² on fixed pin. If ||R||≤η||f_0|| with η<sqrt(δ), projection off constants yields
 Var(f)/E|f|² ≥ ((sqrt(δ)−η)/(1+η))².
Proof triangle inequality for centered projection and ordinary norm. Direct row corrections from integrated H_i satisfy ||H_i||≤(k_i+1) min(r(15),1.5 beta), giving absolute determinant perturbation bounds but not relative to small f_0, which can vanish identically for aligned rows/orientations. At beta2.5 no quantitative relative margin verified, and even tiny beta may have degenerate f_0. Strong derivative countermodel above shows proof cannot be finished from that input alone. Need Wilson-specific lower estimate for coupled bivector covariance or resolve degenerate nonlinear leading terms.

Exact checker check_r7_coupled_fourth_haar_and_polymer_stability.js verifies K values. Companion robust local perturbation note separately proves q<.972 for actual previous three-shell observable on positive small class/polymer deformations, respecting fiber pins. No fourth-shell contraction, fixed registered shear, or continuum claim.

## Improved vMF mixture reference polynomial loss (no e^-30 minorization)
For all t∈[0,15] and any vMF direction a, any real polynomial P on S³ of degree≤2, prove E_{vMF(t,a)} P² > κ E_H P² for nonzero P, κ=7×10^-8. Let s=a·M, restrict s∈[3/5,19/20], length7/20. Log density t s−log z4(t) concave in t (log z convex), hence endpoint minimum gives p_t(s)≥min(1,e^9/z4(15))>.18 (positive series lower exp9, upper z4(15)<43751 from third-shell checker). Haar s-density (2/pi)sqrt(1−s²)>.19 in cap.

Write remaining coordinates sqrt(1−s²) ξ with ξ uniform S². Decompose P into angular orthogonal sectors: scalar p0(s) degree≤2; vector sqrt(1−s²) p1(s)·ξ degree≤1 vector polynomial; traceless quadratic (1−s²) ξ^T Q ξ with Q fixed traceless. Haar and vMF cap both maintain angular orthogonality. For degree d polynomial p(s) on cap interval, use Legendre basis y=(s−31/40)/(7/40), so full s∈[-1,1] gives |y|≤11. Reproducing kernel for uniform y∈[-1,1] K_d(y)=sum_{j=0}^d(2j+1)P_j(y)^2, d=0,1,2 bounded by 1,364,164169 respectively. Therefore ∫cap p² ds≥(7/20)/K_d sup_{full}|p|². On cap factor (1−s²)≥39/400, while full factors ≤1. Each sector's cap weighted L² dominates its full Haar L² by at least (7/20)*.19*.18 times respectively 1/164169,(39/400)/364,(39/400)^2/1; all >κ exact checker. Sum sectors. This holds for p−c for any constant c as well, so Var_vMF P≥κ Var_H P by inf over constants. Marginal mixture variance ≥ average conditional variances, thus same lower under actual shared M law. Upper pointwise sup P²≤14 E_H P² from orthogonal polynomial space on S³ of dimension14 (harmonics degrees 0,1,2; reproducing diagonal constant by O4 transitivity, trace14). So relative polynomial loss under actual mixture ≥ (κ/14)/(1+K)=5e^-9/(1+K), replacing much weaker e^-30/(1+K). Exact cap arithmetic appended checker PASS. This remains reference degree-two polynomial, not the actual nonlinear coupled determinant; same relative residual criterion applies with improved δ.
