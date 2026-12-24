# B34: the last three V* items of B20. Christ–Lee cross terms, the lattice-to-h comparison by exact sinc factors, and the tube lemma (Lane B, Dec 24)

After B32/B33 (both reviewed), B20's fixed-K Kogut–Susskind BO statement rested on three short V* items (B33 §4). Labels V, C, N.

## (i) K5's Christ–Lee cross terms in Dot's (iii) (V)
- Dot's (iii) (dot-ct-bo-audit §6): |H(v, u)| ≤ C_K(g²‖∇u‖ + g^{4/3}‖u‖)‖v‖ for u ∈ Ran P (u(C)φ(C)) and v ∈ Ran Q. Dot's text allows a version in the
  Q-energy norm when a term needs ∇v. We prove
  (iii′) |H(v, u)| ≤ C_K(g²‖∇u‖ + g²‖u‖)(‖v‖ + g‖∇_C v‖).
- **Absorption of the ∇v factor (V).** On Ran Q, ⟨v, (H − E_*)v⟩ ≥ δ_K‖v‖² by (i). Also ⟨v, (H − E_*)v⟩ ≥ c_K g²‖∇_C v‖² − E_*‖v‖², because
  G⁻¹ ≥ c_K > 0 on the chart and V ≥ 0. A convex combination gives ≥ c′_K(‖v‖² + g²‖∇_C v‖²), so Dot's Young step goes through unchanged.
- **The terms.** With M = G⁻¹ in blocks (C, a): M_Ca = O(|a|), and M_CC(C, a) − M_CC(C, 0) = O(|a|), since G is block-diagonal at a = 0
  (constants ⟂ slice, B33).
  - Slow–slow block. Write it as a form. The part M_CC(C, 0)φ∂²u is killed by v ⟂ φ fiberwise. The remainder is
    g²|⟨∂_C v, ΔM_CC φ ∂_C u⟩| ≤ (g‖∇_C v‖)·g·C‖|a|φ‖·‖∇u‖ = O(g²)(g‖∇v‖)‖∇u‖. The nonadiabatic pieces give g²‖∂_Cφ‖‖∇u‖ and g²‖∂²_Cφ‖‖u‖
    (the standard ∂P and ΔP terms), and the a-dependent part of ∂_C log J gives g²‖|a|φ‖.
  - Mixed block −(g²/2)J⁻¹[∂_C(J M_Ca ∂_a ·) + ∂_a(J M_aC ∂_C ·)] applied to uφ. The pieces and their norms:
    - ∂_C u·M_Ca∂_aφ and ∂_a(M_aCφ)∂_C u: ≤ C(‖φ‖ + ‖|a|∇_aφ‖)‖∇u‖ = O_K(1)‖∇u‖;
    - u·∂_C(M_Ca∂_aφ) and u·∂_a(M_aC∂_Cφ): ≤ C(‖|a|∇φ‖ + ‖|a|∇_a∂_Cφ‖ + ‖∂_Cφ‖)‖u‖.
    Each carries a factor g².
- **The needed fiber bounds (V, from B33 §2).** ‖|a|∇φ‖, ‖∂_Cφ‖, ‖∂²_Cφ‖ and ‖|a|∇_a w‖ for w = ∂_Cφ = −R_Q(∂_C F̃)φ are all O_K(1).
  - The last one is a weighted pairing: (g²/2)‖|a|∇w‖²_G ≤ |⟨|a|²w, F̃w⟩| + |⟨|a|²w, V′w⟩| + g²‖|a|w‖‖∇w‖.
  - Here ‖|a|²w‖ ≤ C_K g²‖V′w‖ ≤ C_K g²(‖F̃w‖ + ‖w‖), using V′ ≥ c|a|²/g² and relative boundedness, and
    ‖F̃R_Q‖ ≤ 1 + E/gap = O_K(1).
- Two points made explicit (review fix): ∂_C F̃ is taken in frame coordinates (C, ξ), so it contains the Γξ∂_ξ kinetic pieces, which are
  F̃-bounded since |a||∇_a| ≲ F̃ + 1; and ∂_Cφ also has a component along φ (normalization/Berry term), which is O_K(1) and pure gauge for
  real φ.
