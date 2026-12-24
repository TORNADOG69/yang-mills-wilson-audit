# Adversarial review of DRAFT-M97 and DRAFT-M98 (independent subagent, 2026-12-24)

Read: DRAFT-M97.md, DRAFT-M98.md, BOARD.md (M96, M57, M60, M67, D19, X9, X27/M82, M85, M87, M90, M91), PROOF-SKELETON.md, Dot's seed note
(origin/research/dot-ir-r7-20261223, 2026-12-23-r7-four-dimensional-purity-doubling-robust-seed-criterion.md). Checks run inline, no files
written except this one:
- u1_seed.py run: PASS, numbers as stated.
- Independent numpy re-implementation (full mode list, explicit vacuum factor): d = 5.5856, 4.3615, 3.2659, 2.6889, 2.1743, 2.0390, 1.9960,
  1.9767 at n = 2, 3, 4, 5, 8, 12, 16, 20. Matches. Vacuum energy cancels exactly.
- Termwise lattice ≤ continuum check: n·ω_lat(m) ≤ π|m| for every m in (−n, n]³, n = 2..10 (asinh y ≤ y, sin x ≤ x). The per-mode term
  log((1+e^{−x})/(1−e^{−x})) decreases in x, so d_lat(n) ≥ Σ_{m∈(−n,n]³∖0} (continuum term) = 1.83 (n = 2), 1.936 (n = 3), ≥ 1.94 (n ≥ 4).
- Dot §7 constants, exact F, mpmath 40 digits: at e = 0.022, (a1..a4) = (2.47, 10.24, 43.95, 204.76)·10⁻⁴, D4/e² = 42.31 ≤ 43,
  H4/e² = 73.02 ≤ 74, q = 0.946, log(500/473) = 0.05551, 2C_H/C_z² = 0.080 < 1. Consistent with Dot's rational bounds (floating, N).

## DRAFT-M97

