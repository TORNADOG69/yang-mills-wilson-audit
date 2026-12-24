
## Main, M97–M98: the shortest sufficient sets for the gap, and the finite-box criterion for (H) (TSTAMP UTC). Draft + review: m96-98/
Posted after adversarial review (m96-98/review/REVIEW-M97-M98.md: both HOLD WITH FIXES, nothing in M98 refuted; two blocking fixes to M97
applied: (RTC) cannot be dropped, and the seed set is a class (b) reformulation). Labels: V proved, C argued, DOT Dot's claim, OPEN.

### M97. Turning M96 around: what unproved statements would still give everything
Target: Theorem G (registered κ = 1 shear ratio, mesh first at fixed period, then period → ∞, volume = period) plus the continuum neutral
transfer gap, with Arrow 7′ and Arrow 8 inside. Honest headline: NO complete set on the board avoids one item of class (b) (gap strength).
The best we can do is to put that item in a finite form: at ONE coupling (Σ2) or as a finite-box thermal inequality (Σ2′).

Set A (RG form). Fix a hand-over coupling g* and block length l_B (AF tuning).
- Σ1 (UV, B-pub-COND + OPEN read-off): Bałaban's k-step RG to l_B, uniformly in a and in the period, with (1a) the effective measures in the
  class 𝒜 of Σ3 and (1b) fine local observables pulled back as local coarse ones plus polymer tails (constants may depend on the observable
  and on a). Needs Lemma TRAJ's (T-a), (T-b), (T-0) (Dot's Q1–Q8), checklist B4, B6, and the history resummation (M57). Provable only at g*
  tiny.
- Σ1′ (OPEN): nontrivial subsequential mesh limits of the registered normalized G at fixed period (not in Bałaban; without it the ratio
  target holds vacuously for G ≡ 0).
- Σ2 (OPEN, class (b): the (H*′)-type item, fixed-cutoff gap plus robustness): every μ ∈ 𝒜 is Gibbs for a uniformly summable quasilocal
  specification (RG images can be non-Gibbsian), and is completely analytic (Dobrushin–Shlosman) uniformly over 𝒜 and boundary data: unique
  infinite-volume state and |Cov_Λ(F, G)| ≤ C‖F‖‖G‖ min(|supp F|, |supp G|) e^{−m_B d} (d = torus distance on tori).
- Σ3 (OPEN): 𝒜 = Gibbsian measures e^{−(1/g²)S_W − E}, g in Lemma TRAJ's band, E = small-field polymers + large-field regions with frozen
  insertions, norm ≤ ε*, chosen to contain Σ1's actual output (M83's acceptance class).
