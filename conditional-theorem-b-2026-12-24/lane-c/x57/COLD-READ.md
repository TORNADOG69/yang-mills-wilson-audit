# X57 cold read: CONDITIONAL-THEOREM-B.md, §1–2, §3′ (B′), §3″ (B″), supporting §4–6

Logic only, from the text. Verdict: **HOLDS WITH FIXES**. No step fails. Seven fixes, two of them substantive (F2 and F4).

## B′ (§3′)
Hypotheses. The simple vacuum and the gap m at each (P,a) come from (B1) via §4(a), so (i) is on every side ≥ 2(L+a₀) and P ≥ 4(L+a₀) covers this. The ν(P) → 0 trace bound is credited to (B1), not to the gap (line 68, citing the S1 counterexample). The positive transfer is used in the convex arm bound, and the A = DP_{s′}D* ≥ 0 Hermitian step is correct. The four-point input is (A4), and the positivity input is (P) = liminf_P liminf_a Freg > 0 for each fixed u. That is the ordered sense: not diagonal, not uniform in u. The conclusion limsup_P limsup_a is in #210's order. The text says outright that it does not give sup_{a≤a₀} (lines 24, 69, 125–126). I checked the HS/Hölder step: with P_t = e^{−tH}, l′ − η = P/2, so ‖P_{(l′−η)/2}QP_{(l′−η)/2}‖₂² = Tr(Qe^{−PH}) = ν(P). Correct. The order argument also checks: limsup_a ≤ e^{−bm} + sqrt(lim_a Creg · ν̄(P))/liminf_a Freg (Z_P ≥ 1), then P → ∞.

**F1 (line 64, notation).** Q, P_t, ν(P), Creg and Freg are used but never defined, and P_t collides with the period P, with P_{≥1} and with P_q. Add: "P_t := e^{−tH}; Q := P_{≥1}; ν(P) := Tr(Qe^{−PH}) = Z_P − 1; Freg := F/Z_P, Creg := Ccl/Z_P (registered constants cancel); l′ − η = P/2."

**F2 (line 64, load-bearing).** r ∈ (0, 2η] is left free. (A4) controls arity-four limits at fixed separations only. The bound "Creg bounded by (A4)" is valid only if r is a fixed physical value independent of P, aligned so that r/a ∈ ℕ for every registered a (e.g. r ∈ bℕ). With r ~ η (B″'s rule) the inner separation grows with P, and (A4) says nothing. Fix: "fix r ∈ bℕ independent of P; take P ≥ P₀(u) := max(4(L+a₀), 2(u+2d) + r)", so that 2η ≥ r and η > 0.

**F3 (§1 line 16 / §3′ line 64).** The numerator arm l′ = P − u − 2b − 2τ matches §1's l − b = P − u − 2b − c₀ only if c₀ = 2τ. This is never stated. Add "c₀ = 2τ (d = b + τ)".

**F4 (§4(d), cited by B′ line 67 and B″ line 82).** §4(d) proves only the constant bound ν(m′a) < 0.832. The exponential factor is missing. Add after line 103: "Hence ν(P) ≤ e^{−m(P−m′a)}ν(m′a) ≤ 0.832e^{−m(P/2−a)} (P − m′a ≥ P/2 − a/2, gap m from (i)), uniformly in a ≤ a₀, and Z_P = 1 + ν(P) ≤ 1.832."

**F5 (line 53–56 / 62).** (B1) is required on every (N,p) row, but the conclusion does not say along which sequence limsup_a runs. Add "along each such row, with m from that row's a₀". Delete "and local section" from (B1): z_a is insertion-free. "τ = 2 slabs" (line 60) reads as a count. Write "two slabs, each padded by τ".

## B″ (§3″)
(H4) is stated with the bare trace Ccl = Tr(P_{2η−r}AP_rA), with no κ factors. It is homogeneous of degree 4 in X, as is V_s². V_s > 0 is stated separately. The sup in Λ₄ runs over both a ≤ a₀ and P ≥ P₀. The chain works: F ≥ V_s (vacuum row, s = u − b) and Ccl ≤ Λ₄Z_PV_s² give ratio ≤ e^{−bm} + sqrt(Λ₄ · 1.832 · 0.832 e^{−m(P/2−a₀)}), uniformly in a ≤ a₀ (P/2 − a ≥ P/2 − a₀). So limsup_P sup_{a≤a₀} ≤ e^{−bm}, and the uniform form follows (given F4). (H4′) = o(e^{m(P/2−a₀)}) also suffices. Checked.

**F6 (line 79).** "P₀ ≥ 2(s′+2d+r)" uses r = r(P,a) ≈ η, and 2(s′+2d+η) = P, so the condition is vacuous or circular. Replace it with "P₀ ≥ max(4(L+a₀), 2(s′+2d) + 2a₀)", which gives η > 0 and r ≥ one lattice step.

**F7 (line 83, mild overclaim).** "(they are incomparable as stated ...)" is not shown. The parenthesis only explains why (EB_δ) ⇒ (H4) is not evident, and says nothing about (H4) ⇒ (EB_δ). Replace it with "no implication either way is known; (EB_δ) allows subexponential growth of C_δ, (H4) does not". It is correctly called an alternative, not weaker.

## Items 3–4
No mesh or period is used outside its hypotheses once F2, F4 and F6 are in. No sign slips: D* = −D, D*Ω ⊥ Ω, every trace term ≥ 0, F ≥ vacuum row. No circularity: m comes from the (B1) seed, not from any gap assumption. (A4) is part of #210's own hypothesis, and the text says so. No overclaim on scope. Line 3 and §6 say plainly that this is not a gap proof. (B1) is marked OPEN (lines 27, 120, 133–136), and (H4) is marked OPEN for SU(2) (line 88). B′'s inputs are listed as unproved (line 133).
