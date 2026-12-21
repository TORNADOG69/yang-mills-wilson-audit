# Marked non-Abelian curvature anchors and cut-wide adjoint gauge-projection locality

21 December 2026. Base 9179cb5. Actual finite isotropic SU(2) Wilson ring, original antipodal cuts, ordinary joint deficit source bound of #36. Conditional on the registered squared-mark density cap w=|h|^2/N<=exp(9L) with L=log(1/a), beta>=1 and beta=O(L), at fixed physical period and sufficiently fine calibrated mesh. The result concerns the covariant ADJOINT SITE Laplacian in lattice units. It is not a physical color-singlet transfer gap.

## 1. Uniform local noncommutation under the marked law

At a spatial cut site x choose plaquettes P in (+1,+2), Q in (-1,+3), with only their root shared. Private links at x+e1 along e2 and x-e1 along e3 do not share any plaquette. Freeze all other links. Their conditional Wilson laws are independent vMF densities on S^3, concentrations kappa<=6 beta; holonomy multiplication/inversion is an orthogonal quaternion map.

For a vMF variable q=x s+sqrt(1-x^2)n with n uniform S^2, E x^2>=1/4 by monotone cosh reweighting of Haar |x|. Polar integration by parts gives kappa E sin^2(theta)=3 E cos(theta)<=3 and kappa E sin^4(theta)=5 E[cos(theta)sin^2(theta)]<=5 E sin^2(theta). The transverse second moment is >=c/(1+kappa): for kappa>=1 substitute t=kappa(1-x), whose density is proportional to exp(-t)sqrt(t(2-t/kappa)) on [0,2kappa]. Restrict the numerator of E sin^2(theta) to t in [1/4,1/2], and bound the normalization by the gamma integral, obtaining c/kappa. Continuity handles bounded kappa. Thus transverse fourth moment is <=C/(1+kappa)^2 and radial fourth <=1<=16(E x^2)^2. Every linear functional (any center/orthogonal map) has fourth moment <=C times squared second moment by decomposition into radial and transverse parts. Diagonalization and Cauchy give the same fourth-vs-second bound for positive quadratic forms: E A(q)^2<=C(E A(q))^2.

Let p,q be the imaginary vectors of the two holonomies. Their second moment matrices dominate c/(1+beta) I. By independence, W=|p cross q|^2 has E W>=6c^2/(1+beta)^2. Applying the quadratic-form moment bound successively gives E W^2<=C(EW)^2. Paley-Zygmund yields conditional probability at least p0>0 of W>=c/(1+beta)^2 uniformly in the frozen field. The exact quaternion identity d([P,Q])=2W supplies a gauge-invariant non-Abelian witness.

Pack M well-separated roots so no private active links share a plaquette. Conditional independence yields Chernoff failure <=exp(-cM) for fewer than p0 M/2 successes. The mark density cap transfers this with factor exp(9L). In addition, set s=|p|^2+|q|^2. If >=eta M cells have s>R/beta, then the sum of the 2M distinct X_p=beta d_p is >=eta M R/2. The #36 exponential moment bounds ordinary failure by (1-theta)^(-3M) exp(-theta eta M R/2). Choose fixed R large and eta<p0/4. Consequently a positive fraction of packed cells satisfy both W>=c/beta^2 and s<=R/beta, with ordinary failure <=C exp(-cM). At every such cell

    |(Ad_P-I)v|^2+|(Ad_Q-I)v|^2=4 v^T(s I-pp^T-qq^T)v >= (4W/s)|v|^2 >= c_R/beta |v|^2.

These are simultaneous bounds for all color vectors, including configuration-dependent vectors. Abelian commutators vanish identically.

## 2. Density improves the cut-wide site bound to gamma >= c/L

Partition each periodic spatial cut into boxes of side between r and 2r with r=ceil((A L)^(1/3)), n=P/a much larger than r. Pack c r^3 separated interior roots per box. Union bound over O_P(a^-3) boxes and weighted transfer by density cap gives failure <=C_P a^-12 exp(-c r^3), tending to zero for A large. On good event every box has a fixed positive density of thermal anchors whose two loops are in that box.

Let d_U v(e)=Ad_{U_e}v(y)-v(x) for oriented edge x->y, and Delta_U=d_U^*d_U on adjoint site fields. Parallel transport telescopes each four-edge loop, so the anchor matrix bound above gives |v_x|^2<=C beta times local two-loop edge energy at every anchor. Bounded overlaps give sum_anchor |v_x|^2<=C beta E_box. By unitarity f_x=|v_x| satisfies |f_x-f_y|<=|d_Uv(e)|; box scalar discrete Poincare gives sum_box|f-fbar|^2<=C r^2 E_box. If anchor set A_box has density >=eta0, then |box| fbar^2 <=(2/eta0)(sum_A f_x^2+sum_A|f_x-fbar|^2). Sum over boxes to obtain

    sum_x |v_x|^2 <= C(beta+r^2) sum_e |d_Uv(e)|^2,
    Delta_U >= gamma I, gamma=c/(beta+r^2)>=c/L.