| Claim | Verdict |
|---|---|
| Goal (iii) "no member that is the gap or the target again" | FIX: met only in letter. Σ2 is (H*′)-type (fixed-cutoff gap plus robustness, M96 row 22, class (b)); Σ2′ is the cutoff-uniform gap in thermal form (class (b) modulo a DOS bound). Say in the goal line that (iii) fails for Σ2′ and holds only formally for Σ2. |
| Σ1, Σ3 statements and labels (OPEN, B-pub-COND) | OK. |
| Σ1 "(UV stability only)" in the Σ2′ set | FIX: as written Σ1 contains (1a) and so Σ3. State the reduced item separately (Σ1′: nontrivial subsequential mesh limits of the registered normalized G at fixed P). Label OPEN: nontriviality is not in Bałaban. Without it Theorem G holds vacuously (R ≡ 0 satisfies the ratio). |
| Σ2 (DS complete analyticity over 𝒜) | FIX: DS needs a specification. Members of 𝒜 carry large-field regions with frozen insertions and history dependence (M57 §1). RG images can be non-Gibbsian (van Enter–Fernández–Sokal). Σ2 must say that every μ ∈ 𝒜 is Gibbs for a uniformly summable quasilocal specification, or be restated for the polymer representation. Label stays OPEN. "Only member false for weak-coupling U(1)/O(2)": OK (C). |
| Step 1, covariance bound "uniformly in P ≥ P₀" | FIX: on the torus write min(t, P − t) (torus distance) or C(e^{−mt} + e^{−m(P−t)}). |
| Step 1, spectral step | OK (V). Valid per a with C_{A,B,a}. Only the rate has to be uniform. |
| Step 2 "torus and infinite-volume states differ by ≤ C e^{−m(P−n)} … uniformly in a" | REFUTED as stated. Step 1 and (1b) let C depend on A and a, so the error is absolute with a-dependent constants. The registered G_a(n) of a composite or loop source can vanish as a → 0 (power law for the T₁₂ shear, e^{−c·perimeter/a} for bare loops), so with mesh first the RELATIVE error can blow up. Relative thermal control uniform in a is exactly X9's (RTC), which M97 does not have. |
| Step 2 "(c1′) holds" | FIX: true only with (RTC) or an equivalent relative bound. With it the argument is right: ground-state ratio exact at each a, thermal relative error → 0 as P → ∞, so limsup_P[G_P(n+b) − qG_P(n)] ≤ 0 at fixed n. |
| Step 3 "every subsequential limit G = ∫_{[m,∞)} e^{−En}dν" ⇒ q = e^{−mb} | OK given step 2 repaired (V). |
| Step 3 "No source normalization (W), (RTC), (CR-T) is needed: the target is a ratio" | REFUTED for (RTC). The ratio at κ = 1, mesh first, contains the excited-to-excited thermal pairs R_{l₀}(s)/V_s (X9, V parts). (W) and (CR-T) are only for the converse arrow: OK. Correct statement: no normalization is needed for the GROUND-STATE ratio (P → ∞ before a → 0, or T = ∞) or for the continuum gap (step 5). For the registered κ = 1 target, (RTC) stays. |
| Step 4 (Arrow 7′) "Σ2's uniqueness gives one infinite-volume state, so the Gelfand spectrum is one point" | FIX: uniqueness at each a is not uniqueness in the ordered limit (M90: the phases come from the limits, and at finite mesh the vacuum is always unique). Correct route: the spectral ratio bound at each a gives time clustering of normalized vectors in every limit, so the limit vacuum is unique and X is one point. This needs step 2 repaired. |
| Step 4 "uniform over #64's characters because Σ2 is uniform over boundary data" | REFUTED: characters are Gelfand-spectrum points of the ground-compression algebra (M90), not boundary conditions. Delete. Once X is one point the uniformity is trivial. |
| Step 5 continuum gap | OK (C). Say which order is used. P → ∞ at fixed a, then a → 0, works from a uniform gap with no source input. It is not Theorem G's order. |
| REG not needed at fixed n after P → ∞ | OK given (RTC) (consistent with X27: subdominance matters only at n ~ P). |
| "(A8a), (A8b), (U∞), (c1′): consequences of Σ2" | FIX: (A8b) (period-uniform q for n + b ≤ w(P)) is not a consequence. Near n ~ P/2 it needs REG (Δ_sel < 2m, X27) as well as (RTC). Drop (A8b) or restrict to w(P) ≤ (1 − ε)P/2 and add (RTC). |
| Escape table | OK, except: row 28 FIX. The decay that gives (c1′) must be relative (ratio form), not DS absolute decay. |
| Σ2′ ⇒ "transfer gap ≥ log(500/473)/L on every periodic slice with sides ≥ 2n₀" | FIX (overstatement of Dot §3/§7): only on common-window slices, with all sides in [2^k n₀, 2^{k+1} n₀] for some k ≥ 1 (this includes every cubic slice of side ≥ 2n₀). Thin rectangular slices are not covered (Dot says so). Sides ≥ n₀ only if also Δ(n₀) ≤ e. n₀ = L/a must be an integer ≥ 2 (use ⌈L/a⌉). |
| "and a nondegenerate ground state" ⇒ 7′ | FIX: nondegeneracy at finite volume is Perron–Frobenius for Wilson and gives nothing (M90). 7′ comes from the uniform gap through limit clustering (see step 4). |
| "Dot's theorem (V; core steps checked in M60, rational majorants by Dot's checker)" | FIX label: core V (M60); majorants DOT, not re-checked by the board. This review checked them in floating point (N, above). |
| "Steps 1–5 go through with m = 0.055/L" | FIX: step 2 needs (i) a thermal trace bound and (ii) (RTC). (i) is free from Dot only partly. ν_S(t) = Σ_{r≥1}(λ_r/λ₀)^t ≤ e^{d_time(t,S)} − 1 decreases in t, and d is controlled at dyadic t' = 2^k n₀ with S in [t', 2t']. So ν_{S_P}(P − n) ≤ q^{2^k} when P ∈ [t' + n, 2t'], e.g. P = 2^{k+1}L (V). Periods P ∈ [2^k L, 2^k L + n) are not covered: restrict the period sequence, add an interpolation lemma, or assume Σ2′ for all L ∈ [L₁, 2L₁] (C). (ii) is not supplied. X9 reduces (RTC) to ρ_E*(s) × (Z_e(l₀) − 1) plus a tail. Σ2′ bounds the second factor (dyadic periods), not ρ_E*(s). |
| "the shortest complete set on the board is {Σ1, Σ2′}" | REFUTED for Theorem G (κ = 1 registered target): add Σ1′ (nontrivial limits, OPEN) and the source factor of (RTC) (sup_a ρ_E*(s) < ∞, OPEN). It is complete (C) for the continuum neutral transfer gap with Σ1′. Either way it is a class (b) reformulation, so say "shortest sufficient set", not progress on (H). |
| "temperature ≈ √σ/4.2" | FIX: factor 2. With m n₀ ≈ 7.5–8 and m ≈ 3.6√σ, L = n₀a gives L√σ ≈ 2.1–2.2, so T = 1/L ≈ √σ/2.1 (≈ 0.6 T_c, D19). M57's "L√σ ≈ 4.2" is the LONG side 2n₀a (12·2·0.185 = 4.4 at β 2.5). The gap bound is then ≥ 0.055/L ≈ 0.026√σ. |
| "equivalent to it modulo a DOS bound" | OK as C. FIX the converse: it also needs uniform-in-a convergence of z_a(L/a), not just a gap and a DOS bound. |
| "as any finite criterion that implies the gap must be" | FIX: unsupported generalization. Delete, or label GUESS. |
| "a box of physical size ≈ 4/√σ is about 22 lattice units" for the DS box | FIX label: GUESS. The 4/√σ comes from the seed heuristic (long side 2n₀a), not from any DS estimate. The asymptotic-scaling factor e^{(3π²/11)Δβ} is OK; the power is β^{−51/121}, a mild decrease (it reproduces 12 → 40 → 520). |
| Seed-form uniformity paragraph | OK. Coarse numbers inherit M98 §4's factor-2 error. |

