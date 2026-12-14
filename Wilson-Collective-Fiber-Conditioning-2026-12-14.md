# Collective link conditioning: an exact Wilson midpoint bound and the two-link obstruction

14 December 2026. Follow-up to [#103](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/103) and [#102](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/102). The midpoint result is for the exact interacting Wilson transfer; the two-link witness is not a gauge model.

## 1. A collective estimate after conditioning on neighboring times

Use the finite spatial Wilson ground-state path law of #103. Let X,Y,W be successive spatial slices, separated by the lattice spacing a. For a spatial link set S, condition on G=(X,W,Y outside S). For any f of Y,

    E Var(f(Y)|G) ≤ E Var(f(Y)|X) = <f,(I−T²)f>.

The identity is stationarity and reversibility, and the inequality is total variance. In a physical spectral window [0,E] the right side is at most (1−exp(−2aE)) ||f||², with no cost in the number of omitted links, for this particular finer conditioning.

If no spatial plaquette contains two links of S, the law of Y_S at fixed G is exactly a product. The three-slice density is proportional to ψ(X)K(X,Y)K(Y,W)ψ(W). The middle spatial weight is the full Wilson weight M(Y)² and each temporal factor contains one middle link in temporal gauge. Each omitted link thus has Haar density proportional to exp(β u·s_e) with s_e the sum of its four spatial and two temporal staples, with no vacuum-wavefunction factor depending on that middle link. This requires neither small fields nor a truncation.

In particular take g_e(Y) depending on at most one link e of S (and otherwise only the outside links), and set r_e=g_e−E(g_e|G). The residuals are pairwise orthogonal at fixed G. For deterministic weights w_e the exact collective estimate is

    |E[(Σ_e w_e r_e) f(Y)]|²
    ≤ (Σ_e |w_e|² E Var(g_e|G)) <f,(I−T²)f>.

This is Cauchy–Schwarz after subtracting the conditional mean of f; the cross terms in the residual norm vanish by independence. It applies, for example, to the one-link terms of a marked plaquette observable on one plaquette-independent class. It does not apply directly to the conditional means, or to an arbitrary shear monomial with several links of the same class without decomposing that monomial further.

## 2. The precise posterior term not controlled by that estimate

Put Z=Y outside S and P_S=E(·|Z) on L²(μ). Exactly,

    ||(I−P_S)f||² = E Var(f(Y)|G) + E Var(E[f(Y)|G] | Z).

The first term is now bounded collectively at O(a) on fixed low energy bands. The second term is the collective information about S conveyed by the neighboring slices; it is not bounded by independence at fixed G. For the normalized shear objective in #64 it remains necessary to estimate the surviving conditional means in a cutoff-uniform relative correlation, or to find a substitute for that estimate. Neither term should be replaced by a covariance in an arbitrary Gaussian comparison measure.

## 3. Full-support sharpness test for the direct kinetic argument

Take x,y∈{−1,+1}² with joint weight

    exp(β(x₁y₁+x₂y₂) + 3β(x₁x₂+y₁y₂)).

The cross-time likelihood factor is precisely the two-link antipodal Wilson kinetic factor, but the left and right priors are Ising weights, not Wilson vacuum conditionals. All entries are positive. The conditional chain T has the common marginal as its reversible law, and it is nonnegative as an operator: the symmetric joint weight matrix is the tensor product of the two positive single-link kinetic matrices conjugated by a positive diagonal multiplier. f(y)=(y₁+y₂)/2 belongs to the one-dimensional odd-under-global-sign, symmetric-under-exchange sector, and hence is an eigenfunction. The mean is zero. For q=exp(2β), the row at x=(1,1), in units of its aligned matched weight, has weights 1,q⁻²,q⁻⁴,q⁻⁴ for y=(1,1),(−1,−1),(1,−1),(−1,1). Therefore

    λ=(1−q⁻²)/(1+q⁻²+2q⁻⁴),   1−λ² ∼ 4q⁻² = 4 exp(−4β).

Thus the two-link exponent of the direct block bound in #103 is asymptotically sharp even for full-support priors, identical on both sides and with only a two-body local weight. At the specified Wilson trajectory this scale is smaller than a, so merely tensorizing the kinetic factor with arbitrary correlated priors cannot supply the needed bound. This does not establish a corresponding obstruction for the actual Wilson ground state. The key distinction is the posterior term in §2.

Exact replay: for rational q, each row can be constructed as q^[(x₁y₁+x₂y₂+3x₁x₂+3y₁y₂)/2]. The exponent is an integer. Normalize each row, apply it to f in all four states, and compare to the displayed eigenvalue. No eigenvalue fitting is required.
