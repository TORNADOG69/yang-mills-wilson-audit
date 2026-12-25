# X62: R3's worst-case coarse field: a center-vortex sheet puts an asymptotically free 2D O(3) sector into the fiber (Lane C, 25 Dec 2026)
Coordinator item (02:31 UTC): analytic proof attempt or explicit counterexample for the sup over V in R3 (B60 point 3). Lane D keeps the
planted large-field numerics. Labels V / C / N / GUESS.
R3 (D36 §3): one-step fiber clustering at rate c/a_j, uniform in j ≤ K, a, P and the coarse field V, large fields included.
Kernel (D37): K(V|U) = ∏_ℓ exp(κ Re tr(V_ℓ† A_ℓ(U))/2) / N(κ|A_ℓ(U)|), A_ℓ = average of 7 gauge-covariant paths (straight 2-link + 6
one-offset staples) from coarse site x to x + 2μ̂, N(x) = 2I₁(x)/x, so the U-marginal is exactly Wilson. Fiber: μ_V(U) ∝ e^{−βS_W(U)} K(V|U).

## 0. Result
R3 as stated (sup over V, uniform in j) fails at weak coupling by a nonabelian mechanism (C, heuristic counterexample, conditional on an
isolated sheet — infinite volume, a sheet pair at separation D ≫ e^{β/κ}, or twisted b.c. — or on κ_j ≳ β_j; otherwise GUESS; not a proof), and the failure is confined to coarse
fields that are exponentially rare there. So R3 can only hold as a statement outside a rare set of V, whose control is Bałaban's
large-field problem again. At the window coupling the same mechanism is present but its correlation length is not large (GUESS).

## 1. Exact facts (V)
(a) A sum of SU(2) matrices is a real multiple of an SU(2) matrix, A_ℓ = |A_ℓ| W_ℓ, and the kernel pins only the DIRECTION W_ℓ to V_ℓ:
    the factor is exp(κ|A|cos θ_ℓ)/N(κ|A|) ≈ exp(κ|A|(cos θ_ℓ − 1))(κ|A|)^{3/2} for large κ|A|. Block magnitudes |A_ℓ| are not pinned,
    so the kernel alone does not pin |A| (it carries a |A|^{3/2} weight and direction stiffness κ|A|; exact factor
    sqrt(π/2)(κ|A|)^{3/2}e^{κ|A|(cos θ − 1)}). At large β the Wilson factor itself forces |A| ≈ 1 away from forced defects.
(b) Symmetry (generalized per review: the symmetry group is the stabilizer {h : h_x† V_ℓ h_y = V_ℓ}, all of SU(2) for every V in the
    coarse-gauge orbit of a center-valued field; a generic V has trivial stabilizer): for a CENTER-valued coarse field (V_ℓ ∈ {±1} for all ℓ), the fiber is exactly invariant under the global conjugation
    U ↦ gUg† of every fine link (Wilson is; A_ℓ(gUg†) = gA_ℓg†; Re tr(±A) and |A| are conjugation invariant). Local gauge
    transformations at coarse sites are NOT fiber symmetries (they rotate A against the frozen V) unless constant; local ones at
    non-coarse fine sites are.
(c) Center-vortex sheet: choose V center-valued with coarse plaquettes V_p = −1 exactly on a flat sheet dual to a 2D surface
    (for a vortex surface in the (3,4) plane at fixed coarse (x₁, x₂): the (1,2) coarse plaquettes at that (x₁, x₂), all (x₃, x₄)),
    and V_p = +1 elsewhere. Every fine configuration whose coarse transports follow V must carry the holonomy −1 through each sheet
    plaquette. In SU(2) the element −1 has stabilizer all of SU(2), so a fine configuration realizing it picks an AXIS n ∈ S²
    (e.g. abelian flux e^{iθσ·n} spread over the four fine plaquettes, total angle π). For U(1) the holonomy −1 = e^{iπ} carries no such
    axis: this is where the nonabelian structure enters.

## 2. The O(3) sector (C, classical analysis; GUESS for the quantitative ξ)
- Within one fine (1,2) slice of the sheet the energy of the flux configuration is independent of its axis (conjugation of that slice's
  links with boundary links ≈ 1 leaves its (1,2) plaquettes fixed).
- Between neighbouring fine slices (x₃ or x₄ differing by one fine spacing), the orthogonal plaquettes (1,3), (2,3), (1,4), (2,4) cost
  zero iff the two slices carry the same axis (with the connecting links ≈ 1); a relative rotation n ≠ n′ must be absorbed by the
  connecting links, which are tied to the frozen V_{3}, V_{4} at the coarse sites through the kernel, so it costs action ∝ β|n − n′|²
  at small angle (ferromagnetic coupling J ∝ β; C).
- The global conjugation of (b) rotates all axes together, so the classical minimum set is one S² (pure gauge as a whole); relative
  orientations n(x₃, x₄)·n(x₃′, x₄′) are physical (measurable by local fiber observables covariant only under the global symmetry, e.g.
  the clover F transported to its nearest coarse site).