Overall M97: HOLD WITH FIXES. Two fixes are blocking and change the headline. (1) (RTC) is not removed. Steps 2–4 for the κ = 1
mesh-first target need it, so both sets must carry it (Σ2′ supplies only its thermal-trace factor). (2) {Σ1, Σ2′} must be labelled a
class (b) reformulation (the gap in thermal form), complete for Theorem G only with (RTC)'s source factor and nontrivial limits.

## DRAFT-M98

| Claim | Verdict |
|---|---|
| §1 statement of Dot's criterion | FIX: "every periodic slice with sides ≥ 2n₀" → common-window slices (see M97 row). Hypothesis, threshold, gap constant and robustness c < η/(32n₀⁴) are OK. |
| Lemma BI, Z_coarse(n) = Z_fine(2^k n) | OK (V) for the UNNORMALIZED exact pushforward (any measurable block map, Gaussian or heat-kernel smearing with ∫K = 1 included) on tori whose blocks tile, i.e. fine sides divisible by 2^k. |
| Lemma BI, constants cancel | FIX: the constant must be c·|n| with c independent of the torus shape. A normalization C(n) = c|n| + w(n) shifts d by 2w(n) − w(D_i n). The finite-size (wrapping) part of a vacuum-energy normalization is of the same nature and size as z itself (D19: z is exactly the wrapping clusters). Bałaban's normalized effective densities, normalized by expansion-computed or finite-volume constants, are therefore NOT covered unless the normalization is tracked exactly. |
| Lemma BI, T_c = T_f^{2^k} in every direction | OK (V). One fixed T_c serves every integer coarse t, odd included. Coarse slice S ↔ fine slice 2^k S exactly. Positivity and trace class come from T_f, which is positive in all four directions for Wilson. Note: T_c acts on the FINE Hilbert space of slice 2^k S. Nothing is said about a transfer for any coarse local action. |
| BI scope | FIX (honesty): BI is a tautology. z_coarse(n₀) IS z_fine(2^k n₀), and applying Dot directly to the fine lattice gives more (all common-window fine slices, not only those divisible by 2^k). The "coarse theory" is a torus-indexed family of non-local marginals, not one coarse action. |
| (b) no RP of the block map needed | OK, and it can be strengthened: an approximate coarse action used only to COMPUTE z need not be RP or admissible. Dot is applied to the exact theory, so only |z_exact − z_approx| ≤ η is needed. Dot's pointwise sup-norm robustness is sufficient, not necessary: |Δ log Z| ≤ c·vol on the two shapes suffices. |
| (c) Σ2′ ⇒ cutoff-uniform physical gap ≥ 0.055/L | OK (V given Dot) for the finite-volume transfer on common-window slices. Infinite-volume lattice gap by the limit S → ∞: C/V standard. FIX the slice wording. |
| §3 free Maxwell numbers, dispersion, two polarizations, vacuum cancellation, Dot's shape (time n, space (2n)³) | OK (V). Reproduced independently. Per mode d = log((1+x)/(1−x)) ≥ 0. "At every n" is provable, not only sampled: termwise x_lat ≤ x_cont gives d_lat(n) ≥ 1.83 for all n ≥ 2 (≥ 1.93 for n ≥ 3). Add this one-line proof. |
| §3 zero modes | FIX: say k = 0 is excluded. For noncompact fields the constant spatial modes are flat (T not trace class). For compact U(1) they form a rotor (electric flux e ∈ ℤ³, energy g²e²/(2L_s)) that contributes d₀ ≈ (3/2)log(4π/g²) + (3/2)log 2 > 0, which grows as g → 0. So the bound is a lower bound, as claimed. |
| §3 compact Villain "only nonnegative terms" | OK (C), with a correction. Flux and holonomy factors are traces of positive transfers, so each has d ≥ 0 and d adds. The monopole-loop factor is not separately a positive transfer, so its d need not be ≥ 0. It is exponentially small at weak coupling, which is what the C rests on. Say that instead of "only add nonnegative terms". |
| §3 SU(2) ⊗ U(1) "d adds" | OK (V): Z factorizes on each torus, log is additive, d_SU(2) ≥ 0 by Dot's purity identity, so z ≥ 1.83. |
| §4 fine-lattice costs (n₀ ≈ 12/40/520, 3·10⁵, 4·10⁷, 10¹²) | OK (heuristic, consistent with M57 §3 and D19: 12·0.185·3.6 ≈ 8). |
| §4 "met at L√σ ≈ 4.2 (m·n₀ ≈ 7.5–8)" with L = n₀l_B | FIX: internally inconsistent. m n₀ ≈ 7.5–8 means n₀a√σ ≈ 2.1–2.2. The 4.2 is 2n₀a. |
| §4 coarse "n₀ ≈ 4.2/(l_B√σ): 4–5, ≈ 10⁴ sites" and "c < … ≈ 5·10⁻⁵η" | FIX: n₀ ≈ 2.1/(l_B√σ), so 3 at l_B√σ ≈ 1 (2 is just below threshold). Tori 3·6³ and 6⁴ ≈ 1.3·10³ sites; c < η/(32·81) ≈ 4·10⁻⁴η. The conclusion (small instance, but the coarse action is known only through the O(1)-coupling RG) is unchanged. |
| §4 "At β = 2.5 Monte Carlo can ESTIMATE z" | FIX: contradicts D19 and M67's correction of M60. MC cannot estimate z directly in the window (⟨c⟩_n − ⟨c⟩_2n needed to 1e−6–1e−8; a snake estimator needs about 2(2n)³ factors at 3·10⁻⁵ each). It can only estimate the spectral (glueball-gas) proxy. The "variance ~ e^{c(2n₀)³}" claim is M98's own: label it C, or replace it with D19's count. |
| §4 certification statements (n₀ = 2 at β ≲ 1.2, Dot §8 anisotropic only, no certified 4D tensor contraction) | OK (D19; GUESS label kept). |
| §4 / §5 conclusion "does not close the window" | OK. |
| §5(i) MC estimate of z at β 2.3–2.7, n = 4–16 | FIX: by D19 this can only be the spectral proxy (measure masses and torelons, sum the gas). It tests M57's heuristic and cannot falsify Σ2′ itself. Reword. |
| §5(ii) sharper robustness via wrapping expansions | OK as a proposal. Note that robustness only has to control |z_exact − z_approx|, not the sup norm. |