This improves the isolated-anchor path estimate of order L^(-2). It is a covariant ADJOINT SITE statement; it removes continuous stabilizers on good configurations but says nothing by itself about the singlet shear or Wilson Hessian on link one-forms. Upper spectral bound is b=12 (six incident edges), with Delta of range one.

## 3. Chebyshev finite-range horizontalization

Exact horizontal projection is Q=I-d_U Delta_U^+ d_U^*, where + is the pseudoinverse. On the good event take the deterministic lower bound gamma<=lambda_min Delta_U, b=12, and polynomial

    residual_m(lambda)=T_m((b+gamma-2lambda)/(b-gamma))/T_m((b+gamma)/(b-gamma)),
    p_(m-1)(lambda)=(1-residual_m(lambda))/lambda,
    Q_m=I-d_U p_(m-1)(Delta_U) d_U^*.

Here T_m is Chebyshev, residual_m(0)=1, p polynomial. On [gamma,b], |residual_m|<=2 q^m, q=(sqrt(b)-sqrt(gamma))/(sqrt(b)+sqrt(gamma)); on [0,gamma] residual_m is positive <=1. Thus Q_m is globally a selfadjoint contraction, exact identity on ker d_U^*, with finite graph range <=m+1. Q_m^2 is positive contraction, doubled range, good-event error <=4 q^m. In particular ||Q-Q_m||<=2q^m on good event. Taking m below endpoint separation gives off-diagonal decay of Q bounded by C exp(-c dist sqrt(gamma)), without the inverse prefactor; physical locality length O(a sqrt(L)). Set m asymptotic C sqrt(L) log L for small error and vanishing physical radius.

Along a unit-speed single-link Haar rotation Ad exp(tX) has trigonometric degree at most 2. Both d_U and Delta_U have degree <=2 in that variable, so Q_m has degree <=2m+2. Its operator norm bound globally gives, via scalar trigonometric Bernstein on matrix elements, ||D^j Q_m||<=(2m+2)^j; ordered derivatives in fixed separate variables obey the corresponding product bound. These are polylogarithmic, volume-independent costs for fixed local derivative order. Also ||d_U^* Q_m||<=max(sqrt(gamma),2sqrt(b)q^m) globally; on good event only latter needed. Local inputs gain only the stated finite radius.

For any gauge-invariant scalar forecast h, Ward differentiation gives d_U^* grad h=0 (left tangent convention local gauge variation is -d_U v). Consequently Q_m grad h=grad h everywhere, including bad fields, and <Q_m c,grad h>=<c,grad h> exactly. Existing collective directional budget is applied to ORIGINAL frozen-data c, not the adaptive projected field. No nonzero overlap of such pilots or convergence for arbitrary adaptive normalized gradients is proved.

## 4. Scope and curvature obstruction

In full 4D the same density argument with boxes r^4 comparable to L gives site Gram lower gamma>=c/L under marked good event; pinned Dirichlet Gram inherits by zero extension. Along product geodesics with velocity u local incidence gives ||d'||_HS^2<=C||u||^2, ||d''||_1<=C||u||^2. Writing A=d Delta^-1/2 isometry and B=d' Delta^-1/2, the log determinant Hessian trace terms are bounded by C gamma^-1||u||^2 (use A*B+B*A in the squared trace), hence O(L) on good fields. This controls only orbit determinant, not full coarea constraints or quotient Ricci.

For a concrete limitation, on a periodic constant configuration U_i=exp(alpha T_i), i=1,2,3 orthogonal unit imaginary quaternions, U_4=I, plaquettes have d=2 sin^4(alpha), adjoint site gap >=c alpha^4 from nonparallel commutators. Uniform tangent shifts alpha_1=alpha+t, alpha_2=alpha-t, alpha_3=alpha are horizontal because they commute with their links. Wilson action per site 2 sum_{i<j} sin^2(alpha_i)sin^2(alpha_j) has second derivative -16 sin^4(alpha) at t=0. Take alpha=A beta^(-1/4) (fixed large A) to obtain thermal deficit scale and site gap order beta^-1 but negative horizontal beta-weighted Hessian, even dominating ambient Ricci for sufficiently large A. Such fields are not asserted typical or stationary. Thus site curvature-anchor coercivity alone cannot provide a deterministic Bakry-Emery lower bound or singlet physical gap.

Independent audits checked private-link packing, vMF moments, density coercivity, polynomial locality, horizontal pairing and the scope of the Hessian obstruction. No uniform D(u+b)<=qD(u) with q<1 is established. The marked actual singlet shear response and continuum mass gap remain open. Do not merge main.
