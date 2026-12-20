# Registered compact Ward shells and a finite-step force-variance budget

2026-12-20. Independent continuation of #64, #209–210 and #260; no change to main requested. This is a conditional spectral certificate, not a proof of continuum mass gap or of a new uniform Wilson dynamical estimate.

## 1. Actual registered fields and scope

Pin upstream yang-mills-group/YM at 319ecd5274241200b27bb5b143a59133fd670ea6, submissions/openai-20261028. Source slots are the actual registered shear and its reflected/conjugate partner; do not substitute a clover polynomial. The degree-four force field in direction b is the signed smear

F_chi = - sum_a energy[a,b](partial_a chi).

The lattice tokens for its components are the degree-four representatives S.representative 4 (F.sector.energy a b). S.rep in submission/HierarchyBridge.lean (publicReconstruction) identifies their quotient tags exactly. See submission/YM/Euclid/Stress.lean (Window, shellGrad, StressLaws), submission/YM/Spec/Closed.lean (Locals.charges, Locals.derivatives, Materializes.transport), submission/YM/Euclid/Differential.lean (Derivatives.kernels), and checks/AcceptanceSpec.lean (TranslationWard). The sign is fixed: F_chi inserts the positive coordinate derivative. Opposite moving directions have opposite derivatives. No independent renormalization or arbitrary force coefficient is fitted.

Locals.charges and Locals.derivatives give the Ward identity directly on the unselected continuum table S, and AcceptanceSpec gives it separately in every phase. HierarchyBridge.wilsonLimit and submission/PublicWilson.lean (SeparatedTest, Converges) identify the unselected table as the ordered Wilson limit for fixed compact separated tests. Thus no differentiation under a phase integral is needed to identify the unselected force insertions. No ordinary Wilson equality to a selected phase is asserted here; a phase bridge and the registered shear gap transfer still need their own hypotheses.

Use fixed compact smooth source bumps A and B_r, with B_r obtained by rigid translation along the transfer direction. Suppose the reflected pair C(r) has its positive Laplace representation C(r)=integral exp(-r E) d rho(E) on the separated domain. For b>0, r-b must lie strictly in that domain. Put B^b_r=B_(r+b)+B_(r-b)-2B_r, and D(r)=<A B^b_r>. Then

D(r)=integral exp(-r E) 2(cosh(b E)-1) d rho(E).

It is positive if the registered smear has nonzero positive-energy spectral weight; the zero-energy atom is removed. These statements concern this fixed compact reflected smear, NOT sharp-time slices, growing spatial smears or arbitrary cutoff-dependent normalizations. Matching another reading requires a separate controlled approximation.

## 2. Three nested shells and finite differences

For a fixed interval of r values choose smooth compact windows chi_1, chi_2, chi_3 equal to 1 on the swept moving triplet support; choose supp chi_i strictly inside the open unity region of chi_(i+1); require the outer support to avoid the fixed spectator A. The derivatives of the windows occupy mutually separated compact shells, away from both source supports. This is possible whenever the compact swept support stays disjoint from the fixed source with positive clearance. Otherwise partition the integration into sufficiently small subintervals and use termwise windows where eligible. There is no claim a flat infinite spatial collar is compact.

Apply the Ward identity to the moving slot, with the outer force as a spectator, then with both outer forces as spectators. All configurations are collision-free. Since the translation derivative of the moving test is minus its spatial derivative, integration by parts gives D^(k)(r)=<A B^b_r product_{i=1}^k F_i> for k=1,2,3 (use outermost k windows). No contact term, no derivative of a finite-cutoff limit. The actual forces are signed linear combinations, not necessarily positive Euclidean random variables.

For h>0, define M_k(r)=(-1)^k Delta_h^k D(r)/h^k, k=1,2,3. This equals (-1)^k times the k-force reading with the moving test averaged over the k-fold shift cube [0,h]^k. The averaging is fixed and smooth with compact support. Its arity is k+2, all labels registered, and all supports separated. These are therefore ordinary separated Wilson tests: take mesh first at each suitable fixed period, then the increasing-volume limit, and only then vary watchpoints. The identity is an equality of the ordered LIMITS, not a finite-cutoff Ward assertion.

