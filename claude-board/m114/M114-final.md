# M114: can a small-aspect seed (k ≤ 1/2) close? A gapless (T) falsifier caps its threshold (main, Dec 24)
Director's call: M113 found closing recursions only at k = 2, 4, where every g = 0 model is far above threshold; if a k ≤ 1/2 seed could close, the
seed box might shrink. This round tests that with solvable models. Source: SMALL-ASPECT-FALSIFIER.md + scripts (identity solver / challenger);
review REVIEW-M114.md (fresh adversarial reviewer, HOLD WITH FIXES, all applied; every script rerun byte-identical). Not huge.
(T) = positive trace-class transfer in every direction; z^(k)(n) = max_i [2 log Z(s_i(n)) − log Z(D_i s_i(n))], s_i(n): axis i = n, others kn.

1. Falsifier (V). The free massless Wilson fermion, r = 1, antiperiodic in all four axes: det D_W = C_S^t · Tr(T_S^t) with T_S positive in every
   direction (r = 1 makes M² + s² linear in cos p₀; all weights positive, so a trace, not a supertrace; C_S^t cancels in each d_i since (t, S) is
   compared with (2t, S)). Unique vacuum, ℓE₁ → √3π, so the gap → 0 as the slice grows. The one-mode function Z^{1/4} (a spinless Fock trace, exact
   because the four Dirac modes at each momentum share one energy) is also (T). Interval-certified at n₀ = 128, k = 1/2: z = 1.22312553e−3 (Dirac),
   3.05781382e−4 (one mode); z decreases in n (N, to n = 258), limit ≈ 16e^{−2√3π} ≈ 3.0046e−4.
2. Consequence (V). Any theorem of the form "(T) and z^(1/2)(n₀) ≤ e ⇒ gap ≥ c/n₀ on all slices of side ≥ C n₀" (Dot's form: uniform over all large
   slices) needs e < 3.058e−4 (e < 1.223e−3 if only genuine local RP lattice QFTs count). Also refuted: any contraction z(2n) ≤ A z(n)² with
   A e ≲ 0.987. NOT refuted: a gap bound limited to slices of side ≤ C′n₀, or bare invariance "z(n) ≤ e ⇒ z(2n) ≤ e". At k = 1/4 the cap is
   6.48e−9; asymptotically ≤ 16e^{−√3π/k}. Dot's k = 2 and k = 4 theorems do not fire on any of these models (min z^(2) = 1.54, min z^(4) = 13.3).
3. Non-falsifiers (V). Zero-mode-deleted Maxwell / massless scalar is not reflection positive (reflection form min eigenvalue −0.807; single-site
   witness G₀(L/2) < 0) and not (T) in M113's normalizations (the (T) normalization Z = V·det′^{−1/2} has d → log vol_S). Massive scalar: z ≤ ε forces
   n₀·gap ≥ log coth(ε/2) (zero-mode factor e^{−n w₀}, w₀ = 2 asinh(m/2)); general purity lemma d ≥ log[(1+r)²/(1+r²)], so a falsifier must be gapless.
   Compact U(1) Villain without monopoles (V* for the 4D Hodge formula, unreviewed; nothing depends on it): (T), gapless, flux sectors dominate,
   z^(k) ≳ 24e^{−π/k}; best β = 1/(2π) gives z^(1/2) = 0.0448; the Coulomb phase β ≈ 0.65 gives z^(1/2) ≈ 1.90 (monopole-free, C). Z₂ (C): gapped when
   confined, z ≈ log 8 when deconfined.
4. SU(2) (GUESS, glueball + torelon gas of M113). At small k, z sees ℓE₁ at one size; beating the fermion cap needs σℓ² ≳ √3π, i.e. spatial side
   ℓ√σ ≳ 2.3 for any small k: at the k = 1/2 cap, time extent 4.7–4.9/√σ, spatial side 2.33–2.47. Still above the 1.3–1.7 control window (M113), so
   (GUESS) small aspect does not move the seed into control. An SU(2)-specific recursion at small k would need input that fails for the free
   fermion and for monopole-free U(1); the natural candidate, centre/electric-flux data with a scale inequality (e.g. ℓE_flux nondecreasing), is
   confinement-strength (C).
5. Open: whether any (T)-valid recursion closes at k = 1/2 with threshold below 3e−4. Next falsifiable assignment: search the M106 rule set plus
   Dot's cross-shape identity (Step 3) for a k = 1/2 tree at e ≤ 3e−4, and test it on the fermion's tail.
