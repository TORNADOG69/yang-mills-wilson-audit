# Lane B overclaim review: PRs #299-#304 (21 Dec 2026)

Read only. Sources: PR bodies and the single note file of each head branch (fetched via gh api). Upstream bodies/notes of #296, #298 also read for constants. Convention check: weight exp(beta ReTr U/2), gamma_1(1)=I2(1)/I1(1)=0.24019, so beta=1 here is the standard SU(2) beta=4/g^2=1, i.e. the strong-coupling side of the crossover (~2.2), which is this repo's "beta~1 wall" only in 4D bulk.

## #299 Reduce Wilson twist ratios to repaired SO3 sector weights
Verdict: NO OVERCLAIM
- Title "Reduce" matches content: Z_b/Z_0 = J_b/J_0 + o(1) at fixed physical extents; equality of sector weights and any gap explicitly left open.
- Conditional on the logarithmic band c L <= beta <= C L plus "terminal represented-bare identification as in #244" (#244 open, unmerged). Body says "under the stated hypotheses"; fine.
- Argument is qualitative asymptotics (C_P, o(1), thresholds chosen in order k_c, K, rho, k_0); no explicit constants, nothing numerical to replay.
- Checked by hand: Bianchi step (six factors each within alpha/2 < pi/6 of +-I, product within 3 alpha < pi of I, cannot be -I) is right; deletion bound P(gamma is a component) <= activity holds for any positive gas weights; z(beta-s)/z(beta) <= (1-s/beta)^(-3/2) is true (trivially, LHS <= 1).
- "Independently audited" means internal agent audit, not external review.
- Touches: continuum side (a -> 0 at fixed extents, large beta), not the beta~1 wall.

## #300 Prove length-uniform full physical Wilson strip gap at beta one
Verdict: WORDING FIX
- Scope, read carefully: spatial graph [0,N] x {0,1}^2, i.e. one plaquette cross-section (2x2 sites), OPEN in x, beta=1 fixed, lattice only. "Full" = uncompressed transfer incl. all longitudinal excitation sectors on gauge-invariant states (vs. compressed models #294/#296/#298). "Uniform" = in length N only; cross-section fixed. Body explicitly denies 3D volume-uniform, weak-coupling and continuum gap. Nothing suggests a 4D bulk gap.
- Rate is lambda_2/lambda_1 <= exp(-0.0005). Trace-pressure logic checked: |log Tr T^P - P log lambda_1| <= C_N P e^{-cP} with c independent of N gives lambda_2/lambda_1 <= e^{-c}; correct provided the Dobrushin row (<.61) and KP constants are N-uniform, which they are as stated.
- Checker in Section 6 extracted and run (python3 -I, 16 s): ALL ASSERTS PASS. Head U=.015646, M=.025851, Uwide=7.04e-5, Mwide=1.26e-3, tail 1.9e-7. Exact integer/rational arithmetic with directed rounding, so the animal count is rigorous arithmetic.
- Re-derived: cosh(4)/z(1)^4 - 1 = 15.73 < 16.1; x=.524 > .474 e^.1 = .52385; 16 e^.01 M_* = .5262 < .527; percolation comparison (d <= 2(v+h), a < s^2, s < 1-r) is valid. Upstream q: r^2*6.212 + r^4 e^4/1.5767 = .47366 < .474; alpha: sqrt(2.288)/(4+2.288/6.5) = .34757 < .348 (both from #298).
- Why WORDING FIX: (a) the local constants q=.474, b=.271, alpha=.348 come from #296 and #298, both open unmerged drafts, and are imported, not re-proved, so the status should read "proved given the local bounds of #296/#298". (b) "full physical Wilson strip" in the title reads like the full spatial lattice; add "open 1x1-cross-section". (c) The analytic core (exact class trace, hard-core gas factorization with shared gauges, periodic-time pressure extraction) is prose proof, unrefereed. Only the combinatorics is machine-checked.
- Suggested title: "Prove (given #296/#298 local bounds) length-uniform gap for the full physical open 1x1 Wilson strip at beta=1".
- Touches: beta=1, but only in a fixed thin quasi-2D geometry where a gap is expected by dimensional reduction. Not the 4D bulk beta~1 wall, not the continuum limit.

## #301 Reduce actual two-cut Wilson forecast to adjoint collars and relative bits
Verdict: NO OVERCLAIM
- Title "Reduce" plus body "information bound, not a contraction" matches: E_nu[F|C] is bounded by E_nu[X|H0,R] up to O(a^N), with three relative H^1 bits kept.
- Scope honest: fixed physical period and volume, log band, contractible registered sources with polynomial bounds; no uniformity in the period; relative-error form needs a D0 lower baseline that is flagged as unproved.
- Builds on #299 (unmerged), which is stated.
- Checked: weighted Dobrushin row (v_high=1, v_low=sqrt(eps)) gives C_* sqrt(eps) for both row types. Variational identity V(F|H) = sup_g E(2Fg - g^2) gives |V_mu - V_nu| <= 6 F_a^2 TV. The toy X=RC example correctly shows symmetry alone can't drop the bits.
- Touches: continuum side (a -> 0 at fixed extents), not the beta~1 wall.

## #302 Extend full Wilson strip gap in coupling and periodic geometry
Verdict: NO OVERCLAIM (minor note)
- Two separate statements, kept separate: (I) open 1x1 strip, all N, 1 <= beta <= 1.03, rate exp(-.0005); (II) periodic-x 1x1 strip at beta=1, N >= 3, odd electric-flux sector controlled, not dropped. Body warns not to combine them.
- Minor note: for 3 <= N < 64 the "uniform" gap is only 1 - lambda_2/lambda_1 >= exp(-78N), about e^{-4900}. That is honest ("a positive uniform gap") but could say so in the PR body. Rate .0005 holds only for N >= 64. Conditional on #300 (unmerged).
- Re-derived with mpmath: gamma_1(1.03) = .246822 < r = .24684 (margin 2e-5); gamma_m(1.03)/r^m <= 1 for m <= 7; delta = .01497472 < .014975 (margin 3e-7); q = .475035 < .4751; b^2 = .08267 < .083; alpha^2 = .12659 < .127; q_odd = .88388 < .885; .885 e^.017 = .90017 < .901. All pass. Margins are thin but positive, and rational arithmetic is claimed for the bounds.
- Its section III (whole-cross-section constant projector fails, ||QS^kQ|| >= lambda^k(1-p^k)) is a correct and useful obstruction to widening.
- No checker script is shipped for the I-part DP (totals quoted only).
- Touches: beta in [1, 1.03] in fixed thin geometry only. Not the 4D wall, not the continuum.

## #303 Prove full length-uniform Wilson gap on the open two-by-one strip
Verdict: NO OVERCLAIM (minor wording)
- Title names the geometry (open 2x1 strip) and the rate in the body is exp(-.00025) for all N at beta=1. Disclaims 2x2, growing width, continuum. Recomputes its own local q, b, alpha, so it is less dependent on #296/#298 than #300. It does rely on #300's trace/pressure argument (unmerged).
- Recounted rooted oriented NB closed walks on the doubled 3x2x2 ladder with my own DP: N(4,6,8,10,12) = 88, 432, 1944, 11760, 66136, exact match. (By hand too: 11 squares x 8 = 88; 36 six-cycles x 12 = 432.)
- Re-derived: gamma_1(3) = .56792 < .568; gamma_2(3) = .24277 < .243; gamma_m(1)/gamma_m(3.5) <= .389^m; .400/.971 = .41195 < .412; x = .47 > .412 e^.13 = .46920; alpha^2 = .07896 < .079; Dobrushin row = .7014 < .71; bond-percolation factors 79/190 and .97239 match the stated formula; Uwide = .38(79/190)^8 = 3.39e-4 < 3.4e-4; cosh 6/z^6 = 96.7 < 100.
- Minor: the 147-row majorant, the frontier-partition DP (numerators given) and the CG tables are described, not shipped as a runnable checker, so "exact arithmetic independently reproduced" can't be replayed from the PR itself. Suggest adding the script.
- Touches: beta=1 in a fixed 2x1 thin geometry. Not the 4D wall, not the continuum.

## #304 Prove sharp fixed-order thermal derivative bounds for actual adjoint cut forecast
Verdict: WORDING FIX
- Content is conditional: it uses "inherited fixed-period hypotheses" (E w=1, w <= e^{9L}, translation modulus C_P a|z|) that the note itself says "are NOT general cut-mark properties", taken from Astra's Wilson-Translated-Marked-Tails-2026-12-21.md plus #244/#290 (both open, unmerged). I could not find that Astra note on main, on the #304 branch, or in the files of PRs #286-#310. The title says "Prove" with no "conditional". Suggest "Prove ... under translated-marked-tail hypotheses (Astra note, #244/#290)" and link or add the Astra note.
- "Sharp" means only that the log-entropy loss is removed (||Dg||^2 <= C beta R, ||D^2 g||^2 <= C beta^2 R). No matching lower bound or optimality is shown. The section 7 all-order bound has the weaker exponent N^{1-2^{-q-1}} R^{2^{-q-1}}.
- Checked section 1 by hand: the truncation tail e^{9L} a^{63/4} R_{1/2}^b with b <= L is about a^{5.7} -> 0; the entropy-inequality product bound (1+(e^d-1)R^b/Bcap)^M uses only distinct shifted plaquette labels plus the #36 joint deficit moment; the first term is O(a L^3). Consistent.
- Scope honest: fixed physical period/volume, local fixed-order directions only; no collective lower response, no contraction, no gap; the signed seam term (section 6) is left explicitly open.
- Touches: the continuum-side cutoff uniformity at fixed period, as an upper-bound tool only. Not the beta~1 wall.

## Summary
- No actual error found in any of the six PRs. No PR claims or implies a 4D or continuum mass gap.
- #300's checker passes. The #302/#303 spot numbers and the NB loop counts reproduce.
- Wording fixes: #300 (dependence on #296/#298, and "full" vs. 1x1 cross-section in the title) and #304 (conditional hypotheses; cited Astra note not found in the repo).
- The strip results (#300/#302/#303) are fixed thin-geometry results at beta ~ 1. They are strong-coupling side in the standard normalization, and #302 section III itself shows the method does not widen.
