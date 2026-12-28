# REVIEW of B75 (T × L³ reference boxes: caps and floors), fresh hostile referee, Dec 27

Verdict: HOLDS WITH FIXES. Nothing is broken. The caps reproduce, the certificates rerun, and the flux-floor algebra is right. But the
headline floor (2.94) is labelled C when it also depends on the caps being optimal, which is N. A floor that is provable from the
step alone is weaker (≈ 1.91) but still outside the window, so the obstruction survives with a smaller margin. Several smaller
label and wording fixes follow.

Reruns (scratch in /tmp, nothing in lane-b changed except this file):
- certify.py: reran in 2 s. All five terminal z values match the note exactly (6.313e−12, 2.341e−8, 5.649e−5, 7.048e−5, 1.626e−5).
- Float vs interval (check 1): the capsearch.step float chain and b66 run() agree at 6 checkpoints on two chains (2 × 3³ at
  .0087, 10 × 20³ at .0255; after 2, 6 and all steps). Relative difference ≤ 1.5e−12. The two steps are the same map.
- Bistability (check 2): along the 2 × 4³ chain, z at h = .0248 collapses to 2e−8. At .024891 to .024892, z hovers near .01 for
  about 10 steps and then exceeds .0232 at the last step. At .025 the guard fails. So it is bistable, as the note says.
- DP order: a topologically ordered (heap) DP gives the same feasibility as capsearch.feasible at 4 h values each for 2 × 4³
  and 4 × 6³.
- 2 × 3³: shipped capsearch gives feasible(2,3,.00875) = True and feasible(2,3,.00876) = False. No .out file holds this case.
- Floors: floors.py's flux column reproduces to 3 decimals. The spectral model at (ρ 2, c .0235) gives 3.905, and at
  (1.5, .0087) gives 3.42.

## Findings

1. MAJOR (label). §0.3: "Whole-class floor (C, with E₁(L) ≤ σL as in M124): any T × L³ reference for this chain needs
   L√σ ≥ √(ρ log(3/c(ρ)))". §4: "an obstruction labelled C, because it rests on E₁ ≤ σL, which is unproved. The rest of the logic is V."
   Reason: the floor is a necessary condition only if c(ρ) is an UPPER bound on the true cap, i.e. no chain does better. The note
   itself labels optimality N (§1: "a richer step set could raise c slightly"), and the certificates give only LOWER bounds on the cap.
   So 2.94 is "C given the cap's optimality (N)", not C. "The rest of the logic is V" is false.
   Fix: there is a provable upper bound. The first step's axis-1 guard needs (k/n)log(1+h) < (m/n − 1)log 2 with k > m (a chain with
   k ≤ m fails the next step's guard). So for every chain of Dot's step type, log(1+h) < (1 − 1/ρ)log 2, i.e. c(ρ) < 2^{1−1/ρ} − 1
   (V given the step). With M124 (i) and E₁ ≤ σL, this gives a floor of L√σ ≥ √(ρ log(3/(2^{1−1/ρ} − 1))) (C):
   2.05 (ρ 1.1), 1.96 (1.2), 1.93 (1.3), 1.91 (1.4–1.5), 1.95 (1.8), 1.99 (2), 2.21 (3), 2.43 (4). The minimum is ≈ 1.91 at ρ ≈ 1.45.
   It is still above the window's 1.3–1.7, but only by 1.1–1.5×. Suggested statement: "floor ≥ 1.91 (C); ≥ 2.94 if the found caps
   are optimal (C + N); ≈ 3.3 spectral (N)".

2. MODERATE. §0.4: "Uniformity (V as logic): (B1) needs ν_a(T; L³) ≤ c(T/a, L/a) for every a ≤ a₀ ... Since c is scale-free, this is
   a single continuum statement, Σ_{states ≠ vacuum} e^{−T E} ≤ c_∞(ρ)".
   Reason: (a) "c is scale-free" is N. Caps were searched only up to T/a = 16 and certified only at T ≤ 10. As a → 0, T/a → ∞, so the
   reduction to c_∞ needs a certified lower bound on c(T/a, L/a) uniform in T/a, and there is none. (b) At h → c the chain length
   diverges (z hovers near .01 for about 10 steps just below the cap, rerun above). So a seed at a fixed physical scale needs a strict
   margin, ν_a ≤ c − ε uniformly, and the terminal box size depends on ε.
   Fix: keep "V as logic" for "(B1) ⇐ ν_a ≤ c(T/a, L/a) − ε for all a ≤ a₀". Label the reduction to one continuum statement with
   c_∞ N, and state the margin.

