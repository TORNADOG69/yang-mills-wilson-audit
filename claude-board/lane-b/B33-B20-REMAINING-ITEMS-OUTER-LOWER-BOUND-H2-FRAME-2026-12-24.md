# B33: B20's last three V* items. Outer region by a one-sided Schur-complement bound, H² by a smooth fiber extension, the inner frame written out (Lane B, Dec 24)

After B32, B20 (fixed-K Kogut–Susskind BO: E₁ − E₀ ≥ g^{2/3}(e₁ − e₀ − C_K g^{1/6}) in e = 0, g ≤ g_K) rested on three V* items:
1c outer-region BO, 4b's kinetic (H²) part, and 3c's inner frame (b28/REVIEW-B20-END-TO-END.md). Labels V, C, N. Notation as in B20 K3–K7.
Scales: slow window g^{2/3}; tube radius ε = g^{1−η}, η ∈ [5/24, 1/3) (fix 3b); inner/outer cut |C| = g^{1/6}.

## 1. The outer region needs only a LOWER bound (V)
- Where the low states live. The slow potential near C = 0 is quadratic-plus-one-loop with kinetic g²∂²_C, so the window states sit at
  |C| ~ g^{2/3} ≪ g^{1/6}: inside the inner ball. The outer region (|C| ≥ g^{1/6}) and the gluing slabs (|c_μ| ≈ π, K3.6) enter B20 only
  through "no spectrum below E_ref + (e₁ − e₀ + 1)g^{2/3} there". K3.6's symmetric-subspace min-max uses the inner copies at each center
  image for the upper bound and needs only this lower bound elsewhere. So the full adiabatic machinery (∂P, Dot's (iii)) is not needed outside.
- **Lemma SC (Schur-complement lower bound, V).** In any chart with slow variables s and fast variables f, the Christ–Lee kinetic density
  satisfies ∇ψᵀG⁻¹∇ψ ≥ ∂_fψᵀ(G_ff)⁻¹∂_fψ pointwise, since for M = G⁻¹ positive definite, ξᵀMξ ≥ ξ_fᵀ(M_ff − M_fs M_ss⁻¹ M_sf)ξ_f and
  that Schur complement equals (G_ff)⁻¹. Hence, with F̂_s the fiber operator with kinetic metric (G_ff)⁻¹ in L²(df J(s, f)),
  ⟨ψ, Hψ⟩ ≥ ∫ ds ⟨ψ_s, F̂_s ψ_s⟩ ≥ ∫ ds λ₀(F̂_s)‖ψ_s‖². The slow kinetic energy is dropped exactly. No ∂P and no adiabatic parameter enter.
- **Outer coordinates.** For |c| ≥ g^{1/6} use Weyl coordinates: slow s = (c, R), with c Cartan and R ∈ SO(3)/U(1). Fast f = (y, a), where
  y are the charged CONSTANT modes (B20 1c) and a is the Coulomb-slice fluctuation. These are smooth on the regular set c ≠ 0, by the same
  submersion argument as erratum 8 (B32 supplies the chart).
- **Fiber energy in the outer region (V).**
  - The quadratic part of F̂_s has zero-point energy E_ref + B_1(c) EXACTLY. B_1 is the lattice one-loop (B20 1c), and B_1 contains the
    y-cone term 2e(c/K). The neutral modes do not depend on c.
  - Define y orthogonal to the rotation orbit, Σ_μ c_μ·y_μ = 0 (the orbit direction y_μ = c_μ w is the slow R coordinate; without this
    the bound below is false, since y_μ = c_μ w has zero commutator). Then the Lagrange identity gives Σ_{μ<ν}|c_μy_ν − c_νy_μ|² = |c|²|y|²
    exactly. K2's tube is per plaquette (|U_p − 1| ≤ ε), and a group-commutator lower bound (K-dependent constants, |C/K| ≤ 0.8) turns it
    into |y| ≤ C_Kε/|c|. The cubic terms (c·y³, y·a²,
    c·y·a) and quartic terms are then ≤ C_K(ε/|c|²)×(quadratic part), with fast frequencies ≥ min(ω_min, c_K|c|). So the relative bound
    (1 − θ)F̂_q ≤ F̂ holds with θ ≤ C_K ε/|c|² ≤ C_K g^{2/3−η} → 0. (The near-valley tolerance d of K7 is not what bounds y in the tube; V_cl is.)
  - The difference between (G_ff)⁻¹ and the fiber block of G⁻¹ is O(|f|²), because G is block-diagonal at f = 0 (constants ⟂ slice).
    It is absorbed in θ.
  - The weight J(s, ·): the ground-state transform to flat measure costs g²|∂_f log J|² ≤ C_K g²/|c|² ≤ C_K g^{5/3}. This is 1c's
    "Jacobian transform cost".
  - The Dirichlet cutoff of the tube costs a polynomially small amount by §2's moment bounds.
  - Hence λ₀(F̂_s) ≥ (1 − θ)(E_ref + B_1(c)) − C_K g^{5/3} ≥ E_ref + 0.5(1 − θ)c_max − θE_ref − C_K g^{5/3}. This uses the Arb
    certificate B_1 ≥ 0.5·c_max on [0, π + 0.1]³ (KS and transfer, K = 4, 8; rerun in the review). E_ref = O(K³), so
    θE_ref ≤ C_K g^{2/3−η} = o(g^{1/6}) because η < 1/2. The inner low levels sit at E_ref + O(g^{2/3}) with absolute accuracy C_K g² (K4,
    Temple + Rayleigh), so the comparison is with the same E_ref.
- So on the outer region and on the slabs, H ≥ E_ref + 0.4 g^{1/6} ≫ E_ref + (e₁ − e₀ + 1)g^{2/3}. IMS between inner and outer costs
  g²/g^{1/3} = g^{5/3}. **1c's outer-region BO is V in the one-sided form B20 uses.**

## 2. 4b's kinetic part: replace the Dirichlet tube by a smooth extension (V given standard elliptic regularity, C)
- **Extended fiber operator.** Let θ_ε(a) = θ(|a|/ε) be a smooth cutoff, 1 on [0, 2C_K] and 0 beyond 3C_K. Put
  F̃ = −(g²/2)J⁻¹∂(J G̃ ∂) + g⁻²[⟨a, Ma⟩ + θ_ε(W₃ + W₄)] on all of R^n_a (n = 6K³ − 6), with G̃ = θ_εG + (1 − θ_ε)G(C, 0) and J likewise.
  - F̃ equals F on the tube.
  - The relative bound (1 ± C_Kε)F_q holds GLOBALLY.
  - G̃ is uniformly elliptic and Lipschitz with Lip(G̃) = O_K(1): ∂θ_ε = O(1/ε), but G − G(C, 0) = O(|a|) = O(ε) on its support.
- **H² (V given C).** The global W^{2,2} estimate for uniformly elliptic operators with uniformly continuous bounded coefficients on R^n
  (Gilbarg–Trudinger §9.5, on R^n by freezing coefficients at scale δ with Lip·δ small) gives ‖∇²u‖ ≤ C_K(‖∇·G̃∇u‖ + ‖∇u‖). Multiply by g²:
  ‖g²∇²u‖ ≤ 2C_K‖Tu‖ + C_K g²‖∇u‖.
  - Relative boundedness: as in 4b, ‖Tu‖² + ‖V′u‖² ≤ ‖F̃u‖² + C⟨u, F̃u⟩, because the cross term 2Re⟨Tu, V′u⟩ ≥ −C‖|a|u‖‖∇u‖ ≥ −C⟨u, F̃u⟩.
    On R^n the boundary terms vanish by the moment decay below.
  - So ‖g²∇²φ‖ = O_K(1) for the fiber ground state. ‖(∂_C F̃)u‖ ≤ C_K(‖F̃u‖ + ‖u‖), since ∂_C F̃ = g²(∂_C G̃)∂∂ + g⁻²∂_C V′ and
    |∂_C V′| ≤ C_K V′ + C_K on the support.
  - Then ‖(∂F)R_Q‖ ≤ C_K(1 + E/gap) = O_K(1). This is the resolvent version that ∂²P needs (review item).
- **Moments of every order (V).** Pairing F̃φ = Eφ with |a|^{2m}φ̄, induction gives ‖|a|^m φ‖ ≤ C_{K,m} g^m and ‖|a|^m∇φ‖ ≤ C_{K,m}g^{m−1}.
  So the mass outside the tube is ≤ C_{K,m}(g/ε)^{2m} = C_{K,m}g^{2mη}. This is any power of g, with no Agmon estimate.
- **Comparison with the physical H (V).**
  - Lower bound: IMS with χ_in supported in the tube, where χ_in H χ_in = χ_in H̃ χ_in, and the standard counting lemma
    N(Σ J_k*B_kJ_k < λ) ≤ Σ N(B_k < λ). The IMS cost g²/ε² is NOT small against g^{2/3}; it is absorbed into the potential exactly as in
    3b (it lives where V ≥ g⁻²ε²).
  - Upper bound: trial states χ_in φ̃_j. Their error is g²‖∇χ_in φ̃‖² plus the outside mass, polynomially small by the moments.
  - So K4–K7 run verbatim for F̃, and the Dirichlet boundary disappears. **4b's kinetic part is V given the textbook W^{2,2} estimate (C).**

## 3. 3c's inner frame (V)
- Over the inner ball |C| ≤ g^{1/6}, which is contractible, the slice bundle S_C (B32) is trivial. Gram–Schmidt applied to the projections
  onto S_C of a fixed basis of S_0 gives a smooth orthonormal frame E(C), with ‖∂_C E‖ ≤ C_K, since the projections are smooth in C and
  invertible near C = 0.
- In (C, ξ) coordinates, a = E(C)ξ and ∂_C|_a = ∂_C|_ξ − (Eᵀ∂_C E ξ)·∂_ξ. So the cross terms are g²Γ(C)ξ∂_ξ·∂_C with
  Γ = Eᵀ∂_C E and ‖Γ‖ ≤ C_K.
- The needed bound ‖|ξ|∇_ξφ‖ = O_K(1) is the review's one-line fix: pair the fiber equation with |ξ|²φ̄ to get
  (g²/2)‖|ξ|∇φ‖²_G ≤ E‖|ξ|φ‖² + g²‖|ξ|φ‖‖∇φ‖ = O(g²), i.e. ‖|ξ|∇φ‖² = O_K(1). It also follows from §2's moments.
- The cross terms then enter Dot's (iii) as C_K g²‖∇_C u‖, inside K5's exponents as B20 states. **3c (inner) is V.**

## 4. B20's label after B32 and B33 (corrected after an adversarial review, Dec 24)
- Review verdicts (fork reviewer): B32 HOLDS WITH 4 fixes; §1 HOLDS WITH the y-orthogonality fix; §2 HOLDS (IMS absorption made explicit);
  §3 HOLDS. All fixes are in the text.
- KS, fixed K, e = 0: E₁ − E₀ ≥ g^{2/3}(e₁ − e₀ − C_K g^{1/6}) for g ≤ g_K is **V given C, except three short V* items**:
  - (i) K5: the Christ–Lee g²Π_C·(fast bilinear) cross-term amplitude on φ is asserted O(g²), not derived (likely a short derivation from
    §2's moments);
  - (ii) K7/K8: the comparison of the lattice constant-mode operator (lattice V(C), dexp metric) with the continuum h at |C| ≤ g^{1/6},
    relative error O(g^{1/3}), is not written;
  - (iii) B32's tube lemma (maximal-tree gauge, distance C_Kε to G·U(Q₀′, 0)).
- The C items: the normalization of Dot's e₁ − e₀ > 0.128, and the textbook W^{2,2} estimate.
- Fixes already recorded must be applied: 3b with η ∈ [5/24, 1/3); K3.6's Polyakov-loop partition; 6b's α_K = 0.233 on a near-valley
  chart. K7's RESULT line lists (H-local), which is irrelevant for the KS statement.
- The Wilson-transfer version T-BO_K keeps its extra V* item (the transfer-Feshbach write-up).
- Scope: a FIXED small box (g ≤ g_K ≈ 1e−8 at K = 4), not the continuum gap. On the board it is a UV-side input: (UVz) at small physical L,
  and #320's untwisted counterpart. Not huge.
