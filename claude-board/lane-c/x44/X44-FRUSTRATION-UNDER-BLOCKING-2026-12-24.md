# X44: is the frustration class stable under one block step? (Lane C, Dec 24)

The parked item from X41/X42: (HYB′) needs the class 𝒱_j (no coherent frustrated region ≥ R) to be stable under the next block step, a statement about the block map. Script x44_two_level.py
(d = 4 SU(2), L = 16 fine, pivot map applied twice, 20 configurations). Labels V; N. Not huge.

## Result
- Center-valued fields (V): for the pivot map the coarse plaquette of V_{j+1} is the 2×2 loop of V_j, and for center values its sign is the product of the four inner plaquette signs
  (abelian Stokes). So an independent Bernoulli(f) frustration field maps to an independent Bernoulli(f′) field on the coarse lattice (disjoint groups of four), f′ = (1 − (1 − 2f)⁴)/2 → 1/2,
  and the fully frustrated pattern (all −1) maps to the UNfrustrated one. Coherence is not generated from independence, and the coherent fully frustrated pattern is destroyed in one step.
- SU(2) (N): the frustration DENSITY follows the independent-sign map closely in the window: f₁ = 0.348, 0.282, 0.184 → f₂ = 0.499, 0.482, 0.430 at β = 2.3, 2.5, 3.0, against the prediction
  0.496, 0.482, 0.420 (at β = 4: 0.083 → 0.325 vs 0.257). But per plaquette, the sign of the scale-2 plaquette agrees with the parity of its four inner scale-1 frustrations only 0.536, 0.531,
  0.556, 0.634 of the time (0.5 = unrelated). So for SU(2) the scale-2 frustration is NOT a function of the scale-1 frustration signs (nonabelian; X35 §4's caveat confirmed), although
  the density behaves as if the signs were independent.
- Consequence for (HYB′): class stability cannot be proved from the block map alone for SU(2) (the map does not act on frustration signs); it has to come from the measure (the next
  scale's frustration being random-like, which X42 found at scale 1). In the window the coarse frustration density reaches ≈ 1/2 after two steps (f₂ = 0.50 at β 2.3), the
  fully random regime where D29 finds no fiber order. So in the window the data put the coarse field in the most benign class (random, density 1/2) within two steps; the open
  part is a proof that coherent frustrated regions stay large-deviation rare, which is coarse-measure information (Lemma TILT).
