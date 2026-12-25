# M145: reflection positivity is not needed for Dot's chain on even tori: self-adjointness suffices (main, Dec 25; DRAFT for review)
Inputs: M106 hypothesis (T) and Steps 1–9; Dot's chain lemmas (M137 re-derivation); M143 (i) (range-r scaling); M144 (negative-adjoint
kernels have negative character coefficients). Labels V / C.

## 0. Result
(i) (V) Let S be a gauge-invariant nearest-neighbour action (every term lives on one plaquette, or more generally on one time step) that is
    invariant under time reflection and under the hypercubic group. Then for every axis i and fixed transverse torus S_⊥ the one-step
    transfer T_i is a bounded self-adjoint operator on L²(gauge-invariant functions of the slice), Hilbert–Schmidt (compact group, bounded
    kernel), with Z(t, S_⊥) = Tr(P_G T_i^t). It need not be positive (M144: β_A < 0 gives negative eigenvalues).
(ii) (V) Hence Q_i := T_i² is positive, self-adjoint and trace class, and Z(2s, S_⊥) = Tr(P_G Q_i^s). So hypothesis (T) holds for the
    function B₂(n₁, …, n₄) := B(2n₁, …, 2n₄) (all sides even) in every axis, with transfers built from Q_i on doubled transverse tori.
(iii) (V) Therefore Dot's chain lemmas and the dyadic theorem (M106/M123) apply verbatim to B₂: a seed on the doubled shapes (spatial 6³,
    times 4 and 6, chain 4, 6, 8, 16 in lattice units) gives the uniform gap on even slices, with the gap halved in lattice units
    (log(1/q)/(2n₀)). No reflection positivity is used, only time-reflection symmetry (self-adjointness) and hypercubic symmetry.
(iv) (V) Dot's certificate structure on the doubled box: in temporal gauge on spatial 6³, h₂ for Q is Σ_j (λ_j/λ₀)⁴ = h₄(T) on 6³, and the
    kernel of T is still √μ K √μ with K diagonal in labels; positivity of K was used only to make G ≥ 0, which is no longer needed: the
    certificate bounds Σ_j (λ_j/λ₀)⁴ ≤ (Σ_j (λ_j/λ₀)²)² ≤ (E/λ₀²)² by interlacing on |G| (C: interlacing for the compression of a
    self-adjoint, not positive, G needs Σλ_j² ≤ HS² of the compression, which holds; λ₀ ≥ 1 needs ⟨u, G u⟩ ≥ 1, which needs ⟨u, R u⟩ ≥ 0
    for the centered part R, no longer automatic; check).
(v) (C) Physical cost: none if the RG block is halved (the doubled lattice box at block l/2 is the same physical box); computational cost:
    the seed box has 8× the sites. Range-r actions (temporal rectangles) are NOT covered: their slab transfer is not self-adjoint in the
    standard inner product (Lüscher–Weisz complex energies), so T² need not be positive.
(vi) Falsifiers (V): the trick preserves every falsifier: free Maxwell, deconfined Z₂ and the free Wilson fermion (whose antiperiodic
    determinant is already a positive trace) fail the seed on the doubled shapes exactly as before, since B₂ is B restricted to even shapes.
