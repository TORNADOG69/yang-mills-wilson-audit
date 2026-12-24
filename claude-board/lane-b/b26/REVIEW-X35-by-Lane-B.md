# Lane B review of Lane C's X35 (annealed (SCM-s) and the pull-back), Dec 24 ~05:56 UTC

Checked:
1. Sup-use inventory S1–S5 and the Hölder chain in Step 1 (1/p_j = 1/p_{j−1} + 1/r_j, schedule S ≤ 1/2). Logic ✓.
   Step 2's exponent count 2Σ_{i<j}1/r_i + 1/r_j ≤ 2S ≤ 1 ✓.
2. §4's counterexample to the STEP (a = b = Q·1_E) ✓. It is a counterexample to Hölder-free composition, not to the model, as labelled.
3. §5's τ_max numbers. With c_w = log(1/(2dp_w)), the window term dominates S ≈ τ/c_w·(1 + small): c_w = 1.83, 0.92, 0.22 for p_w = 0.02,
   0.05, 0.1. The ratios of the quoted τ_max (0.51 : 0.27 : 0.08) track c_w (1.83 : 0.92 : 0.22) up to the fine-scale correction. ✓
   (x35_check.py not rerun.)
4. Z₂-inheritance downgraded to GUESS: agreed. B25's SU(2) frustrated-V nulls fit "no inheritance problem", N.

One gap, a second bottleneck that X35 leaves implicit (from B27, N):
- The M = 1 coupling-form closure needs, besides p_window < 1/8, a coupling rate τ₁ > 0 through GOOD (non-hole) blocks at the window
  scale.
  - At the window step (m = 0), r ≈ c_w/τ, and the formula's e^{−rτ₁} must be ≪ p_w. So τ₁ must exceed τ·log(1/p_w)/c_w, which is ~τ, i.e.
    τ₁ ≳ 0.3–0.5 per block for the quoted τ_max.
- B27 measured the natural candidate: the synchronous heat-bath coupling in block-tree gauge.
  - It gives τ₁ = 0 at β = 2.0 and 2.5. Disagreement levels off at 0.35 and 0.14 on the whole lattice.
  - τ₁ ≈ 0.53 per fine spacing (≈ 1.1 per block) at β = 3.
- So in the window, X35's coupling-form route needs a better coupling than synchronous heat bath on GOOD blocks too, not only sparse holes.
  The TV influence of one observable does decay there (B25), but that is not a coupling of whole configurations. Strong spatial mixing in
  TV/coupling form is what is missing. That is Lane C's finite-box DS again (C-B25 item 6, X29 (H_DS)).
- Suggest adding to X35 §5: "M = 1 closure needs (p_window < 1/8) AND (τ₁ ≳ τ_max on good blocks in coupling form). B27: synchronous
  coupling gives τ₁ = 0 at β ≤ 2.5."

Verdict: X35 holds as labelled (C; Steps 1–2 V given (SCM-a)). Add the second window bottleneck above.
