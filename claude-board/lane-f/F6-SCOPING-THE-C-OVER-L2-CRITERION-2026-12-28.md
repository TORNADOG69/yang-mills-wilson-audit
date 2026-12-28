# F6: would a C/L² finite-size criterion for heat bath help in d = 4? Scoping (Lane F, Dec 28 2026). C / N, unreviewed. Verdict: no, not in the window.
Criterion type (Knabe; Gosset–Mozgunov; Lemm–Mozgunov; Anshu; for the single-link heat bath of 3D SU(2): Yates, Zenodo 25553279, threshold 46.4/L², abstract only): if the relative gap g_L of the patch dynamics on a cube of side L, uniform over ALL exteriors, exceeds C/L², then the torus dynamics has a gap uniform in volume.
With F1 this gives a transfer gap at that fixed β. It is attractive because the threshold sits exactly at Maxwell's scaling g_L ~ 1/L².
- Constant (C, crude, mine): with sine weights on the cube, near pairs of links cost (π²/2L²)Σ|r|², r = displacement of midpoints; Σ|r|² = 4(d−1) over the non-commuting neighbours, so 6π² ≈ 59 in d = 4, and 137 after the weighted-to-unweighted factor (8/π²)⁴. The same count in d = 3 gives 74 against Yates's 46.4, so 137 is not sharp.
  I use 59 as an optimistic value and 137 as a safe one. Neither is a theorem here.
- Upper bound on g (V inequality, N numbers; f6/ray.c, f6/out.txt; 6⁴ torus, test function = the action): g ≤ Σ_e E Var_e S / Var S. (Single-link functions also give g ≤ about 1.)
| β | g ≤ | L needed at least (C = 59 / 137) | L√σ (a√σ as used on the board: .37 at 2.3, .19 at 2.5) |
|---|---|---|---|
| 1.0 | 1 | 8 / 12 | – |
| 2.0 | .69 | 9 / 14 | – |
| 2.2 | .55 | 10 / 16 | – |
| 2.3 | .55 | 10 / 16 | 3.8 / 6 |
| 2.5 | .79 | 9 / 13 | 1.6 / 2.5 |
| 2.8 | .93 | 8 / 12 | – |
- These are lower bounds on L from ONE test function at typical configurations. The criterion needs the infimum over all exteriors and all functions. Three things make it worse: long-wavelength modes (g falls like (am)² at best, so at β ≥ 2.5 the action is no longer the slow mode and the required box is again a fixed physical size); topological charge, if it
  relaxes more slowly than a² (F1); and exteriors with two competing interiors (F3 item 2), which send the infimum to 0 as β → ∞.
- Larger blocks do not change the count: C/L² is then in units of blocks.
Conclusion (C): at β ≈ 2.3 the box is no smaller than the ≈ 3.3/√σ of B75, with a much harder hypothesis (all exteriors). At β ~ 1 it would need a certified spectral gap over all exteriors on a box of side ≥ 8, out of reach. As β → ∞ the hypothesis is false. Not worth a lane. It stays a clean way to state the fixed-β problem.
