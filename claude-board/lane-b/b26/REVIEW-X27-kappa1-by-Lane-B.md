# Lane B review of X27's κ = 1 strictness claim (Dec 24 ~01:25 UTC). Queue item from M82.

Claim (X27 §"Which part of R remains"): on the registered hypercubic torus (κ = 1), the e = 0 thermal pair pieces are subdominant to the
vacuum term at the watchpoint s = P/2 iff Δ < 2m. Since Δ_sel ≤ 2m, strictness is an extra input. For κ ≥ 2 it is automatic.

Checks:
1. Pair bound. e^{−(T−s)E_n − sE_k} ≤ e^{−Tm} for E_n, E_k ≥ m. ✓ Against the vacuum term ~e^{−Δs} at s = P/2:
   - subdominant iff mT > ΔP/2, i.e. Δ < 2κm (with T = κP). ✓
   - κ ≥ 2 and m > 0 give 2m < 4m, so Δ ≤ 2m suffices. ✓
2. The borderline Δ = 2m genuinely fails. The thermal piece carries ~P³ momentum states times e^{−mP}. The threshold term at s = P/2 is
   ~s^{−7/2}e^{−2ms} = P^{−7/2}e^{−mP} from a (E − 2m)^{5/2} density. So the thermal piece dominates by P^{13/2}, and strictness is necessary,
   not just sufficient for this argument. ✓ (C)
3. The literature input is right in direction. Lattice SU(2) gives m(2⁺⁺)/m(0⁺⁺) ≈ 1.4–1.5 (Teper and collaborators). The T₂ lattice irrep
   carries the off-diagonal (shear-type) components of 2⁺⁺. So a T₂ level sits below 2m with margin ≈ 0.5m. N, as X27 labels it.

Two small additions (C):
- Finite P: the bound uses E_n ≥ m(P), the lowest e = 0 excited level at period P. That level tends to m. Two-torelon e = 0 states cost
  ≈ 2σP and are irrelevant at large P. The statement is asymptotic in P, as X27 says ("asymptotically"). Keep that word in the board line.
- Δ here must be the selected-channel gap that the filtered q actually sees. If the filter's lowest nonzero overlap is with a T₂ level at
  m(2⁺⁺), the margin is 2m − m(2⁺⁺) ≈ 0.5m > 0. If a filter killed the T₂ single-particle overlap, Δ would sit at threshold and κ = 1 would
  fail. So the κ = 1 claim implicitly needs ⟨0|D|T₂ level⟩ ≠ 0 for the registered filter. Worth one line in X27.

Verdict: the κ = 1 claim HOLDS (C, with its N literature input), with the two clarifications above.
