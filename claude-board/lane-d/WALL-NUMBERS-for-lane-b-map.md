# Lane D measured numbers for Lane B's β ≈ 1 wall map (unmarked SU(2) Wilson measure, CHECKED)

Source: draft PR #287, commit edb8d6b. Jackknife errors; slices 8³/12³/16³ (×8). Repo β = standard β.

| quantity | β = 1.0 | β = 2.0 | β = 2.3 | β = 3.0 |
|---|---|---|---|---|
| average plaquette ⟨Re q⟩ | 0.2426 | 0.501 | 0.6009 | 0.723 |
| negative-plaquette fraction | 0.297 | 0.108 | 0.051 | — |
| #283 bad-face density δ | 0.482 | 0.295 | 0.164 | 0.035 |
| U_actual / N_e | 0.1058 | 0.0298 | 0.0114 | 0.0014 |
| U_min / N_e (annealed, upper bound) | 0.0742 | 0.0291 | 0.0114 | 0.0014 |
| center part 2U_min ÷ avg(1−|t|) | 0.27 | 0.13 | 0.061 | 0.010 |
| avg(1−|t|) temporal (exact-identity term) | 0.545 | 0.439 | 0.375 | 0.274 |
| avg(1−t²) temporal (folded, #283 §1) | 0.72 | 0.61 | 0.545 | 0.430 |
| vortex clusters in slices | percolating | percolating | finite (χ ≈ 31) | finite (χ ≈ 5) |
| #284 cone-fill bound / N_e | 7.7–15 (vacuous) | 4.5–8.8 (vacuous) | 2.0–2.8 (vacuous) | 0.27 |
| faces with a spatial plaquette below cos 0.5 (#283 §3 threshold) | — | 0.98 | 0.97 | 0.93 |
| shear-channel (F₁₀·F₂₀+F₁₃·F₂₃) C(1)/C(0), 8³×16, unsmeared | 0.103 | 0.119 | 0.147 | — |

Reading for the map: at β = 1 every large-β simplification of track 1 fails (center part a quarter of the deficit, not
in its ground state, one giant vortex cluster). The center Ising "freezes" and vortex clusters stop percolating only
between β = 2.0 and 2.3, i.e. at the crossover, not at β ≈ 1.
