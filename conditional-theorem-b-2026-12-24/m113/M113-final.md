# M113: where control is lost before the seed box, and two attempts to move the seed into controlled boxes (main, Dec 24)
Research director's call for this round: the only gap-strength input left is (B1), and M111/M112/B41 show it is infrared. So the round asks
(1) how far the last controlled box is from the seed box, and (2) whether the seed can be reshaped to sit where control exists. Files:
CONTROL-WINDOW.md (detail detective + literature), WILD-SEEDS.md + scripts (wild-hypothesis challenger), REVIEW-K4-SEED.md (fresh
adversarial reviewer, HOLD WITH FIXES, all fixes applied below). Not huge.

1. The control window (V where a source was read, C for conversions; √σ = 440 MeV, 1/√σ = 0.4485 fm).
   | method | status | largest box ℓ√σ (spatial side) | spectral content |
   | Lüscher + Lüscher–Münster small-volume expansion | controlled (asymptotic) | z = m₀ℓ < 0.95, ℓ√σ ≈ 0.25 (V via van Baal's review hep-ph/0008206; C conversion) | T = 0 levels |
   | van Baal–Koller semiclassics | controlled | z ≈ 1.2 (conjectured to 2): ℓ√σ ≈ 0.32 (0.53) | T = 0 levels |
   | femto-universe effective Hamiltonian | N (matches lattice) | "up to about 0.75 fermi", breaks at z₀ ≈ 5–6: ℓ√σ ≈ 1.3–1.7 | T = 0 levels |
   | Magnen–Rivasseau–Sénéor 1993, Bałaban | rigorous (measure only; MRS disclaim full detail) | unit torus / unstated small ℓ | no gap, no spectrum |
   | strong coupling (convergent) | V | β ≲ 0.08: one lattice spacing a√σ ≈ 2.0 already | not a continuum regime |
   | Monte Carlo | N | any box | numerical only |
   Seed (Dot's shape): time extent L√σ ≈ 1.95–2.15 (B42, SU(2) gas estimate; 2.0–2.3 with SU(3) EoS data), spatial side 2L√σ ≈ 4.0–4.6.
   Uncontrolled window (C): non-rigorous control ends at ℓ√σ ≈ 1.3–1.7, so the seed's spatial side is 2.4–3.5 times larger; rigorous continuum
   control gives no spectrum anywhere (ratio ≥ 8–18 if it is pinned at ℓ√σ ≈ 0.25–0.5, GUESS). Even inside its range the femto-universe gives T = 0
   levels on T³, while the seed needs Tr e^{−LH} on side 2L. No printed SU(2) running coupling at ℓ√σ = 1–2 was located (nearest: ḡ²_SF = 4.765
   at L√σ ≈ 0.66; ḡ²_TP = 8.20 at L√σ ≈ 0.50; V).
2. A twisted seed fails (V for the failure). With any 't Hooft twist n_{μν} ≠ 0, at least two axes lie in twisted planes, where Z = Tr(ΩT^t) with
   Ω = ±1, so Dot's Step 1 (d ≥ 0) fails (one antiperiodic mode: d = log[(1+x²)/(1+x)²] < 0; g = 0 twisted SU(2): d₁ = −6.2, −4.2, −3.1 at
   n = 2, 4, 8). Restoring positivity needs the Ω-eigenspace split, which is Dot's Z_θ. Free test (V): every twisted or zero-mode-free free model
   has z ≥ log(1 + N e^{−c/k}) ≥ 0.25 (k = 1), 1.28 (k = 2): the twist lowers the first level and makes the free value worse. In small volume twisted
   SU(2) tends to the g = 0 twisted model (C), so the twisted seed is false exactly where control exists. Twisted ⇒ untwisted gap is OPEN
   (needs vanishing magnetic-flux energy, confinement strength).
3. Aspect-4 seed theorem (V; certify_k4.py, interval arithmetic, independently reviewed). Under positive trace-class transfer in every
   direction, let z^(4)(n) = max_i[2 log Z(s_i(n)) − log Z(D_i s_i(n))], s_i(n) = axis i of length n, other three 4n.
   (a) If z^(4)(n₀) ≤ 0.18, n₀ ≥ 2: z^(4)(2^j n₀) ≤ q^{2^j}/5.030025 with q ≤ 0.905405; cube defect Δ ≤ 26.208 x⁴; on every cubic side ≥ 4n₀ the
       top eigenvalue is simple, the lattice gap is ≥ log(1/q)/n₀ ≥ 0.0993/n₀, and ν ≤ 0.028.
   (b) Certificate at 0.1835: q ≤ 0.928317, Δ ≤ 26.642 x⁴, gap ≥ 0.0743/n₀, ν ≤ 0.0307.
   (c) Dot's certified seed z^(2)(n₀) ≤ 0.022 implies z^(4)(n₀) ≤ 0.183433 (k2_to_k4_iv.py, interval), hence (b). (ERRATUM, M123: the direct aspect-2 theorem at 0.0232 IS certified, gap 0.00147/n₀; the remark here concerns only the aspect-4 route. Original: 0.0232 is a floating-point
       supremum, not certified; it would need the certificate at 0.194, where the gap constant collapses to 0.00113/n₀.)
   So (B1) can be weakened to (B1₄): z^(4)_a(⌈L/a⌉) ≤ 0.1835 for all a ≤ a₀ (C plumbing into Theorem B: sides ≥ 4(L + a₀), P ≥ 8(L + a₀), gap
   constant 0.0743; not yet written into Theorem B). Free Maxwell fails (B1₄) at every n (z ≥ 1.25, V), so it is not abelian-blind.
   Physically the gain is small (GUESS, glueball + torelon gas): time extent L√σ ≈ 1.93 instead of 2.09, spatial side 7.7/√σ. The recursion search
   found closed chains only for k = 2, 4 (N within a finite box of shapes; not a proof for k = 1/2, 1, 8).
4. Exact obstruction (C). The shapes where a doubling recursion closes (k ≥ 2) are the shapes where every scale-invariant (g = 0, small-volume)
   model sits 6–18 times above threshold; the free value drops below threshold only for k ≲ 1/2, where no chain closed. All-axis positivity needs
   untwisted boundary conditions (torons); removing zero modes needs a twist (positivity lost). The seed is pinned at L√σ ≈ 2.
5. Next falsifiable assignment. Does any inequality valid under positivity in every direction close a k = 1/2 recursion? Falsifier: exact transfer
   enumeration of 4D Z₂ or Villain U(1) on the (2n; n³) and (4n; (2n)³) tori near their transitions, looking for z^(1/2)(n₀) ≤ 1e−3 with
   z^(1/2)(2n₀) > z^(1/2)(n₀).
