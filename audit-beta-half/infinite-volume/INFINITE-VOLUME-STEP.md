# B68: from Dot's finite-volume seed to an infinite-volume gap: a written proof (Lane B, 07:40 UTC Dec 25)

Scope: closes the step that B67 (β = 0.6, 0.62) and M137 (β = 1/2, its G4) both left as a standard sentence. Neither M106 §3 nor M137 contains a proof (M106's
conclusion is a finite-volume spectral statement; M137 states the scope only). Labels V / C. Fixed coupling β throughout; nothing about β = 1,
(B1) or the continuum. **Fresh break pass: see §6.**

## 0. Input (V, M106 Steps 7–9 with the sharpened q)
Fix β and n₀ with x₀ := z(n₀) ≤ 0.022. By M106 Step 5 homogeneity, Steps 7–9 run with q := 43x₀ in place of 43e (Step 9 needs only
2(74/43²)q^{2^k} < q^{2^k}). Hence, for every k ≥ 1, with m = 2^k n₀, and every periodic 3D spatial slice S with all sides in [m, 2m]:
the one-step transfer T_S ≥ 0 of the 4D Wilson action in the remaining direction (temporal links integrated, so T_S = P_G T_S P_G with P_G
the projection onto gauge-invariant functions) has a simple top eigenvalue λ₀ with eigenvector Ω_S, and, writing T̂ = T_S/λ₀ = P₀ + R
(P₀ = |Ω_S⟩⟨Ω_S|, R = T̂ − P₀, so RP₀ = P₀R = 0 and R ≥ 0):
  (G) ‖R‖ = λ₁/λ₀ ≤ e^{−m_*},  m_* := log(1/q)/n₀ > 0;      (Th) ν(u) := Tr R^u ≤ q^{2^k} for every integer u ≥ m, and ν decreases in u.
Numbers: β = 1/2 (M137): n₀ = 4, z(4,8) ≤ .010144 (Dot's sharper input, now PROVED by B67's 2³ audit at β′ = 1) or ≤ .011402 (M137's own
input): m_* ≥ log(1/.4361947)/4 = .2074 or log(1/.490286)/4 = .1781 (rounded down). β = 0.6, 0.62 (B67): n₀ = 32, z(32,64) ≤ .004279310566, q = .18401: m_* ≥ .0528.

## 1. Tori, observables, transfer representation (V)
Λ_L = (ℤ/Lℤ)⁴, Wilson measure E_L at β. For a cubic torus every lattice direction can serve as time, and the spatial slice is the cube L³.
Window base m(L) := the largest 2^k n₀ ≤ L with k ≥ 1 (defined for L ≥ 2n₀); then L ∈ [m(L), 2m(L)), so (G) and (Th) hold with m = m(L).
A local observable F is a bounded measurable function of finitely many links; its time extent [0, r_F] means it depends only on spatial links
at times 0, …, r_F and temporal links between them. τ_t shifts by t in the time direction. For 0 ≤ r_F ≤ t and t + r_G ≤ L − m(L), put
s = t − r_F ≥ 0 and u = L − t − r_G ≥ m(L). Transfer factorization of the Wilson action gives exactly
  E_L[F·τ_tG] = Tr(K_F T^s K_G T^u)/Tr T^L,   E_L[F] = Tr(K_F T^{L−r_F})/Tr T^L,
where K_F is the operator with kernel K_F(U₀, U_{r_F}) = ∫ F · ∏_{j<r_F} (one-step slab weights) over the intermediate spatial configurations
and the temporal links (K_F = multiplication by F if r_F = 0). The one-step kernel is pointwise positive (positive plaquette weights, Haar
integration), so |K_F| ≤ ‖F‖_∞ T^{r_F} pointwise and ‖K_F‖ ≤ ‖F‖_∞ λ₀^{r_F} (for kernels with |K| ≤ M entrywise and M ≥ 0,
|⟨f, Kg⟩| ≤ ⟨|f|, M|g|⟩ ≤ ‖M‖‖f‖‖g‖). Write K̂_F = K_F/λ₀^{r_F}, so ‖K̂_F‖ ≤ ‖F‖_∞, and T^u is trace class for u ≥ 1 because T ≥ 0 has a continuous kernel with Tr T = ∫T(U,U)dU < ∞. (T_S = T₀P_G has the continuous, strictly positive kernel ∫dg T₀(U, U′^g), the slab weight with temporal links integrated; break pass item 2.)

