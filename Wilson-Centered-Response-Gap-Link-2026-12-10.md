# A uniform centered response bound is as strong as a gap

10 December 2026. Abstract operator lemma, a gapless free-field control and a large-coupling one-face scan. This is a statement about which estimates can serve as stepping stones, not a mass-gap result.

## Why this matters for the program

The [rotor note](Wilson-Hamiltonian-Rotor-Centered-Response-2026-12-10.md) and the [deletion bounds](Wilson-Finite-Transfer-Link-Deletion-2026-12-10.md) control the centered one-link response by an excitation energy plus an additive constant, and absorb the constant only by assuming a gap. The lemma below gives the converse direction. A uniform bound on the centered response quotient forces a lower bound on the energy of every low-energy state that the insertion can see. So a volume-uniform one-link response bound cannot be an estimate strictly easier than a gap: up to the visibility factor, it is a gap estimate.

## Lemma

Let G ≥ 0 be self-adjoint with a vacuum Ω, G Ω = 0, and let P_E be the spectral projection of G on (0, E]. Let A be symmetric with P_E-range in its domain, and put

    R_E = sup { |⟨f, A f⟩| / ⟨f, G f⟩ : 0 ≠ f ∈ Ran P_E }.

For every unit f0 ∈ Ran P_E with ε = ⟨f0, G f0⟩ and g = P_E A f0 ≠ 0,

    R_E ≥ ‖P_E A f0‖ / (2 √(E ε)),   equivalently   ε ≥ ‖P_E A f0‖² / (4 E R_E²).

No centering of A is needed for the statement; for a centered insertion such as D_e − b_e it applies as written. Nothing about volume, gauge group or spin cutoff enters.

**Proof.** Put a = ‖g‖², K = ⟨g, G g⟩ ≤ E a, t = ⟨f0, A f0⟩ and s = ⟨g, A g⟩. For real β the vector f = f0 + β g lies in Ran P_E. Since ⟨g, A f0⟩ = ⟨P_E A f0, A f0⟩ = a,

    ⟨f, A f⟩ = t + 2 β a + β² s,
    ⟨f, G f⟩ = ε + 2 β Re⟨f0, G g⟩ + β² K ≤ (√ε + |β| √K)²,

using Cauchy–Schwarz for the positive form G. Take β = ±√(ε/K). The two numerators differ by 4a√(ε/K), so one of them has absolute value at least 2a√(ε/K); that choice has f ≠ 0. Its denominator is at most 4ε. Hence R_E ≥ a/(2√(εK)) ≥ √a/(2√(εE)). ∎

In 3000 random finite models (check script) the ratio of R_E to this bound never fell below 2.001, so the constant 1/2 is probably not sharp. Only the stated constant is proved.

## Consequences

1. **Gap from a response bound, given visibility.** If R_E ≤ C uniformly and every unit low-energy state f0 has ‖P_E A f0‖ ≥ v > 0, then every vacuum-orthogonal state in the window has energy at least v²/(4EC²). The rotor note's direction is R_E ≤ 1 + w/Δ. Together, a uniform response bound and a uniform gap are equivalent up to the visibility constant.
2. **Gapless theories violate it.** Take the free massless lattice scalar on an antiperiodic L³ torus (no zero mode), with A = :π_x²:, the one-site kinetic energy and the closest Gaussian analogue of D_e. With f0 the lowest one-particle state, ε = ω_min ≈ √3 π/L. The three-particle part of P_E A f0 gives a lower bound on the visibility that converges to a positive constant (about 1.69 at E = 9). The lemma then gives R_E ≥ 0.281/√ε, so R_E grows like √L: 0.342, 0.483, 0.682, 0.965, 1.182 at L = 8, 16, 32, 64, 96. With mass 0.5 the same bound saturates near 0.40. So a uniform-in-volume centered one-site response bound genuinely fails in a gapless theory at fixed lattice spacing. The repo's [failure on the full neutral space](Wilson-Hamiltonian-Rotor-Centered-Response-2026-12-10.md) is the ε = 0 case of the same vacuum-mixing mechanism; here the near-vacuum state is a soft particle instead of the vacuum.
3. **The continuum limit needs smeared insertions.** *(Heuristic.)* In a physical energy window, a single link's low-energy content plausibly vanishes as the spacing a → 0, so its visibility does too, and the lemma then says nothing. For a sum A_B of single-link insertions over a physical block of N_B ≈ (ℓ/a)³ links, the triangle inequality for forms gives R_E(A_B) ≤ N_B · max_e R_E(A_e). Feeding that into the lemma yields a physical gap bound only if the single-link quotient decays like the link's share of the block, R_E(A_e) = O((a/ℓ)³), while the block insertion keeps visibility of order one. A per-link response of order one, which is what the deletion bounds aim at, is too weak by that factor. A rough glueball count (response per link about energy times (ma)³) suggests the scaled target is physically consistent, but nothing here proves it. *Correction:* these targets need the coupling normalization $g^2A$ in which the electric energy density has a continuum limit; see [the electric sum rule note](Wilson-Electric-Sum-Rule-Ladder-2026-12-10.md).

## One-face scan at large coupling

In the one-face sector of `check_hamiltonian_rotor_20261210.py` (rotor units, H = D − τV), the actual quotient over the first three excited levels stays near 1/4 for τ from 2 to 8192 (0.268, 0.239, 0.251, 0.253 at τ = 2, 32, 512, 8192, stable between spin cutoffs 300 and 600), while the deletion bound 1 + 4τ/Δ grows like √τ, reaching 92 at τ = 8192. So the additive deletion constant is far from sharp along increasing τ in this sector. One face is degenerate (D = 4D_e there, so the insertion is a multiple of the free energy), and this says nothing about volume dependence.

## What remains

The lemma moves the open step, it does not close it. A volume-uniform gap would follow from a volume-uniform response bound for one insertion with uniform visibility, and conversely. Neither is proved here. For the continuum the relevant objects are block-smeared insertions with the per-link scaling in consequence 3, together with the periodic-state and continuum bridge of the earlier notes. No positive four-dimensional mass gap follows.

Run `python3 check_centered_response_gap_20261210.py` (NumPy and SciPy) for the random-model, free-field and one-face checks. They are numerical checks of the stated inequalities and examples, not Wilson simulations.
