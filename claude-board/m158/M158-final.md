# M158: twisted ratios plus generic structure cannot give LB; a pure-gauge spectral input is needed (main, Dec 27). Not huge. Labels V / C.
Review: REVIEW-M158.md (fresh adversarial reviewer, HOLD WITH FIXES, applied: temporal twists, a rigorous Gaussian counterexample,
weaker title). LB (M156): a strict fixed-step contraction of the registered reading's low-momentum channel. (Z): Z_m/Z → 1 for every
't Hooft twist m on growing isotropic tori.

## 1. What the twisted ratios measure (V for the duality, C for the reading)
Electric flux is the Z₂ Fourier dual of the TEMPORAL twists (twists in the (0, i) planes): Z_e ∝ Σ_{m temporal} (−1)^{e·m} Z_m, so
Z_m/Z → 1 for all temporal m is equivalent to Z_e/Z_0 → 0 for every e ≠ 0 ('t Hooft's confinement criterion on an isotropic torus).
Every local gauge-invariant source, the registered shear included, lives in e = 0. The twisted ratios compare flux sectors and, heuristically,
constrain the e = 0 spectrum no further than Z_0 itself (C). Sanity check: U(1)'s Coulomb phase fails (Z), so a pure-gauge
counterexample to "(Z) ⇒ LB" would need a confining theory with a gapless e = 0 channel; none is known to us.
## 2. Counterexample with matter (V given the cited strong-coupling facts)
Model: (SU(2) Wilson at small β) ⊗ (massless lattice Gaussian field φ), no interaction. Twists act only on gauge links, so Z_m/Z of the product
equals the gauge factor's, and (Z) holds at small β (strong-coupling cluster expansion; C, cited). Source S = X_gauge + cos(φ_{x+e1+e2} − φ_x)
− cos(φ_{x+e1−e2} − φ_x): bounded, local, depends only on field differences (no zero-mode issue), invariant under gauge transformations,
and odd under coordinate-one reflection like the registered shear (the reflection swaps the two diagonal bonds up to a translation).
Its φ-part connected correlation is exact for a Gaussian: for bond differences A, B, Cov(cos A, cos B) = e^{−(σ_A²+σ_B²)/2}(cosh Cov(A,B) − 1),
with Cov(A,B) ~ r^{−4} in d = 4, so the connected correlation of S decays like a power (leading term ½Σ s_a s_b C_ab² ~ r^{−8}, which the odd
combination does not cancel generically). The zero-momentum time correlation then decays like a power, so no q < 1: LB fails.
## 3. Conclusion (C)
(Z) plus generic positive-transfer structure cannot give LB, because decoupled massless matter leaves (Z) intact and breaks LB. For pure SU(2)
with the registered gauge source the implication is not refuted, but a proof would need, beyond (Z), a pure-gauge spectral input linking
the e = 0 low spectrum to the flux sectors (for instance glueball energies bounded by torelon energies; folklore, no proof known to us).
(Z) remains useful for the seed route's flux share of (B1_mix) (M121, X66), not for LB.
