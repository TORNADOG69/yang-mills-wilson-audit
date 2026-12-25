# M129: Theorem B's seed and conclusion, electric flux, and the Tomboulis–Yaffe bound (main, Dec 25)
Review: REVIEW-M129.md (fresh adversarial reviewer, HOLD WITH FIXES 1–8, all applied; it read Kanazawa 0808.3442 Thm 1 eq. 4 and
Tomboulis 0707.2179 §6 eq. 6.4, not their proofs). Not huge. Labels V / C / GUESS.

## 0. Result
(i) (V) Exact link between the seed and finite-box spectra: z ≤ e ⇒ ν(n) ≤ e^e − 1 on the seed shapes; ν(n) ≤ e^{e/2} − 1 on each axis
    ⇒ z ≤ e (from P ≥ (1 + ν)^{−2}). So a purity seed is a quantitative finite-box gap in all electric-flux sectors (λ₁/λ₀)^T ≤ ν, at one
    size. (C/GUESS: that size is ≈ 3–4/√σ, M124.) Dot's bootstrap carries it to all larger tori at the same a, with the weaker gap
    0.0555/n₀ (the seed's own gap is ≈ 3.8/n₀, ~70× stronger).
(ii) (V) For transfer along 0 on slice S and a twist n_{0j} in the (0, j) plane: Z⁻ = Tr(P_G Ω_j T^{L₀}) = Σ_e (−1)^{e_j} Z_e, so
    (1/2)(1 − Z⁻/Z) = ν_{e_j=1}/(1 + ν), with ν_{e_j=1} := Σ_{e: e_j=1} Z_e/(λ₀^{L₀}) ≤ ν. (A spatial loop needs transfer along one of its
    in-plane axes.)
(iii) (V for the statement as read) Tomboulis–Yaffe/Kanazawa: ⟨W(C)⟩_Λ ≤ 2[(1/2)(1 − Z⁻/Z)]^{A_C/(L_μL_ν)}, W = (1/2)Tr, rectangular C,
    W and Z⁻ on the same periodic Λ, any β, any site-reflection-positive one-plaquette action, with loop sides dividing lattice sides by
    powers of two (L_μ = 2^p l_μ, L_ν = 2^q l_ν). (Tomboulis eq. 6.4 prints no prefactor and χ_{1/2}; read literally with χ_{1/2} = Tr it fails
    a 1×1 weak-coupling check, so Kanazawa's form is the one used.)
(iv) (C) With Theorem B's ν(t) ≤ e^{−m₀t}, m₀ = 0.0555/n₀ (lattice units): −log(⟨W⟩/2) ≥ A_C·m₀/ℓ on lattices of side ℓ ~ R; long
    lattices give ⟨W(R × T)⟩_Λ ≤ 2e^{−m₀RT/ℓ} with ℓ = 2^p R, i.e. a BOUNDED-POTENTIAL bound V_Λ(R) ≥ m₀/2, finite-volume, and empty for a
    fixed loop as ℓ → ∞. Not an area law. Reason: Dot's recursion squares ν per doubling, so −log ν grows like the linear size, while the
    exponent divides by an area; this route to an area law would need a recursion that is quartic per doubling (a sufficient condition,
    not a necessary one). Mixed aspects change only constants.
(v) (C) Flux sectors matter: 4D Z₂ gauge theory in its deconfined phase has a local gap but 8 near-degenerate flux sectors on a periodic
    T³, splitting δ ≈ 2L·e^{−2βL²} (low-temperature estimate), so ν ≥ 7 − o(1) and every purity seed fails ((T) holds for Z₂ at β > 0);
    the uniform gap and the ν bound fail there. (λ₀ stays simple at every finite L by Perron–Frobenius: the draft's claim otherwise is
    REFUTED.) So Theorem B's conclusion includes flux-sector non-degeneracy E_e(L) ≥ m₀ for all large L (V, flux states are in the
    spectrum), whose only consequence via T–Y is the bounded-potential bound in (iv).
(vi) (OPEN) A converse T–Y (area law ⇒ flux suppression with constants) is not known (M128); no counterexample on the board.
