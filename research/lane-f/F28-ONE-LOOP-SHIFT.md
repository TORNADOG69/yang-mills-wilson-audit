# F28. The first SU(2)-specific number: the one-loop shift of the coarse stiffness (IN PROGRESS)
Lane F, Dec 30 2026. For F26's map. Status: numbers N (evidence only, not refereed); the proof with a sharp error is NOT written.
## 1. What is computed
S_eff'' at V = 1 should be beta K_1 + C_1(L, kappa) + o(1) (C, part (a) below). C_1 is the second derivative of (1/2) log det of the second variation of the action at the classical minimiser, for a wave V = exp(eps cos(2 pi x_2/NC) T_3) on links in direction 1. The minimiser is abelian and odd in eps.
Tree gauge: no ghost term, flat measure at this order. Neutral fluctuations give the U(1) answer, the two charged ones the extra SU(2) part. "Shift of beta" = second derivative divided by the classical one.
Known value to compare with (C): the running of beta between scales 1 and L is -(11/(3 pi^2)) log L = -.3715 log L for SU(2). For U(1) no growth.
## 2. Results (f28/out.txt; kappa = 20, eps = .03, Bloch momenta 4 in direction 1, 2 in directions 3, 4)
| NC (wavelength in cells) | L | U(1) shift | charged part | SU(2) total |
|---|---|---|---|---|
| 4 | 2 | -.2142 | -.5950 | -.8091 |
| 4 | 3 | -.2254 | -.6936 | -.9190 |
| 4 | 4 | -.2295 | -.7736 | -1.0031 |
| 8 | 2 | -.2347 | -.5405 | -.7752 |
| 8 | 3 | -.2397 | -.6235 | -.8632 |
| 2 | 2, 3, 4, 5 | -.174, -.194, -.205, -.226 | -.695, -.798, -1.004, -1.128 | -.869, -.991, -1.209, -1.354 |
**Reading.** SU(2)'s shift is negative and keeps growing with L, U(1)'s settles at long wavelength. Slope of the charged part against log L: .24 and .28 (NC = 4, L = 2 to 3 to 4), .20 (NC = 8, L = 2 to 3), against .3715 expected for large L.
Sign and trend are as expected; **the value .3715 is not confirmed**: blocks are too small, and NC = 2 (shortest wave) has corrections growing with L.
## 3. Checks and pitfalls
- f28/check.py: both quadratic forms agree with brute-force second differences of the exact SU(2) action, to 9 or 10 digits (L = 2, plaquette angle .11, periodic; Bloch phases not covered).
- eps = .02 and .05 agree (first version of the code, L = 2).
- With only 2 Bloch momenta in direction 1 the wave feels the torus holonomy and the shift is wrong at long wavelength (-.478 instead of -.775 at NC = 8, L = 2). 4 and 6 momenta agree to .002.
- kappa = 1 hides the effect (noise dominates the stiffness).
- Even L: the root is off centre.
## 4. Exact next steps
1. L = 5, 6 at NC = 4 (about 15 minutes and 1 GB each with dense algebra; split by Bloch momentum and save each), then fit A + s log L + B/L^2. Better: write the second-order perturbation sum in momentum space.
2. Referee for sections 1 to 3.
3. Part (a), the proof: repeat F27's integration by parts once, inserting the cubic and quartic terms of H and the quadratic terms of f. Orders beta^(1/2) vanish at V = 1 (odd moments). Target: S'' = beta K_1 + C_1 + O(beta^(-1/2)(L/kappa)^a log^a beta).
4. The growth of C_1 for all L (analytic): compare with the known background-field calculation; the infrared is cut off by the pin at scale L.
Not a gap: one step, weak coupling. It is the first quantity in F20 to F28 that differs between SU(2) and U(1).
