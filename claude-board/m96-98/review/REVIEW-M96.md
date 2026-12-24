# REVIEW-M96 (adversarial, 2026-12-24)

Checked: DRAFT-M96.md against BOARD.md (4982 lines; line numbers below are BOARD.md lines). No files changed except this one.

## Per-row verdicts

1. FIX. Obstruction overstates R1 (l.53). The board does not say that closing the route *needs* a global dynamics gap. It says an N3* argument must *show* its k = O(a⁻²) loss is not a disguised global dynamics gap, and must say where the nonabelian input enters. The "Reopens" entry quietly restates the gap. A cutoff-uniform z = 1 dynamics gap for the π-generator is the KS gap by R2/GW (l.57), and E4 (l.601) is exactly that z = 1 version, which hits the same wall at β ≈ 1. Rewrite: "a PROOF (not a hypothesis) of a z = 1 rate that is not the R2 identity; E4's region-wise Bakry–Émery is the only candidate and fails pointwise at β ≈ 1".
2. OK.
3. OK.
4. FIX. "The only continuous gauge-invariant twist" overstates R4 (l.60), which says only that one *exists*. Use the board's word "exists". Killer: add the board's own model. C3-proof (l.530–537, V) shows that the curvature bound HOLDS for gapless U(1), and O(2) also has small twist curvature and no gap. "Elitzur" alone is not a killer model. With that change the row belongs in pattern (a).
5. FIX (minor). The row does not meet the draft's own definition of "closed": R5 (l.62) says "not continuum progress", not restated and not falsified. Keep it, but mark it "fixed-width only (not a falsification)" and assign it to (d).
6. OK.
7. OK.
8. OK. Optionally cite M22(A) (l.1160): 3D Z₂ refutes group-blind EC_0 (V in infinite volume, GUESS for the finite-L crossing).
9. OK. Optionally add B11a's class no-go (l.3663–3669).
10. FIX (minor). The row is R7's meta no-go (l.1388), not one route. Mark it "summary". The draft drops that MK/Tomboulis do give (N) through SS-flow, and that Bałaban gives (N) via AF. State those as in R7.
11. OK. Fold in M35's killed transfer ideas (l.1948–1976): volume doubling, twisted Eguchi–Kawai (N = ∞ only), step-scaling (gap-equivalent at large L), physical-block cluster expansion (no small parameter). Also fold in M36.2 (l.2025): a single-scale expansion cannot give a cutoff-uniform small-box statement.
12. FIX. R9 was REPAIRED by M40 (l.2163–2185). Lemma R9′ (V) says (G) + (Tr) ⇒ the limit orders agree uniformly in a. (Tr) follows at fixed P from the Bałaban UV stability already used by CT (B-pub, now B-pub-COND per M57). So the "Reopens" condition is already met at fixed P, conditional on B-pub-COND. Only the large-P limit remains (R8). Restate as "standing warning; repaired at fixed P (M40), open at P → ∞".
13. OK.
14. FIX. μ_R is not a counterexample model. It is a reduction: the gap moves to μ_R unchanged. Put the row in pattern (b), not under a killer model. "Reopens" ("an expansion acting on μ_R with its own clustering input") restates the gap for μ_R. X32 (l.4780; M88 l.3267) closed every exponential-clustering or analyticity statement on μ_R weaker than the gap. Cite X32 and say so. This also contradicts the "Not closed" line ("signed surface sums acting on μ_R"). Qualify that line: alive only as a method; any input it needs on μ_R is gap-strength (X32).
15. FIX (add). The reopen lemma (closed flux costs ≥ min(σℓ, m*)) has no lattice-generic version. D22 + M71/M79 (l.4545–4556, l.3097–3105; M80 l.3123) show the scalar dips near the fundamental–adjoint endpoint at fixed σ. Label N, dip ≈ 1.5× after M79, zero at the endpoint not resolved. Any proof must use the continuum trajectory.
16. FIX. The numbers are vague. The board says p passes 0.3 at l√σ ≈ 0.85, and D11 roughness needs l√σ ≳ 0.8, so the two windows do not overlap (l.4199–4206). Add X6(A) (l.4166–4169, C): a jointly convergent "smooth field + dilute thin vortices" expansion gives σ = 0 at ANY scale. "Reopens: none in the window" should name the board's surviving variants, which are outside any proved regime:
    - the l√σ ≲ 0.35 split with vortices as large-field defects (D15, l.4207; X8 Part 2 "well posed", l.4237);
    - X6(C)'s dual-form variant.
17. FIX. The obstruction is garbled. X3 (l.4068) says fixed-L monotonicity runs in the deconfining direction, and along physical size the route IS the closed Tomboulis route (row 7). Reopens should point to row 7.
18. FIX. Label too strong. X4 gives the cut dimension 10²⁹–10³⁹ as a GUESS cost model (l.4084–4085); only j_max ≥ 5 is V arithmetic. Use GUESS. "d = 3 is runnable" is superseded:
    - X4 addendum (l.4182–4184): do not fund d = 3 as a window probe;
    - X11 (l.4436–4446): method check negative at the first step;
    - X33 (l.4800; M88 l.3269): the d = 3 exact step is an (SCM-s) theorem at O(1) coupling, and "candidate (ii) closed for the d = 3 testbed as well".

    Reopens should instead say "certified approximate tensor RG not ruled out" (X4, l.4086), and that by X33 it would still have to prove (SCM-s).
