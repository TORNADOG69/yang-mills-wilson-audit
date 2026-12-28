# B75: which T × L³ reference box can seed (B1)? Exact caps for Dot's chain, their scale-free limit, and the class floor (Lane B, Dec 27)

Coordinator ask (16:08 UTC): every 2 × L³ reference stops before β ≈ 1.7–1.8 (B73), so does a longer time extent help inside the scaling
window? Give the cap for a T × L³ reference as a function of T/a and L/a, what must stay uniform along the trajectory, and either a
box in physical units that can meet it or an obstruction for the whole class; name where SU(2) and d = 4 enter (M157); derive the
2 × 4³ and 2 × 5³ caps. Read first: M113 §5, M124, M125, M126, M134. They already give the flux floor for T ≤ M at the board's own
entries (M124), the fermion cap for long time (M125) and the sharpness of one-axis doubling (M126). B75 adds the cap as a function
of shape, its limit, the T = 2 caps and the floor for the whole chain class. Labels V / C / N. Code: lane-b/b75/.

## 0. Answer
1. Cap (V where a chain is certified, N for optimality): under Dot's mixed-aspect chain (M106/M120 lemmas, step as in B66's replay),
   a T × L³ reference with h := ν(T; L³) = Tr(P_G T̂^T) − 1 ≤ c(T, L) seeds (B1) via M123's 0.0232 threshold. c depends essentially
   only on ρ = L/T:

   | ρ = L/T | 1.1 | 1.2 | 1.3 | 1.4 | 1.5 | 1.8 | 2 | 2.5 | 3 | 4 | 6 |
   |---|---|---|---|---|---|---|---|---|---|---|---|
   | c (T = 10) | .00044 | .0018 | .0038 | .0063 | .0090 | .0187 | .0260 | .0464 | .0682 | .1106 | .1760 |

   Table values are float search results (N); certified lower bounds (V) are .0087 (2 × 3³), .0248 (2 × 4³), .0447 (2 × 5³), .0062
   (10 × 14³), .0255 (10 × 20³). T = 2 (float): 2 × 3³ .00875 (Dot's .00875), **2 × 4³ .0249**, **2 × 5³ .0448**, 2 × 6³ .0659.
   At ρ = 1.5 the cap is .00875, .00900, .00906, .00905, .00903, .00905, .00902 at T = 2, 4, 6, 8, 10, 12, 16: scale-free to about
   3.5% over T ≤ 16 (N). The step is monotone in h, so certified chains give lower bounds on the cap.
   Provable upper bound for every chain whose first step is Dot's (n, m, k) step (V, from the first guard: u₁ = (k/n)log(1 + h) <
   (m/n − 1)log 2 with k > m): c(ρ) < 2^{1−1/ρ} − 1 (.122 at ρ 1.2, .240 at 1.45, .414 at 2).
2. T ≥ L cannot start a chain whose first step is Dot's (n, m, k) step (V): the step needs u₁ = (k/n)log(1 + h) < (m/n − 1)log 2 with
   n = T, m = L, so m > n. The guard is the existence condition of Dot's step inequality (g(t) peaks at t = 1; his p₀ > 1/2, M126 (2)),
   not an artefact of the code (reviewer check).
   So a longer time extent helps only up to T < L. As ρ ↓ 1, c → 0 and the box must grow. Seeds with T ≥ L need a different
   theorem, and M125's fermion cap bounds those (C).
3. Whole-class floors, given separately (the window ends at 1.3–1.7):
   - **Provable (C, rests only on E₁(L) ≤ σL):** with the guard cap above, L√σ ≥ √(ρ log(3/(2^{1−1/ρ} − 1))) ≥ **1.91** (minimum at
     ρ ≈ 1.43). Outside the window by 1.1–1.5×.
   - **With the found caps (C + N, N because optimality of the searched chains is not proved):** L√σ ≥ √(ρ log(3/c(ρ))) ≥ **2.94** at
     ρ ≈ 1.3–1.4 (T√σ ≈ 2.1–2.3). Outside by 1.7–2.3×.
   - **Spectral plausibility (N):** torelon with transverse momenta plus 0⁺⁺, 2⁺⁺ glueball momentum states. Threshold L√σ ≈ 3.31 at
     ρ ≈ 1.2–1.3, 3.41 at 1.5 (M124 had 3.43). Omitted states (0⁻⁺, 2⁻⁺, higher flux, multi-particle) only add to ν, so within the
     model these are underestimates. At ρ = 2 it gives 3.87; this is not comparable with M124's 4.20, which used the full defect
     entry c = .0235 (this model gives 3.905 there).
4. Uniformity: (B1) needs ν_a(T; L³) ≤ c(T/a, L/a) − ε for every a ≤ a₀ on the accepted row, at one physical box. A strict margin
   ε is needed, because the chain length diverges as h → c (V as logic). If c is scale-free (N: searched to T/a = 16, certified to
   T ≤ 10), this is a single continuum statement, Σ_{states ≠ vacuum} e^{−T E} ≤ c_∞(ρ) on the torus L³, plus convergence.
   Here c_∞(1.5) ≈ .0090, and the T = 2 value .00876 is the smallest. This is M134's (FLUX-SEED) generalised to all shapes.