3. MINOR. §1: "So the cap is sharp to the bisection tolerance, for the explored chain family."
   Reason: every cap chain ends at m ≈ 1360–1400 because of maxlen = 700, so the truncation binds before the bisection does. Rerun:
   h = .024891 is infeasible in the DP for 2 × 4³, but feasible with a longer extension (… 688, 963, 1348, 1887, 2642, 3699, 7398;
   terminal 4.3e−6). The effect is about 1e−5 relative, so no number changes. Separately, capsearch.feasible never re-queues a state
   whose z improves after it was processed (the sort is disabled by "if False"), so its DP is not exact. The heap-DP comparison showed
   no effect on the cases tested. Both errors are conservative: they only lower the cap.
   Fix: "sharp to ~1e−5 relative (chain truncation at length 1400) for the explored family". Fix the DP order in capsearch.py.

4. MINOR. §0.1: "T = 2: 2 × 3³ .00876 (Dot's .00875), **2 × 4³ .0249**, **2 × 5³ .0448** ... scale-free to < 3% (N)", labelled
   "V where a chain is certified".
   Reason: the bold numbers and the whole table are float caps. The certified values are .0087, .0248, .0447, .0062 (ρ 1.4, T 10)
   and .0255 (ρ 2, T 10). The shipped code puts the 2 × 3³ cap in [.00875, .00876), not at .00876, and no .out file holds it. With
   .00875, the ρ = 1.5 spread to .00906 is 3.5%, not < 3%. Also, "lower bound for all h ≤ certified h" uses monotonicity in h, which
   the note does not state. It is true: g and a both increase in t on (0,1), and u_{i+1} increases in u_i.
   Fix: print certified values beside the float caps. Write .00875 and "≈ 3.5%". Add the one-line monotonicity remark. Add a
   cap_2_3.out file.

5. MINOR (check 3: the guard is fine). §0.2: "T ≥ L cannot start the chain at all (V)".
   Reason: holds. g(t) = (m/n)log(1+t^n) − log(1+t^m) has its maximum over all t > 0 at t = 1. For m ≤ n, g ≤ 0 everywhere. So the
   guard is the existence condition for t in Dot's step inequality itself, and it is Dot's p₀ > 1/2 condition (M126 (2)). It is not
   an implementation artefact. Starting with k ≤ m does not escape either, because the second step's guard then fails. T = L fails
   strictly.
   Fix (wording): "cannot start any chain whose first step is Dot's (n, m, k) step". Cite M126 (2) for the origin of the guard.

6. OK (check 4). The flux floor algebra holds: 3e^{−TE₁} ≤ ν ≤ c, then TσL ≥ log(3/c), then L√σ ≥ √(ρ log(3/c)). It needs c < 3,
   and it keeps 3 of the 7 nonzero sectors, which is enough for a lower bound. All 11 table entries reproduce, and the minimum is
   2.94 at ρ 1.3–1.4 (T√σ 2.10–2.26). The only problem is the label (finding 1).

7. MODERATE (check 7). §0.5: "SU(2) enters only in the floor, through the centre: 3 = (number of axes) × (|Z₂| − 1) single windings
   give 'log(3/c)' (for SU(N) it would be 3(N − 1))".
   Reason: (a) "number of axes" is d − 1, so d enters the floor too. This contradicts the split "d enters through the four axis
   steps", "SU(2) enters only in the floor". (b) The SU(N) count is wrong for N ≥ 4. Only e = ±1 per axis carries the fundamental
   tension. A sector with |e| = k is a k-string with σ_k > σ, so it cannot be bounded by e^{−TσL}. With a single σ, the count is
   2(d − 1) = 6 for every N ≥ 3. 3(N − 1) agrees only for N = 2, 3. (c) M157's filter concerns where SU(2) or d = 4 enters a PROOF.
   The chain is group-blind, so by M157 (F2)/(F3) every SU(2)/d = 4 input must sit in the seed hypothesis ν ≤ c. That is the useful
   statement, and the note says it only implicitly. "Abelian-blind" for the caps would better read "model-independent
   (group-blind)". "The cap would change with d" is unlabelled and should be C.
   Fix: "3 = (d − 1)(|Z(G)| − 1) for SU(2). For SU(N ≥ 3) with E ≤ σL use 2(d − 1). The chain is group- and model-blind, so by
   M157 all SU(2)/d = 4 content must enter through ν_a ≤ c, a box-scale confinement statement."

