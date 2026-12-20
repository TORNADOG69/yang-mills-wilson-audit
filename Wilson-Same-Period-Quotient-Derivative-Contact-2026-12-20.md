# Same-period two-cut quotient derivative: exact identity, contact alternative and obstruction

20 December 2026. Actual finite Wilson ring and marked antipodal forecast, with a separate abstract counterexample. Extends #255, #265 and #277. The required contact-free source-relative temporal denominator bound is still open.

## 1. Exact integration by parts before taking absolute values

At fixed even P lattice steps put H=P/2, K=T^H, J=T^s A T^r, s+r+ell=H, A supported in a fixed marked cell of length ell, guards s,r≥1, Z=Tr T^P. Define m=J/K on both spatial site cuts, mu=K² Haar/Z. For a fixed unit left Haar derivative D in one endpoint link, integration by parts gives exactly

    Z ||D m||²_L2(mu) = ||D J||²_HS + integral |J|² (D²K/K) dHaar.

Indeed expand K²|D(J/K)|²; cross term −D|J|² D logK integrates to |J|² D² logK, and adding |J|²(D logK)² gives the identity. Complex J is allowed; K is real strictly positive. No estimate of a disconnected square is needed. For a physical gauge-projected first slab, the positive temporal Haar integral with local endpoint derivative can be differentiated before bridge averaging. Local SU(2) deficit derivatives |D d_p|≤C sqrt(d_p), |D²d_p|≤C yield

    D²K/K ≤ C beta [1+ sum_(endpoint incident spatial) beta d_p + E_bridge(beta d_temporal incident)].

Spatial endpoint term is controlled under |J|² by #265, and ||DJ||²_HS/Z≤C beta R_k by #255, R_k=(Tr|A|^k/Z)^(2/k), k=P/ell compatible even. Thus only the temporal bridge expectation remains in this sharp thermal derivative estimate. A sufficient same-ring bound is Z^(-1) integral |J|² K_theta/K ≤C R_k, where K_theta=T_theta T^(H−1) and T_theta weakens the chosen first-slab temporal face by fraction theta<1; K_theta/K=E_bridge exp(theta beta d_temporal). Operator order T_theta≤C_theta T does not by itself control this quotient under the marked distribution.

## 2. An exact positive same-period bound with a contact cell

Suppose J is the positive-path kernel with the signed scalar source S inserted inside the marked cell, and let A_2 be its kernel with |S|² inserted in the SAME cell. Let J_2=T^s A_2 T^r. Conditional Cauchy–Schwarz pointwise gives |J|²≤K J_2, so

    integral |J|² K_theta/K ≤ integral J_2 K_theta = Tr(J_2 K_theta*).

This is on precisely the original ring. T_theta has positive kinetic multipliers and is bounded in Loewner order by C_theta T after including the raw trivial-coefficient ratio for the single weakened temporal face, by #277. Hence ||T_theta||_(S^P)≤C_theta Z^(1/P) via eigenvalue monotonicity. Use Schatten Hölder in Tr(T^s A_2 T^r T^(H−1) T_theta) with reciprocal exponents s/P, ell/P, r/P, (H−1)/P, 1/P summing to 1. It gives the exact estimate

    Z^(-1) integral |J|² K_theta/K ≤ C_theta (Tr|A_2|^k/Z)^(1/k).

A_2 need not be positive semidefinite for this norm estimate; its kernel is nonnegative. Together with section 1 this pays the full endpoint derivative at thermal scale O(beta) times R_k and the squared-mark-cell norm. For fixed bare local probes such a contact estimate can be useful. For the actual separated registered shear, however, A_2 has a coincident source square. Its norm need not be comparable to the separated R_k in the required cutoff/physical regime. This is not the desired contact-free bound.

## 3. Why positive-transfer traces cannot resolve the ratio alone

Abstract finite-state example, not the actual isotropic SU(2) Wilson law. Let X be the 2×2 swap, T=I+epsilon X, T_theta=I+epsilon M X with M→infinity, epsilon M→0. Both are strictly positive-entry selfadjoint positive definite for 0<epsilon M<1, and T_theta≤C T with C→1. Take fixed positive pads s=r and compatible fixed ell,H,P. Set A=c X with 0<c≤(T^ell)_12 so it is an insertion bounded in absolute value by 1 on cell paths (e.g. endpoint mark A/T^ell). Tr|A|^k/Z=2c^k/Z. J=T^s A T^s is off-diagonal c(1+O(epsilon²)) and diagonal O(c epsilon) for fixed pads; the J²-weight lies overwhelmingly on off-diagonal pairs. Meanwhile

    (T_theta T^(H−1))_12/(T^H)_12 ~ (M+H−1)/H.

