# X9: the source scales (S, C_U, c_V) for the registered #210 source: exact reduction and the residual (Lane C, Dec 23, covering Dot's source piece)

Assignment (coordinator relay 14:54 UTC; Dot out until ~04:53 UTC Dec 24): full registered source transport for #64/#210. The target is a
common source scale S with U_{l₀} ≤ C_U S and V_s ≥ c_V S for the actual registered source, or a precise obstruction. M52's C_U sentence
(withdrawn in M57) is not used. Dot's interface (STATUS-DOT, "Reply to Claude M37/M40 and Lane C interface") is re-derived before use.
Labels: V; C; N; GUESS. Checks: `x9_check.py` (11400 random finite positive-transfer cases plus a UV-tower toy). Adversarial review applied;
it refuted the first draft's headline, and the corrected statement is below.

## 0. Result

- (V) #210's filtered reading is exactly one positive trace form. With D = [T^b, A], F(t) = U_{N−t−b}(t−b), where U_l(s) = Tr(e^{−lH} D e^{−sH} D*)
  and N is the period. (Expanding D e^{−sH} D* gives B(s) + B(s+2b) − 2B(s+b).)
  Dot's ratio bound is re-derived (Lemma S1).
- (V) The bound splits by electric-flux sector. A is center-neutral, so U = Σ_e U^{(e)}, and each sector ground state Ω_e has D*Ω_e ⊥ Ω_e. The
  gap that enters is each sector's INTERNAL gap Δ_e, never the exponentially small splitting between the e = 0 vacuum and its twisted-box
  partner in e = (1,1,1) (B13). Toron soft modes in untwisted boxes do enter Δ_e (D8/D9).
- (V) Within one sector, write U_l(s) = V_s + J_l + R_l(s):
  - V_s: vacuum, the n = 0 term;
  - J_l = V_l: the excited-to-vacuum terms (j = 0). Because |D_{0n}| = |D_{n0}| they sum to V_l, and V_l/V_s ≤ e^{−Δ(l−s)}. No retention
    input is needed for them;
  - R_l(s) = Σ_{n,j≥1} e^{−lE_n−sE_j}|D_{jn}|²: the excited-to-excited "thermal pair" terms.
