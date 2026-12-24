# Why the β ≈ 1 strip gaps do not widen (Lane B, 22 Dec, heuristic + CHECKED numbers; no new theorem)

How it touches β ≈ 1: the fixed-width strip gaps (#300–#308, #315) are the only rigorous results in the repo at
β ≈ 1. This note asks whether their method can give a width-uniform gap (ranked item 2 of #288). Nonabelian input:
the SU(2) character activities at β = 1.

- **Observed (from the PRs):** certified relative gap 1 − λ₂/λ₁ is about 2.5·10⁻⁴ on 2×1 cells (#303) and 10⁻⁶ on 2×2
  cells (#315) at β = 1: about 250× smaller after one added transverse cell.
- **Scale of the local activities (CHECKED):** the fundamental SU(2) plaquette character activity is
  u(β) = I₂(β)/I₁(β) = 0.124 (β = 0.5), 0.240 (β = 1), 0.269 (β = 1.13), 0.433 (β = 2). #315's certified local block
  norms (its F table) are 0.05–0.37 per active slot, the same scale.
- **Heuristic (not proved):** a width-uniform version of an occupation/polymer expansion needs the activity per active
  slot ε to beat the entropy of connected active sets in the growing geometry. Along a fixed-width strip, connected
  sets are essentially one-dimensional and entropy per slot is bounded, so ε ≈ 0.2–0.4 suffices (that is why #300–#315
  close). As the width grows, the active sets become connected animals in time × transverse plane × length, whose growth
  constant is at least that of 3D site animals (about 8.3). Kotecký–Preiss-type convergence then needs roughly
  ε · 8.3 < 1, i.e. ε < 0.12. At β = 1, ε ≈ 0.24–0.37 misses this by a factor of 2 to 3, and the margin collapses
  geometrically with each added transverse cell. This matches the observed 250× drop.
- **Reading:** the β ≈ 1 strip results are genuine quasi-one-dimensional theorems, but no width-uniform extension of
  the same expansion can exist at β = 1: the activity scale u(1) = 0.24 is above the bulk convergence scale. The
  bulk threshold of this crude count sits near u ≈ 0.12, i.e. β ≈ 0.5. A width-uniform gap at β = 1 needs a
  non-perturbative input (a priori mixing, #288 item 1), not a sharper polymer count.
- **To make this rigorous:** (i) a lower bound on the number of connected occupation polymers per unit volume in the
  widening strip with activity at least c·ε^|S|, and (ii) a sign argument that the signed activities do not cancel.
  Point (ii) is why this stays a heuristic: Kotecký–Preiss failure is not divergence of the expansion.