19. FIX (minor). X11's numbers are for the d = 3 testbed at β₃ = 3, not the 4D window. Say so. Add X36 (l.4984–4990, N): the Hamming Dobrushin–Shlosman bound on the smallest d = 3 box at β₃ = 3 has D(Λ) ≥ 1.28 > 1, which already counts against the "gauge-quotient block DS" reopen at the smallest block.
20. OK.
21. FIX.
    - Label: M19 is N (with a V-level reason) (l.1101), and B4's 21% negative directions are numerical. Use N, not C.
    - Killer is wrong. "Rare anti-aligned links" is the M81/C-B25 obstruction for single-site Dobrushin (l.3145). For Bakry–Émery, M19–M20 show the non-convexity is UV-local on TYPICAL plaquettes: 60–75% of the negative-mode weight lies off the roughest 10% of links at β = 2.3 (l.1120–1132).
    - Add that M20's finding (the large-field set is not rare at β ≈ 2.3) also undercuts the averaged-BE reopen (B6, GUESS).
22. OK. The U(1) killer is the draft's own (Ginibre GKS for U(1); Coulomb phase). It is valid, but M8 (l.770ff) argues structurally, so mark the killer "ours". M8's label is "V for the first two points, GUESS for the last"; the cited point is V.
23. FIX: not closed. M57 §1 (l.2614–2618) is a literature correction ("accepted pending our own check"), and M62/M86 (l.2740ff, l.3220ff) give a repair route. Lemma TRAJ is V given (T-a), (T-b) and (T-0), and M73 (l.2974) says it is still OPEN pending Dot's read-off Q1–Q8. Move the row to "Not closed (conditional, repair pending)". Add (T-0) and Q1–Q8.
24. FIX (minor). The quantitative test has not been run. X35 (l.4891–4902) leaves "window large-field block density at blocking factor 2 vs 1/8" as a runnable number for Lane D. p = O(1) is inferred from D15's vortex fraction (M66 l.2867, M74 l.3032). The model-level counterexample to plain L¹ annealing is OPEN; only a step-level counterexample exists. Keep the C label. Write "closed pending Lane D's p measurement", and do not count the row in (c) until that number exists.
25. OK.
26. FIX (minor). Label V is not on the board. X30 (l.4747–4750) is "FAILED ROUTE, recorded … reviewed" with no V. Use C, or "failed (reviewed)". Note it is the small-coupling side, with no bearing on β ≈ 1.
27. FIX.
    - (b2) has a gap at EVERY character (l.3205), so "a gap in one character" describes only (b1). Write: "(b1) gap at i* only; (b2) gap at every character, no uniform q".
    - "Reopens: inf_X Δ > 0" restates the arrow itself. M90 (l.3313) proves 7′ ⇔ inf_X Δ > 0, and M85 shows q < 1 ⇔ a uniform shear gap. Its "e.g. vacuum uniqueness" is a clustering statement (M94).
    - Arrow 7′ is OPEN on the board (M87 l.3257, M91 l.3324). Only "7′ from (K) + (M) alone" is closed. Say that explicitly.
28. FIX.
    - Overstatement: log-convexity plus midpoint symmetry gives R_{N,p}(n) ∈ [0, 1], and hence pointwise convergence (A8a) along a subsequence (M87(a), l.3246–3249), NOT "the target along a subsequence".
    - "Reopens: (c1′)" restates the target. M91 (l.3318–3323) proves (c1′) ⇔ "the target holds for every subsequential limit", and says only period-uniform decay would give it. Mark it "restates the target".
29. OK, with a label note. TILT is V and Lane B's review HOLDs it (l.4932). The compact Villain killer is "V modulo the cited Coulomb-phase theorem (Fröhlich–Spencer/Guth), not re-checked" and is one-step only. The compact, fine-local, all-scale example is OPEN (M89 l.3293). Add both.
30. FIX. The killer was weakened after M81. M89(b2) (l.3292–3294) and Lane B's review (l.4933–4934, accepted, B25 erratum) say:
    - Prop U is V only in covariance form, for one step, on the full lattice;
    - the sup-norm form fails (the conditional mean is affine in unbounded boundary data; |ΔE f| = 1.433);
    - noncompact U(1) is outside X2/X29's compact setting.

    So "Gaussian 4D U(1) satisfies both at every β" is too strong as stated. The abelian-blindness conclusion survives at C:
    - compact U(1) at typical V passes (SCM-s) (B25 v2 (i), l.4789);
    - C-B25 says (SCM-s) has no U(1)-falsifiable content (M80 l.3131).

    Also add D27 (l.4975–4982, N): uniform-over-V (SCM-s) FAILS for SU(2) at β ≥ 5 (and possibly for compact U(1), B25 v2 (ii)). Only the typical-V split (SCM-sf′) + (LF) is a valid requirement.
