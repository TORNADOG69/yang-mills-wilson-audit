# M117 DRAFT: the exact statement missing between D37c's guess and X58's form of (B1), and its obstruction (main, Dec 25)
Inputs used, not redone: X58 (Theorem X58, identity (2.1), budget forms (a)/(b)); D36/D37/D37c (source retention through averaging steps;
GUESS: the source part of an RG proof stops at a_K ≈ 0.25/√σ, about one block step above the β 2.5 lattice); M113/B42 (seed box L√σ ≈
1.95–2.3; aspect-4 time extent ≈ 1.93); M114 and X61 (free falsifiers: Maxwell, antiperiodic Wilson fermion, twisted free kinematics).
Labels V / C / N / GUESS. Budgets: m117/budgets.txt.

1. Where the two pieces meet (C). D37c concerns the SOURCE side of an RG proof (Theorem B″'s (H4), or Theorem B's (EB_δ)): through exact
   averaging steps the source correlations stay in the fiber/coarse split with no loss per coarse spacing, until the block a_K reaches
   ≈ t_min/3 ≈ 0.25/√σ. X58 concerns the SEED side: (B1) holds once the exact k-step marginal at some block l is close, in mean E-density,
   to ONE explicit reference whose own seed has margin. The natural meeting point is l = a_K: below a_K both the seed tori and the source
   are "RG-controlled" (GUESS for the source, unproved for the seed); above it everything is one terminal problem on n_c = L/a_K ≈ 7.8–9.2
   coarse sites per short side (aspect 2) or ≈ 7.7 (aspect 4).
2. The missing statement (TERM), with quantifiers. Fix the aspect k ∈ {2, 4} (threshold e₂ = 0.022, e₄ = 0.1835; |L| = 16n_c⁴ resp. 128n_c⁴).
   (TERM) There exist a physical block length l_K with l_K√σ ≤ 0.25, an integer n_c with n_c l_K = L (L the seed time extent), and ONE
   explicit, computable, gauge-invariant reference family S_ref^Λ on the two coarse tori Λ ∈ {S, L} (independent of a), such that
   (TERM-a) for EVERY registered a ≤ a₀ with l_K/a ∈ ℕ, the exact normalized block marginal S_eff,a^Λ at block l_K satisfies, along the
            segment S_t = S_ref + t(S_eff,a − S_ref), either
            (volume form)       sup_{t ∈ [0,1], Λ} |e_Λ(t)| ≤ ε,  with 2|S|ε + |L|ε ≤ e_k − z_ref, i.e. ε ≤ (e_k − z_ref)/(32n_c⁴) (k = 2), or
            (finite-size form)  sup_t |e_S(t) − e_L(t)| ≤ ε′, with |L|ε′ ≤ e_k − z_ref;
   (TERM-b) z_ref(n_c) < e_k strictly (one finite inequality, checkable in principle by certified quadrature, X58 §4).
   Then (B1) (k = 2) or (B1₄) (k = 4) holds uniformly in a ≤ a₀ (V: Theorem X58, which only needs identity (2.1) and Lemma BI).
   Numbers (V arithmetic): at n_c = 8, ε ≤ 1.68e−7·(1 − z_ref/e₂), ε′ ≤ 3.36e−7·(1 − z_ref/e₂); at n_c = 9, 1.05e−7 and 2.10e−7; aspect 4
   gives no relief (1.75e−7 and 3.50e−7 at n_c = 8).
   Quantifier points: the reference must NOT depend on a (otherwise (TERM-b) is infinitely many checks); a₀ may be chosen small, so
   lattice artefacts of the marginal at block l_K are not the issue (they vanish as a → 0 if the marginals converge); the condition is
   uniform over all a ≤ a₀, not along a subsequence.
3. What (TERM-a) means (C). Two readings, both IR at the terminal scale:
   (i) Volume form. If the exact marginals converge as a → 0 (a renormalized trajectory at block l_K), (TERM-a) asks that one explicit action
       reproduce the limit's mean E-density along the segment to 1.7e−7 per coarse site, at a coupling where ḡ²(l_K) is O(1) (no printed SU(2)
       running coupling at l√σ ≈ 0.25–0.5 was located; the nearest printed SF value is ḡ² ≈ 4.8 at L√σ ≈ 0.66, M113). Every known
       approximation scheme for blocked actions at such couplings leaves per-site errors that are powers of ḡ² or truncation errors of
       order 1e−2–1e−3 (GUESS from the board's experience: M72b's blocked β_A ~ 0.06, D33/D37 contact terms); none is within a factor 10⁴ of
       1.7e−7. And if S_ref is taken to BE the limit, it is no longer explicit, so (TERM-b) is the original problem.
   (ii) Finite-size form. e_S − e_L is the difference of the mean E-density between the two coarse tori, i.e. the thermal response of the
       observable E at T = 1/L. Since z_ref itself is of the same order (z ≈ 16n_c⁴·(f_S − f_L)), the condition reads: the reference
       reproduces the thermal (finite-size) part of the effective action's response to within a fixed FRACTION θ = |L|ε′/(e_k − z_ref) < 1
       of the seed budget. That is scale-free but it is a statement about the box-scale (T = 1/L ≈ 0.6–0.7 T_c) thermodynamics of the
       terminal coarse theory: confinement-strength IR input (C; X58 §2(b) already says it needs box-scale clustering).
4. Falsifiers (V). For free Maxwell, the antiperiodic Wilson fermion (M114) and twisted free kinematics (X61, M113 §2) the exact block
   marginals are Gaussian (bilinear) and explicit, so S_ref := the exact marginal gives ε = ε′ = 0 and (TERM-a) holds trivially; (TERM-b)
   then FAILS (z ≥ 1.83, z^(2) ≥ 1.54, z ≥ 1.28 at k = 2 respectively). So (TERM) is not satisfied by any of the falsifiers, and it fails
   exactly at the finite inequality, as an input must. (TERM-a) alone is abelian-true; all gap content sits in (TERM-b) plus the
   requirement that the reference be BOTH explicit and within the budget.
5. Proof attempt and the obstruction (C). (TERM-b) at n_c ≈ 8 is a ratio of integrals over ≈ 72n_c⁴ ≈ 2.9e5 (S) and 5.9e5 (L) gauge-fixed
   real dimensions at O(1) coupling: no certified method exists (certified character/tensor truncations converge only at β ≲ 1.2, D19;
   deterministic quadrature is exp(dimension)). (TERM-a) needs either per-site mean accuracy ~1e−7 of an explicit action at ḡ² = O(1)
   (volume form) or relative control of the terminal theory's box-scale thermal response (finite-size form). Both are the crossover:
   the first is a quantitative renormalized-trajectory statement beyond any scheme's accuracy, the second is IR. The obstruction is exact:
   the source side (D37c) may well stop one block above the lattice, but the seed side has no analogue of "stopping early", because the
   seed's smallness is a terminal-scale (box-scale) property (B41: per-scale bounds cannot supply it).
6. Strongest verified statement (V as logic, given X58): (TERM) ⇒ (B1) uniformly in a, with the explicit budgets above; (TERM) fails on
   every free falsifier exactly at (TERM-b). Next falsifiable assignment: estimate, for SU(2) at β 2.6 with an explicit blocked reference
   (e.g. Wilson + one rectangle term fitted by Schwinger–Dyson, as in M72b), the finite-size response e_S − e_L of E at n_c ≈ 4–8 by Monte
   Carlo, and compare with 3.4e−7 per site; a result ≫ 3.4e−7 kills the finite-size reading for that reference family.