Overall M98: HOLD WITH FIXES (no claim refuted). Lemma BI is correct but trivial and needs the shape-independent-normalization
condition. §3 is right and can be upgraded to "every n" by the termwise bound. §4 needs the factor-2 coarse correction and the MC
correction.

## Required fixes (in order of weight)
1. M97 steps 2–3 and "What was removed": (RTC) is NOT removed for the κ = 1 mesh-first target (X9). Re-insert it, or its source factor
   sup_a ρ_E*(s) < ∞ in the Σ2′ set. "No normalization needed" is true only for the ground-state ratio and the continuum gap (step 5).
2. M97 Σ2′ set: relabel as a class (b) reformulation (gap in thermal form). Theorem G needs {Σ1′ nontrivial limits (OPEN), Σ2′, ρ_E* part
   of (RTC)}. Goal (iii) fails for Σ2′; say so. Delete "as any finite criterion that implies the gap must be".
3. M97 step 4: replace "Σ2 uniqueness at each a" by limit time-clustering from the spectral ratio bound. Delete "uniform over characters
   because uniform over boundary data" (characters ≠ boundary data, M90). Nondegenerate finite-volume vacuum ≠ 7′.
4. Slices (M97 Σ2′ paragraph, M98 §1, §2(c)): only common-window slices (sides in [2^k n₀, 2^{k+1} n₀], k ≥ 1), which includes all cubic
   slices of side ≥ 2n₀; sides ≥ n₀ only if Δ(n₀) ≤ e. Dot's majorants are labelled DOT (+ N here), not V.