Let mu_r be the normalized positive measure with density exp(-r E) 2(cosh(b E)-1)/D(r) against rho. Set Y=1-exp(-h E). Then h^k M_k/D = E_mu[Y^k]. In particular

v(r)=h^2 (M_2/D-(M_1/D)^2) >=0.

For different increments h,k, the analogous mixed second difference gives Cov_mu((1-exp(-h E))/h,(1-exp(-k E))/k)>=0 by the monotonicity of both functions of E. This is a spectral covariance, not a claim about signs of arbitrary finite Wilson force correlators. Letting h,k tend to zero after the limits gives the spectral energy variance when there is exponential slack.

## 3. An independently testable third-force certificate

Write D_j=D(r0+jh), y_j=E_j Y=1-D_(j+1)/D_j, x_j=1-y_j>0, v_j=Var_j Y, and kappa_j=E_j[(Y-y_j)^3]. The same four readings D_j,...,D_(j+3), or the fixed compact force tests above, determine these numbers exactly. Under the next tilt, d mu_(j+1)=(1-Y)d mu_j/x_j. Expanding the first two moments gives

y_(j+1)=y_j-v_j/x_j,

v_(j+1)=v_j-kappa_j/x_j-v_j^2/x_j^2.

Thus y_j decreases to 1-exp(-h m_*), where m_* is the infimum of the support of the filtered spectral measure. The limit follows by positive Laplace tilt concentrating on every interval above its lower edge, not from an assumed gap.

Suppose on every late step j>=J one could prove the independent signed-moment inequality

kappa_j+v_j^2/x_j >= gamma v_j^(3/2),   gamma>0.       (A)

For v_j>0 this implies

sqrt(v_j)-sqrt(v_(j+1)) >= (gamma/2) v_j/x_j.

Indeed divide v_j-v_(j+1) by sqrt(v_j)+sqrt(v_(j+1)) <= 2 sqrt(v_j); if v_j=0 the loss is zero and stays zero. Summation proves

y_infinity >= y_J - 2 sqrt(v_J)/gamma.

If the right side is a strictly positive c, the actual compact filtered source has fixed-step contraction D_(j+1)<= (1-c) D_j for all j>=J, and m_* >= -log(1-c)/h. A weakened version allows exceptional bad steps, provided the sum over them of v_j/x_j+(2/gamma)(sqrt(v_(j+1))-sqrt(v_j))_+ is at most B; subtract B from the calibrated lower bound. This is a sufficient third-moment sign/budget test, not a necessary characterization of a gap. No bound (A) or exceptional budget is proved for Wilson here.

## 4. Limits and obstructions

A gapless gamma spectral density gives D(r) proportional to r^(-alpha), so y~alpha h/r, v~alpha h^2/r^2, kappa~2 alpha h^3/r^3. Both the skewness and calibration asymptotically saturate, rather than give positive room. Even finite absolute total variance is insufficient: it can exhaust the whole initial loss budget. The improved conserved stress of a free massless scalar in four dimensions has a separated shear correlation proportional to r^(-8) along the axis, hence filtered D~const*r^(-10) for fixed local smears with nonzero leading amplitude. Translation Ward identities and all separated derivatives coexist with zero spectral edge in that comparison theory.

A true gap need not imply (A): take positive energies m+2^-n, choose successive weight ratios exp(-t_n(2^-n-2^(-n-1))) with rapidly growing t_n, e.g. 2^(3n). Near successive crossover times two adjacent atoms exchange dominance; on approach the variance increases, violating (A) for any positive gamma. The other atoms are exponentially suppressed away from their respective crossing windows. This is a positive spectral counterexample, not a Wilson stress counterexample. Conversely taking m=0 gives gapless mixtures with arbitrarily late long near-single-atom windows: tiny normalized variance at sparse watchpoints cannot certify a tail. A finite set of checks cannot distinguish a sufficiently weak slow component.

Actual remaining input: a Wilson-specific separated three-force estimate (A) with strict calibration, or another summable tail loss bound, for a fixed source covered by the registered gap-transfer theorem and the required phase/limit order. Compact Ward identities alone supply neither such estimate nor mass gap. No claim of a new Lean proof or finite-cutoff translation Ward identity.
