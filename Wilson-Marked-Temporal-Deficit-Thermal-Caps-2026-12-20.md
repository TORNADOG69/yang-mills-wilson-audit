# Marked temporal deficit tails and thermal cap comparison

20 December 2026. Actual finite isotropic SU(2) Wilson transfer. Complement to the spatial-only cut-cylinder estimates in #265 and the vacuum Doob form in #276. Results are cutoff-wise; no continuum mass gap claimed.

## 1. A marked temporal Chernoff bound with ONE energy error

Use the unprojected positive temporal-gauge kernel T=M K_beta M and its invariant Perron vector psi, normalized in Haar L2. Let lambda0 be its Perron root, pi=psi² Haar and rho=psi(U)T(U,V)psi(V)/lambda0 times double Haar. On the invariant sector this is the actual physical transfer. W=psi f, ||f||²_pi=1, and put E_D=<W,(1−T/lambda0)W>. Then E_D=1/2 E_rho|f(U)−f(V)|². In a physical spectral band H−E0≤Lambda, E_D≤1−exp(−a Lambda).

For deterministic temporal link slots S in a SINGLE transfer step, d_e=1−U_e dot V_e. Weaken their temporal couplings to (1−theta_e) beta with 0≤theta_e<1. The kernel is T_theta=T exp(sum theta_e beta d_e) in raw deficit normalization. The normalized convolution multipliers r_j increase with beta (#276). Hence K_weak≤[product z((1−theta_e)beta)/z(beta)] K_beta in Loewner order, and the same for T with M at both sides. Here z is the trivial raw deficit coefficient, not the unnormalized exp(beta q dot v) coefficient. By the SU(2) Haar scaling bound of #36, the product R≤product (1−theta_e)^(-3/2). All inequalities hold also on the unprojected space. No larger volume trace is used.

Let h=|f| and W_abs=psi h. For any exchange-symmetric event B on this edge,

    E_rho[|f(U)|² 1_B] = E_rho[h(U)h(V)1_B] + (1/2) E_rho[(h(U)−h(V))² 1_B].

The second term is at most E_D (reverse triangle). The first uses a NONNEGATIVE product, so exponential tilting inside the pointwise integral is legitimate. If sum theta_e beta d_e≥t on B, it is at most exp(−t)<W_abs,T_theta W_abs>/lambda0≤R exp(−t). In particular, for m distinct slots and v>3/2,

    E_rho[|f(U)|² 1_{sum_S beta d_e ≥ vm}]
    ≤ exp(−m[v−3/2−(3/2)log(2v/3)]) + E_D.

Optimize theta=1−3/(2v). The E_D error occurs ONCE, even when m grows. For a union of symmetric events use a union bound only on the nonnegative product term; still add E_D once. This is not a bound on simultaneous classical electric spin labels. It controls actual temporal plaquette deficits in the ground-transformed edge law, not arbitrary nonsymmetric events or arbitrary finite-period two-cut forecast densities.

## 2. Thermal cap comparison for the actual local pair

Fix Urest with one live spatial link q=U_e. Choose a spatial plaquette through e, let q0=q0(Urest) be its alternate three-link transport with the orientation giving d_sp=1−q dot q0. Then |q−q0|²=2d_sp. Let A be the product cap |q−q0|≤R0/sqrt(beta), |V_e−q0|≤2R0/sqrt(beta). Its complement is contained in the union of spatial bad d_sp>R0²/(2beta) and temporal bad d_e>R0²/(2beta) by the triangle inequality. By #265 (4) for W in the finite-energy band, and section 1,

    E_rho[|f(U)|² 1_(A complement)] ≤ C exp(a Lambda−c R0²) + 1−exp(−a Lambda).

Constants do not grow with mesh or volume for the fixed face and edge. This is a bound on marked mass, not on the ordinary probability alone.

Conditioned on Urest, the joint q,V density has positive priors alpha(q) omega(V) and interaction exp(beta q dot V_e). On the product cap, absorb linear and constant pieces around q0 into the product priors. The remaining exponent beta(q−q0) dot (V_e−q0) has absolute value ≤2R0². Relative to the normalized product cap law, joint density lies between exp(−4R0²) and exp(4R0²), and so do its marginals. By the variational characterization of conditional variance (inf over predictors of V),

    E[Var(f(q)|V,Urest,A)|Urest,A] ≥ exp(−8R0²) Var(f(q)|Urest,A).

In detail, lower the joint integral by exp(−4R0²), minimize under the product prior (best predictor is constant), then compare the q marginal back to the cap law using its upper density bound. Conditional variance decomposition and E_D centered at the best V,Urest predictor now give

    <W,(H−E0)W> ≥ exp(−8R0²)/(2a) E_rho[P(A|Urest) Var(f(q)|Urest,A)].

The coefficient for fixed R0 is independent of beta, replacing the full worst-case exp(−2beta) penalty for this retained cap form. All variables are actual Wilson configurations; no Gaussian approximation or chosen replacement for the registered polynomial has been introduced.

## 3. Limitation of discarding the cap complement

Small marked mass outside A need not make the true conditional variance equal to the retained cap variance. Writing t=P(A|Urest), the variance decomposition contains t(1−t)|m_A−m_Ac|² and (1−t)Var_Ac. In particular replacing the cap mean by the full mean costs a cross term E[(1−t) E(|f|²|Urest)], which is not the marked bad mass E[|f|²1_Ac]. The available tail estimate does not bound this mixed term relative to the conditional variance. Likewise, projecting f to a finite-energy band does not prove that the actual late registered shear is quantitatively retained by these local updates. A source-relative lower bound across physical blocks (with appropriate joint variance, not a naive sum of bounded edge forms) remains required. No uniform D(u+b)≤q D(u) for q<1, no mass gap, and no change to main.