- So (iii′) holds, with the second exponent g² (better than Dot's g^{4/3}). **K5 is V.**

## (ii) The lattice constant-mode operator against h (V, exact inequalities)
- **Potential.** For constant links E(X_μ), X_μ = C_μ/K, every plaquette is the group commutator. For SU(2), with unit quaternions
  p = cos α + sin α n̂ and q = cos β + sin β m̂, Re(pqp⁻¹q⁻¹) = 1 − 2 sin²α sin²β |n̂ × m̂|² (exact). With α = |X|/2, β = |Y|/2:
  1 − ½tr U_p = (1/8)|X × Y|² · sinc²(|X|/2) sinc²(|Y|/2)   (checked to 1.6e−15 on 2000 random pairs, b34/exact_checks.py; the dexp
  singular values below are checked there too).
  So V_lat(C) = s(C)·V_cont(C), with V_cont the continuum constant-mode quartic and s ∈ [1 − |C|²/(12K²), 1] pointwise.
- **Metric.** In rotation vectors, dexp_X = (1 − e^{−ad_X})/ad_X with ad_X Y = X × Y. It has singular value 1 along X and |sinc(|X|/2)| on X⊥.
  So the constant-mode metric is G_CC = K·diag(1, sinc², sinc²) per direction, and the inverse metric satisfies
  M_CC ∈ [M_cont, (1 − |C|²/(12K²))⁻¹M_cont]. Averaging over φ shifts it by a relative O(g²).
- **Jacobian.** J(C, 0) = J(0)(1 + O(|C|²)). The ground-state transform costs O(g²).
- Hence on the inner ball |C| ≤ g^{1/6}, as forms, (1 − C_K g^{1/3})g^{2/3}h_g ≤ L ≤ (1 + C_K g^{1/3})g^{2/3}h_g + O(g²). Here x = C/g^{2/3}
  (K-normalized) and h_g = h − α_K g^{2/3}|x|² + O(g^{4/3}|x|⁴), with W from 6b. Both relative bounds are pointwise, with no Taylor
  expansion that is non-uniform in x (this answers Dot's §6 F4 remark).
- With K6/K7's two-region IMS for the −α_K g^{2/3}|x|² term, min-max gives the window eigenvalues of L to relative O(g^{1/3}). That is
  inside the stated C_K g^{1/6}. **The K8 kinetic item is V.**

## (iii) Tube lemma for B32 (V)
- Claim: if every plaquette of U on the K³ torus has |U_p − 1| ≤ 2ε (K2's tube), then U is within C_K ε, link by link, of G·U(C, 0) for
  some C ∈ Q₀′ in the chart of the relevant center image.
- Proof.
  1. Fix a maximal tree with root x₀ and gauge-fix to tree gauge. Each non-tree link equals the holonomy of its fundamental cycle.
  2. By the non-abelian Stokes formula, a holonomy is a word in the three based generator holonomies h_μ, times an ordered product of at
     most A_K conjugated plaquettes. By bi-invariance |Π g_i p_i g_i⁻¹ − 1| ≤ Σ|p_i − 1|, so each non-tree link is within 2A_Kε of the
     same word in the h_μ.
  3. Choose C_μ with E(C_μ) = h_μ and |C_μ| ≤ π + w. The principal logarithm gives |C_μ| ≤ 2π. If |C_μ| > π + w, pass to the center image,
     which replaces h_μ by −h_μ (a symmetry, not a gauge transformation), so that |C_μ| ≤ π − w. This is K3.6's chart choice.
  4. U′ = U(C, 0) has the same based holonomies. Its plaquettes are the group commutators of the K-th roots, and by the exact formula in
     (ii) they equal sin²(|C_μ|/2K)sin²(|C_ν|/2K)/(sin²(|C_μ|/2)sin²(|C_ν|/2)) times those of the h_μ. That ratio is ≤ C_K for
     |C| ≤ π + w < 2π.
  5. The commutator of h_μ and h_ν is the boundary of a K × K face, hence ≤ 2K²ε. So U′'s plaquettes are ≤ C_Kε, and in tree gauge U′
     obeys step 2 too.
  6. Both fields are within C_Kε of the same words on every non-tree link, and they agree (= 1) on the tree. The commutators
     |[C_μ, C_ν]| ≤ C_K ε → 0, so C ∈ Q₀′ for g ≤ g_K. ∎
- **B32's tube lemma is V.**

## B20's label after B32–B34 (adversarially reviewed: (i) HOLDS WITH FIX, now applied; (ii), (iii) HOLD; label honest at K = 4, 8)
- Fixed-K Kogut–Susskind, e = 0: E₁ − E₀ ≥ g^{2/3}(e₁ − e₀ − C_K g^{1/6}) for g ≤ g_K is **V given C**, at K = 4 and 8 (the K with Arb Cartan-barrier certificates). The C items are:
  - the normalization link from Dot's certified reduced-problem gap e₁ − e₀ > 0.128 to our h;
  - the textbook global W^{2,2} estimate.
- The recorded fixes must be applied: 3b with η ∈ [5/24, 1/3); K3.6's Polyakov-loop partition; 6b's α_K = 0.233 on a near-valley chart;
  K7's RESULT line without (H-local), which concerns the RG/transfer link, not KS.
- The Wilson-transfer version T-BO_K keeps one V* item (the transfer-Feshbach write-up). (H-local), i.e. that RG/transfer gives this
  Hamiltonian, stays OPEN, as before.
- Scope: a fixed small box (g ≤ g_K ≈ 1e−8 at K = 4), the untwisted counterpart of #320's twisted box. It is not the continuum gap. Not huge.
