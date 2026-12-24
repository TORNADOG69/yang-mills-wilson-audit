# Draft M89–M91 (main, Dec 24). For adversarial review before posting.

## M89: uniform-over-V fiber mixing (SCM-u): does it carry anything?
(a) Statement. Fix one RG step j with block map B (b = 2 pivot map, as in B25/X11). For a coarse field V let μ_V be the fiber measure
μ_V(dU) ∝ e^{−S(U)} δ(B(U) − V) (it depends only on the fine action and B, not on the coarse marginal). (SCM-u): there are C, τ > 0 such that for
EVERY coarse field V (no small-field restriction, no typicality), every pair of boundary conditions / frozen data on a set Γ, and every local
observable f supported at fiber distance d from Γ, |E_{μ_V,ξ}f − E_{μ_V,ξ′}f| ≤ C‖f‖ e^{−τd}, uniformly in V, ξ, ξ′, volume and cutoff; "at every
scale" means for every step j with the same C, τ. Typical-V (SCM-s) asks this only for V outside an event of small coarse probability, and
(SCM-sf′) only for small-field V, with (LF) controlling the rest.
(b) What it does in the chain.
 (b1) (V as logic) (SCM-u) ⇒ (SCM-s) and (SCM-sf′); in X2's pull-back it removes the need for (LF): the averaging over V in Lemma T is then
      uniform, so no large-field percolation estimate is needed. That is all it does in the (P) slot.
 (b2) (C; V at one step) It does NOT supply (H_min) or any coarse clustering. Reason: (SCM-u) is a property of the fiber kernels only, and a
      gapless theory satisfies it: noncompact Gaussian 4D U(1) satisfies (SCM-s) and (SCM-sf′) uniformly over V, boundary data, holes and frozen
      data at every β (B25 Prop U, V for one step; every scale C per C-B25), i.e. (SCM-u), while it is massless. Since X29 gives (H_min) ⇔ gap
      modulo (SCM-s), (U), (TL), any implication "(SCM-u) + (U) + (TL) ⇒ (H_min)" would make noncompact Maxwell gapped (assuming it satisfies
      (U), (TL), which are uniformity/time-locality inputs it meets as a Gaussian theory, C). So (SCM-u) is only a stronger form of the (P)-slot
      input; (H_min) is untouched.
 (b3) The compact U(1) contrast (Lane B: chirality order at flux-π V) is a statement about compact U(1)'s fibers, not about its gaplessness:
      noncompact Maxwell is gapless with good fibers; compact U(1) at strong coupling is gapped (confined) and its flux-π fiber is disordered
      (entropy dominates at small β), so it satisfies (SCM-u) there (C); at weak coupling it is gapless and fails (SCM-u) at flux π (N, Lane B).
      The correlation "fails (SCM-u) ⇔ gapless" is broken by noncompact Maxwell, so it cannot be a theorem.
(c) Tests. R10 product (SU(2) ⊗ noncompact U(1)): the fiber factorizes, so the product satisfies (SCM-u) iff SU(2) does; if SU(2) did, the product
    would be a gapless theory satisfying (SCM-u), consistent with (b2). Near the fundamental–adjoint endpoint (D22, D25): (SCM-u) concerns
    fibers at fixed coupling; nothing in (b) depends on the coarse phase, so the endpoint gives no further test of (b2) (N tests of the fiber
    there are possible but would not change (b)). U(1) at strong coupling: see (b3).
(d) The SU(2) flux-π fiber, analytically.
 (d1) One-cell connectedness (V-sketch; numerics m89-91/cell.py). Model: four fine plaquette holonomies W₁..W₄ (transported to a common frame)
      with ordered product −1 (a frustrated coarse plaquette, coarse holonomy = center element). Minimize Σ_j (1 − ½tr W_j). Write W_j =
      exp(iα_j n_j·σ), α_j ∈ [0, π]. The geodesic distance on S³ ≅ SU(2) satisfies π = d(1, −1) ≤ Σα_j. For Σα_j ≥ π the cost Σ(1 − cos α_j) is
      minimized at α_j = π/4 (cost 4(1 − cos π/4) = 1.1716; numerically confirmed over 60 restarts), and equality in the triangle inequality
      forces all W_j onto ONE geodesic from 1 to −1, i.e. a common axis n: W_j = exp(i(π/4)n·σ). The geodesics from 1 to −1 in S³ are indexed by
      n ∈ S², so the minimizer set is ≅ S² (times the residual gauge orbit): CONNECTED. For U(1) (circle) there are exactly two geodesics, so two
      minimizers (θ_j = ±π/4, chirality ±; numerically confirmed). So the coordinator's guess holds for one cell: SU(2) has no two-fold
      chirality, and the Z₂ order parameter of compact U(1) has no SU(2) analogue.
 (d2) (GUESS) But connectedness does not exclude ORDER. With a center-valued flux-π V (coarse links ±1, odd number of −1 per coarse plaquette), V is
      fixed by global conjugation, so the fiber measure has an exact global SO(3) symmetry acting on the axes n_P (gauge-invariant under the
      residual internal gauge freedom, since gauge transformations at coarse sites must be constant to preserve a central V). Neighbouring
      frustrated coarse plaquettes share fine links, which couples their axes; at large β the fiber behaves like a 4D O(3) model of axes, which can
      order spontaneously in d = 4 (no Mermin–Wagner obstruction), with Goldstone modes and algebraic decay. If so, (SCM-u) FAILS for SU(2) at large
      β too, and the chain must keep (SCM-sf′) + (LF) (center-valued flux-π V are exponentially rare in the coarse measure at large β). Test queued
      for Lane D (D26).
