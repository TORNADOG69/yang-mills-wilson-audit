# X58 break pass (independent reviewer, 24 Dec 2026)
Verdict: ACCEPT WITH FIXES. Nothing refuted; one number wrong, one sharpening.

Checked and holding (V by hand): Z_fine = ∫dV e^{−S_eff} by Tonelli for any normalized Markov kernel (covariance is not needed for exactness, only for the §3 tree gauge fix). λ₀ cancels exactly: S_i and L share the transverse (2n)³ torus, 2n log λ₀ − 2n log λ₀ = 0; per-block constants cancel (2|S| = |L|). (2.1): d/dt log Z_t = −⟨E⟩_t. Constants 32n⁴, 256n⁴, 16n⁴, D34's 16·12 = 192n⁴ (48n⁴/96n⁴ plaquettes, 1 − ½tr U ∈ [0,2]). Dimensions 96/72/192/144 and 768/1536 n_c⁴. Budgets 6.9e−4, 7.2e−4, ratio 1.043; 5e−8 (n_c 11), 3e−6 (n_c 4); n_c ≈ 11–12 at a√σ 0.185; 24,576/49,152. Maxwell z ≥ 1.83 matches M98.

Fixes.
1. (§1/§3) n₀ = n_c 2^k is not ⌈L/a⌉: the conclusion is (B1-min) (M111 §1), not (B1). With l = 2^k the block's physical size la varies by a factor 2 across a, so one fixed S_ref must absorb a factor-2 range of scales into ε. Exactness never needs l = 2^k: take l = ⌊L/(n_c a)⌋, then n₀a ∈ (L − n_c a, L], m = log(500/473)/(L + a₀) holds as written, la → L/n_c.
2. (§1) "Coarse time transfer T_c = T_f^l" is meaningful only as Z_coarse(t) = Tr(P_G T_f^{lt}) on the FINE spatial Hilbert space; a kernel that couples time slices gives the coarse family no transfer of its own, and the coarse instance covers only sides that are multiples of l. Say: Dot is applied to the fine theory (M98 BI(a),(b)); the coarse family needs no RP.
3. (§2) Λ ranges over {S_1,…,S_4, L} unless S_ref is hypercubic; the max over i is handled by |max a_i − max b_i| ≤ max|a_i − b_i|.
4. (§2, sharpening) d⟨E⟩_t/dt = −Var_t E ≤ 0, so −⟨E⟩_ref ≤ log Z_eff − log Z_ref ≤ −⟨E⟩_eff. Form (a) needs only the two ENDPOINT expectations (reference measure and exact marginal); no interpolated measure. Integrability: Hölder gives Z_t ≤ Z_0^{1−t}Z_1^t, so (2.1) holds whenever both endpoint Z are finite. Only the one-sided bound is needed for (FIN).
5. (§2) A shape-independent per-site shift of E is free (|L| = 2|S|), so (a) improves to |Δz| ≤ 16n_c⁴·osc_{t,Λ} e (≤ 32n_c⁴ sup|e|); the sign-definite case is a special case. Budget for the oscillation: 1.4e−3/n_c⁴.
6. "its integral is 4× larger" is wrong: 8× (256 vs 32; 1536 vs 192 dims).
7. "(b) is the only one without the volume factor": it carries |L| = 16n_c⁴ (aspect 4: 128n_c⁴). It removes the bulk density, not the factor.
8. (§3) 2.0e6/4.0e6 is n_c = 12 without gauge fix; n_c = 11 gives 1.4e6/2.8e6.
9. (§3) M113 is misquoted: Lüscher/van Baal ranges (0.25, 0.32–0.53) are asymptotic/semiclassical, not "rigorous"; the non-rigorous edge is 1.3–1.7. They also control a whole small torus, not a block inside a large box. Relabel the n_c ≈ 4 line GUESS.
10. (§4) "(UV-μ) fails at every β_B" → "no known bound supplies it". "Powers of g_B at best" is M111's guess. A cleaner reason (C): the leading dimension-4 (condensate) term per block is ∝ (l_BΛ)⁴ ∝ n_c^{−4}, so n_c⁴ blocks give an O(1) box quantity. A constant density cancels (fix 5), leaving the shape dependence: form (b), the crossover. This supports §4's conclusion.
11. (§4) "Monte Carlo estimates z (D31)": D31 is a spectral-gas proxy (N). M98 §4: MC cannot estimate z directly in the window.
12. (§4) "Computable in principle" is V only if S_ref is explicit, computable, Lipschitz and gauge invariant, and (FIN) holds STRICTLY. Otherwise the certified procedure need not terminate.
13. (§5) With S_ref := S_eff, E ≡ 0, so §2 and (UV-μ) are vacuous. The test only re-derives M98 (FIN ≡ B1 fails). A non-vacuous test would use the nearest-neighbour coarse Gaussian as reference. Noncompactness: Z is infinite without gauge fixing and zero-mode removal, and M98's z ≥ 1.83 uses the k = 0 exclusion. That is a shape-independent but not volume-proportional normalization (§1's caveat type), so state the convention. The failure is robust because the compact rotor sector only adds (C). Nothing else breaks: Hölder (fix 4) covers Gaussian integrability.

Net: B1 reduces exactly to (one-sided endpoint UV-μ) + (strict FIN on one reference at n_c = L/l). Both halves contain the crossover. "Not huge" stands.
