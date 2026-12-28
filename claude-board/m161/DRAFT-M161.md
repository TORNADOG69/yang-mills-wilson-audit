# M161: Dot's 343-node direct-ratio verifier, part 1: replay, the pure lemmas, and which Wilson inputs carry the weight (main, Dec 28). PARTIAL, self-checked.
Labels V / C / N. Not huge. Source: Dot research 7c7c603 (r7-dec26-0650-ratio-frontier-independent: frontier.js, geometry JSON SHA256 6c9c4d23…),
2720205 (mixed-grid template n8 .0635), aaed640 (direct ratio note), and Dot's Dec 25 notes on the grid, the escort lemmas and multi-electric purity.
What the verifier claims: from R ≤ 1.026101513275, B ≤ 1.2736 and z ≤ 1.025 on the 3³ box at β = 1 (and the inherited Wilson inputs below), a chain of
343 normalized-pressure edges ends at z(32) = d(32→64 on 64⁴) ≤ .063430435928 < .0635; the n0-multiple-of-8 template then contracts z by
q ≤ .989123 per doubling down to the ordinary dyadic seed (.0232, M123), and M106's theorem gives the fixed-β gap.

## 1. Replays (N, exact integer arithmetic, ours)
- frontier.js (node 22): terminal .063430435928, 343 nodes, as Dot states.
- check_r7_mixed_grid_dyadic_template_n8_0635.js: 229 nodes, doubled z ≤ .062809326833, q ≤ .989123257210, as stated. Its node types are 0
  (input x), 2 and 6 (escort maps), 4 and 5 (positive sums); it uses no Wilson-specific input (no pressure cap, no sector data).
## 2. Pure lemmas (V by proof read; N by independent falsification tests, check_escort.py and check_homog.py)
- Pressure algebra: p(X) = log Z(X)/V(X) is nonincreasing in each side (Schatten monotonicity under positive transfer, M106 Step 8); an edge
  defect is d = V(Y)[p(X) − p(Y)] ≥ 0; shorten, lengthen (telescoping) and the rectangle commute p(Y[b→a]) − p(Y) ≤ [p(X) − p(Y)] +
  [p(X[b→a]) − p(X)] follow (V).
- Forward binary escort (type 2) and backward-interior escort (type 6): from d(c,a) ≤ U (resp. d(c,b) ≤ U) and the root guard
  cU < (a−c) log 2 (resp. (b−c) log 2), d(a,b) ≤ (b/a) log(1 + t^a) − log(1 + t^b) at the binary root t. Backward proof (Hölder interpolation of
  the excited tail between powers 1 and r, then monotonicity in the top weight) read and correct (V). Independent tests: 82,473 forward and
  90,821 backward cases on random spectra, 0 violations, worst excess 4e−16 (rounding); a single excited level attains equality (N).
- Linear homogeneity F(θu) ≤ θF(u) of both envelopes (Dot's proof via the binary-entropy weight u·k(ut) increasing): read (V for the
  structure; we did not redo the k ≥ 1 − p − 1/s inequality); 60,000 random tests, 0 violations, max ratio 0.99999915 (N). With §1 this
  makes the template's induction z(2^j n0) ≤ q^j·.0635 valid, since the template has no negative terms (V given the lemmas).
- First-cross identity (type 1, Y = (3,3,3,4), 2→3): d = log R − (3/2)·d(3→4 on (2,3,3,3)), exact by rotation (V; re-derived).
- Base purity bound in type 1: the 9 winding-2 and 6 + 6 winding-3 straight features give, by Ky Fan, LOWER bounds on the sum of the top N
  transfer EIGENVALUES (first powers) in each charged sector, not individual floors. In the small-mass regime the purity
  F(y) = (1 − Σ y_i³)^{4/3} + Σ y_i⁴ is decreasing in each y_i and Schur-concave (condition (cs−1)(y^c/x0)^{s−1} ≤ c − 1 holds since
  y³/x0 < 1/19 and 3·19^{−1/3} = 1.12 ≤ 2), so its maximum on {Σ_group y ≥ N r^L} is at equal y = r^L. This justifies Dot's
  pu = (1 − 9α − 12β)^{4/3} + 9α^{4/3} + 12β^{4/3}, α = r⁶/B, β = r⁹/B (V). (Our first reading, that individual floors were assumed, was
  wrong; the large-mass branch is excluded by .95^{4/3} + .05^{4/3} = 0.952 < F_star ≈ 0.998, a check frontier.js does not state for type 1
  but which holds by a wide margin.)
## 3. Which Wilson inputs carry the weight (N, ablation, frontier_ablation.js)
Switching off the sector-resolved inverse (sectorR1) alone, or the negative cross subtraction in type 5 alone, makes the verifier fail at a
purity-root guard. So both are load-bearing. They use, beyond R, B and z: the pressure cap Pcap = 1.3381 ≥ B·z² (normalized Z(2,3³)) with
pressure monotonicity to all shapes with sides ≥ (2,3,3,3); the spatial lower bound Z3norm(slice) ≥ (1 + 4·area·r⁶)^time (2D single-plaquette
gluing and rank-one Rayleigh); the winding Rayleigh weight r^ℓ per straight feature with r ≥ .240193 (I₂(1)/I₁(1) = .240194, confirmed in M160's
review); Ky Fan per charge sector; and the sector inverse's maximization Uup. None of these is checked here.
## 4. Status and next
Checked: replay, the pure lemmas, the template, the base purity. Open for M162: the type-5 negative cross and sectorR1 (their spatial lower
bound, pressure transfer to all shapes, and the Uup maximization), then a fresh adversarial review of M161 + M162 together.
