# M117: the statement missing between D37c's stop scale and X58's form of the seed, and why it is the crossover (main, Dec 25)
This is X58 §3's first bullet (there n_c ≈ 11–12 at the β 2.5 spacing) re-run at a free block scale l (D37c's stop scale 0.25/√σ was WITHDRAWN by Lane D at 02:42 UTC after review: the block test was a contact term, no measured rate; it is no longer an input), with quantifiers fixed.
Review: REVIEW-M117.md (fresh adversarial reviewer, HOLD WITH FIXES, all applied). Budgets: budgets.txt. Labels V / C / N / GUESS / OPEN. Not huge.

1. Where the pieces meet (labels as stated). D37/D37c (N: one and two soft averaging steps at β 2.5, averaged over coarse fields,
   plaquette observable): the per-coarse-spacing fiber decay survives two steps. GUESS, now WITHDRAWN (02:42 UTC, Lane D review: d=1 was a link-sharing
   contact term): the source part of an RG proof stops at a_K ≈ 0.25/√σ. Uniformity in a and in the coarse field, and D36's R4, R5, are OPEN. "RG-controlled below a_K" is GUESS for the source
   and OPEN for the seed. The block l is a FREE PARAMETER of (TERM) (C); §7 shows the statement and its obstruction for every l.