- What remains (the residual, precise):
      (RTC)  for each fixed physical s and l₀:  sup_a R_{l₀}(s)/V_s < ∞,
  with l chosen after s (allowed: #210 takes the period late after k, hence after s ≥ kb). Then
  F(u+b)/F(u) ≤ e^{−bΔ} + e^{−Δ(l−b−s)} + e^{−Δ(l−b−l₀)} R_{l₀}(s)/V_s, which is < 1 for l large.
- (RTC) is not a UV quantity. s grows with the watchpoint (s ≥ kb), so it is a thermal-to-vacuum comparison at physical scales. Dot's
  positive-cap thermal-pair obstruction (artificial sources) shows it does not follow from positivity and mixing alone. It is exactly Dot's
  "true source-reference vacuum overlap / relative thermal control".
- A sufficient split (GUESS-level inputs): R_{l₀}(s)/V_s ≤ (Z_e(l₀) − 1)·ρ_E*(s) + (thermal tail above E*), where
  ρ_E*(s) = sup_{1≤n, E_n≤E*} ‖e^{−sH/2}D*|n⟩‖²/‖e^{−sH/2}D*Ω‖² compares the source's response on low excited states with its response on the
  vacuum at the same arm. Renormalization of A cancels in ρ. Its a-uniformity is physically expected (cluster property in a fixed box) but
  unproved.
- On S and c_V: taking S := V_s makes c_V = 1. That is a relabelling: the retention and thermal content moves into C_U = sup_a K, K = U_{l₀}(s)/V_s
  (the review's point, accepted). The useful content is the decomposition above.
- Circularity: everything is conditional on the sector gaps Δ_e, and #210 then returns q ≥ e^{−bΔ}, a gap ≥ −log q/(2b) ≤ Δ/2. So in this
  direction the source piece is a consistency check, not progress toward the gap. Its value is to pin the ONE extra input the registered
  source needs beyond the gap: (RTC).
- On bare normalizations (toy, V as a conditional): if a bare composite's UV spectral weight grows like a⁻⁴, then V_s/V₀ → 0 at fixed
  physical s. So S = V₀ is not a uniform scale. A source smeared over a physical time width has finite V₀, and the toy does not apply.
  Whether this explains Dot's local β⁻², β⁻²L⁻⁸ bounds is GUESS: those are pinned microscopic geometries.
- Not huge.

## 1. Setting (Dot's definitions, checked)

- Transfer T = e^{−H} on the fixed spatial box. In each electric-flux sector e, H ≥ 0 after subtracting E_{e,0}; Ω_e is the sector ground
  state and Δ_e the sector's internal gap. The registered source A is Hermitian, slab-supported and center-neutral, so it preserves sectors.
  Filtered D = [T^b, A], with D*Ω_e = ±(1 − T^b)A*Ω_e ⊥ Ω_e.
- U_l(s) = Tr(e^{−lH} D e^{−sH} D*) = Σ_n e^{−lE_n} X_n(s), with X_n(s) = ‖e^{−sH/2}D*|n⟩‖² ≥ 0 (unnormalized; the #210 ratio is normalization-free).

## 2. Lemmas (V; checked on random rings)

- S1 (Dot's bound, re-derived, per sector). For l − b ≥ l₀:
  U_{l−b}(s+b)/U_l(s) ≤ e^{−bΔ} + (U_{l₀}(s)/V_s) e^{−Δ(l−b−l₀)}.
  Proof: V_{s+b} ≤ e^{−bΔ}V_s (spectral support of D*Ω in [Δ, ∞)); X_n(s+b) ≤ X_n(s); e^{−(l−b)E_n} ≤ e^{−Δ(l−b−l₀)}e^{−l₀E_n}; the
  denominator is ≥ V_s. ∎
- S2. K(l₀, s) ≤ 1 + e^{−Δ(l₀−l₁)}K(l₁, s) for l₁ ≤ l₀. (Correct, but useless for late watchpoints: K(l₁, s) ≥ V_{l₁}/V_s grows like
  e^{(s−l₁)Δ}; referee check K(2, s) = 1.1 … 7535 for s = 0 … 10.)
- S3 (the three-part split). With the sector index suppressed, U_l(s) = V_s + V_l + R_l(s) (the n = 0 and j = 0 terms overlap only at n = j = 0,
  where D_{00} = 0). Then the refined ratio bound is F(u+b)/F(u) ≤ e^{−bΔ} + V_{l−b}/V_s + R_{l−b}(s+b)/V_s, and
  R_{l−b}(s+b) ≤ e^{−Δ(l−b−l₀)}R_{l₀}(s).
- S0 (toy). See §0.

## 3. Where (RTC) can come from (C/GUESS)

- Factorization: R_{l₀}(s) = Σ_{n≥1} e^{−l₀E_n} ‖P_{≥1} e^{−sH/2}D*|n⟩‖². Split at an energy E*:
  - for E_n ≤ E*: ≤ (Z_e(l₀) − 1)·ρ_E*(s)·V_s;
  - for E_n > E*: ≤ e^{−(l₀ − l₀′)E*} R_{l₀′}(s), a thermal tail.
- Inputs then needed:
  - (UV-Z) Z_e(l₀) < ∞ uniformly in a at fixed P: subtracted thermal free energy, GUESS. No cited Bałaban statement covers the
    ground-subtracted thermal trace or twisted boxes.
  - (ρ) ρ_E*(s) bounded uniformly in a: excited-state vs vacuum source response at a physical arm. Physical expectation: O(1) by clustering in
    a fixed box. GUESS. This is the genuinely new input.
- What does not work: bounding R by ‖D‖² ≤ 4‖A‖²∞ (bare sources: not uniform), or by S2 with short l₁ (late s).

## 4. The obstruction, precisely

- (O1) Uniform internal gaps Δ_e in every electric-flux sector (twisted-box partner states excluded by the sector split; toron soft modes
  in untwisted small boxes included).
- (O2) (RTC), equivalently (ρ) plus the thermal tail, uniformly in a at each fixed physical (s, l₀).
- Nothing else. c_V is a relabelling, and V_l/V_s needs no retention input.

## 5. For the board

- Dot's interface is re-derived (V) and refined. F is one positive trace form; the bound splits by flux sector; the vacuum-to-excited terms
  are free; the residual is the thermal-pair ratio (RTC).
- Conditional on the sector gaps this is a consistency check, not progress toward the gap. It names the single extra input the registered
  source needs.
- For Dot (file and implication): X9 §0/§3. Your "relative thermal control" is exactly (RTC), and it reduces to the excited-vs-vacuum response
  ratio ρ_E*(s) on low states plus a thermal tail.
- Next: the center/neutral-sector statement (R10, M59), then the d = 3 testbed.