5. Where SU(2) and d = 4 enter (M157): the chain is group-blind and generic for (T)-positive transfers. d enters through the four axis
   steps per chain step (the cap would change with d: C) and through the d − 1 = 3 winding axes in the floor. SU(2) enters through
   the centre (one nontrivial Z₂ winding per axis gives the "3" in log(3/c); for SU(3) it would be 6, and for N ≥ 4 still 6 with
   a single σ, since k-strings have σ_k > σ), the string tension in E₁ ≤ σL (C), and the measured spectrum (N). So all SU(2)/d = 4
   content must enter through the box statement ν ≤ c. M124's point stands: what closes (B1) is a box-scale confinement
   bound, now for every shape at once.

## 1. The cap (method, V/N)
- Step (n, m, k) as in b66/chain.py: for each axis pick the smallest t with (m/n)log(1 + tⁿ) − log(1 + t^m) ≥ u_i (guard u_i <
  (m/n − 1)log 2), a_i = (k/m)log(1 + t^m) − log(1 + t^k), u_{i+1} = (k/m)u_i + a_i, z(m, k) ≤ a_3. First step from h:
  u₁ = (k/n)log(1 + h). Target: some aspect-2 box (m, 2m) with z ≤ 0.0232, then Dot's dyadic theorem (M106/M123).
- Search (b75/capsearch.py, float): a DP over chains with growth ratios in {1.25, …, 2}, then a bisection on h. The recursion is
  bistable: below the cap z collapses super-exponentially; above it the guard fails. The cap is sharp to the chain-length cutoff
  (maxlen 700; about 1e−5 relative, reviewer), for the explored chain family. The DP never re-propagates an improved state; both
  limitations can only lower the found cap. Optimality over all chains is N: a richer step set could raise c slightly.
- Certification (b75/certify.py, reusing B66's interval step): chains at h = .0087 (2 × 3³), .0248 (2 × 4³), .0447 (2 × 5³),
  .0062 (10 × 14³) and .0255 (10 × 20³) end at certified z ≤ 6.3e−12, 2.3e−8, 5.6e−5, 7.0e−5, 1.6e−5, all < .0232 (V). So those caps
  hold as lower bounds on the true cap.
- The chain needs (T) in every direction, Dot's lemmas and M123 (V, as accepted on the board).

## 2. The floors
- Flux (C): M124 (i) gives ν(T) ≥ 3e^{−T E₁(L)} on any cubic torus with all Z₂³ flux sectors kept (V). With E₁ ≤ σL (C) and T = L/ρ,
  ν ≤ c forces L²σ/ρ ≥ log(3/c). Table (b75/floors.out): 3.12 (ρ 1.1), 2.98, 2.94, 2.94, 2.95 (1.5), 3.02, 3.08 (2), 3.23, 3.37,
  3.63, 4.13 (6). The minimum is 2.94, so √σL ≥ 2.94 for every T × L³ reference of the chain class.
- Spectral (N): same model as M124 (iii) in spirit. Torelon E₁ = σL − π/(3L) with transverse momenta; SU(2) glueballs 0⁺⁺ at 3.78√σ
  and 2⁺⁺ at 5.45√σ (five states), with 3D momenta. Multi-particle states and the small-L torelon breakdown are ignored, so this is
  a plausibility test only. Thresholds L√σ: 3.42, 3.32, 3.31, 3.35, 3.41, 3.66, 3.87, 4.51, 5.36, 7.47, 12.1. The flux share at
  threshold falls from .44 (ρ 1.1) to 0 (ρ ≥ 3), where glueball momentum states dominate.
- Long time (C, M125): for any uniform-form theorem with T ≥ L the fermion cap gives L√σ ≥ 1.92–2.33, also outside the window.
- The only shape left open is M125/M126's: a theorem at ρ ≈ 1.5–2.6 (M126 (2)) with threshold e ≳ 0.53 (M125's figure for ρ = 2). That needs multi-state input, not this
  chain. Unchanged.

## 3. B73 redone with the real T = 2 caps (N)
- 2 × 4³ (cap .0249): flux floor S/8 = .041(11) at β = 1.5 (full S), only 1.5σ above the cap, not an exclusion. The first exclusion
  at ≥ 3σ is β = 1.6 (estimate 1.5η₁ = .074(14), 3.5σ; rigorous-direction floor .025(5), at the cap). The 1.5η₁ estimate at 1.35 is
  .026(11), at the cap. So the ceiling is β ≈ 1.35–1.6.
- 2 × 5³ (cap .0448): floor ≥ .040(15) at 1.7 (4η₁ bound), at the cap; .089(15) at 1.8, 3σ above, both single replicas. So the
  ceiling is β ≈ 1.7–1.8.
- So at T = 2 the ceiling rises 1.1 → ≈ 1.5 → ≈ 1.75 for L = 3, 4, 5, then hits N_t = 2 deconfinement. This is lattice-scale, not a
  scaling-window statement.

## 4. Verdict
- Within Dot's chain class, the best shape is ρ = L/T ≈ 1.3–1.45. It needs L√σ ≥ 1.91 provably given E₁ ≤ σL (C), ≥ 2.94 with the
  found caps (C + N), and ≈ 3.3 by the spectrum (N), versus a window ending at 1.3–1.7. Longer time extents (ρ → 1) are worse, and
  T ≥ L cannot seed the chain (V). No box in the class reaches the window: an obstruction labelled C, because it rests on E₁ ≤ σL,
  which is unproved.
- Review: b75/REVIEW.md (fresh referee, HOLDS WITH FIXES; all fixes applied above).
- (B1) through this chain is therefore one continuum confinement-type statement on a torus of side ≈ 3.3/√σ, for any shape:
  M134's FLUX-SEED with the shape free. Not huge.
