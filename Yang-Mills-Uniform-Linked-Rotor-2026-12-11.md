# Uniform linked expansion for the SU(2) rotor ground-state correction

11 December 2026. Follow-up to [PR #4](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/4). This proves a convergent expansion and a gap estimate in an electric-dominated Hamiltonian rotor, uniform in spatial volume. It does **not** establish a gap in the isotropic Wilson scaling limit. The exponential ansatz is of Kirkwood–Thomas type; see [Datta–Kennedy](https://arxiv.org/abs/cond-mat/0104199) for a spin-system application. Here no spin cutoff is used.

## Statement and normalization

On a cubic spatial torus of side L≥4, set D=−Σ_e Δ_e/2 in the unit-quaternion metric and H=D+V, where V=−Σ_p t_p χ_p/2 for independent elementary plaquette couplings, counting each unoriented face once. For s≥1 put r_s=1/(768s) and R=64s max_p |t_p|. On max |t_p|<r_s there is a holomorphic connected expansion S in the rooted norm below with ||S||_s≤R. For real couplings S equals log Ω up to a constant, where Ω is the normalized positive vacuum. In particular B_e=(D_eΩ)/Ω has an edge-rooted expansion of norm at most R+3R²/2≤3/32. The tail with more than m plaquettes has sup norm at most (3/32)s^(−m−1); the linear term is Σ_(p∋e) t_p χ_p/8 and the remainder has rooted norm ≤9R²/2. With s=2 and real max |t_p|<1/1536, the Hamiltonian has a gap at least 3/8 in rotor units on the full product space and on its gauge-invariant subspace.

## Fourier algebra and the fixed point

Write a Peter–Weyl block as Tr(M_ρ ρ(U)), absorbing the irrep dimension into M_ρ, and use the norm ||f||_A=Σ_ρ||M_ρ||_1 (matrix trace norm). This dominates the sup norm. To multiply two blocks use M⊗N and unitarily decompose the tensor product into irreducibles. Only diagonal blocks enter the trace. Pinching to them is trace-norm contractive by averaging unitary conjugations by block phases; the block-diagonal trace norm is the sum of the block norms. Combining multiple copies of a block uses the triangle inequality. Consequently ||fg||_A≤||f||_A||g||_A. Removing the completely trivial block by Π is contractive.

Let λ_e=2j_e(j_e+1) be the edge Casimir and λ=Σ_eλ_e. A left-invariant unit-quaternion generator has eigenvalues i(−2j_e,−2j_e+2,…,2j_e) on spin j_e, so the coefficient multiplier norm per axis is 2j_e≤λ_e. Two derivatives on one edge cost at most (2j_e)^2≤2λ_e. On distinct edges they cost at most 4j_ej_f≤λ_e+λ_f. The fundamental trace χ_p has a coefficient matrix of dimension 16 and Frobenius norm 4: all positive orientations give the cyclic tensor permutation, while an inverted factor uses the dual representation and swaps its pair of coefficient indices. Partial transpose and identification of the dual with the fundamental by a unitary preserve the Frobenius norm. Thus ||χ_p||_A≤16.

Let C be a nonempty finite plaquette set connected by shared links, with link union U(C). Each function S_C depends on U(C) and has zero Haar mean. Keep its tag even when some Fourier factors on U(C) are trivial. Set

    ||S||_s = sup_g Σ_{C:g∈U(C)} s^|C| Σ_ρ λ(ρ)||M_{Cρ}||_1.

At a fixed box this is a Banach norm: sum over roots instead of the supremum to get an equivalent finite sum of weighted Fourier norms. Let Q(S,T)=½D⁻¹Π Σ_{e,a}(∂_{e,a}S)(∂_{e,a}T), where a runs over three axes and tagged products are assigned to the union tag. A nonzero differentiated product uses a shared edge e, so the union remains connected. To estimate at root g, overcount the union indicator by the two indicators for g in U(C) and in U(C′). In the first, sum the partner's differentiated Fourier coefficients at e, with its s-weight, at cost ≤||T||_s since λ_e′≤λ′. The first factor's sum over e costs Σ_e λ_e=λ, and s^|C∪C′|≤s^|C|s^|C′|. The other term exchanges S,T. The inverse D cancels the output λ on every nonconstant block. The three axes, two root choices and factor ½ give

    ||Q(S,T)||_s ≤ 3||S||_s||T||_s.

Put F=−D⁻¹Π V with singleton tags. There are four faces at each link and ||χ_p||_A≤16, so ||F||_s≤32s max |t_p|. The map S↦F+Q(S,S) preserves the R-ball by R/2+3R²≤R and is a contraction with factor ≤6R≤1/2. Fixed-point iteration also converges uniformly on the complex polydisc using the radius 1/12, so its limit is holomorphic there, with the pointwise smaller R bound by uniqueness. The products are bilinear, without conjugation. At a fixed box the λ-norm controls the uniform sum of first and second derivatives. On real couplings S is real, and the fixed-point equation gives

    (H exp S)/exp S = DS − ½ Σ_{e,a}(∂_{e,a}S)^2 + V = constant.

Since exp S is strictly positive it is proportional to the unique ground state by positivity improvement of the product heat kernel with bounded real potential. Gauge symmetry and uniqueness imply gauge invariance. Elliptic regularity makes the real S smooth. Choice of scalar normalization has no effect on B_e.

## Correction, locality and convergence

The edge norm sums Σ_{C:e∈U(C)} s^|C| ||B_{e,C}||_A, allowing constants in each tag. Write B_e=D_e S−½Σ_a(∂_{e,a}S)^2. The edge norm of the first term is ≤R since λ_e≤λ; for the second it is ≤3R²/2 by summing both derivative factors rooted at e. A tag of size ≤m only uses plaquettes within shared-edge graph distance m−1 of a plaquette touching e. Dropping larger tags gives the stated sup-norm tail. The linear term D_e F is Σ_{p∋e} t_p χ_p/8 by Dχ_p=6χ_p and D_eχ_p=(3/2)χ_p. Since ||S−F||_s≤3R², the edge norm of the remainder is ≤9R²/2. This gives a local bound, not inverse-volume suppression of the original unmatched remainder: averaging local sup bounds returns the same O(τ²) estimate at homogeneous coupling.

Picard iteration assigns every monomial in the independent t_p to the tag of its exact plaquette support, by singleton forcing and union under multiplication. For homogeneous τ, Banach-valued Cauchy gives ||[τ^n]B_e||≤(3/32)r_s^(−n) by taking radii up to r_s. For q=|τ|/r_s<1 the absolute sum of orders n≥2 times |τ|^n is at most (3/32)q²/(1−q). Thus the connected expansion is genuinely summable, not merely local at each fixed order.

## Uniform gap in rotor units

Take s=2 and the unit 3-sphere product metric. In an orthonormal left-invariant frame the same-edge Hessian entry uses the symmetrized pair of generators, since the bi-invariant Levi-Civita connection is half the bracket. Distinct-edge derivatives commute. For a root row in a tag of m plaquettes, at most 4m links appear. The same-edge entries cost ≤2λ per coefficient, and distinct-edge entries cost ≤λ. The absolute row sum is ≤3(4m+1)λ||M||_1 for a block. Since 3(4m+1)/2^m≤15/2, the Schur row bound on this symmetric Hessian is ||Hess S||op≤15R/2. With μ proportional to exp(2S)dU, the weighted Ricci tensor is Ric−2 Hess S≥(2−15R)I. For L_μ=Δ+2∇S·∇ the integrated [Bakry–Émery](https://numdam.org/item/SPS_1985__19__177_0/) identity gives

    ∫(L_μ f)² dμ ≥ (2−15R) ∫|∇f|² dμ.

On a nonconstant eigenfunction of −L_μ this bounds its eigenvalue below by 2−15R. The ground-state transform of H−E₀ is −L_μ/2, so its gap is ≥1−15R/2≥3/8. Restricting to the gauge-invariant subspace preserves the vacuum and cannot reduce the bound.

## Checks and scope

Run `python3 -I check_linked_rotor_expansion_20261211.py` for exact checks of the generator and orientation conventions, rooted majorant and numerical thresholds. The analytic statements follow from the proof, not a numerical simulation. The threshold is a sufficient constant, not sharp. This controls the electric-dominated Hamiltonian rotor in rotor units, not the cutoff-uniform physical spectrum of the isotropic Wilson theory. Analytic continuation outside the proved disk is not justified; the signed comparison for the original Wilson insertion and the identification of a gapped continuum limit remain open.