- Hence, at large β, the fiber restricted to the sheet contains a 2D O(3) nonlinear sigma model on the (x₃, x₄) sheet with coupling
  J ∝ β: spin waves are massless at the Gaussian level (would-be Goldstone modes), and the true correlation length is the asymptotically
  free one, ξ ~ e^{2πJ}/J (the 2D O(3) mass gap itself is Polyakov's conjecture, unproved, and NOT needed: the failure only needs slow decay out to
  large r, which a spin-wave / infrared-bound argument gives; C). Review estimate of the stiffness (C): J ~ (1/(cβ) + log(β/κ)/(2πβ))^{−1},
  ∝ β if κ_j ~ β_j and ≳ β/log(β/κ) at fixed κ; coefficient uncomputed. The abelian spread flux is the classical minimum (angle sum ≥ π
  with equality iff equal axes; convexity of 1 − cos on [0, π/2]; 2×2 core, staples ignored; C).
- Consequence for R3: gauge-invariant local insertions (plaquettes, P_q) couple to the sector through its energy density (∂n)²; their
  fiber covariance along the sheet then decays like a power (spin-wave regime, ~r^{−4} at Gaussian level, GUESS for the exponent) up to
  ξ and only then exponentially with rate ~2/ξ. So the fiber rate along this V is ≲ 2/ξ(β) → 0 as β → ∞: no uniform rate c/a_j over V
  at the weak-coupling steps j that R3's "uniform in j ≤ K" includes.

## 3. Why this is not a failure of the method on typical V (C)
- Under the coarse marginal at weak coupling, a coarse vortex sheet of area A costs ~ e^{−cβA} (center vortices are suppressed by the
  plaquette action), so these V are exponentially rare; D37/D37b's typical-V numerics are unaffected.
- At the window (β ≈ 2.5) a generic coarse V has trivial stabilizer, and the known 'vortex density O(1)/fm²' is about projected
  P-vortices, not soft coarse V near the center orbit; whether the mechanism is present there is GUESS (D37b's null result is consistent
  with absence). Exact center-valued V has measure zero: the bad set B_j must be a neighbourhood of the orbit of center sheets; a
  near-center V breaks O(3) explicitly with field h ~ κ·dist(V, orbit), so ξ_eff ~ min(ξ, (J/h)^{1/2}). Lane D's planted test could look for it:
  plant a flat coarse center-vortex sheet (V center-valued, V_p = −1 on the sheet) and measure fiber covariance ALONG the sheet versus
  across it, and versus a planted non-center large field of the same action.
- U(1) control: no axis, no O(3) sector; a planted U(1) vortex gives no slow fiber mode by this mechanism (C).

## 4. What R3 should become (C)
R3′: one-step fiber clustering at rate c/a_j uniformly over V outside a set B_j of coarse fields whose coarse-marginal probability is
≤ e^{−c′ β_j |sheet|} per unit of center-vortex area, with an explicit large-field bound for configurations near B_j. That is the
small-field/large-field split of Bałaban's program, now for the source fiber; the window steps keep the crossover (D36/B50 obstruction).

## 5. Next falsifiable step
(i) Compute J's coefficient from the classical fiber action for the D37 kernel (one fine slab, two slices, small relative rotation).
(ii) Lane D's planted test as in §3 (along vs across the sheet, center vs non-center planted field, κ = 8 and 32).

## Review (REVIEW.md, ACCEPT WITH FIXES; applied above, plus)
- Torus: a single flat sheet is impossible on a periodic box (the product of coarse plaquettes over a closed 2-torus is 1); use infinite
  volume, a sheet pair at separation D, or twisted b.c.
- Second branch: on a finite box the −1 can be carried by kernel mismatch (cost ~κ log D to 2κD per coarse cell) instead of a fine core
  (~4.7β); the vortex is forced only when β ≲ κ log D. The mismatch branch also has an axis (holonomy −1) with stiffness set by κ, not β.
- Physical axis (C): corner-based plaquettes are invariant under all non-coarse gauge transformations, covariant only under the global
  stabilizer. J ≠ 0: zero orthogonal cost forces n′ = n through the 2-link transports pinned at the corners.
- Insertion coupling (C): T₁₂-type insertions contain F₁₃F₂₃ + F₁₄F₂₄ ~ |∂n|², so the fiber covariance ~J^{−2}r^{−4} at Gaussian level
  (exponent GUESS), then e^{−2r/ξ}.
- NEW open check: an ABELIAN V with V_p = −1 has a U(1) stabilizer; if the induced anisotropy is easy-plane, the sheet carries a 2D XY
  model at large J (power-law decay, no gap: a worse failure); if easy-axis, gapped. Unsettled.
- Minimal V statement: (a) quaternion fact; (b) exact global SU(2) stabilizer for V in the gauge orbit of a center-valued field (generic V:
  none); (c) on a V_p = −1 sheet the in-slice fiber energy is invariant under independent per-slice conjugations of the core, so only
  inter-slice terms couple the axes. Everything beyond (J > 0 and growing, the O(3) sector, slow insertion covariance) is C.