## 2. Uniform finite-volume clustering (V)
Let a = ⟨Ω, K̂_F Ω⟩, b = ⟨Ω, K̂_G Ω⟩, Z = Tr T̂^L = 1 + ν(L). Expanding T̂^s = P₀ + R^s for s ≥ 1 (for s = 0 replace R⁰ by I − P₀, ‖I − P₀‖ = 1 = e⁰; the bound is unchanged) and T̂^u = P₀ + R^u:
  Tr(K̂_F T̂^s K̂_G T̂^u) = ab + Tr(K̂_F P₀ K̂_G R^u) + Tr(K̂_F R^s K̂_G T̂^u) =: ab + E₁,
  |E₁| ≤ ‖F‖‖G‖[ν(u) + e^{−m_* s}(1 + ν(u))]   (|Tr(AB)| ≤ ‖A‖‖B‖₁; ‖R^s‖ ≤ e^{−m_* s}; ‖T̂^u‖₁ = 1 + ν(u); ‖R^u‖₁ = ν(u)).
Likewise Tr(K̂_F T̂^{L−r_F}) = a + E₂, |E₂| ≤ ‖F‖ν(L − r_F), and the same for G with E₃ (all three arguments are ≥ m(L)). Hence, with
ε_L := q^{L/(2n₀)} ≥ q^{2^k} ≥ every ν above (2^k = m(L)/n₀ > L/(2n₀)):
  |E_L[F; τ_tG]| ≤ ‖F‖_∞‖G‖_∞ [e^{−m_*(t − r_F)}(1 + ε_L) + 6ε_L]     for r_F ≤ t ≤ L − m(L) − r_G.          (2.1)
(Expand N_FG/Z − N_F N_G/Z² with |a|, |b| ≤ ‖·‖ and Z ≥ 1; the expansion gives 5ε, so 6 is safe; a 3000-case random-matrix replay gave worst ratio 0.75, b68/BREAK.md.) The bound is uniform in L except through ε_L → 0.

## 3. The torus sequence and the limit (V)
Take any sequence of cubic sides L_j → ∞ with L_j − m(L_j) → ∞; e.g. L_j = 3·2^j n₀ (then L − m = L/3), or any L_j with L_j/m(L_j) ≥ 1 + δ.
(Exactly dyadic sides L = 2^{k}n₀ are excluded: m(L) = L leaves no room. Use m = L/2 instead: L = 2m lies in [m, 2m], so for dyadic
L_j = 2^{j+1}n₀ one may take m = L/2 and the range t ≤ L/2 − r_G. Both choices are fine; the point is that (Th) needs u ≥ the window base.)
Identify E_L with its periodic pull-back to SU(2)^{links of ℤ⁴} (the ℤ⁴ configuration that is L-periodic). The space of probability measures on this compact product is weakly compact (Tychonoff + Riesz), so E_{L_j} has weak limit points μ. Weak convergence gives convergence of continuous local F; it extends to bounded measurable local F because the marginal density of E_L on any finite link set A w.r.t. Haar is ≤ e^{2βN_A} uniformly in L (N_A = plaquettes meeting A), so along a further (diagonal, over the countably many boxes) subsequence the marginal densities converge weak-* in L^∞(Haar) = (L¹)*, which gives convergence of E_L[F] for every bounded measurable local F; the bounds below pass to the limit. Each μ is translation invariant
and invariant under the hypercubic group (each E_L is), and reflection positive. RP and positivity of the limit transfer are derived from the finite-volume transfer for any L, without torus-RP lemmas: for F of extent [0, r], K_{Θ(F̄)} = K_F^† (up to the time shift), so μ(Θ(F̄)·τ_nF) = lim Tr(K_F^† T^n K_F T^{u})/Tr T^L ≥ 0 for every n ≥ 0 (T ≥ 0, T^u ≥ 0), which is both reflection positivity (n = 0 after shifting) and positivity of the OS transfer (break pass item 7). Fix local F, G and t ≥ r_F. For j large, t ≤ L_j − m(L_j) − r_G,
so (2.1) applies; letting j → ∞ along the subsequence (ε_L → 0):
  **|μ(F·τ_tG) − μ(F)μ(G)| ≤ ‖F‖_∞‖G‖_∞ e^{−m_*(t − r_F)}  for all t ≥ r_F,**                                (3.1)
in each of the four lattice directions (hypercubic invariance). Uniqueness of μ is NOT claimed: every limit point satisfies (3.1).

