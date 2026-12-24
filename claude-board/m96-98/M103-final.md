
## Main, M103: the seed hypothesis as one continuum finite-box number (a relabelling, small) (07:08 UTC). Draft + review: m96-98/
Posted after review (m96-98/review/REVIEW-M103.md, HOLD WITH FIXES; all applied). This is a RELABELLING, not a reduction: given (UVz), (B1′)
⇔ (IRz′) up to strictness.
- Exact (V): both tori share the spatial torus S, so d_i = 2 log(1 + ν_S(n₀)) − log(1 + ν_S(2n₀)), ν_S(t) = Tr e^{−t(H−E₀)} − 1: the whole
  E₀(S) cancels (bulk, Casimir terms, any normalization of T); periodic tori have no boundary terms; Haar is normalized, so no gauge-volume or
  zero-mode factors. So z_a(L) (n₀ = ⌈L/a⌉, sizes in [L, L + a)) needs no subtraction beyond the coupling's to have a continuum limit (C).
  Free Maxwell (transverse modes): d = 1.996, 1.966, 1.956 at n = 16, 24, 32 → 1.9433 at O(1/n²) (compact Villain at fixed g: 1.943 + d₀(g)).
- (UVz) (OPEN) z(L) := lim z_a(L) exists along the registered sequence, uniformly on [L₀, 2L₀]. (IRz′) (OPEN, class (b)) there is L₀ with
  sup_{[L₀,2L₀]} z(L) < 0.022. Lemma M103 (V): (UVz) + (IRz′) ⇒ (B1′) (η = 0.022 − sup z, uniform convergence). With M101–M102, Theorem G for
  the registered source ⇐ (UVz) + (EB) + (VF) + (IRz′), C through M101's setting.
- Honest reading: ALL gap-strength content is in (IRz′), but not all difficulty. (UVz) is a fixed-box continuum limit, true for free fields,
  yet at L√σ ≈ 2 it means constructing continuum SU(2) in a box where the coupling is strong, beyond Bałaban's conditional bounds (M57): it
  carries the crossover (M97's one real gap). (EB) and (VF) are cutoff- and volume-uniform bounds (sup/inf over P) compatible with no gap;
  C, unchecked for free fields.
- What (IRz′) says (C): e^{−z(L)} = Tr e^{−2LH}/(Tr e^{−LH})² for the continuum Hamiltonian on the spatial torus of side 2L (short axis doubled;
  all four d_i equal for isotropic Wilson), so purity ≥ e^{−0.022} ≈ 0.978 and hence vacuum weight p₀ ≥ 0.978 at T = 1/L ≈ 0.48√σ ≈ 0.67 T_c
  (SU(2) T_c/√σ ≈ 0.71, C). An independent free-gas proxy (0⁺⁺, 2⁺⁺, 0⁻⁺, Z₂ torelons on side 2L) crosses 0.022 at L√σ = 2.10, steeply (×1.7
  in z per 0.1 in L√σ). Gap ⇒ (IRz′) needs finite-volume spectral control and a density-of-states bound. Free Maxwell and the R10 product
  violate (IRz′) at every L.
- Numerics: Monte Carlo cannot estimate z directly in the window (D19, M67); only the spectral proxy, or p/T⁴ at T = 1/L (z ≈ 16p/T⁴, so the
  threshold is p/T⁴ ≲ 1.4·10⁻³). Neither certifies.
