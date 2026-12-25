# M145: Dot's chain runs on even tori for real, unit-hypercube actions without reflection positivity; no certificate exists on 6³ (main, Dec 25)
Review: REVIEW-M145.md (fresh adversarial reviewer, HOLD WITH FIXES 1–11, all applied; (iv) of the draft was REFUTED and is replaced).
Not huge. Labels V / C.

## 0. Result
(i) (V) Let S be a REAL gauge-invariant action whose every term fits in one unit hypercube (temporal extent ≤ 1 in every axis: no
    rectangles), invariant under time reflection and the hypercubic group (for SU(N ≥ 3) also k(g) = k(g⁻¹); automatic for SU(2)). In
    temporal gauge the leftover temporal links integrate to P_G; any split of the spatial plaquettes between the two slices gives a similar
    operator; reflection invariance on all periodic lengths ≥ 3 makes any asymmetric part of the step kernel a coboundary, so T_i is similar to
    a bounded self-adjoint Hilbert–Schmidt operator with Z(t, S_⊥) = Tr(P_G T_i^t) for t ≥ 2. T_i need not be positive (M144: β_A < 0).
    Since e^{−S} > 0, Jentzsch's theorem gives λ₀ > 0 simple with λ₀ > |λ_j| for all j ≥ 1.
(ii) (V) Q_i = T_i² is positive, self-adjoint and trace class; Z(2s, ·) = Tr(P_G Q_i^s). For B₂(n) := B(2n) (all sides doubled), (T) holds
    in every axis, with Q on the doubled transverse torus 2S_⊥ (independent of n_i).
(iii) (V) Dot's lemmas and M106 Steps 1–9 use only p ≥ 0 at integer powers, the exact cross identity, integer sides (even actual sides for
    B₂, incl. Dot's 9, 13, 19, 27 → 18, 26, 38, 54) and isotropy; Step 8 needs monotonicity only at B₂'s integer lengths. Conclusion: a seed
    for B₂ gives, on every slice whose actual sides are all even, s_a = 2σ_a with every σ_a in one window [2^k n₀, 2^{k+1}n₀], k ≥ 1,
    a transfer spectral ratio −log(|λ₁|/λ₀) ≥ log(1/q)/(2n₀) (an exponential-clustering rate), and Σ_r |λ_r/λ₀|^t ≤ q^{2^k} for even t ≥ 2^{k+1}n₀
    (odd-t sums can be negative). Even cubes of side ≥ 4n₀ are covered; no odd slices; not every aspect ≤ 2 box.
    "RP is not used by the chain", but a non-RP action has no OS reconstruction, Hamiltonian or positive spectral weights, so this is a
    lattice statement about the transfer spectrum, not a mass gap of a quantum theory.
(iv) (C; replaces the refuted draft claim) Certificate side for indefinite G = √μK√μ (single-plaquette temporal weights only): interlacing
    Σ_{j≥1} λ_j² ≤ ‖PGP‖²_HS is FALSE for indefinite G (counterexample G = diag(a, −b), tan²θ = b/a; fails in ~35% of random tests). Correct
    form: split K = K₊ − K₋ by sign of label eigenvalue, N = √μK₋√μ ≥ 0; then Σ_{j≥1} λ_j² ≤ E + ‖N‖²_op (G ≥ −N), λ₀ ≥ 1 − ⟨u, Nu⟩ =
    1 − Σ_{λ_n<0}|λ_n|·‖Π_nμ‖², and h₂(T) ≤ (E + ‖N‖²_op)/λ₀². h₂(Q) = h₄(T) ≤ h₂(T)² (V). The vMF/Bessel/staple steps must be redone for
    β_A ≠ 0 (M144 §2).
(v) (C) Cost: Dot's HS step scales with D = ∫μ² ≈ e^{0.063·N_plaq}: ≈ 170 on 3³, ≈ 7·10¹⁷ on 6³, so the certificate method as built gives
    NOTHING on the doubled box. Range-r (rectangle) actions: the slab transfer satisfies T_r* = ΘT_rΘ, self-adjoint only in an indefinite
    form, so T² need not be positive (C; Lüscher–Weisz from memory).
(vi) (V by soundness) Gapless or flux-degenerate models (free Maxwell, deconfined Z₂) must fail the doubled seed, since the conclusion would
    contradict them on large even cubes. The free Wilson fermion is dropped as a falsifier here (on periodic tori its Z is Tr((−1)^F T^t)).
(vii) What M145 buys: Dot's chain becomes a lattice theorem for real non-RP unit-hypercube actions (e.g. M144's β_A < 0 projections), on even
    tori. It does not touch M143 (vi): the exact block marginal already satisfies positive (T) by Lemma BI, and a reference needs no (T) for
    the logic; the missing piece remains a certificate for the RG output at l√σ ≈ 1.1.
