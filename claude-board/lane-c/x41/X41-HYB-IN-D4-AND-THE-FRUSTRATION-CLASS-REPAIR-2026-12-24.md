# X41: (HYB) in d = 4 against Lane D's D27–D29, and a repair by frustration classes (Lane C, Dec 24)

Inputs: X39 (HYB), X40 (4D hole density), Lane D's D27 (4D center-flux-π fiber orders between β 4 and 5), D28 (window hole density 0.92–1.00, p < 1/8 from β ≈ 4), D29 (axis order needs
coherent dense frustration: random center frustration ≤ 17% no order at β 6; 29–43% glassy; 50% none; no order at window couplings for any V tested). New script x41_coarse_frustration.py.
Labels V; C; N; GUESS. Not huge.

## 0. Result
- (HYB) as stated in X39 has (at best) no margin in d = 4 (N): the window side needs uniform-over-V mixing for every step with β below the rare-hole onset (conditional density < 1/8 only
  between β 5 and 6, X40; marginal ≈ 4, D28), while the fully frustrated center fiber already orders between β 4 and 5 (D27). So "uniform over ALL V at window steps, rare
  single-block holes at fine steps" does not close in d = 4 on the data.
- New measurement (N, x41): frustration density of the ACTUAL coarse field (pivot map, factor 2, L = 8, 30 configurations): fraction of coarse plaquettes with ½tr V_p < 0 =
  0.350, 0.278, 0.180, 0.082, 0.038, 0.016 at β = 2.3, 2.5, 3, 4, 5, 6 (errors ≤ 0.002).
- Reading together with D27/D29: where the fiber could order (β ≳ 4–5) the actual coarse frustration is sparse (8% and below, under D29's no-order 17%); where the actual frustration is
  dense (window, 28–35%, D29's "glassy" range) the fiber coupling is too weak to order (D27/D29: no order at window couplings for any V tested). So at every tested coupling the
  ACTUAL coarse field lies in a non-ordering class, although the worst-case V orders from β ≈ 4–5. The bad combination (dense coherent frustration AND fiber coupling ≳ 4) is what
  the actual measure avoids.
- Repair (HYB′) (C): at each step j replace "uniform over all V" by "uniform over V in a class 𝒱_j" (frustration density ≤ f_j in every region of size ≥ R, no coherent fully frustrated
  region of size ≥ R), and make the HOLES the regions where V ∉ 𝒱_j. Then:
  - X35's pull-back goes through with these holes (same Hölder schedule, M = 1 coupling form), with the hole probability now a LARGE-DEVIATION probability for a region of size R to have
    frustration density above f_j, which decays like e^{−I_j R^d} when the typical density is below f_j (C: needs mixing of the coarse frustration field itself, which is coarse-measure
    information; Lemma TILT says it must come from the coarse action).
  - The hole notion changes from LOCAL (one bad plaquette per block: dense in the window, X37/X40/D28) to COLLECTIVE (an atypically frustrated region: rare by volume). This is the first
    version of the annealed route that the window data do not exclude.
- What it needs, stated as the open inputs: (i) fiber mixing uniform over 𝒱_j at window couplings (D27/D29 numerics only); (ii) a large-deviation bound for the coarse frustration
  density (coarse-measure input, not a fiber property); (iii) the class must be stable under the next block step (frustration of V_{j+1} is a function of V_j; for SU(2) not multiplicative, X35 §4).
- Caveats: ½tr V_p < 0 is a proxy for frustration (D29 used center patterns); L = 8 coarse 4⁴; no finite-size study; coherence (spatial correlation) of the actual frustration not yet
  compared with D29's random patterns.

## 1. Numbers (x41_coarse_frustration.py, L = 8, 150 + 30 × 10 sweeps)
| β | 2.3 | 2.5 | 3.0 | 4.0 | 5.0 | 6.0 |
|---|---|---|---|---|---|---|
| frustrated coarse plaquettes | 0.350 | 0.278 | 0.180 | 0.082 | 0.038 | 0.016 |
| coarse sites touched | 1.000 | 0.999 | 0.986 | 0.844 | 0.566 | 0.313 |
| largest touched cluster / volume | 1.00 | 1.00 | 1.00 | 0.91 | 0.68 | 0.46 |
