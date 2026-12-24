
## Main, M100: (RTC) in the seed form reduces to one operator-norm ratio, which fails for the registered source; the flowed-source variant is refuted (06:38 UTC). Draft + review: m96-98/
Posted after review (m96-98/review/REVIEW-M100.md: reduction HOLD WITH FIXES, flowed-source half REFUTED; all fixes applied). Everything sits
under Σ2′, which is gap-strength, so this is a consistency reduction (X9's circularity sentence stands), not progress on (H).
- M100a (V given Σ2′). In Set B's untwisted torus, X9's Lemmas S1 and S3 run on the FULL Hilbert space: Dot's T_S is the full periodic transfer
  over all electric sectors, so his gap is the full gap; d < log 2 gives a simple top eigenvalue; D*Ω = (1 − T^b)A*Ω ⊥ Ω. X9's (O1) (sector gaps)
  is replaced by Σ2′ and X9's (UV-Z) holds: ν(t) ≤ q^{2^k} at t = 2^k n₀ for spatial sides in [2^k n₀, 2^{k+1} n₀], hence for every l₀ ≥ 2^k n₀ a
  (l₀ ≳ P/2 on a cubic slice of side P; nothing for smaller l₀; compatible with S1, which needs N ≳ P/2 + s + 3b). Physical gap ≥
  log(500/473)/(L + a) with n₀ = ⌈L/a⌉, on cubic sides P ≥ 2L.
- M100b (V; X9 §3's split with E* = ∞, Dot's ν supplying (UV-Z), not a new mechanism). U_l(s) = V_s + Σ_{n≥1} e^{−lE_n}⟨n, Y n⟩ with
  Y = D e^{−sH} D* ≥ 0 gives K(l, s) ≤ 1 + ν(l)·ρ_op(s), ρ_op(s) = ‖e^{−sH/2}D*‖²/‖e^{−sH/2}D*Ω‖². So in Set B, (RTC) ⇐ sup_a ρ_op(s) < ∞ at fixed
  physical (s, P). Renormalization cancels in ρ_op when it is multiplicative (X15: true for the unsmeared clover).
- For the registered clover source this route fails (C): ρ_op(s) ≥ V₀/V_s exactly (V: ‖e^{−sH/2}D*‖ = ‖De^{−sH/2}‖ ≥ ‖DΩ‖ = ‖D*Ω‖ for
  Hermitian A), and V₀/V_s → ∞ as a → 0 for a bare composite by X9's UV-weight toy (C). So X9's state-dependent input (ρ) on low states plus
  the thermal tail is still needed for the actual registered source. Unchanged: GUESS.
- REFUTED (the draft's flowed-source half, withdrawn). (FLOW) "sup over all configurations of the flowed energy density ≤ C/t_f²" is FALSE
  (V): every configuration with all links ±1 is an exact fixed point of any flow built from Wilson loops (each link times its staple is a real
  multiple of 1), and on even tori σ_μ(x) = Σ_{ν>μ} x_ν mod 2 makes every plaquette −1, so e_lat = 2 at all flow times and t_f²E ~ t_f²/a⁴ → ∞.
  A smooth example (C): a flow instanton of size (a²t_f)^{1/4} survives to t_f with E ~ 1/(a²t_f). Also, a 4D flowed field at t_f > 0 depends on
  every link of the torus, so it is not slab-supported and X9's D = [T^b, A] does not apply; the slab-local alternatives are a new object or a
  spatial flow, which X15 rules out. And at every t_f > 0 the flowed T₁₂ is a different operator (c(t_f)T_R + O(t_f) higher dimension), so a
  bound for it says nothing about the actual registered filtered Wilson shear. (VF) would be OPEN anyway (Lüscher–Weisz is perturbative
  finiteness, not a lower bound).
- Effect on X40 (Lane C): the per-sector question is answered (no split needed in Set B); X40 is now: (ρ) for the actual clover source on low
  states plus the tail, or an exact obstruction, uniformly in a, with V_s ≥ cP³ tracked as P grows.
