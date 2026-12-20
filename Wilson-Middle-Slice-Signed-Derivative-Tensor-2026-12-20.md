# Exact middle-slice signed derivative tensors and interaction-order diagnostics

20 December 2026. Actual finite SU(2) Wilson transfer, using the three-slice conditional color law of #278. This is a collective response estimator without a good-cap requirement, with explicit physical scaling. It does not establish actual registered shear overlap or a continuum gap.

## 1. Exact orthogonal detector tensors

Condition on F_I=(V,W,U_outside_I) for a color I of spatial links sharing no plaquette. The middle slice conditional product has each q_e in S³ distributed proportional to exp(kappa_e q_e dot s_e), with kappa_e=beta|S_e|≤6 beta, where S_e is the sum of four spatial staples and two temporal neighbors. When kappa_e>0, s_e is its unit direction. Let J_1,J_2,J_3 be orthonormal imaginary quaternion units, X_{e,j} f the Haar derivative q_e↦exp(t J_j)q_e, and h_{e,j}=q_e dot (J_j s_e). They are centered conditionally and mutually orthogonal by the rotations fixing s_e. Write m_e=E[q_e dot s_e|F_I], positive for kappa_e>0. Haar integration by parts gives

    E[X_{e,j} f|F_I] = kappa_e E[f h_{e,j}|F_I],
    E[h_{e,j}²|F_I] = m_e/kappa_e,

using X(q dot s)=−q dot Js and X(q dot Js)=q dot s. These hold for smooth f, by approximation on the corresponding weak derivative domains; complex coefficients use squared modulus. Directions are fixed under the active variables, as they depend only on pins. For kappa_e=0 derivative mean is exactly zero, and omit the singular quotient below.

For a distinct-link subset A⊆I and each assignment of tangent directions j_e, independence makes the product of h_{e,j_e}/sqrt(m_e/kappa_e) an orthonormal family over all nonempty subsets and assignments. Iterated integration by parts, commuting distinct-link derivatives, gives the exact lower by Bessel:

    Var(f|F_I) >= sum_{empty≠A⊆I, kappa_e>0} sum_{(j_e)} |E[(product_A X_{e,j_e}) f|F_I]|² / product_A (kappa_e m_e).

In particular, for all active links without a good-cap event,

    Var(f|F_I) >= (1/(6 beta)) sum_{e in I,j=1..3} |E[X_{e,j} f|F_I]|².

The higher tensor denominator may likewise be bounded above by (6 beta)^|A|. No all-good probability or number-of-active-links penalty enters this orthogonal summation. Absolute derivative norms cannot replace these *signed conditional means*. The detector set need not span radial and higher-harmonic sectors.

## 2. Energy and the correct mesh scale

For a stationary Wilson ground Doob path as in #276 and #278, W_f=psi f with physical energy H−E0, E_D=<W_f,(1−T/lambda0)W_f>. Conditional middle variance is at most E Var(f(U)|V)=||W_f||²−||T W_f/lambda0||²≤2 E_D. Thus each color tensor sum is bounded above by 2 E_D; for f in a finite-energy band <=Lambda this is <=(1−exp(−2a Lambda))||W_f||². Summation over colors pays only Nc, bounded by local geometric conflict degree. Conversely a proved lower of c a ||W_f||² on the tensor sum for the actual late source implies physical energy >=c/2 in that state. In the first-derivative bound with 1/(6 beta), the needed unweighted signed mean derivative sum is order beta a ||W_f||², not beta ||W_f||² per elementary slice. A uniform order-one loss per elementary slice is impossible for fixed finite physical energy as a→0. A genuine fixed-physical-block comparison has different scaling. The same conditional orthogonal detector estimate on a finite physical ring is a single-cut diagnostic not requiring psi; it must not be substituted for the actual reflected two-cut product without proof.

## 3. Two direct checks of effective interaction order

Let H_k be the integrated conditional ANOVA mass of degree k, over a fixed color or sum over colors. Independently redraw active links with probability theta in the pinned conditional law. Half the mean square change is

    V(theta)=sum_{k>=1} [1−(1−theta)^k] H_k,    Gamma=V'(0)=sum k H_k.

Since (1−(1−theta)^k)/k decreases with k, for K≥1, theta∈(0,1],

    sum_{k>K} k H_k <= [Gamma−V(theta)/theta] / [1−(1−(1−theta)^(K+1))/(theta(K+1))].

In particular the reciprocal denominator is at most 2 when theta(K+1)≥2. This is an exact sparsity-tail certificate if the actual Gamma and V(theta) are known. A finite list of fixed positive theta tests alone does not bound Gamma: adding H_N=N^(-1/2) changes each V by at most N^(-1/2) but adds sqrt(N) to Gamma. For a stronger sufficient mixed test, conditional inverse thinning R_epsilon=product_e (Id+epsilon(Id−E_e)) on the product color law gives sum (1+epsilon)^(2k)H_k as its squared centered norm. The positive binomial expansion shows

    2 epsilon² sum k(k−1)H_k <= sum [(1+epsilon)^(2k)−1−2epsilon k]H_k.

A source-relative bound on this excess would imply the effective-degree condition in #278. Ordinary forward thinning gives no such inverse-tail bound.

## 4. Actual Wilson limitation of propagation alone

On a fixed nondegenerate cut select k spaced active links of a color and one private spatial plaquette trace character per chosen link, touching no other selected link. Take f as the product of the same SU(2) character chi_n of those holonomies (dimension n+1). Conditional on the pins each factor depends on exactly one active quaternion; its mean has absolute value <=(n+1)r_{n/2}(6 beta), by central convolution and character bound. Its conditional variance is >=exp(−12 beta), using the pointwise vMF lower relative to Haar and Var_Haar(chi_n)=1 for n>=1. Thus if delta_n=exp(12 beta)(n+1)² r_{n/2}(6 beta)², its ANOVA all-k component captures at least (1+delta_n)^(-k) of the total product second moment conditionally. At fixed beta and k, delta_n→0 as n grows. A2/A1 for these functions can therefore approach k−1, even with the actual Wilson spatial measure. At each fixed finite cutoff the positive physical transfer is injective with dense range, so any of these functions in the invariant sector can be approximated by a fixed finite transfer power of bounded sources in L²; the finite-cut ANOVA quadratic forms are continuous. There is no source-independent exact degree bound just from finite propagation. This argument has no uniform bound on input norm, input stencil, or physical energy, and does NOT refute a source-specific estimate for the registered fixed polynomial along the actual scaling sequence.

The actual target remains a quantitative signed detector overlap or effective-degree bound for the physically propagated registered shear, compatible with the ordered limits and repeated late readings. None of the above establishes D(u+b)<=q D(u) with cutoff-uniform q<1 or a mass gap. Main unchanged.
