# B45: cold pre-PR read of the final CONDITIONAL-THEOREM-B.md (with Theorem B′ from X50) (Lane B, Dec 24)

Main's 17:20 request (which it called "B44"; Lane B's B44 was already the h3 note, so this one is B45). Text read:
board-20261223/theorem-b/CONDITIONAL-THEOREM-B.md, 16:55 version. Method: Lane B's own line-by-line read, plus one cold adversarial
referee subagent; script b45/chk.py has 3000 random positive-transfer models. Lane B checked the referee's points against the text and X50 §4.

## Verdict: the mathematics HOLDS. Fix four labelling and overclaim points before the PR
Checks that pass (V):
- m = log(500/473)/(L + a₀) ≈ 0.055513/(L + a₀).
- n₀ = ⌈L/a⌉ ≥ 2, and 2(L + a₀)/a > 2n₀ puts every side in a window with k ≥ 1.
- M107: 16Δ(2n₀) + Δ(4n₀) = 0.605108 ≤ 0.6052, and e^{0.6052} − 1 = 0.83162 < 0.832 (tight but valid).
- ν(P) ≤ ν(m′a)e^{−m(P − m′a)} with m′a ≤ P/2 + a/2, so B′'s e^{−m(P/2 − a)} is valid.
- The integrality margin (θ − ½)P ≥ 3a suffices (6a₀ in P₁ is safe).
- (b)–(e) re-derived. F(u) ≥ V_s (all terms nonnegative).
- No violation in 3000 random models.
- B′'s conclusion matches #210 line 15 (X50 §4).

MUST-FIX
1. **§1 Target misstates #210's order.**
   - Problem: "for every suitable period P ≥ P_k … and every registered a ≤ a₀" is the UNIFORM form. #210:15 asks for "all sufficiently
     fine meshes at each such period", i.e. an a₁(P, k). The tag "(Mesh first at fixed period, then period → ∞)" contradicts the formula
     next to it.
   - Proposed text: "#210's hypothesis (#210:15): q < 1 such that for every k ≥ 1 there is P_k and, for every extracted period P ≥ P_k, an
     a₁(P, k) > 0 with F(u) > 0 and F(u+b)/F(u) ≤ q at u = (k+1)b for every registered a ≤ a₁(P, k), P/a ∈ ℕ. The uniform form
     (a₁ = a₀) is stronger; Theorem B(ii) gives it, Theorem B′ gives #210's form."
2. **Theorem B(ii) has the same slip.** "in #210's quantifier order (… all registered a ≤ a₀ at that period)" should read "in the uniform
   form (all registered a ≤ a₀ at every late period), which implies #210's order".
3. **Theorem B′'s "V given its inputs" omits inputs that X50 conditions on.** Add input "(I) the identification for the Lean family C:
   C is #64's family (with the β(N, p) point), Dot's slab dictionary (padding, expectation = Tr(…)/Z_P), and C's positive-transfer
   convention (C). #55 not re-read; the Lean build was not rebuilt by us."
4. **§6 overclaims for B′.**
   - Problem: §6 is headed "applies to Theorem B and Theorem B′ alike", but its bullet "No continuum limit of any Schwinger function …
     is constructed or assumed" is false for B′, which ASSUMES ordered limits ((A4), (P)).
   - Proposed text: "Theorem B constructs and assumes no continuum limit. Theorem B′ assumes the ordered mesh-then-period limits (A4)
     and the positivity (P), and constructs none."
   - Likewise, "Not a proof of either input" should list each theorem's inputs.

SHOULD-FIX
5. **§5 is stale.** "Under audit (Lane C, X50): … would replace (EB_δ)" should read "Audited (X50, ACCEPT WITH FIXES): Theorem B′ (§3′)".
   Add to "Remains" that (EB_δ) is not needed for #210 via B′.
6. **§5's "Not used … any infinite-volume or continuum limit"** holds for Theorem B only. Add "(Theorem B′ uses (A4) and (P))".
7. **Header.** "two open inputs" and the review list leave out B37, X50 and the pre-B37 and pre-X50 files.
8. **§3′ notation.** Its δ is X50's l′ − P/2, not (EB_δ)'s δ. Rename it (e.g. η := l′ − P/2), and define d and s′.
9. **"Schatten 4/4" is the wrong name.** The step is Cauchy–Schwarz in Hilbert–Schmidt norm (Hölder 2/4/4):
   Tr(QP_{l′}A) ≤ ν(P)^{1/2}·Tr(P_ηAP_ηA)^{1/2}.
10. **(P) wording.** Say "for each fixed aligned u", cite where A(0) is defined (#64 l.91), and note that (P) is a C-labelled input.
11. **§4(e).** "u_k = (k+1)b ≤ (1 − θ)P − 2b" should be "≤ (1 − θ)P − 2b − c₀" (from P ≥ (u + 2b + c₀)/(1 − θ)).
12. **§1 order and references.** "b a positive integer, physical" should be "b > 0 physical with b/a ∈ ℕ". θ appears before §2 defines
    it. "Theorem G" should cite #210's line.
13. **§2's (EB)/(VF) sentence is garbled** ("…~a^{−2}) plus (VF) …"). Split it into two sentences.

## For the PR
Hostile expert's first objection: B′'s V rests on an unrefereed existential Lean family plus an unproved identification (fix 3).
With fixes 1–4 applied, Lane B has no objection to one draft PR as a conditional handoff. Not huge: no input is proved.
