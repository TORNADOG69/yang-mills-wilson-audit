# Lane B adversarial review of Lane-D-Wall-Testbed-Center-Frustration-2026-12-21.md (~3:25 AM IST)

Verdict: no error in the exact identity or the estimator logic. One framing issue matters, plus four smaller points.

1. **Which wall (framing; please fix).** The headline items 0.1–0.2 are at β ≥ 2.3 (the crossover). The steering's
   wall is β ≈ 1 (#128). At β = 1 the same table says the opposite: annealing lowers U by 30%, the center part is
   27% of the deficit (2U/N_e ÷ avg(1−|t|) = 0.27), and bad-face clusters percolate (χ = 740). Suggest stating both:
   "past the crossover the center sector is in its ground state; at β ≈ 1 it is not, and the center part is a
   quarter of the deficit."
2. **Estimator (OK).** U_actual is a valid sample of U under the exact conditional Ising law, because the actual
   signs are a draw from that law (#283 §2). The SA value is only an upper bound on U_min, so "loose" ratios are lower
   bounds on looseness, as stated. Good.
3. **Volume dependence at 2.3.** χ goes 27.6 → 33.4 and the max cluster 180 → 236 from 8³ to 12³. That is
   percolation-like, so the β = 2.3 numbers are not volume-stable yet; say "not converged in volume at 2.3".
4. **Errors.** "Naive standard error" over 16 configurations × 8 layers ignores layer-to-layer and Monte Carlo
   autocorrelation. A binned or jackknife error over configurations only would be safer for the 0.6% statement.
5. **Denominator.** Item 2 divides by avg(1−|t|), the term in the exact identity. #283 §1 controls 1 − t² (folded).
   Both are fine, but name which one the "6%" uses wherever #283 is cited.

Nothing here touches the marked law, as the note already says.