Consequently integral |J|² K_theta/K normalized by Z R_k diverges at least linearly in M. Under the ordinary K²/Z law, off-diagonal mass is O(epsilon²), so ordinary ratio moments of any chosen finite orders remain bounded if epsilon decreases sufficiently quickly relative to M. Trace-power ratios for T_theta to T tend to 1. This shows that positivity, positive guards, a bounded insertion, ordinary moments and normalized repeated-mark trace controls alone cannot prove the marked quotient bound. The example is a positive-transfer comparison, NOT a counterexample to a Wilson-specific temporal plaquette estimate. Its varying fixed-state couplings are not the selected isotropic physical scaling.

## 4. Bridge and spectral limits

A one-step conditional forecast martingale on the same ring moves one cut into the interior, but the resulting marginal has density K_(H−1) K_(H+1)/Z rather than K_(H−1)²/Z. Thus ordinary conditional Jensen changes the marked norm to unequal-arc geometry and cannot simply import #265. Also averaging a fixed physical pad shift on both cuts controls energy differences, not absolute high-high thermal entries. Local vMF pinned connector fields can produce order-beta temporal score even at a flat initial spatial cut under adversarial pins. No uniform pointwise cap-free bound follows from Laplace semiconvexity alone. A bulk average over dense mutable faces can be paid by #252; that estimate excludes single temporal faces touching the cut. The target remains a Wilson-specific marked temporal bridge bound (or genuinely contact-free substitute) on the original full cut, and a source-relative physical lower response at arbitrarily late times. No uniform D(u+b)<=q D(u), q<1, no mass-gap proof; main unchanged.

### Directional normalized-score bound and a reflection-odd variant

For k=logK and a fixed-coefficient sum X of Haar rotations on left cut links (coefficients held fixed under X), the local action second derivative budget gives X²k≥−C beta ||a||²: conditional log-partition differentiation adds a nonnegative variance and the Wilson Hessian upper bound sums local plaquette incidence with bounded degree. Haar flow invariance and this semiconvexity imply E_mu exp(2t Xk)≤exp(C beta ||a||² t²), even conditionally on the opposite cut, for this fixed direction. Weighted Haar IBP also gives, for any smooth h,

    E_mu |h|²(Xk)² ≤ E_mu |Xh|² + C beta ||a||² E_mu |h|².

Integrate X(K²|h|² Xk)=0 and absorb the cross term by Cauchy. This treats the denominator score in terms of the actual marked gradient budget, without a contact source square, but is not an independent upper bound on the gradient itself. Tracing all independent link directions pays the cut area.

The abstract two-state counterexample above can also be swap-reflection odd with equal pads by taking A=c [[0,1],[-1,0]]. Then J=(1−epsilon²)^s A exactly, |A|=cI, and all marked weight is on the off-diagonal pairs. Conjugating by the swap changes its sign, and the same ratio divergence holds. This is also midpoint-time odd (A*=−A), so use the reflected alternating Schatten mark interpretation; it is not an example of the registered midpoint-even unfiltered shear.

A stronger reflection-matched abstract example uses T tensor T, and A=c(S tensor S), S=[[0,1],[-1,0]], on four states. A is real selfadjoint, odd under swap of either individual factor, even under exchange of factors. Equal guards give J=(1−epsilon²)^(2s) A, supported on simultaneous off-diagonal flips; c≤((T^ell)_12)^2 gives bounded insertion. Tilt only the first component of T tensor T. The quotient on marked support is the identical divergent one-factor ratio, with R_k=c²(4/Z)^(2/k). Thus even midpoint-even shear-type parity does not prove the ratio from abstract positive-transfer geometry.

Completing the square in the directional identity also gives a positive bridge force covariance bound: write X²k=Var_bridge(X S_arc)−E_bridge X²S_arc, where the latter is ≤C beta||a||². Then

    E_mu[|h|² Var_bridge(X S_arc)] + 2 E_mu|h Xk + (Xh)/2|²
    ≤ C beta||a||² E_mu|h|² + (1/2) E_mu|Xh|².

This is a dimension-independent marked directional quadratic form for deterministic directions, not an area-independent trace or mixed-force variance bound. It uses the actual (as-yet uncontrolled) marked gradient on the right.
