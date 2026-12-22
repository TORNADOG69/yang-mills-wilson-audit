# Signed block-form control in the interacting SU(2) rotor

11 December 2026. This follows [PR #4](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/4) and [PR #5](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/5). **Proved:** in the full electric-dominated rotor, the vacuum-centered multiplication correction has a volume-uniform signed low-energy form bound at fixed nonzero small magnetic coupling. Its size depends on the Euclidean norm of the link weights, not their absolute sum. No spin truncation or independent-face assumption is made. This is an upper bound, not a matching lower bound in the interacting rotor or a continuum result.

## Lemma

Use the unit-quaternion product metric on a finite product of SU(2) links. Write the positive ground state of H = −Δ/2 + V as Ω = exp(S), normalized, and let μ = Ω² dU. The generator L = Δ + 2∇S·∇ has ground-state-transformed energy operator −L/2. Suppose, uniformly over configurations,

- max_e |∇_e S| ≤ G;
- ||Hess S||op ≤ K;
- Ric − 2 Hess S ≥ ρ I for ρ > 0.

For any real link weights w, put B_w = Σ_e w_e (−Δ_e Ω)/(2Ω). For a normalized state ψ = Ω f in the energy form domain, with E = ⟨ψ,(H−E₀)ψ⟩ in the form sense,

    |⟨ψ,(B_w−μ B_w)ψ⟩|
      ≤ G (1+2K/ρ) ||w||₂ sqrt(2E).

In particular, for the spectral projector P_E onto energy at most E above the vacuum, the corresponding compression has operator norm at most the right-hand side. The same result holds on the gauge-invariant subspace when V is gauge invariant. All statements are at finite spatial lattice spacing.

## Proof

Let W be the parallel endomorphism of the product tangent bundle acting as w_e times identity on each link; set A = W∇S and C = (1/2)⟨∇S,W∇S⟩. Pointwise, ||A|| ≤ G ||w||₂ and ∇C = (Hess S) A, so Lip(C) ≤ KG ||w||₂. The exact chain and weighted divergence rules give

    B_w = −(1/2) div_μ A + C,
    div_μ A = div A + 2⟨∇S,A⟩,
    μ B_w = μ C.

Let P_t = exp(tL). The weighted Bochner identity with curvature lower bound ρ gives ||∇P_t C||∞ ≤ exp(−ρt) Lip(C): apply the scalar maximum principle to |∇P_t C|². Since μ P_t C = μ C and the manifold is compact, the gradient estimate also gives uniform convergence of P_t C to μ C for each finite box. Thus h = ∫₀^∞ P_t(C−μ C) dt solves −Lh = C−μ C with ||∇h||∞ ≤ KG ||w||₂/ρ. The solution identity follows by integrating −L P_t = −∂_t P_t against a smooth test function, then using uniform convergence; it does not require a uniform diameter bound. This is the compact weighted diffusion argument of [Bakry–Émery](https://numdam.org/item/SPS_1985__19__177_0/), used with the generator L, not L/2.

Weighted integration by parts now yields, for complex f,

    ∫ |f|² (B_w−μ B_w) dμ
       = Re ∫ conjugate(f) ⟨∇f, A+2∇h⟩ dμ.

Cauchy–Schwarz and the ground-state energy identity E = (1/2)∫|∇f|²dμ give the result first on smooth functions and then on the form domain by density. For the compression use self-adjointness and the bound on the quadratic form for every unit vector in the spectral subspace. Gauge invariance follows because Ω, Δ_e and therefore B_w are invariant under the gauge action (the action on each link is by left and right rotations).

## Application and what is missing

For the cubic rotor of [PR #5](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/5), take its rooted norm with s=2 and R=128 max_p |t_p| ≤ 1/12 (the preceding PR proves the estimates inside max |t_p| < 1/1536). A derivative per axis costs at most one Casimir weight from its norm, so G ≤ sqrt(3) R. PR #5 bounds K ≤ 15R/2 and ρ ≥ 2−15R ≥ 3/4. Consequently one can use

    G(1+2K/ρ) ≤ 2 sqrt(3) R/(2−15R) ≤ (8/3) sqrt(3) R.

For the average on M links, w_e = 1/M on the block, this yields a signed operator compression O(R sqrt(E/M)), uniform in the total number of links. For weights of size at most 1/M supported on B crossing links the same estimate scales as sqrt(B)/M, provided the correction under consideration is exactly a weighted sum of the B_e. It cannot be applied to an arbitrary magnetic crossing term without another identity. The estimate controls low-energy matrix elements, not the uncompressed multiplication norm or each pointwise configuration.

In spatial dimension three, the bulk result at fixed E in rotor units is b^(−3/2) for a b-sided block, not b^(−3). In particular it does not establish the dilution needed in the proposed block-spin argument. The positive curvature input comes from the small-magnetic-coupling expansion; neither it nor the physical-energy insertion comparison has been transferred to isotropic Wilson scaling. The unresolved step remains a signed estimate for the original four-dimensional Wilson transfer that stays effective in physical units as the cutoff is removed.

## Reproduce

Run `python3 -I check_rotor_signed_block_form_20261211.py` (Python and SymPy) for exact rational checks of the weighted integration identity, including a non-product smooth weight on two SU(2) factors. The test uses Taylor coefficients of the unnormalized weight and exact Haar moments; it is a check of the identity and constants, not numerical evidence about continuum scaling.
