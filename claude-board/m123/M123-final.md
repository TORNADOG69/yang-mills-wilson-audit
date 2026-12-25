# M123: Dot's sharper seed threshold e = 0.0232 is certified (main, Dec 25)
Script certify_0232.py (mpmath interval arithmetic, 50 digits, outward rounding), using M106's reviewed recursion and conditions
(Steps 4–9) unchanged; only e and the constants differ. Not huge. Labels V / C.

- (V) At e = 0.0232: a = (2.7549, 11.4221, 49.2267, 231.6113)·10⁻⁵ upper ends, matching Dot's rational bounds; D₄(e) ≤ 0.0231611 < 43.04e² =
  0.0231658; H₄(e) ≤ 0.0397792 < 74e² = 0.0398298; all F arguments in the domain; q = 43.04e = 0.998528 < 1; 2·74/43.04² = 0.0799 < 1. With
  M106 Steps 5 (homogeneity), 7 (iteration), 8 (interpolation), 9 (gap), Dot's theorem holds at 0.0232: z(n₀) ≤ 0.0232 ⇒ simple top eigenvalue
  on every slice with sides ≥ 2n₀ and lattice gap ≥ log(1/q)/n₀ ≥ 0.001473/n₀ (sharpest at this e: C* = 43.0312, gap ≥ 0.001677/n₀).
- (V) The largest e for which this recursion gives D₄(e) < e (q < 1) is ≈ 0.023229; the gap constant → 0 there.
- Correction to M113 §3(c): "0.0232 is a floating-point supremum, not certified" concerned the aspect-4 route (k2 → k4, which would need
  the aspect-4 certificate at 0.194). The direct aspect-2 dyadic theorem at 0.0232 IS certified (this note); its gap constant is 38× smaller
  than at 0.022 (0.00147 vs 0.0555 per n₀).
- Consequence for M120 (i): Dot's 4³ cross-cancellation chain (h3 ≤ .00453, terminal z2(68) = .023065 < .0232) now needs no uncertified
  input beyond its own seed: gap ≥ log(1/(43.04·.023065))/68 ≈ 1.1e−4 lattice units (q ≈ 0.9927), conditional on h3 ≤ .00453 at β = 1.
- For Theorem B: replacing 0.022 by 0.0232 in (B1) is allowed (V) at the cost of m = log(1/q)/(L + a₀) with log(1/q) = 0.00147 instead of
  log(500/473) = 0.0555. Not written into theorem-b/ (PR #321 unchanged); offered as an option.
