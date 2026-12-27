# X73(a): adversarial review of Astra's TwoGrids and CellAverages (@9149217)

**Verdicts.** TwoGrids: **HOLDS WITH FIXES**. The finite-ring split and the exp(-bc) bound hold. The (3e²/7)δ³ band bound rests on a shell form I could not check, and its pointwise step fails for a generic smear profile. CellAverages: **HOLDS** (minor fixes). Its exponential relative error needs less than stated. Neither note gives progress on q < 1 for G. Both reduce the problem to the low ball, and both say so.

Labels: V = verified by me, C = conditional on named inputs, N = not checked, WRONG. ed425af/Wilson-Filtered-Shear-Loss-2026-12-18.md is **not available**. Every step citing its shell decomposition is C at best.

## Hypotheses (both notes)

Pinned (Accepted fields, per X54 item 6 and 7):
- Converges: all arities, separated tests, at each period.
- The Wilson law.
- OS/LeadingTrace nontriviality and UniqueHeat.
- The spectral condition E ≥ |p|, rotations and the stress tensor (as #55 fields).
- #210 positivity G > 0. This is C via #64's markdown steps.

Extra (not Accepted fields):
- (S3) The slab dictionary (#64/#209/X55).
- The mesh is a = 1/D with **D odd**, on the extracted subsequence.
- A **joint spatial-momentum × energy spectral measure** for the translated family in the ordered limit. This is OS reconstruction with commuting H and P.
- Existence of the period limit for spatially offset readings along one common extraction.
- ed425af's shell form: invariant-mass shells, densities r^α dE with α ∈ {1,3,5}, and the claim that "the radial profile enters the invariant mass weights".
- TwoGrids only: χ nonincreasing (for the bands), and T = t-b ≥ 4b.

## Order of limits (both)

Fix u, b, c, the band depth J and a coefficient truncation. Then a → 0 at fixed P (Converges), then P → ∞ along the extraction, then remove the truncation. That last step is legitimate because the ℓ¹ tails of χ/M_D (and of e^{ip₀x}χ/M_D for x in the cube) are uniform in D and P: C^∞ convergence to χ/M_∞ on supp χ, then Poisson periodization (V).

The spectral bounds hold for all t in the double limit. They go back to finite (a, P) only at fixed u, with thresholds P₀(u,δ) and a₀(P,u,δ). No limits are swapped (V).

"Uniformly at fixed physical c" (STATUS, TwoGrids) is uniformity in t of the **limit** readings only. It is not the spec's cutoff- and period-uniform q. The wording should say so.

## TwoGrids

**Statement.** There are two independent uniform grid offsets on the D³ fine sites of the unit cube. Both are independent of U and are recorded as labels. The left end is reconstructed from grid 1, the right end from grid 2, with coefficients of e^{ip₀·x}χ(p₀)/M_D(p₀). Then the following hold.
- (i) On every finite ring, the label-averaged cross reading equals F_W = Σ_p ŵ(p)χ(p)², with ŵ ≥ 0 the Fourier weights of the translation-invariant PSD filtered Gram. Aliases contribute exactly zero. F_reg = F_W + F_V with V = sin θ (V).
- (ii) In the ordered limit, G_V(t+b)/G_V(t) ≤ e^{-b√(m*²+c²)} ≤ e^{-bc} for all t. Dyadic bands χ_j² - χ_{j+1}² have ratio ≤ exp(-bc·2^{-j-1}).
- (iii) For T ≥ 4b and 0 < δ ≤ 1, Pr_t(|p| ≤ δ/T) ≤ (3e²/7)δ³.

**Key steps, rederived.**
- Grid cells centred at c_j with 0 = c_{j₀}+x. On mode p = p₀+2πn the amplitude is M_D(p)e^{ip·c_{j₀}}·e^{ip₀x}χ/M_D(p₀) = R_D(p)e^{-2πin·x} (V).
- x runs over D consecutive fine offsets per axis, so its average is 1{D | n}. In the fine zone only n = 0 qualifies, so W = χ(p) (V).
- The reading is a Hermitian PSD form B(c_L,c_R) in the insertion vectors: Tr(T^α D_L T^β D_R*), with D* = -D. Independence of the labels gives E B = Σ ŵ·E[R₁]·conj(E[R₂]) = Σ ŵχ² (V).
- The same grid at both ends gives Σ ŵ E|R|² = Σ ŵ|R|². Aliases are kept, as the note says (V).
- Linear vs squared averaging, tested end to end on random PSD Toeplitz Grams on 1D rings. D, P = (3,8), (5,8), (7,12), (9,4). The cross reading equals Σ wχ² to 1e-10. The same-grid reading equals Σ w|R|² and is strictly larger, e.g. .065239 vs .062400 (test 2).
- (ii): 1-χ² lives on |p| > c, so E ≥ |p| > c gives the ratio. Only the **pinned** spectral condition is needed for e^{-bc}. Shells are needed only for the √(m*²+c²) refinement and for G_V > 0. V given the joint spectral measure, hence C overall.
- Band support is |p| > c·2^{-j-1} (V).
- (iii) The pointwise step f(r₁) ≤ 3e²f(r₂) is correct for the bare f = e^{-TE}U/E. Case analysis rechecked: (1-e^{-1})^{-2} ≈ 2.50 < 3. T ≥ 4b gives E₁ > E₂/2. The power integrals and the sum before normalizing are correct (V). Numerically the worst f-ratio is 2.07, and the worst Pr/δ³ over 900 random shell mixtures is .029.

**Break attempt (iii), succeeds against the written proof.** A space-time smeared tensor source has shell weight ρ(m)·|ĝ(E)|²|ĥ(r)|²·Poly(m,r). This depends on (E, r) **along** each shell, not on m alone. The pointwise comparison then needs sup over [0, δ/T] divided by inf over [1/T, 2/T] of the profile. Test 3c: a smooth profile with a near-zero at r = 1.5/T gives a pointwise ratio of 1.4e5.

Repair:
- For analytic ĥ and ĝ, the profile is (1+O(1/T)) times r^{2k} near r = 0, which only helps.
- An integral comparison on [1/T, 2/T] loses at most a bounded factor near zeros of ĝ.
- So a δ³ bound survives for T ≥ T₀(profile) with a profile-dependent constant. As written, (iii) is C on ed425af's exact form, which is unavailable.
- The same "profile enters m-weights" sentence sits under PhysicalCells' integration by parts. Recheck it there.

**Proxy question.** F_W and F_V are filtered channels, and F_W is measured through the labelled two-grid law. Their sum is exactly the registered reading at finite cutoff, by the Gram identity and translation invariance (V given S3). So G = G_W + G_V is the actual registered shear. Normalization and registration are inherited and N, since ed425af is unavailable. The contraction is on G_V only. G_V/G → 0 exponentially, so it contributes nothing asymptotically.

**Checker.** check_two_grids.py passes:
- 2,730 offset sums.
- 3,000 inequalities of the form δ^{α+2}/(2^{α+2}-1) ≤ δ³/7.
- 257 trivial telescoping checks.

It does **not** test the load-bearing steps: |R_D| ≤ 1, the cross vs same-grid identity, the f-ratio, or the support claims. My tests 1-3 cover those.

**Fixes.**
1. State the profile hypothesis for (iii) explicitly, or replace the pointwise step with an averaged comparison valid for T ≥ T₀.
2. Add the odd aligned mesh hypothesis.
3. Say that "uniformly" means uniformly in t of the limit only.
4. Use differences of readings for the bands. The square-root multipliers √(χ_j² - χ_{j+1}²) need not be smooth, so their kernel tails are unproved.
5. Make G_V > 0 conditional on shell support, or say "if nonzero".
6. Note that e^{-bc} needs only E ≥ |p|.

## CellAverages

**Statement.** One centred cell average per unit cell and integer time, with real even periodized coefficients of χ/M_D. Then:
- (i) R_D(p) = χ(p₀)M_D(p)/M_D(p₀), with |R_D| ≤ 1 on every fine mode and R_D = 1 on |p| ≤ c.
- (ii) Hence, on every finite ring, F_reg - F_cell = Σ ŵ(1-|R_D|²) ≥ 0, supported off the low ball.
- (iii) In the ordered limit, 0 ≤ 1 - G_cell/G ≤ e^{-(E_c-r)(t-t₀)}/ν_{t₀}([0,r]) for m* < r < E_c.
- (iv) If M = -log λ/b < c, then the error is ≤ e^{-(c-M)(t-t₀)} on the aligned grid.

**Derivations (V).**
- Alias contraction: the numerator sine only flips sign. For n ≠ 0, |p₀+2πn| ≥ π ≥ |p₀| inside (-πD, πD]. And |sin(p/2D)| is increasing on [0, πD].
- Test 1 checked this on all fine modes for D up to 31.
- check_physical_cells.py part 3 checks the distance inequality in 103,500 cases.
- (iii) Tilt by ν_{t₀}: the numerator is ≤ e^{-(t-t₀)E_c}, and the denominator is ≥ e^{-(t-t₀)r}ν([0,r]). This is correct with a zero edge and singular mass measure (toy massless check, test 4).
- (iv) Log-convexity gives G(t) ≥ G(t₀)e^{-M(t-t₀)}, and the error is ≤ e^{-c(t-t₀)}G(t₀).
- m* ≤ M because the ratios increase toward e^{-b·E_inf}.
- The truncation term 2δ+δ² is correct, since the full vector norm is ≤ the original.

**Strengthening.**
- (iii) needs only the error support E ≥ c (pinned: E ≥ |p|) plus the energy infimum E₀ < c, using E₀ in place of m*.
- If E₀ ≥ c there is already a gap. So the Lorentz-shell hypothesis is dispensable for the use that matters.
-

**Proxy.** G_cell is a reconstruction proxy. It is tied to G by the proved inequality only.

**Checker.** CellAverages names none. The related replay passes (112 + 300 + 103,500 checks).

**Fixes.**
1. Odd aligned mesh.
2. List the joint spectral representation as an input.
3. Weaken the hypothesis to E ≥ |p|.
4. The prefactor 1/ν([0,r]) is not uniform over Accepted's existential trajectories (X54 B1), so the "late time" threshold is trajectory-dependent.

Files: REPORT.md, my_tests.py (run with `python3 -I my_tests.py`).
