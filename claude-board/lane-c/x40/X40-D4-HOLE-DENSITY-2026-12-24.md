# X40: d = 4 large-field (hole) block density at blocking factor 2, for (HYB)'s fine-step side (Lane C, Dec 24)

Script x40_holes_d4.py (vectorised checkerboard SU(2) heat bath, L = 8, 150 + 30×10 sweeps; ⟨½tr U_p⟩ = 0.6032 at β = 2.3, matching the literature value ≈ 0.602). Hole = 2⁴ block touched
by a plaquette with ½tr U_p < c (block-plus-corridor, as in X37). Threshold 1/(2d) = 1/8 on the CONDITIONAL density (M66). Label N. Not huge.

| β | 2.3 | 2.5 | 3.0 | 4.0 | 4.5 | 5.0 | 6.0 | 10 |
|---|---|---|---|---|---|---|---|---|
| ⟨½tr U_p⟩ | 0.603 | 0.652 | 0.723 | 0.799 | 0.823 | 0.843 | 0.870 | 0.923 |
| p (c = 0) | 1.000 | 0.998 | 0.845 | 0.198 | 0.068 | 0.027 | 0.003 | 0.000 |
| P(nbr hole given hole), c = 0 | 1.000 | 0.998 | 0.855 | 0.309 | 0.218 | 0.169 | 0.100 | — |
| p (c = 0.25) | 1.000 | 1.000 | 0.999 | 0.808 | 0.573 | 0.318 | 0.070 | 0.000 |

- In the scaling window (β 2.3–2.8) EVERY 2⁴ block is a hole, even with the most lenient c = 0. The conditional density drops below 1/8 only between β = 5 and 6.
- So in d = 4 (HYB)'s split scale j* must sit at β ≈ 5.5 or above: the window side must supply uniform fiber mixing at frustrated/large-field V for every step with β ≲ 5.5,
  i.e. far beyond the scaling window, at couplings where the SU(2) frustrated fiber may already be ordering (X38's d = 3 onset ~β₃ 10–12; the d = 4 onset is the open number).
- Consistent so far: Lane B's 4D SU(2) non-center flux-π fiber at β 4 and 6 shows no slow decay (05:38 entry). The center-valued 4D test (exact SO(3), M89 (d2)) is Lane D's;
  if the center-valued 4D fiber orders below β ≈ 5.5, (HYB) has no overlap in d = 4 and the route needs a different split.