2. The statement (TERM), aspect k ∈ {2, 4}, thresholds e₂ = 0.022, e₄ = 0.1835.
   Data: a fixed normalized, gauge-covariant block kernel, a product over coarse links, torus-independent and independent of a (D37's
   κ = 32 soft map qualifies); block l(a) = ⌊L/(n_c a)⌋ (X58 fix 1), so the physical block drifts with a by at most one fine spacing and
   the drift is part of ε; coarse tori Λ ∈ {S_i, L_i} for all axes i (8 tori in aspect 4, 2 if kernel and reference are hypercubic).
   (TERM) There are an integer n_c and ONE explicit, computable, Lipschitz, gauge-invariant reference family S_ref^Λ on the coarse tori,
   independent of a (needed for (TERM-b) to be a finite check; finitely many references would also do), such that
   (TERM-a) for every registered a ≤ a₀, the exact block marginals S_eff,a^Λ satisfy osc(e) ≤ ε along the segment S_t = S_ref + t(S_eff,a − S_ref),
            e_Λ(t) the mean E-density, one-sided endpoint expectations only (the board's sharpened X58 form, fixes 4–5), with
            16n_c⁴ ε ≤ e₂ − z_ref (aspect 2) or 128n_c⁴ ε ≤ e₄ − z_ref (aspect 4);
   (TERM-b) z_ref(n_c) < e_k strictly.
   Then (B1-min) (M111 §1) holds uniformly in a ≤ a₀ with L₂ ≤ L (V: Lemma BI + identity (2.1), Theorem X58), and with it Theorem B's
   conclusion (i); for k = 4 the plumbing (B1₄) ⇒ gap is C (M113 §3). At the former choice l√σ ≤ 0.25 and L√σ ∈ [1.93, 2.3], n_c ∈ {8, 9, 10}:
   ε ≤ 3.36e−7, 2.10e−7, 1.37e−7 times (1 − z_ref/e_k) at n_c = 8, 9, 10 (aspect 2; aspect 4 gives 3.50e−7 at n_c = 8, no relief). The
   volume form (32n_c⁴) is redundant, since |e_S − e_L| ≤ osc(e).
   Hidden input (C/OPEN): for (TERM-a) to have a chance uniformly in a, the torus-indexed exact block marginals must converge, at a rate,
   as a → 0 at fixed physical block (a quantitative renormalized-trajectory statement). Shrinking a₀ removes no meshes near 0.
3. What (TERM-a) asks (V for the identities, C for the reading).
   - Exact identity: z = 16n_c⁴(φ_S − φ_L) with φ_Λ = log Z_Λ/|Λ| (aspect 2; 128n_c⁴ in aspect 4). By (2.1) the condition compares
     |L|·|e_S − e_L| with the MARGIN e_k − z_ref (at most 0.022), not with z_ref, and it is (B1) relabelled at the coarse level (X58 §4's
     verdict), not a new reduction.
   - e(0) − e(1) is the Jeffreys divergence per site between the endpoint measures (V), so (TERM-a) forces the bulk J-divergence density
     between the exact marginal and the reference to be ≲ 2ε ≈ 7e−7 per coarse site at n_c = 8, at a block where the coupling is O(1)
     (the nearest printed values are box couplings: ḡ²_TP = 8.20 at L√σ ≈ 0.50, ḡ²_SF ≈ 4.8 at L√σ ≈ 0.66; M113).
   - GUESS: known truncation schemes for blocked actions at such couplings leave per-site errors of order 1e−2–1e−3 (M72b's blocked β_A ~ 0.06,
     D33/D37 contact terms), factors 3e3–3e4 above the budget. If S_ref is taken to be the limit marginal itself, it is not explicit and
     (TERM-b) is the original problem.
4. Free tests (V for the values, with S_ref := the continuum blocked Gaussian family, so ε → 0 as a₀ → 0 given the Gaussian convergence):
   free Maxwell gives z_ref = 1.943 (continuum; ≥ 1.83 at every n, M98) and the Wilson fermion (r = 1, antiperiodic) min z^(2) = 6.18 (M114
   SMALL-ASPECT-FALSIFIER; the 1.54 belongs to the one-mode function Z^{1/4}, which has no block marginal). Both fail exactly at (TERM-b).
   Caveats: the coarse families have no transfer of their own (X58 fix 2); zero-mode-deleted Maxwell is not (T); for the Grassmann case
   (2.1) holds algebraically and Z_t ≠ 0 along the segment must be checked. Twisted free kinematics (M113 §2) fails positivity and lives on
   twisted tori: a comparison, not a falsifier.
5. Obstruction (C/GUESS). (TERM-b) at n_c = 8 is a ratio of integrals over ≈ 2.9e5 and 5.9e5 gauge-fixed real dimensions at O(1)
   coupling: no certified method is known (certified truncations converge only at β ≲ 1.2, D19). (TERM-a) needs a per-site J-divergence of
   ~1e−7 between an explicit action and the exact marginal at ḡ² = O(1): no known scheme comes close. The source side may stop one block
   above the lattice (D37c, GUESS), but the seed has no analogue of stopping early, because its smallness is a terminal (box-scale)
   property (B41).
6. Next falsifiable assignment (replacing the draft's non-executable one). Either (a) a two-replica fiber estimator of the endpoint
   J-divergence density between the exact one-step marginal and an explicit reference (Wilson + rectangle, Schwinger–Dyson fitted as in
   M72b) at β 2.6, against the 7e−7 target; or (b) X58 §6(i): z_ref(4) for an explicit reference by Monte Carlo of the reference alone.
7. General block scale (added after Lane D withdrew the stop scale; V for the formulas, C for the reading).
   (TERM) is X58 at any integer n_c ≥ 1 with l(a) = ⌊L/(n_c a)⌋; nothing in §2's logic used 0.25/√σ. The budget is
   ε(n_c) = (e_k − z_ref)/(16n_c⁴) (aspect 2): n_c = 1, 2, 3, 4, 6, 8 give 1.4e−3, 8.6e−5, 1.7e−5, 5.4e−6, 1.06e−6, 3.4e−7 (× (1 − z_ref/e_k)).
   - n_c = 1 is the seed itself (TERM-b is (B1) on the box, TERM-a asks S_ref to be the exact box marginal to 1.4e−3 per site uniformly in a).
   - Small n_c (block l√σ ≈ 0.7–2): (TERM-b) is a small finite system, but the block sits at or past the crossover, where the exact
     marginal is nonlocal and strongly coupled; matching it to 1e−4–1e−5 per site by an explicit action is the crossover problem.
   - Large n_c (block l√σ ≲ 0.25): the block coupling is smaller, but the budget falls as n_c⁻⁴ and (TERM-b) is a large O(1)-coupling system.
   The trade-off has no window where both halves are known to be controlled (C/GUESS): the obstruction survives for every stop scale.
   What D37c's withdrawal changes: no measured scale now supports placing the block anywhere; n_c is a pure design choice.
