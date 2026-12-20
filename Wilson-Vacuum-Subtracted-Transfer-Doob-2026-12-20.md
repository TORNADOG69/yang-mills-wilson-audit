# Wilson transfer excitation response and local Doob comparison (2026-12-20)

Scope: finite cutoff, actual SU(2) Wilson transfer, with the physical gauge-invariant restriction. No claim of a uniform physical gap or of a lower bound for the registered shear.

## 1. Exact vacuum-subtracted responses

Write T=MKM with K the product temporal convolution, normalized by each trivial Fourier coefficient, M=exp(-S_sp/2). B=K^(1/2)M, T=B*B and T_hat=BB*. On an isolated positive differentiable eigenbranch, polar partners have the same eigenvalue. Vary one temporal coupling beta_e. Its Fourier multiplier is r_j=I_(2j+1)(beta_e)/I_1(beta_e), and G_e=partial_beta log r_j. Because G_e commutes with K, T_hat'={G_e,T_hat}/2. Therefore

    partial_beta_e (a E_n) = <G_e>_vac,polar - <G_e>_n,polar,

where a E_n=log(lambda_0/lambda_n). Varying one spatial coupling instead gives T'=-{d_p,T}/2, d_p=1-ReTr(U_p)/2, so partial_beta_p (a E_n)=<d_p>_n-<d_p>_vac. In a degenerate isolated cluster diagonalize the compressed derivative. A common scalar normalization cancels. These identities do not differentiate a changing mesh or a moving volume. Absolute thermal moment bounds do not give a signed excess.

For an antipodal reflected numerator N=Tr(A* D_L A D_R) whose A is independent of the varied seam couplings, its normalized electric derivative is the expectation of G_L+G_R under the positive weights (D_L)_alpha (D_R)_gamma |A_(alpha,gamma)|^2. For two numerators on the same ring with the same varied seams, the denominator cancels in the logarithmic ratio derivative. Couplings inside A cannot be varied without the additional derivative of A.

## 2. Uniform electric-score estimate

For beta>=1 and n=2j+1>=2, write R_n=I'_n/I_n and d=R_n-R_1. The Bessel equation gives

    d'+(R_n+R_1+1/beta)d=(n^2-1)/beta^2.

The regular small-beta solution is positive. R_n=n/beta+I_(n+1)/I_n; the ratio is in (0,1) by its Riccati equation. R_1>=1/2 for beta>=1 (R_1>=1/beta through beta=2, and at a later crossing of 1/2 the derivative 1+1/beta^2-R_1/beta-R_1^2 is positive). Integrate the positive ODE on the last interval of length beta/[2(beta+n+2)] to obtain d>=c(n^2-1)/[beta(beta+n)]. For the upper bound, beta d <= n-1+beta from the ratio bound; for n<=beta and beta>=2, integrate from beta/2 using damping >=1, with the same crude bound at the starting point, to get d<=C(n^2-1)/beta^2. Compact beta in [1,2] is covered by the crude bound with adjusted constants. Hence uniformly

    c (n^2-1)/(beta(beta+n)) <= G_j <= C (n^2-1)/(beta(beta+n)).

j=0 gives exactly zero. This includes thermally populated j growing as sqrt(beta). The comparison is a single-link score, not a comparison of vacuum-subtracted sums. In particular high spin cannot be treated by a fixed-j asymptotic.

## 3. Local excitation form without a thermal trace ratio

Use the unprojected product kernel on the full compact link cut. Its strictly positive Perron vector psi is gauge invariant (uniqueness and gauge symmetry), so the same vacuum and quadratic form apply on the invariant subspace. Normalize ||psi||=1. Let pi=psi^2 Haar and rho(U,V)=psi(U)T(U,V)psi(V)/lambda_0 relative to double Haar. Its marginals are pi. For W=psi f,

    <W,a(H-E_0)W> >= <W,(1-T/lambda_0)W> = (1/2) E_rho |f(U)-f(V)|^2.

The logarithm inequality follows spectrally from -log s >= 1-s. Fix all U links except one q. Then the conditional joint density of q,V has form alpha(q) omega(V) exp(beta q dot V_e) with positive base weights. For either conditional channel q->V or V->q, the likelihood ratio of two rows has ratio of maximum to minimum at most exp(4 beta), since q and V_e are unit quaternions. For a normalized likelihood ratio l in [m,M] with M/m<=R, TV<= (M-1)(1-m)/(M-m) <= (sqrt(R)-1)/(sqrt(R)+1). Thus the roundtrip q->V->q is reversible positive with TV coefficient at most tanh(beta)^2. Its centered L2 norm is bounded by this coefficient: for bounded centered real g, ||L^k g||_infty <= tanh(beta)^(2k) osc(g); spectral theorem and density yield the bound, then extend to complex functions. Consequently

    E[Var(f(U)|V,U_rest)] >= sech(beta)^2 E_pi Var(f(U)|U_rest).

Conditional centering in the edge form yields, for every fixed link e,

    <psi f,(H-E_0)psi f> >= sech(beta)^2/(2a) E_pi Var_e(f).

No assumption of a physical gap, global trace ratio, or product ground-slice probability was used. One cannot sum this inequality over all links: even a product reference permits a product of centered spins with each conditional variance equal to its total variance. A coherent block of N spins under arbitrary jointly correlated base weights reduces to two signs coupled by exp(N beta xi eta), giving conditional variance sech(N beta)^2. Thus the crude prior-independent block coefficient cannot replace a genuine source-relative bound. Neither example is a claim about the selected Wilson vacuum.

## 4. Remaining actual-source problem

The score estimates and the local energy lower bound must be applied to the *actual* late registered shear or its spectral support, with a lower bound on retained conditional variance/excess and a legitimate physical-volume scaling. A local finite-cutoff bound is not a uniform lower bound after refinement. Compressing transfer to coarse labels may discard low-energy states. In particular no inference of D(u+b)<=q D(u) with uniform q<1 has been obtained. Main remains untouched.
