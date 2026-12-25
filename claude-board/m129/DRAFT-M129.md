# M129: what Theorem B's seed and conclusion say about electric flux and confinement, with Tomboulis–Yaffe (main, Dec 25; DRAFT)
Inputs: M124 (flux necessary condition), M128 (Tomboulis–Yaffe 1985 as restated in Kanazawa 0808.3442 / Tomboulis 0707.2179:
⟨W(C)⟩_Λ ≤ 2[(1/2)(1 − Z⁻(Λ)/Z(Λ))]^{S/A}, C a planar loop of area S, A the area of Λ's cross-section in C's plane, Z⁻ twisted in that
plane; all β, reflection-positive one-plaquette actions; C-level for us since read through restatements). Labels V / C / GUESS.

## 0. Result
(i) (V) Seed side, both directions. ν(T, S) ≤ c ⇒ (λ₁/λ₀)^T ≤ c, i.e. a finite-box gap ≥ log(1/c)/T in ALL flux sectors of S; conversely a
    finite-box gap Δ with a state count N_S(E) gives ν ≤ ∫ e^{−TE} dN_S. So every purity seed is "a quantitative gap in a finite periodic
    box of side ≈ 3–4/√σ, in all electric-flux sectors, plus a multiplicity bound": the target itself at one finite size, which Dot's
    bootstrap then carries to infinite volume.
(ii) (V) Fourier identity: for a twist in the (0, j) plane and transfer along 0 on slice S, 1 − Z⁻/Z = 2 Σ_{e: e_j = 1} Z_e / Σ_e Z_e ≤
    2ν_flux(L₀, S)/(1 + ν) ≤ 2ν(L₀, S), with Z_e the trace of T^{L₀} over flux sector e (Z₂ characters).
(iii) (C, via T–Y) Theorem B's conclusion (ν(t) ≤ q^{2^k} for t ≥ 2^k n₀ on slices of side in [2^k n₀, 2^{k+1}n₀]) gives through (ii) and
    T–Y only a PERIMETER-type bound: on Λ with L₀ = L₁ = ℓ = 2^k n₀, −log⟨W⟩ ≳ (S/ℓ²)·ℓ log(1/q)/n₀, i.e. ∝ ℓ for an ℓ × ℓ loop. An area
    law would need 1 − Z⁻/Z ≤ e^{−σA}, i.e. E_e(ℓ) ≳ σℓ for all ℓ (linear flux energy), which a uniform gap does not give. Consistent with
    gap ≠ confinement in general.
(iv) (C) Necessity of flux sectors: 4D Z₂ lattice gauge theory in its deconfined (weak-coupling) phase has a local gap but near-degenerate
    electric-flux sectors on a periodic T³ (topological order; E_e(L) → 0 as L grows, GUESS: like e^{−ρL²}), so ν → 7 and every purity seed
    fails, and Dot's conclusion "simple top eigenvalue on every large slice" is false there. So Theorem B's conclusion is stronger than "local
    gap": it includes E_e(L) ≥ m for all large L (V, since flux states are in the spectrum), a weak (non-linear) form of flux confinement.
(v) (OPEN) Converse T–Y (area law ⇒ flux suppression with constants) is not known (M128); no counterexample on the board either.