Labels: (a) definition; (b1) V as logic; (b2) C (V at one step); (b3) C/N; (d1) V-sketch + N; (d2) GUESS, falsifiable.

## M90: does #64/#210's phase average have M85's dense-orbit symmetry?
Definition (as Dot read Phase/Mixture.lean, R7 frontier note 2026-12-23 "strict-stress-curl", branch research/dot-ir-r7-20261223; we did not read
the Lean file): the phases are the characters of the abelian C*-algebra generated by the ground compressions P₀A_wP₀ of distinct slab words in the
"unselected chamber", X its compact metric Gelfand spectrum, μ a full-support representing probability; phase values are character evaluations.
This is case (b) of M85's question (Gelfand spectrum of an invariant algebra, an extremal decomposition of the ground space), not a dual group.
(i) (V) From the definition alone there is no dense-orbit symmetry: the definition is satisfied by any reflection-positive transfer system whose
    ground space is degenerate, and nothing in it relates different points of X. Counterexample within the axioms (V, abstract): a direct sum of
    two OS-positive theories with ground states Ω₁, Ω₂ and different spectra (e.g. gaps Δ and 0) gives X = {1, 2}; no automorphism commuting with H
    maps phase 1 to phase 2 when the spectra differ. A lattice gauge example of the same shape (C): the SU(2) fundamental–adjoint action ON its
    first-order line (D22/M71 hysteresis), where two non-symmetry-related phases coexist in infinite volume.
(ii) (V) Sufficient conditions in terms of the definition: if X is a single point (the ordered-limit ground space is one-dimensional in the
    unselected chamber: vacuum uniqueness), 7′ is trivial; if a group of lattice symmetries commuting with the transfer matrix and mapping the
    registered q to ±q (spatial D_s, translations, spatial center (Z₂)³) acts on X with a dense orbit of i*, 7′ holds by M85 (R1).
(iii) (C) For the Wilson theory on the AF trajectory, the expected situation is X = one point in the confined phase (unique vacuum; spatial center
    symmetry unbroken at zero temperature), so 7′ is expected to hold; but vacuum uniqueness in the ordered limit is itself a clustering statement,
    not supplied by any input on the board (it would follow from the gap). So 7′ ⇔ (on the actual trajectory) "all phases of X share the selected
    gap", and its cheapest sufficient form is vacuum uniqueness (U-vac), OPEN.
Labels: (i) V (abstract) + C (lattice example); (ii) V; (iii) C, with (U-vac) named OPEN.

## M91: the weakest extraction-free condition for the target
Setting: per-period continuum quantities R_p(n) (mesh limit at fixed period, assumed as in #64), G_p(n) built from them; subsequential limits
exist by M87 (a) (positive transfer). Target for a limit: G(n + b) ≤ qG(n) for n ≥ n₀.
(i) (V) Weakest condition: (c1′) for every n ≥ n₀, limsup_{p→∞} [G_p(n + b) − qG_p(n)] ≤ 0. Then EVERY subsequential limit satisfies the target
    (G is a finite combination of R's, so G_{p_k}(n) → G(n) along a convergent subsequence). Conversely, if every subsequential limit satisfies
    the target, (c1′) holds: otherwise pick p_k realizing a positive limsup at some n, extract a convergent sub-subsequence (M87 (a)), and its limit
    violates the target at n. So (c1′) ⇔ "target for every subsequential limit" (V given per-period mesh limits and a positive transfer matrix).
(ii) (V as logic) (c1′) is implied by #210's sufficient hypothesis stated for ALL sufficiently late periods instead of the prescribed extraction;
    it is weaker than X23's (A8b) (which asks q on a growing window at finite P) and weaker than (U∞) + target.
(iii) Do the board's small-box or RG inputs supply it? No. Small-box results (CT, BO) are at fixed P ≤ P₁ and say nothing as P → ∞ (R8, V).
    Bałaban-type UV inputs are volume-uniform UV stability (B-pub-COND) and give no infrared control of ratios at n ~ physical times as P grows.
    The only inputs that would give (c1′) are period-uniform decay statements, i.e. the gap again (C).
Labels: (i) V; (ii) V; (iii) V for the small-box part (R8), C for the RG part.