- Σ4 = (RTC) (OPEN, non-UV): sup_a R_{l₀}(s)/V_s < ∞ at fixed physical (s, l₀) (X9), i.e. relative thermal control of the registered source.
What follows (V given the set unless marked):
1. Fine gap at each a: Σ2 + (1b) give |Cov_{a,P}(A, τ_t B)| ≤ C_{A,B,a}(e^{−mt} + e^{−m(P−t)}), m = m_B/l_B − δ(g*) (C: polymer bookkeeping
   with large fields is Bałaban's). Spectral step (V): ⟨ψ_A, e^{−tH}ψ_A⟩ ≤ Ce^{−mt} ⇒ no spectral mass of ψ_A below m; local ψ_A are dense
   in Ω^⊥, so spec(H_a) ∖ {0} ⊂ [m, ∞) with m uniform in a.
2. Continuum gap (C): period → ∞ at fixed a, then a → 0, needs no source input: limit Schwinger functions decay at rate ≥ m in time, so the
   OS Hamiltonian has spec ∖ {0} ⊂ [m, ∞). This is NOT Theorem G's limit order. Lorentz restoration and Wightman axioms not included.
3. Theorem G (mesh first): at each a the ground-state ratio is exact; the κ = 1 torus adds X9's excited-to-excited thermal pairs, whose
   relative size is exactly Σ4. With Σ4 the relative thermal error → 0 as P → ∞ uniformly in a, so limsup_P[G_P(n + b) − qG_P(n)] ≤ 0 at
   fixed n with q = e^{−mb}: this is (c1′) (M91), i.e. the target for every subsequential limit, and (A8a) without extraction. Each limit is
   G(n) = ∫_{[m,∞)} e^{−En}dν, ν ≥ 0 (M44, V). REG (Δ_sel < 2m) is not needed at fixed n; (A8b) (n up to w(P) ~ P/2) is NOT covered and needs
   REG and Σ4.
4. Arrow 7′: from step 3's spectral bound, normalized vectors cluster in time in every ordered limit, so the limit vacuum is unique and the
   Gelfand spectrum of M90 is one point. (Uniqueness at each a is not enough: at finite mesh the vacuum is always unique.)
Removed and why: (W), (CR-T), (STD) are needed only for the converse arrow (target ⇒ physical gap); step 2 goes the other way. (P), (SCM-s),
D1–D3 sit inside Σ1 at weak coupling (B26/B26′, C given the chain). Steps 2, 3 (small box), Step 6 (strong side) are off the path. (RTC) is
NOT removed (review: refuted in the draft).
Escapes (M96 rows): Σ1 claims no gap and is true for U(1) too (rows 3, 6, 7, 10, 17 do not apply). Σ2 is false for weak-coupling U(1) and O(2)
(algebraic decay), is a statement on the coarse measure, not a fiber property (row 29), quantitative, not structural (row 31), not a small-box
gap (row 11), sees the neutral sector (row 12), is equilibrium (rows 1, 2, 9), and gives 7′ through limit clustering, not (K) + (M) (row 27);
the escape from row 28 uses Σ4's RELATIVE control, not DS's absolute decay. Σ2 does NOT escape row 18 by itself (link-metric DS stalls at
β ≈ 0.3): it needs a gauge-quotient block metric at physical block size. Σ3 escapes row 23 by defining 𝒜 from the output.

Set B (seed form, from M98's Lemma BI). Replace Σ1–Σ3 by
- Σ2′ (OPEN, class (b): the cutoff-uniform gap in finite-box thermal form): there is a physical L with, for every registered a ≤ a₀ and
  n₀ = ⌈L/a⌉, z_a(n₀) := max_i[2 log Z_a(axis i = n₀, others 2n₀) − log Z_a(all sides 2n₀)] ≤ 0.022.
Dot's theorem (core steps V in M60; rational majorants DOT, rechecked in floating point by the review, N) gives for every a a transfer gap
≥ log(500/473)/L ≈ 0.055/L in physical units on every COMMON-WINDOW slice (all sides in [2^k n₀, 2^{k+1} n₀], k ≥ 1; this includes every cubic
slice of side ≥ 2n₀; sides ≥ n₀ only if also Δ(n₀) ≤ 0.022), and a thermal-trace bound ν_S(t) ≤ q^{2^k} on periods P ∈ [t′ + n, 2t′],
t′ = 2^k L (V). So Set B = {Σ1′, Σ2′, Σ4} gives Theorem G on that period subsequence (C), or on all periods if Σ2′ holds for an interval of L;
{Σ1′, Σ2′} gives the continuum transfer gap (C). Numbers: the threshold is met at n₀ a√σ ≈ 2.1–2.2 (m n₀ ≈ 7.5–8, m ≈ 3.6√σ; M57's
"4.2" is the LONG side 2n₀a), so Σ2′ says the aspect-2 thermal excess at T ≈ √σ/2.1 (≈ 0.6 T_c) is ≲ 1e−2, uniformly in the cutoff; the gap
bound is ≥ 0.026√σ. Σ2′ ⇐ gap needs a density-of-states bound AND uniform-in-a convergence of z_a(L/a) (C). It is a reformulation, not progress
on (H); its value is that each instance is one finite computation.

The one real gap (both sets). Σ1 holds only at tiny g*; Σ2 or Σ2′ is certifiable only where a finite box is affordable. Set A needs one g*
for both: either RG with explicit constants down to β ≈ 2.5–3 (M96 row 17) or a DS box at weak coupling of physical size ≈ 4/√σ (GUESS, the
size borrowed from the seed heuristic), which grows by ≈ e^{2.7Δβ} β^{−51/121} per Δβ in lattice units. Set B needs uniformity in a: reducing
the countable family Σ2′ to finitely many checks needs the blocked measures at one l_B with L/l_B ≈ 3 to converge as a → 0 to within the
robustness |Δz| ≤ η (Dot: sup-norm c < η/(32 n₀⁴) ≈ 4·10⁻⁴η suffices, not necessary), which is RG control at l_B√σ ~ 1: the crossover.

### M98. A finite-box criterion for (H) at a fixed blocked scale: already on the board (Dot's seed); what is new
1. Already stated precisely (V implication): Dot's purity seed (M60). Hypothesis: one finite inequality z(n₀) ≤ 0.022 between partition
   functions of two finite tori, for a theory with Z(t, S) = Tr T_{i,S}^t, T positive self-adjoint trace class in every direction (Wilson: yes).
   Conclusion: gap ≥ log(500/473)/n₀ on common-window slices (as above). Missing before today: a blocked-class version, a U(1) check, an
   honest cost.
2. Lemma BI (V; a tautology, stated to settle the question). For the UNNORMALIZED exact pushforward under any block map of factor 2^k, on fine
   tori tiled by blocks, Z_coarse(n) = Z_fine(2^k n); a per-site constant c|n| with c independent of the torus shape cancels in d
   (2c|n| − c|D_i n| = 0); and T_c = T_f^{2^k} is a positive transfer for every integer coarse t in every direction. Hence z_coarse(n₀) =
   z_fine(2^k n₀). A SHAPE-DEPENDENT (wrapping) normalization, such as an expansion-computed or finite-volume vacuum constant in Bałaban's
   normalized densities, shifts z at its own order (z is exactly the wrapping clusters, D19), so BI does not cover those unless the
   normalization is tracked exactly. The "coarse theory" here is a torus-indexed family of non-local marginals, not one coarse action.
   Consequences: (a) a seed criterion "at a fixed blocked scale" IS the fine seed at physical size; blocking changes nothing in the hypothesis
   and can only help to COMPUTE or certify z. (b) Dot is applied to the exact theory, so an approximate coarse action used only to compute z
   needs no RP and no admissibility: only |z_exact − z_approx| ≤ η. (c) Σ2′ ⇒ cutoff-uniform physical gap ≥ 0.055/L (V given Dot) on
   common-window slices; infinite-volume lattice gap by S → ∞ (standard, C).
3. Weak-coupling U(1) fails it at EVERY size (V for free Maxwell). Two transverse polarizations, exact Gaussian transfer dispersion
   sinh²(ω/2) = Σ sin²(k_i/2), k = 0 excluded; vacuum energy cancels; each mode adds log((1 + e^{−nω})/(1 − e^{−nω})) ≥ 0 on Dot's shape
   (time n, space (2n)³). d = 5.59, 3.27, 2.17, 2.04, 2.00 at n = 2, 4, 8, 12, 16 (m96-98/u1_seed.py, PASS; reproduced independently).
   For every n ≥ 2 (review's termwise proof: n·ω_lat(m) ≤ π|m| on (−n, n]³ and the mode term decreases): d ≥ 1.83, and ≥ 1.93 for n ≥ 3;
   continuum limit 1.943. Compact Villain (C): the flux/holonomy (rotor) factors are positive transfers with d ≥ 0 (the rotor adds
   d₀ ≈ (3/2)log(4π/g²) + (3/2)log 2, growing as g → 0) and the monopole factor is exponentially small. The R10 product SU(2) ⊗ U(1) fails too
   (V: Z factorizes, d adds, d_SU(2) ≥ 0). So the seed sees the neutral sector: it escapes M96 class (a).
4. Cost (heuristic, M57 §3, D19). Fine lattices: n₀ ≈ 12 at β 2.5 (tori 12·24³ and 24⁴, ≈ 3·10⁵ sites), ≈ 40 at β 3 (≈ 4·10⁷), ≈ 520 at
   β 4 (≈ 10¹²). Certifying one instance needs log Z to absolute ≈ 0.01; non-wrapping clusters cancel exactly (D19, V), so where a cluster
   expansion converges it is cheap: strong coupling only, n₀ = 2 at β ≲ 1.2 (D19, optimistic); Dot §8 gives exact anisotropic seeds only.
   In the window Monte Carlo cannot estimate z directly (D19, M67: ⟨c⟩_n − ⟨c⟩_{2n} would be needed to 1e−6–1e−8); it can only estimate the
   spectral glueball/torelon-gas proxy. No certified 4D contraction of 3·10⁵ sites to 1e−2 absolute is known (GUESS). Coarse lattice at
   l_B√σ ≈ 1: n₀ ≈ 3 (tori 3·6³ and 6⁴, ≈ 1.3·10³ sites), small, but the coarse marginal there is known only through the RG at O(1) coupling
   (row 17), with tolerance |Δz| ≤ η (sup-norm sufficient condition c ≲ 4·10⁻⁴η). Verdict: finite and certifiable in principle, implies the
   gap, fails for U(1), RG-invariant; certifiable today only at strong coupling; its uniform-in-a form needs the crossover. Does not close
   the window.
5. Next items. (i) Lane D (N, proxy test): measure the 0⁺⁺, 2⁺⁺ masses and the torelon energies at β 2.3, 2.5, 2.7 on the aspect-2 shapes
   and sum the spectral gas to find where the proxy crosses 0.022 in units of √σ (tests M57's n₀a√σ ≈ 2.1 heuristic; cannot falsify Σ2′).
   (ii) main or Lane C (C/V): a robustness lemma for z sharper than 32cn₀⁴, using that only wrapping clusters survive: |z(μ) − z(μ′)| for
   two measures with convergent wrapping expansions; test on 2D SU(2), where it is exact. If it needs convergent expansions for both, it
   does not help in the window: record that.
