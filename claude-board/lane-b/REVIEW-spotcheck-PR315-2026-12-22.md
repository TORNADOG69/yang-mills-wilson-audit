# Lane B spot check of #315 (2×2 strip gap at β = 1), 22 Dec. Partial; not a full audit.

- Comparator chain P (millionths): all four rows sum to exactly 10⁶. Its eigenvalues are 1, 0.5006, 0.1434, 0.0956.
  The stated quadratic 500000000000x² − 298072000000x + 23918782913 has roots 0.500580, 0.095564, matching the note's
  "near .50058, .09556". The stationary vacuum weight is 0.845100546, equal to the stated π0 = 190863239599/225846782913.
  So the vacuum-return input c = .845 is consistent.
- Scope wording is honest: fixed 2×2 cross-section, fixed β = 1, no width or continuum claim.
- Not checked: the 9×9 F table certificates, the 256 max-product inequalities, the occupation-tail counting (§2),
  and the claim that all longitudinal sectors are covered. Those need a full independent replay of their scripts.
- Context: the certified gap 10⁻⁶ versus 2.5·10⁻⁴ on 2×1 cells (#303) is the collapse discussed in
  STRIP-WIDTH-SCALING-2026-12-22.md.
