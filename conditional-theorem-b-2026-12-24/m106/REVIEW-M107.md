# REVIEW-M107 (adversarial): one seed makes every size from 64 n₀ on a seed; Theorem B at one L

Overall: HOLD WITH FIXES. Nothing refuted. Lemma M107 is correct as stated. Its use in Theorem B is correct. Fixes 1–4 are about rounding
and wording. Fix 5 is a shorter route that makes the lemma unnecessary for Theorem B (constant 256 → 4).

What was run
- certify_m107_all_sizes.py: ALL PASS. Bounds for k = 1..8: 0.6051, 0.5385, 0.4272, 0.2702, 0.1095, 0.01837, 5.25e−4, 4.31e−7. First k under
  0.022 is 6.
- Synthetic positive-transfer tests (/home/user/m107test, not on the board). (T) holds exactly for every 4D shape in both models.
  (A) anisotropic massive lattice Gaussian, κ ∈ {(1,1,1,1), (1,.7,1.3,.5), (.4,.3,.6,.2)}, M² ∈ {1e−3, .05, .5, 2}, defects Σ log coth computed
  stably. (B) independent 1D chains per direction, B = Σ_i (vol/n_i) log Tr T_i^{n_i}, three spectra, including degenerate excited levels and
  cases where Δ(n) increases with n. Checked: Δ(n) is the same in all 24 axis orders and z(n) ≤ Δ(n) for n ≤ 12; Δ(n′) ≤ 16Δ(m) + Δ(2m) for
  every m ≤ 11 and every n′ ∈ [m, 2m]. 5,655 checks, 0 failures, including far outside the seed regime (Δ up to 4·10³).
- Full chain with a seed just under threshold. Model (B), n₀ = 2, z(n₀) = 0.0184, 0.0206 and 0.0210, mpmath at 60 digits. For every n′ ∈ [2, 511]:
  z(n′) ≤ Δ(n′), and for n′ ≥ 128, Δ(n′) is under the M107 bound and z(n′) ≤ 0.022. For every N ∈ [512, 551] with n′ = ⌈N/4⌉: N ∈ [2n′, 4n′],
  ν_S(2n′) < 1 and 2n′ ≤ N/2 + 3/2. 0 failures.

Per claim
1. Interpolation Δ(n′) ≤ 16Δ(m) + Δ(2m): OK. Δ(n′) = 16n′⁴[f(n′⁴) − f((2n′)⁴)]. f(n′⁴) ≤ f(m⁴) and f((2n′)⁴) ≥ f((4m)⁴) by one-side moves
   (Step 8's Schatten monotonicity, B/t nonincreasing whatever the sign of B; any integer sides; non-cubic shapes are covered by (T)).
   The bracket f(m⁴) − f((4m)⁴) ≥ 0, so ×16n′⁴ ≤ 256m⁴ keeps the inequality. 256m⁴[f(m⁴) − f((2m)⁴)] = 16Δ(m), 256m⁴[f((2m)⁴) − f((4m)⁴)] =
   Δ(2m). Signs and powers are right.
2. z(n′) ≤ Δ(n′): OK. Telescoping c₀ = n⁴ → (2n)⁴ with axis i last gives 16B(c₀) − B(c₄) = 8d + 4d + 2d + d_i(s_i(n)). Every term ≥ 0 by
   Step 1 purity (non-cubic shapes, by (T)). Max over i.
3. Numbers and coverage: OK, FIX 3. m = 2^k n₀ (k ≥ 1, so Step 7 applies to Δ(m) and Δ(2m)). The windows [2^k n₀, 2^{k+1} n₀) for k ≥ 6
   partition [64n₀, ∞). The script checks k ≤ 39. Beyond that the bound is decreasing in k because q < 1, but the text does not say so.
4. Theorem B application: OK, FIX 1, 2, 4. Take N = P/a (an integer) and n′ = ⌈N/4⌉. Then 4n′ ≥ N and 2n′ ≤ N/2 + 3/2 ≤ N (N ≥ 3), so the
   spatial cube lies in the seed-n′ k = 1 window. Step 9 then gives ν_S(t) ≤ q² for t ≥ 2n′. t′a ∈ [P/2, P/2 + 1.5a] (≤ P/2 + 2a if P/a is not
   an integer). n′ ≥ 64n₀ follows from P ≥ 256(L + a₀), because ⌈L/a⌉ ≤ (L + a₀)/a. The gap constant does come from the original seed:
   (i) uses n₀'s windows for every side ≥ 2n₀. The new seeds give only log(500/473)/n′, which the draft rightly does not use.
   Rounding: l₀ = θP is rounded down by up to a, and the (EB_δ) time is θP − δ ≥ (θ + 1/2)P/2 (minus that rounding). So t′a ≤ l₀ − δ needs
   (θ − 1/2)P ≥ 6a, not 4a. This is harmless because P → ∞.
5. Other uses of (B1′): M103 at one L is OK, because z(L) := lim z_a(⌈L/a⌉) is M103's own definition, and strict (IRz′) at L gives (B1) after
   shrinking a₀. X46/M104's normalized retention (Z(N) = 1 + ν < 2 on M101's arms) uses ν at times ≥ the placed time, so the same placement
   covers it. Nothing else on the board uses the interval.

Fixes
- FIX 1 (rounding): replace "(θ − 1/2)P ≥ 4a" with "(θ − 1/2)P ≥ 6a" (l₀ is rounded down). Optionally write t′a ≤ P/2 + 1.5a for integer P/a.
- FIX 2 (hypothesis): state (B1) with L > a₀, so n₀ = ⌈L/a⌉ ≥ 2 as M106 requires. State that P/a is an integer (registered cubic tori).
- FIX 3 (step 3): add "the bound is decreasing in k since q < 1", so that the k ≥ 40 tail is covered.
- FIX 4 (consequence): say that X46/M104's normalized retention (Z(N) < 2 on the arms) needs only the same placed time, so it also holds at
  one L.
- FIX 5 (recommended simplification): Theorem B needs only ν bounded below 1 at some time ≤ (θ + 1/2)P/2 − a on the side-N cube, not a new
  seed. Take m′ = ⌈N/2⌉, so N ∈ [m′, 2m′]. Step 8 gives d_time(m′, S) ≤ Δ(m′). The interpolation with k ≥ 1 gives Δ(m′) ≤ 0.6052 for every
  m′ ≥ 2n₀. Step 9 gives ν_S(m′) ≤ e^{Δ(m′)} − 1 ≤ 0.832 < 1 (p₀ ≥ P needs no P > 1/2), at m′a ≤ P/2 + a/2. So P ≥ 4(L + a₀) replaces
  256(L + a₀), and Lemma M107 becomes a side remark (still true, and nice: every size ≥ 64n₀ is a seed).
Scope (unchanged): the seed itself near β ≈ 1 is still OPEN. M107 only removes the interval in L.
