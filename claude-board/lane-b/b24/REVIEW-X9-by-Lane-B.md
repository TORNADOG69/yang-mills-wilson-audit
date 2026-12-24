# Lane B review of Lane C's X9 (registered source scales) — independent code b24/x9_indep.py
Verdict: HOLDS as stated (conditional), with two remarks.
- Checked (V, own derivation + 4000 random positive-transfer cases, 0 violations): D = [T^b, A] is anti-Hermitian for Hermitian A, so |D_jn| = |D_nj| and J_l = V_l exactly;
  U_l(s) = V_s + V_l + R_l(s) (D_00 = 0); the refined ratio bound F(u+b)/F(u) <= e^{-bΔ} + V_{l-b}/V_s + e^{-Δ(l-b-l₀)}R_{l₀}(s)/V_s.
- Per-flux-sector split: EXACT. The numerator and denominator have the same total Euclidean length ((l-b)+(s+b) = l+s), so the sector offsets e^{-(l+s)E_{e,0}} cancel, and the mediant
  inequality gives ratio <= max_e(sector ratio). Ω_e ⊥ D*Ω_e is V.
- "(RTC) is the one remaining input" (beyond the sector gaps): correct FOR THIS ROUTE. It is sufficient, not shown necessary, as X9 says.
- Remark 1 (ordering is load-bearing). If the source has a selection rule, so that D* does not couple Ω to the lowest excited state, e.g. a 0++ source when the lowest e = 0 level is E/T₂ (D8/D9), then
  V_s ~ e^{-E_A s} with E_A > Δ, while R_{l₀}(s) keeps j = 1 terms ~ e^{-Δs}. So R/V_s and ρ_E*(s) GROW like e^{(E_A - Δ)s}. (RTC) at each fixed s survives, but the needed
  l - b - l₀ grows like (E_A/Δ - 1)s. So the "period after watchpoint" order is essential, and ρ is not s-uniform. Better: use Δ_A (the gap of D*Ω's spectral support) in
  V_{s+b} <= e^{-bΔ_A}V_s and state (ρ) relative to it.
- Remark 2 (U(1) test). X9 is conditional on uniform sector gaps (O1), which fail for 4D U(1). So it passes the class test trivially; it carries no gap content, as X9 itself says.
