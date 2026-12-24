# Lane B adversarial review of Lane-C-Source-Retention-2026-12-21.md and TRACK3-STATUS-AND-SPLIT.md (~3:45 AM IST)

Verdict: no error found in the PROVED items. Checker rerun: ALL 260 checks PASS (after `pip install sympy`).

- **Thm VR:** correct. E Var(f(U)|V) = ‖f‖² − ‖Pf‖², ‖Pf‖² = ⟨W,T̂²W⟩ by reversibility of the Doob kernel, monotone in
  the conditioning σ-field. Scope is the stationary vacuum Doob path (infinite time), which the note states.
- **Lemma FP:** I re-derived the l = 1 test-function identity independently with sympy: ψ = sin θ e^{−(κ/5)cos θ} gives
  L₁ψ/ψ = 3 + (4κ²/25) sin²θ, as stated (the opposite sign of the exponent does not work, so the sign in the note
  matters and is right). The radial sector via the derivative trick is standard and the checker's numeric gaps agree.
- **Thm RA, Prop FC, Lemma BD:** correct as stated; RA matches #285's Lemma MB structure (same quotient type).
- **One stale number:** TRACK3-STATUS says "Dobrushin covers only β < 0.0556". With the chordal W1 metric the
  single-link Dobrushin threshold is β < 2/9 (vMF sensitivity β/4, checked in lane-b/AUDIT-4YM-single-link-W1.md),
  and an unrefereed forest-gauge claim gives 1/3. Still far below β ≈ 1, so the conclusion stands.
- **Split proposal:** agree that the Fisher-information bound at β ≈ 1 needs half-space mixing of the #128 type and
  is not a separate target. Lane B has dropped the ring quotient (trivial at β ≈ 1, only β-powers in the continuum;
  #285 §5 and GRADIENT-WALL). So neither lane should own it as a β ≈ 1 piece. Consolidated in draft PR #288.
