# REVIEW-M158 (fresh adversarial review, Dec 27). Overall: HOLD WITH FIXES (conclusion right, weaker than the title)

## §1 't Hooft duality: FIX (wrong twists)
- Electric flux is the Z₂ Fourier dual of the TEMPORAL twists k ∈ (Z₂)³ (planes 0i), at fixed magnetic (spatial) twist m:
  Z(e,m) = 2^{−3} Σ_k (−1)^{e·k} Z[k,m] = Tr_{H_m, e} T^t ≥ 0. The note sums over spatial m, which are magnetic flux, with
  e·m mixing a 6-vector and a 3-vector. With the fix the equivalence holds: since Z(e) ≥ 0, Z[k]/Z → 1 for all temporal k ⇔
  Z(e)/Z(0) → 0 for e ≠ 0. On an isotropic 4-torus hypercubic symmetry makes "all six twists" equivalent to "all spatial twists",
  so (Z) as defined is the 't Hooft confinement criterion (F_e → ∞). Then V as a standard identity ('t Hooft 1979).
- "Local gauge-invariant sources live in e = 0": OK. "Twisted ratios put no constraint on the e = 0 spectrum beyond Z₀": heuristic.
  Magnetic twists compare the e = 0 sector of H_m with that of H_0. Label C, not V.
- Useful sanity check to add: the U(1) Coulomb phase does NOT satisfy (Z), since Z(e,m)/Z(0,0) → O(1) constants. So (Z) excludes
  the F1/F2 falsifiers of M157, and a pure-gauge counterexample would need a confining theory with a gapless e = 0 channel.

## §2 product counterexample
- Strong-coupling SU(2): area law and gap (Osterwalder–Seiler 1978); Z_m/Z → 1 with deviation ~ L² e^{−σL²}-type from wrapping
  polymers (cluster expansion). OK (C).
- Twists act on gauge links only, so (Z) passes to the product unchanged. OK (V).
- XY Goldstone: FIX the label. Fröhlich–Simon–Spencer (CMP 50, 1976) gives long-range order in d ≥ 3. A Bogoliubov/Ward-type
  inequality gives a transverse SPIN susceptibility ≳ M²/p². But the source is the bond-energy operator, and a power-law lower
  bound for its connected correlations (two-Goldstone continuum) is spin-wave heuristics, not proved as far as I know. "Massless
  spectrum near p = 0" for this channel is C (heuristic), not C (theorem).
- Better fix (makes §2 V): replace XY by a massless Gaussian lattice field φ (zero mode quotiented out; the source sees only
  differences). Take the source S = cos(φ_{x+e1+e2} − φ_x) − cos(φ_{x+e1−e2} − φ_x). It is bounded, local, has positive transfer,
  is odd under x1-reflection and even under time reflection. Then exactly
  Cov(cos A, cos B) = e^{−(σ_A²+σ_B²)/2}(cosh Cov(A,B) − 1) with Cov(A,B) ~ |x|^{−4}. The connected correlation decays as a power
  (|x|^{−8} order; check that the odd combination does not cancel the leading term, or use a single bond if parity is not needed).
  The spectral measure then has mass near E = 0, and LB fails rigorously.
- Admissibility FIX: cos(θ_x − θ_{x+ê}) is EVEN under coordinate-one reflection, while the registered shear is odd (M156 §3). So
  "reflection-compatible like the registered shear" is false as written. Use the off-diagonal combination above (≈ −2∂1θ∂2θ), or
  drop the claim.
- Low-momentum channel: the cross terms vanish by independence, so F = F_gauge + F_matter, and F_gauge decays exponentially. The
  ratio → 1 and LB fails. OK (C with XY; V with the Gaussian fix). Fine whether LB is read in lattice units or in ordered limits
  (fixed-β gauge factor: gap → ∞ in physical units; matter: massless free limit).

## Strength of conclusion: FIX the title
- It refutes only the over-general statement "(Z) ⇒ LB for every gauge theory, matter allowed", which is close to a straw man:
  any decoupled massless matter does it. Retitle along the lines of "(Z) alone, plus generic structure, cannot give LB; any proof
  must use the absence of matter, i.e. a pure-gauge spectral input". §3 already says this. OK.
- §3 "(Z) is the flux share of (B1_mix), M121/X66": not re-checked (cited).
