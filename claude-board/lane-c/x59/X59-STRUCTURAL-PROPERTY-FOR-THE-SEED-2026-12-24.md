# X59: is there a structural nonabelian property that gives the seed without brute computation? (Lane C, 24 Dec 2026)
Coordinator assignment (after X58). Test: the property must use nonabelian input and FAIL for U(1). Labels V / C / N / GUESS.

## 1. An exact split of the seed by center flux ('t Hooft duality) (V given the standard lattice twist identity)
Seed torus: time n, spatial cube side 2n (aspect 2), normalized transfer T/λ₀ on the gauge-invariant space with periodic spatial b.c.
That space splits into electric-flux sectors e ∈ Z₂³ under twisted (center-valued) gauge transformations; write w_e = Tr_e (T/λ₀)^n ≥ 0,
so Z = Σ_e w_e = 1 + ν. Inserting the twisted gauge transformation Ω_m (equivalently, a temporal Z₂ twist m ∈ Z₂³ on a stack of (0, j)
plaquettes) gives Z_m = Σ_e (−1)^{e·m} w_e ('t Hooft, NPB 153 (1979) 141; lattice form as in Tomboulis–Yaffe, CMP 100 (1985) 313: C).
Hence (8 terms) w₀ = (1/8)Σ_m Z_m and, exactly,
   ν = ν₀ + ν_flux,   ν₀ := w₀ − 1 (neutral-sector excitations),   ν_flux := Σ_{e≠0} w_e = (1/8) Σ_{m≠0} (Z − Z_m),        (1)
with 0 ≤ Z − Z_m (since |(−1)^{e·m}| ≤ 1, w_e ≥ 0). So if every temporal twist is "cheap", Z_m ≥ (1 − η)Z for all m ≠ 0, then
ν_flux ≤ (7/8)η(1 + ν). Twist insensitivity is the electric-flux / center-vortex free-energy criterion of confinement: a genuinely
nonabelian (center Z₂) property. It FAILS for weak-coupling U(1) (integer electric fluxes cost ~g²k²/ℓ, so flux sectors are nearly
degenerate and twisted partition functions are not ≈ Z) and for small-volume SU(2) (the femto universe: flux sectors split only by
tunnelling, so Z_m ≪ Z for m ≠ 0, η ≈ 1). It holds in the confined large-volume regime.

## 2. Both parts are needed; the flux share is 10–50% (N, crude spectral estimate; see the review fix below)
Spectral-gas estimate on the seed torus (units √σ = 1; single-glueball states 0⁺⁺ at 3.7 and 2⁺⁺ at 5.5 with lattice momenta 2πk/(2L);
Nambu–Goto torelons for the 7 flux sectors):
   L√σ  = 1.6     1.8      2.0      2.2      2.4
   ν₀   = 3.9e−2  1.9e−2   9.8e−3   5.0e−3   2.5e−3
   ν_fl = 2.9e−2  6.8e−3   1.4e−3   2.5e−4   3.9e−5
   z ≲ 2log(1+ν) = 0.131, 0.052, 0.022, 0.010, 0.005
The crossing z = 0.022 at L√σ ≈ 2.0 agrees with D31/B42 (2.0–2.3). est.py as written omits torelon transverse momenta, which undercounts the flux part ~5× (review): with them the crossing moves to
L√σ ≈ 2.09 and the flux share is ≈ 36% (19–47% for m_G = 3.4–4.0√σ). So the flux share at the crossing is ≈ 10–50%, central ≈ 1/3
(N, crude); the crossing stays inside D31/B42's 2.0–2.3. Both pieces are comparable and both are needed: ν₀ needs a neutral-sector
finite-volume glueball bound (m_G·L ≈ 7.4 at the crossing, a value, not a derived requirement) plus a count of momentum states; ν_flux
needs box-scale center-flux confinement. The first is gap-strength (M96 class (b)), the second confinement-strength (C).

## 3. Candidates tested against the requirement (C)
- Reality of SU(2) characters / Dot's real-character rigidity (D34: Tr_χ ≤ Tr_neutral): compares sectors, gives ν_flux ≤ 7·w₀-type
  bounds, never smallness. Fails the requirement (no seed content).
- Small-volume nonabelian zero-mode potential (quartic [A, A]², the femto-universe mechanism; absent for U(1), so it passes the "fails
  for U(1)" test): lifts glueball levels to Eℓ ≈ e_i·(g²)^{1/3} with e_i of order 8–13 (Lüscher 1983; GUESS on exact values), but
  leaves the flux sectors nearly degenerate (η ≈ 1 in (1)), so ν_flux ≈ 7 and z ≈ log 8-scale. Fails the seed.
- Center-vortex free energy (twist insensitivity, §1): nonabelian, fails for U(1), is the right object for ν_flux, but covers ≈ 13% of
  ν at the crossing and is itself unproved at O(1) coupling; note that strong-coupling compact U(1) is confined and twist insensitive too, so
  under the Coulomb-phase rule it passes the abelian test only via U(1)'s weak-coupling phase (Tomboulis's 2007 confinement claim is not accepted; Monte Carlo of vortex
  free energies is evidence only).
- Strong-coupling / character expansion: works only for β ≲ 1.2 (D19) and also holds for strong-coupling U(1) (which is confined and
  gapped there), so it is not nonabelian input. Fails the test.
Verdict: none of the four tested candidates passes (one rule for all: the property must fail in U(1)'s Coulomb phase; strong
coupling is rejected for its range β ≲ 1.2, the vortex criterion because it covers only ν_flux and is unproved). The exact duality (1) is the best structural statement: it shows the seed's content is
(neutral glueball gap at the box scale, the majority) + (center-flux confinement at the box scale, the minority), both gap-strength.
Not huge.

## 4. Next falsifiable step
Measure, on existing β = 2.5–2.7 ensembles if any, the two pieces of (1) separately (temporal twisted Z_m/Z by the standard ratio
method, and ν₀ via the neutral thermal excess); if ν_flux is larger than the spectral-gas 13%, the vortex route becomes the main lever.

## Review (REVIEW.md, ACCEPT WITH FIXES, nothing refuted; applied)
- 1a: the vacuum lies in e = 0 (Perron–Frobenius; Ω_m preserves positive functions), so ν₀ = w₀ − 1 ≥ 0. 1b: twist insensitivity is
  equivalent to small ν_flux up to O(1) factors: a Monte-Carlo-measurable restatement, not a reduction. Identity (1) verified (Ω_m
  commutes with T and the Gauss projector, represents Z₂³; all 8 sectors in Dot's trace; references real).
- 2: U(1) weak coupling and femto-universe statements are C (standard physics); "holds in confined large volume" is C (Monte Carlo only).
- 3: flux share corrected (above). 4: "none of the four tested candidates passes"; "confinement-strength" for the flux piece.
- §4 estimator for ν₀ needs the λ₀ normalization (e.g. ν₀ = w₀ − 1 with w₀ = (1/8)Σ_m Z_m measured by ratio methods relative to a reference
  volume); left for whoever runs it.