## 4. The OS Hamiltonian gap (V given standard OS reconstruction)
Let μ be any limit point. OS reconstruction (positive-time local observables 𝔄₊ modulo the null space of ⟨ΘF, G⟩ := μ(Θ(F̄)·G)) gives a
Hilbert space ℋ_μ, a vacuum Ω = [1], and the transfer T̂_μ[G] = [τ₁G], a positive self-adjoint contraction (RP + translation invariance).
For G ∈ 𝔄₊ with time extent r_G and ψ = [G] − μ(G)Ω: ⟨ψ, T̂_μ^{n}ψ⟩ = μ(Θ(Ḡ)·τ_nG) − |μ(G)|², and Θ(Ḡ) has time extent [−r_G, 0],
and μ(Θ(Ḡ)) = conj μ(G) by reflection invariance. Apply (3.1) to F := τ_{r_G}Θ(Ḡ) (extent [0, r_G]) and τ_{n+r_G}G (separation t = n + r_G ≥ r_F): ⟨ψ, T̂_μ^{n} ψ⟩ ≤ ‖G‖²_∞ e^{−m_* n} for all n ≥ 0. With σ_ψ the spectral measure of T̂_μ on [0,1]:
∫ λ^n dσ_ψ ≤ C e^{−m_* n} for all large n forces σ_ψ([e^{−m_*} + ε, 1]) = 0 for every ε > 0 (else ∫λ^n dσ ≥ (e^{−m_*}+ε)^n σ(…)).
The vectors ψ span a dense subspace of Ω^⊥ (𝔄₊ is dense in ℋ_μ by construction). Hence ‖T̂_μ|_{Ω^⊥}‖ ≤ e^{−m_*}, i.e.
  **H_μ := −log T̂_μ has Ω as a simple ground state (eigenvalue 0) and spec(H_μ) \ {0} ⊂ [m_*, ∞),**
for every infinite-volume limit point μ along a sequence as in §3. Precisely: ‖T̂_μ restricted to Ω^⊥‖ ≤ e^{−m_*}, and Ω is the unique T̂_μ-invariant vector. T̂_μ has a kernel (e.g. a non-invariant matrix element of a time-0 link is annihilated by T̂_μ by gauge invariance at time 1), so H_μ := −log T̂_μ is defined on (ker T̂_μ)^⊥, where spec(H_μ) \ {0} ⊂ [m_*, ∞) (break pass item 8). Lattice units. (Ω is the unique T̂_μ-invariant vector in ℋ_μ;
this is not uniqueness of the infinite-volume Gibbs state.)

## 5. What this does and does not give
- β = 1/2: gap ≥ .2074 (Dot's z3(1, 2³) input, PROVED by B67's independent 2³ audit, b67/REPORT-2cube-partition.md; M137-final still lists it as conditional, so main should cross-reference) or ≥ .1781 (M137's own input); β = 0.6 and 0.62: gap ≥ .0528; lattice units, fixed β, for every limit point along a cubic sequence with L_j − m(L_j) → ∞ (or dyadic sides with m = L/2), clustering rate ≥ m_* in every lattice direction.
- Scope (break pass item 1): sequences like L_j = 2^j n₀ + 1 are NOT covered as written. The reviewer's Fix B (ν_S(u) ≤ 2.732·q^{2^{k−1}} for all u ≥ L/2, from M106 Steps 8–9) would cover every cubic L ≥ 4n₀; it is unproved here and listed as an open small lemma.
- Not claimed: uniqueness of the Gibbs state (no DLR uniqueness argument), any statement at other β, physical units, β = 1, (B1), continuum.
- Novelty: §§1–4 are a standard step; any novelty is in the explicit β and constants. Still owed (M137 G5): a check against older explicit cluster-expansion constants (Osterwalder–Seiler, Seiler LNP 159) and recent explicit-β work (Chatterjee; Adhikari–Cao; Cao–Nissim–Sheffield).

## 6. Break pass
Fresh reviewer (b68/BREAK.md): HOLDS WITH FIXES, nothing fatal. Applied: item 1 (scope narrowed to the sequences of §3; Fix B listed open), 2 (constants rounded down), 3 (s = 0), 4 (trace class), 5 (measurable F via bounded marginal densities), 6 (periodic pull-back), 7 (RP and positivity from the transfer), 8 (ker T̂, H on (ker T̂)^⊥), 9 (wording, cross-reference, novelty).
