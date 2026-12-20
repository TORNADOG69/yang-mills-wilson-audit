# Quantum marginal control and ordered one-cut row-angle obstruction

20 December 2026. After [#251](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/251), [#258](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/258) and [#259](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/259). The Wilson kernel marginal estimate is exact; the rare-chain example is an anisotropic gauge-compatible comparator, NOT the selected isotropic P_q.

## 1. Operator-level marked marginal tails

At fixed compatible finite Wilson P=2H lattice steps, k even, ℓ=P/k, H=s+ℓ+r, positive transfer T, K=T^H, J=T^s A T^r, Z=Tr T^P, D=||J||HS²/Z, R_k=(Tr|A|^k/Z)^(2/k). For u>1, 2u≤k, d=P(u−1)/(2u)≤s, factor T^(−d)J as T^(s−d) A T^r on support (all right-side powers nonnegative). Reciprocal Schatten exponents sum to 1/(2u), hence ||T^(−d)J||_{2u}^{2u}≤Z R_k^u. For arbitrary orthogonal projection Q in the cut Hilbert space, use Hölder with p=2u/(u−1):

    ||QJ||HS² ≤ ||Q T^d||_p² ||T^(−d)J||_{2u}².

Compression trace Jensen bounds ||Q T^d||_p^p≤Tr Q T^P: diagonalize Q T^(2d) Q on its range, apply scalar convexity with exponent p/2 to each eigenvector, sum (dp=P). Thus

    ||QJ||HS²/Z ≤ R_k (Tr Q T^P/Z)^(1−1/u).                  (1)

This holds for arbitrary Hilbert projections, not just multiplication by a cut event, and at the other end using r in place of s. Equivalently for D>0 and normalized densities ρ_J=JJ*/||J||HS², ρ_T=T^P/Z, the sandwiched Rényi entropy of ρ_J relative to ρ_T of order u is at most u/(u−1) log(R_k/D). Indeed its trace expression is Z^(u−1)||T^(−d)J||_{2u}^{2u}/||J||HS^{2u}≤(R_k/D)^u. These formulas use positive-power factorizations or finite supported spectral truncations, not bounded inverse on all states. They give marked spectral tightness if actual thermal projections are tight, not control of the rank or joint endpoint relation themselves.

## 2. Exact bounded row-angle criterion

Full paired cut law μ=K²/Z, f=J/K. Near-only conditional projection onto functions of first cut X corresponds to row-wise Hilbert-Schmidt projection Π_X J onto the span of K_x, i.e.

    (Π_X J)(x,y)=K(x,y) ⟨J_x,K_x⟩/||K_x||²,
    E|f−E[f|X]|²=||J−Π_XJ||HS²/Z.

Normalize T's top eigenvalue to 1 with normalized positive vacuum ψ. Write K=ψ⊗ψ+K_exc, j=Jψ, J=j⊗ψ+J_exc, J_exc=J(I−Πψ). Set w(x)=||K_x||²=ψ(x)²+r(x), r(x)=||K_exc(x,·)||². Since ⟨K_x,ψ⟩=ψ(x), the residual of projecting the rank-one j⊗ψ is exactly squared norm ∫|j|²r/w. Hence

    ||f−E[f|X]||₂ ≤ ||J_exc||HS/√Z + [Z^−1 ∫ |j(x)|² r(x)/w(x) dx]^(1/2).    (2)

Here 0≤r/w≤1: no division by ψ² in the integrand. Under thermal one-cut μ_X=w/Z, E(r/w)=(Z−1)/Z; and |j|²≤diag(JJ*). #251 marginal moments give second squared term at most R_k[(Z−1)/Z]^α, α=1−1/u≤2s/P. But α shrinks at fixed near physical guard as period grows. Far-column HS mass in (2) may vanish under the right-end estimate (1) if thermal tails and repeat normalization cooperate; neither that nor trace convergence proves the source-weighted row term vanishes.

A sufficient additional input (with ordered thermal excess vanishing) is uniform integrability of |j/ψ|²/D0 under vacuum cut law ψ²dx across the ordered family, since E_vac(r/w)≤∫r=Z−1 and r/w bounded. Or directly bound the term in (2) for the actual marked rows at both readings against D0. Fixed-period one-cut moments alone do not supply this.

## 3. Fixed-polynomial comparator with unique vacuum and true positive physical gap

Take one binary loop-sign chain with stationary π=(1−ε_a,ε_a), ε_a→0. Normalize vacuum ψ=(√(1−ε),√ε) and excited vector e=(−√ε,√(1−ε)), T=|ψ><ψ|+λ|e><e|, λ=e^(−ma) with fixed m>0. T positive definite, strictly positive entries. Let D be multiplication by indicator of the rare state. Use two independent copies and fixed bounded bare polynomial mark on a two-step cell

    S=(D_1(t+2a)−D_1(t))(D_2(t+2a)−D_2(t)).

It is time-reflection EVEN about cell midpoint. Normalize by c_a=ε_a(1−ε_a)(1−λ²)^2, independent of period. In one-spin energy basis [T²,D]=√(ε(1−ε))(1−λ²) B, B=[[0,1],[−1,0]] (overall commutator sign irrelevant to product). Thus normalized A=B⊗B exactly symmetric. Every fixed separated moment is finite trace of fixed A with physical powers of T and converges as mesh is removed. Full limiting transfer has energy levels {0,m,m,2m}, unique vacuum and strictly positive gap m; Z_P=(1+e^(−m P_phys))² tends to 1 in outer period limit, uniformly over meshes with compatible physical P. There is no hidden degenerate vacuum.

Let N=P_phys/a be even, H=N/2, n_s+n_r+2=H, J=T_pair^{n_s} A T_pair^{n_r}. Then the full two-cut norm is exactly

    ||J||HS²/Z = (λ^(2n_s)+λ^(2n_r))²/(1+λ^N)².

Mesh removal first at fixed near physical s=n_s a>0, then P_phys→∞, gives e^(−4ms)>0. Yet closing the far cut produces one-cut numerator diag(JK), whose one-spin factor has energy-basis offdiagonal entries λ^(n_r+H) and −λ^n_s; in configuration basis diagonals are ±√(ε(1−ε))(λ^(n_r+H)−λ^n_s). Product diagonal is O(ε). The ordinary diagonal weight factors π_i+λ^N(1−π_i) are bounded below in mesh limit at EACH FIXED P. Hence the one-cut norm²=O_P(ε²)→0 before outer period extraction. Far-column J_exc vanishes as outer r grows, but j=λ^(2n_s)e⊗e concentrates on rare,rare row, where r(x)/w(x)→1 at fixed P in mesh-first order. The bounded residual in (2) tends in outer limit to e^(−4ms), not zero. Also the rare-row ordinary thermal mass after mesh is e^(−2mP_phys)/Z, with marked row energy e^(−4ms); its v_X L^u term scales as exp[−4ms+2mP_phys(1−1/u)], exhibiting the shrinking exponent restriction above.

Gauge comparison realization: a Z2 spatial graph consisting of one contractible plaquette cycle has loop sign as gauge-invariant cut state. Temporal Wilson convolution yields tanh K_eff=(tanh β_t)^4; spatial plaquette field h gives the diagonal field. Any such symmetric two-state T satisfies K_eff=(1/4)log(T++T--/T+-²)>0 and h=(1/2)log(T++/T--)≥0, up to irrelevant scalar. Two disjoint cycles give the product. This is a fixed bare gauge polynomial on a product anisotropic geometry with cutoff-dependent couplings, not the actual isotropic SU2 theory or P_q. The countermodel concerns insufficiency of transfer/moment/one-cut information to establish ordered row recovery; it does not challenge the registered Wilson mass gap. No conclusion from a cutoff-wise Perron limit with limits interchanged.

Independent audits checked the projection factorization, bounded row angle and exact finite transfer comparison. **No continuum mass-gap proof or its disproof.**