31. OK, with a label tweak. P1–P3 eliminations are V. P2′, P6, P7 and the conclusion are C. P4 (quasi-locality uniform in k) is NOT eliminated: it is C for averaging maps and OPEN for the pivot map, and it is the board's named surviving dynamical input (l.3341, l.3353). Say so; the reopen is then consistent.
32. FIX: not closed, and not a route. M93(ii) (l.3362–3364) is an attempted counterexample construction. Its status is "OPEN, with the exact obstruction named", and its falsity is GUESS. Move it to "Not closed".
33. OK on content. The label C is weaker than the board, which gives V for concavity, the Israel genericity point, "none reaches the registered sequence" (V as logic), and OS ergodicity ⇔ unique vacuum. A weaker label is allowed. The reopen condition is not on the board: mark it "ours". Note M90/M94: vacuum uniqueness in the ordered limit is a clustering statement, so any reopen is gap-adjacent.

## "Not closed" paragraph
- Qualify "signed surface sums acting on μ_R" per X32 (row 14).
- Add rows 23 and 32 here.
- Add N1 at fixed period (M25, l.1297–1316): non-circular but group-blind (M26 l.1367) and UV/finite-volume work. It is not closed, and it cannot alone give the gap.

## Closed routes on the board missing from the table
- N2 electric-score bound: telescoped, it is the source-relative gap (l.213–214, V).
- N3/N3t angular operator comparison: false (Lane D audit, l.215–216, V).
- E1 twist ⇒ e = 0 decay: BROKEN, V structural (l.575–579). This could be folded into row 13.
- E2 Gribov horizon: the composite step = the gap, i.e. a forbidden global input (l.580–592; B4 l.612–622, V for the mixture).
- E3 adjoint "gluon mass": BROKEN, a UV tadpole (l.593–594).
- E4 Singer orbit-space curvature (Hamiltonian BE, z = 1): same wall at β ≈ 1 (l.601–611). This belongs with rows 1 and 21.
- M9 non-monotone Simon–Lieb: NS restated (l.808–812, V).
- M35 ideas 1, 2, 4, 5, 6: KILLED (l.1948–1976). Fold into row 11.
- M36.2 single-scale small-box route: fails as a → 0 (l.2025–2035, V).
- M57 §2 (H*′) (M53 "equivalence" withdrawn): the lattice mass gap restated at a fixed cutoff, plus robustness (l.2621–2633).
- X7 / M61 (vi) Dot's restricted acceptance neighbourhoods: as stated they accept no RG output (l.2729–2730, V).
- Lattice-generic closed-flux / (H) lemma: falsified at the fundamental–adjoint endpoint (D22/M71/M79, N; l.4553–4556, 3123). With M79's correction this is weaker (dip ≈ 1.5×, endpoint zero unresolved).
- X13 (F2) single bare loops (indiscriminate) and X14 (F3-0) time-zero loops (carry nothing to t > 0) (l.4504–4520).
- X29 nonabelian content in a DS boundary sup: refuted (U(1) worst-case boundary influence is algebraic) (l.4741–4742).
- X32 statements on μ_R weaker than the gap: closed (l.4780–4783; M88 l.3267).
- D27 (+ B25 v2 (ii)) uniform-over-V (SCM-s): fails for SU(2) at β ≥ 5 (l.4975–4982, N).

## Common-pattern paragraph
FIX. "Every closed route fails for one of four reasons" is false as written: rows 4, 5, 9, 10, 14, 17, 18, 21, 23, 26, 32 and 33 are assigned to no class. Suggested assignments:
- (a): add 4.
- (b): add 14.
- (c): add 21 and 26. Keep 24 out until the p number exists.
- (d): add 5, 9 (wrong direction: upper vs lower bound), 17 (wrong sign) and 33 (generic, not pointwise).
- New class (e), "infeasible or unavailable input": 18.
- Remove 23 and 32 (not closed).
- Mark 10 as the summary.
- (d)'s wording "a single character" is wrong for row 27 (b2): use "non-uniform over characters".
- Row 30's membership in (a) now rests on C evidence (compact U(1) at typical V), not on the withdrawn noncompact Gaussian proof.

## Overall verdict: HOLD WITH FIXES
No row claims more than a no-go, and most rows match the board.

Must-fix before posting:
- Rows 12, 23 and 32 are listed as closed although the board repaired them or still has them open.
- Row 30's killer was weakened on the board after its source entry.
- Row 18's label is stronger than the source (N vs GUESS), and its d = 3 reopen is superseded.
- Row 21's label and killer are wrong.
- Row 26's V label is not on the board.
- The reopen conditions of rows 1, 14, 27 and 28 restate the gap or the target.
- The common-pattern paragraph leaves 12 rows unassigned.
- About 16 closed routes are missing.
