# Fractional plaquette matching cancels the rotor boundary transition to first order
11 December 2026. Follow-up to [block-response PR #1](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/1). This is a finite-volume result for the anisotropic SU(2) Hamiltonian rotor, not a result for the isotropic Wilson transfer or the continuum mass gap. Use the rotor normalization of PR #1, based on the [Wilson Hamiltonian formulation](https://doi.org/10.1103/PhysRevD.11.395).

Let H(τ)=D−τV, D=Σ_e D_e, V=Σ_p s_p and s_p=χ_p/2, where χ_p is the fundamental character of the plaquette holonomy. Work on the gauge-invariant Hilbert space with product probability Haar measure on a cubic torus. The free constant has energy zero and each χ_p has energy 6 (four links of Casimir 3/2). The elementary characters are orthonormal: for distinct plaquettes, an edge in their symmetric difference changes the parity under its central sign flip. This assumes distinct plaquette edge sets, as is the case here.

## 1. Exact first variation (proved, no spin truncation)

For link weights w_e and independent plaquette weights η_p define A(τ)=Σ_e w_e D_e−τΣ_p η_p s_p. Let W=Σ_e w_e>0, and let A_c subtract its expectation in the full ground state Ω(τ). Let P_6(τ) continue the entire free energy-six cluster at fixed volume, not one eigenvector. Then

    (d/dτ at 0) [P_6(τ) A_c(τ) Ω(τ) / W]
      = (1/(2W)) Σ_p ((Σ_{e∈p} w_e)/4 − η_p) χ_p.

Indeed Ω'(0)=Σ_p χ_p/12 from the ground-state equation with perturbation −V. The derivative of P_6 multiplies A_c(0)Ω(0)=0. Scalar centering contributes nothing in the excited projection. The weighted electric term on χ_p gives (3/2)Σ_{e∈p} w_e; the explicit magnetic derivative contributes −η_pχ_p/2. Bounded perturbation at fixed volume gives analytic spectral projections in the D graph norm, so the unbounded electric insertion can be differentiated on these states. The derivative vanishes if and only if η_p is the mean of the four edge weights.

There is also a vacuum-orthogonal witness. Choose a spectator plaquette s disjoint in links from the plaquettes under test, with w=0 on s. Project and normalize χ_s and χ_sχ_p into the continuing whole energy-six and energy-twelve clusters. For any normalized combination of such products the derivative of its transition from the spectator is the corresponding combination of the same coefficients. To check this for each p, the ket derivative against χ_sχ_p is 1/12 by the energy denominator and the matrix element −1/2 of −V. The bra derivative vanishes since the free weighted electric term annihilates χ_s. The direct derivative is −η_p/2, and scalar centering has no matrix element between these orthogonal clusters. The spectator products are orthonormal by parity. A remote spectator exists, for example on a torus of side L≥b+4 for the block below.

## 2. A boundary obstruction for sharp matching, and its correction (proved)

Mark all three outgoing links at every vertex of a b×b×b cube, so W=3b³. Set η_p=1 only when all four links are marked. Only crossing faces survive the derivative. Among them take xy plaquettes with y=b−1, 0≤x<b−1, and 0≤z<b, with the block based at the origin. Exactly three of each plaquette's links are marked. Each contributes 3/(8W) to the derivative. The resulting norm is at least

    sqrt(b(b−1)) / (8 b³).

The exact squared norm of the vacuum-to-band derivative is (10b−7)/(96b⁵). Per orientation, on each of the b in-range transverse slices, k=1 occurs on the two incoming edges of the base-vertex square (2b faces), k=2 at the outgoing corner (one face), and k=3 on the two outgoing edges excluding that corner (2(b−1) faces). All k=0 and k=4 coefficients are zero. Summing k²/(64W²) over these counts and the three orientations gives the stated value. The spectator witness gives the same lower-bound exponent without using the vacuum. This rules out inverse-volume decay for the first Taylor coefficient of the sharp matched probe, even though its interior first-order term cancels. It does not rule it out at fixed nonzero τ: the neighborhood in which the cluster can be continued and the higher-order remainder may depend on L.

For fractional matching, set η_p=(Σ_{e∈p} w_e)/4. The first-order cancellation now includes every crossing face. There is also an exact conservation identity for this choice. Let A_x be the fractional insertion for the translate by x of the cube. Each link is marked in b³ translations, and the sum of fractional weights of each plaquette across translations is b³ as well. Hence

    Σ_x (A_x−〈A_x〉_Ω) / W = (H−E₀)/3 .

For sharp matching every plaquette is fully marked in b(b−1)² translations; the corresponding identity has the extra term

    (τ/3) [1−(b−1)²/b²] (V−〈V〉_Ω).

This formula uses outgoing links, not only edges with both endpoints in the block; the count follows from the plaquette's three distinct base vertices, spanning two sites in each of its two directions. The required base vertices relative to the plaquette anchor are 0, e_i and e_j. Exact cancellation of the translation sum for fractional matching does **not** bound a single compression or the absolute values of block terms.

## 3. Check and remaining estimate

Run `python check_fractional_plaquette_matching_20261211.py`. It enumerates geometric counts and rational coefficients, including the boundary witness and the translation identity; it does not claim numerical evidence for an interacting uniform bound.

The next estimate is a cutoff- and volume-uniform bound for the **individual** fractionally matched compression at physical low energy, or a higher-order obstruction to that bound. Fractional weights do not remove the boundary current [H,A]; they only eliminate the first-order channel above and fix the zero spatial Fourier mode exactly. No step controls the remaining modes, adjacent energies or the exact 4D transfer operator on the continuum trajectory.