5. M97 Σ2′ route, step 2: the thermal trace bound from Dot covers periods P ∈ [t' + n, 2t'] (t' = 2^k L) only. Restrict the periods,
   add interpolation, or assume Σ2′ on an L-interval.
6. Factor 2 (M97 "√σ/4.2" → ≈ √σ/2.1; M98 §4 coarse n₀ ≈ 3, ~1.3·10³ sites, c ≲ 4·10⁻⁴η). M57's 4.2 is the long side 2n₀a.
7. M98 Lemma BI: require an unnormalized pushforward with a shape-independent per-site constant. Shape-dependent (wrapping) normalization
   shifts z at its own order. State that BI is a tautology and that the "coarse theory" is a torus-indexed family of non-local marginals.
8. M98 §4 and §5(i): MC cannot estimate z directly in the window (D19, M67); only the spectral proxy. Reword (i) as a proxy test.
9. M97 step 1: use torus distance. Step 2: "uniformly in a" contradicts (1b)'s a-dependent constants. (A8b) is not a consequence (needs
   REG near P/2). Row 28 escape needs relative decay.
10. M97 Σ2: require Gibbsianness (a quasilocal specification) of the class 𝒜 for DS to make sense (RG images can be non-Gibbsian).
    Σ1 "(UV stability only)" must be a separately stated item (Σ1′).
11. M98 §3: add the termwise proof "for every n ≥ 2, d ≥ 1.83". Say k = 0 is excluded (compact rotor adds d > 0). Replace "only add
    nonnegative terms" by "flux/holonomy factors have d ≥ 0; the monopole factor is exponentially small".
12. M97 "One real gap": the DS box ≈ 4/√σ is GUESS, borrowed from the seed heuristic.