8. MINOR (check 5). §2 spectral model: the N label is honest. Its inputs are 0⁺⁺ 3.78√σ and 2⁺⁺ 5.45√σ × 5 (standard SU(2) values,
   from memory, C), torelons with 2D transverse momenta (right: p along the winding axis needs string excitation), and |e| = 1 only.
   Omitted are 0⁻⁺, 2⁻⁺, |e| = 2, 3 flux and multi-particle states. All of them ADD to ν, so within the model the thresholds are
   underestimates. Say this direction. Also, "3.87 at ρ = 2" is not comparable with M124 (iii)'s (B1) threshold of 4.20. M124 used
   the actual defect entry, while here ν ≤ c is used directly. This model at c = .0235 gives 3.905. So the two are not a
   disagreement. The ρ = 1.5 comparison (3.42 vs M124's 3.43, both for an h-type entry) does match.

9. MODERATE (check 6). §3, 2 × 4³: "flux floor S/8 = .041(11) at β = 1.5 (full S), 1.5σ above the cap ... So the ceiling is
   β ≈ 1.35–1.5", and the summary "1.1 → ≈ 1.4 → ≈ 1.7".
   Reason: 1.5σ is not an exclusion. At 1.35 the estimate is at the cap, and 1.4 (5 replicas) is consistent with zero. The first
   ≥ 3σ exclusion in B73's data is at β = 1.6: the 1.5η₁ estimate is .074(14), 3.5σ above .0249. The rigorous-direction η₁/2 there
   is .025(5), right at the cap. For 2 × 5³, the 1.7 point (.040(15), at the cap) and the 1.8 point (.089(15), 3σ) are SINGLE
   replicas. ("4η₁ bound" = B73's S ≥ 4η₁. I checked it: S/8 = W_tot ≥ (W₁ + 2W₂ + 3W₃)/3 = η₁/2, given w_e ≥ 0. Fine.)
   Fix: 4³ ceiling "β ≈ 1.35–1.6, excluded at ≥ 3σ only from 1.6". 5³ "≈ 1.7–1.8 (single replicas)". Summary
   "1.1 → ≈ 1.5 → ≈ 1.75". The qualitative conclusion (N_t = 2 deconfinement, lattice-scale) is unchanged.

10. MINOR. §2: "The only shape left open is M125/M126's: a theorem at ρ ≈ 1.5–2.6 with threshold e ≳ 0.53."
    Reason: M125 says k ≈ 3/2–4. The 2.6 comes from M126 (2)'s 1.05√k < 1.7, which the note does not cite, and e ≳ 0.53 is M125's
    k = 2 figure only. Fix: cite M126 (2) for the 2.6 and say "e ≳ 0.53 at ρ = 2".

11. MINOR. §0.3: "it misses by 1.7–2.5×".
    Reason: this mixes the C floor (2.94/1.7 = 1.73) with the N spectral value (3.31/1.3 = 2.55). With the provable floor of
    finding 1, the miss is 1.1–1.5× (C). Fix: give the three margins separately.

## V or C that should be weaker (check 8)
- §0.3 and §4 floor 2.94: C → C + N (cap optimality). Replace it with 1.91 (C) as the provable floor (finding 1).
- §4 "The rest of the logic is V": delete.
- §0.4 reduction to one continuum statement with c_∞: V → N (finding 2).
- §0.1 table and bold T = 2 caps: float, N. Only the five certified h values are V (finding 4).
- §0.5 "the cap would change with d": unlabelled → C.
- Kept as is: §0.2 V (for Dot's step), §1 certification V, §2 spectral N, §3 N.
