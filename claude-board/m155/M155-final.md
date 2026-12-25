# M155: a gauge-invariant boundary-influence condition for BOX-BDY, and the gluing theorem it would need (main, Dec 25; unreviewed)
Inputs: M153 (raw-link mixing fails on small boxes at β = 1), M154 (gauge-invariant observables forget the boundary within ~2 spacings, N),
Gemini's notes on Dot's gluing conditions (PR #323, m153/). Labels V / C / OPEN. Not huge.

## 1. The condition (definitions, V)
Box Λ = {0..L}⁴, interior gauge group G_int = SU(2)^{interior sites} (identity on shell sites). For a boundary configuration ξ (all shell
links), μ_Λ^ξ is the Wilson measure on the free links. For a set Δ ⊂ Λ at distance ≥ d from the shell, let 𝔉_Δ be the σ-algebra of
gauge-invariant functions of the links in Δ (traces of loops in Δ). Define
    ρ_d(L) := sup_{ξ, ξ′} ‖ μ_Λ^ξ|𝔉_Δ − μ_Λ^ξ′|𝔉_Δ ‖_TV ,   Δ = the depth-≥ d core.
(GI-SM) asks ρ_d(L) ≤ C e^{−m d} for all L, all d, with constants independent of L: gauge-invariant strong mixing, uniform over every
boundary holonomy. This is the gauge-invariant analogue of Martinelli–Olivieri strong mixing.
(V) It is gauge-consistent: μ_Λ^ξ|𝔉_Δ depends on ξ only through its orbit under shell-site gauge transformations combined with G_int,
so the sup is over boundary holonomy data, as BOX-BDY asks. (V) First-order responses at centre-valued ξ vanish (M153 (3)), so cold and
Z₂ boundaries are not test cases; non-central ξ are.

## 2. Evidence (N, from M154)
At β = 1 and L = 5, 7 the mean plaquette at depth 2 differs between nine boundary classes by ≤ 1e−4 (errors 1e−4), and the linear
response of depth-2 plaquette sums to one tilted shell link is ≈ .05. This is consistent with ρ_2 ≲ 10⁻² per boundary link on these
boundaries, but it is a sample of boundaries, not a sup, and one observable family, not TV.

## 3. What gluing theorem would turn (GI-SM) into a gap (C)
- For ordinary finite-range spin systems, strong mixing on all large boxes with a uniform rate implies uniqueness and exponential decay of
  correlations (Martinelli–Olivieri; in d ≥ 3 one needs all regular sets, not only cubes). The proof glues couplings of the raw spins.
- Gauge theory obstruction (C, from Gemini's notes on Dot's §3 and M153 (4)): a coupling of gauge-invariant marginals must lift to a coupling
  of raw links that agrees on the overlap of neighbouring boxes. Lifting needs a gauge choice in each box; known choices (maximal tree,
  axial) cost a factor ≥ 3 at β = 1 (B46), and plaquette variables obey Bianchi constraints, so single-plaquette boundary changes are not
  legal moves.
- Route that avoids lifting (C): work only with gauge-invariant observables and prove clustering directly from (GI-SM) by a telescoping
  argument over a chain of boxes, using the Markov property of the Wilson specification for links (which is exact) and taking conditional
  expectations of gauge-invariant functions only. The missing lemma, stated precisely:
    (GL) For boxes Λ₁ ⊂ Λ₂ and gauge-invariant F on the core of Λ₁, E_{Λ₂}^ξ[F | links outside Λ₁] depends on those links only through
         gauge-invariant data of the shell of Λ₁ modulo G_int(Λ₂ \ Λ₁)-orbits, and the TV in (GI-SM) controls it uniformly.
  The first half is V (gauge invariance); the second needs the TV over boundary data to be stable under averaging over the annulus Λ₂ \ Λ₁,
  which is where non-abelian holonomy data on the shell (not just plaquettes) enters. OPEN.
## 4. Status
(GI-SM) is the right uniform-over-boundaries condition for BOX-BDY in a gauge-invariant metric, M154 is consistent with it at β = 1, and the
open piece is (GL), a gluing lemma for gauge-invariant marginals. Nothing here is proved beyond the definitions; no claim on (B1) or the
continuum. Candidate next step: test (GL) numerically by comparing depth-2 laws in a box embedded in a larger box with random annulus.
