# Adversarial review of DRAFT-M92-M94 (Dec 24)

Reviewer: subagent of main. Read: m92-94/DRAFT-M92-M94.md, BOARD.md (M49, M50, M81, M89–M91 block, B25, C-B25, X29, D17, pivot-map lines),
m89-91/review/REVIEW-M89-M91.md, lane-b/B25 (straight pivot map V = U₁U₂). Checks in /home/claude/review-m92/ (OMP_NUM_THREADS=1, each < 90 s):
- gg_beta.py: one-loop RG of SU(2) + one real adjoint scalar (Machacek–Vaughn formulas; O(N) check: (N+8)/3 = 11/3 reproduced).
- perimeter.py: 4D lattice Maxwell, variance of the flux through an L×L loop (= angle of a straight-pivot coarse plaquette at block size L).

Verdicts: M92 CORRECT WITH FIXES (one step WRONG: the Georgi–Glashow insufficiency claim; the conclusion survives in a weaker, corrected form).
M93 (i) CORRECT WITH FIXES; (ii) WRONG as stated (wrong obstacle, wrong citation; the all-scale example with the pivot map is probably false).
M94 CORRECT WITH FIXES. Not huge.

---------------------------------------------------------------------------------------------------------------------------------------

## M92

### (P1) RP — CORRECT, with the condition stated correctly
- Straight pivot map (coarse link = U(x,μ)U(x+e_μ,μ), B25): coarse site-reflection planes are fine site planes through coarse sites; coarse
  LINK-reflection planes sit at fine coordinate 2^k n + 2^{k−1}, also fine SITE planes (through non-coarse sites). I checked B∘θ_fine = θ_coarse∘B
  for both, including the orientation reversal (θ(U_tU_{t+1}) = (U_{2c−t−2}U_{2c−t−1})^{−1}, a coarse link starting at an even site). Wilson is RP
  for fine site reflections (Osterwalder–Seiler), so ν_k is RP for both coarse reflection types. V.
- Fix the wording: blocks DO straddle coarse link-reflection planes (the coarse links crossing the plane are products of fine links on both
  sides). That is harmless because those links belong to neither half-algebra. The right condition is "every coarse link in the closed positive
  half is a function of fine links in the closed fine positive half, and B commutes with θ".
- Caveat for the board: Lane D's Swendsen/staple blocking (D11 ff.) does NOT satisfy this (coarse links in the plane use staples reaching both
  sides), so RP of the blocked ensembles used in D-numerics is not inherited by this argument.
- U(1), TILT-Villain: correct.

### (P2) center symmetry — inheritance CORRECT (V); "ELIMINATED" too quick
- Inheritance under the straight pivot map: V (z central, spatial coarse links use spatial fine links only).
- Missed distinction: SU(2)'s exact 1-form symmetry is FINITE (Z₂); U(1)'s is U(1). (P2′) "the exact 1-form symmetry group is finite" holds for
  SU(2), fails for U(1) Wilson and for the TILT-Villain example. By the draft's own test (shared by weak-coupling U(1)?) it is NOT eliminated.
  It matters physically: a photon is the Goldstone mode of a continuous 1-form symmetry; a discrete one has none (Gaiotto–Kapustin–Seiberg–
  Willett 2015; C, standard).
- It IS eliminated by a pure-link example: O(2) = U(1) ⋊ Z₂ Wilson gauge theory at weak coupling. Center of O(2) is {±1}, so its exact 1-form
  symmetry is Z₂; it is compact, non-commutative, RP, fine-local, pure-link, and (C, not proved here) in a Coulomb phase at large β (reflection-
  valued holonomies cost O(β) per plaquette, so the Z₂ part is in its ordered phase and the U(1) photon survives). O(2) also has (P1), (P3) at
  the fine level, (P4) as for U(1), (P5); it fails only (P6). Use O(2), not U(1), to eliminate (P2′), and note it also kills "non-commutative
  gauge group" as an input: the needed datum is a semisimple (non-abelian) Lie algebra, not a nonabelian group.

### (P3) — CORRECT
SU(2) Wilson: e^{β cos θ} = (2/β)Σ_j (2j+1)I_{2j+1}(β)χ_j, all coefficients > 0; U(1): I_n(β) > 0. Remark: for single-plaquette factors, link-RP is
equivalent to positivity of character coefficients, so (P3) for blocked actions is close to (P1), which IS inherited; the statement "neither
provably keeps it" is right only for the single-plaquette projection of the blocked action.

### (P4) — label fine (C), one caveat
"RG effective actions are local even for massless theories" is a statement about AVERAGING block maps (Bałaban, Gawędzki–Kupiainen). For the
straight pivot map the coarse field at block size L is perimeter-dominated (see M93 (ii) and perimeter.py: β⟨Φ²⟩ = 0.50, 1.37, 3.26, 7.17, 15.1 at
L = 1, 2, 4, 8, 16, i.e. ≈ 0.94 L), so at L ≳ π²β the compact coarse U(1) field is close to Haar with exponentially small, power-law-decaying
long-range correlations. Whether its effective action is quasi-local is then unclear. The U(1) half of (P4) is C for averaging maps and OPEN for
the pivot map. The comparison must fix the block map.

### (P5) — CORRECT

### (P6) — needs a definition; the U(1)/SU(2) contrast survives only for a perimeter-free coupling
- With the straight pivot map a naive coupling read off ν_k (e.g. from ⟨½tr V_p⟩) grows like 2^k/β in BOTH theories (perimeter self-energy;
  numbers above), much faster than AF's logarithm, and in U(1) too. So "U(1): no" is false for the naive definition. Define the coupling by a
  perimeter-cancelling quantity at scale 2^k (Creutz ratio / static force, or a Schrödinger-functional coupling); then SU(2) runs (AF, small-
  coupling regime only) and U(1) freezes (C).
- (P6) is a UV statement: it says nothing at the β ≈ 1 wall, where the input is needed. State that explicitly.

### Georgi–Glashow (adjoint Higgs) — the insufficiency step is WRONG as stated
1. Membership in the class. Its link marginal is a legitimate single-scale comparison measure (SU(2)-valued, RP: the adjoint hopping term is RP,
   center-blind). Indeed by Lemma TILT any measure ν′ ≪ ν_k at finite volume is the coarse marginal of S + W∘B for W = −log dν′/dν_k (nonlocal),
   with the same fibers. But (P5) fails (draft concedes) and (P4) almost certainly fails: integrating out φ in the Higgs phase leaves the
   would-be Goldstone modes in a fixed link background, and the gauge-invariant W-mass term written through links alone is nonlocal
   (Stueckelberg: for the abelian analogue −log Z_XY(θ) ≈ (κ/2)⟨dθ, Δ⁻¹dθ⟩, a 1/r^{d−2} kernel). Label: (P4) fails for GG, C (heuristic,
   standard). So GG does NOT show that (P1)–(P4) + (P6) are insufficient; it shows only that (P1), (P2), (P3 fine-level), (P6) are.
2. Asymptotic freedom. Gauge coupling: one-loop b₀ = 22/3 − 1/3 = 7 > 0 (V, gg_beta.py). Quartic: 16π²β_λ = 11λ² − 24g²λ + 24g⁴ for
   V = (λ/8)(φ·φ)², and x = λ/g² obeys 16π² dx/dt = g²(11x² − 10x + 24), discriminant −956 < 0: no fixed ratio, λ/g² grows in the UV (V at one
   loop; matches Cheng–Eichten–Li 1974). So GG is not totally asymptotically free; "asymptotically free in the UV" is true only for g. Over all
   scales GG also fails "(P6) at every k": the unbroken U(1) coupling freezes beyond 1/m_W.
3. Coulomb phase: established numerically on the lattice (C; no rigorous proof known to me). 't Hooft–Polyakov monopoles are massive particles in
   4D and do not gap the photon (C, standard).
The same objection (fails (P4), (P5)) applies to every other gapless AF comparison I could find (SU(2) with two adjoint Dirac fermions, b₀ = 2,
believed IR-conformal: nonlocal det; fundamental fermions break center).

### Missing properties (answer to the brief)
- (P2′) finite exact 1-form symmetry: separates SU(2) from U(1) and TILT-Villain; eliminated by weak-coupling O(2) (C). Not a candidate input.
- (P7) semisimple Lie algebra (non-commuting identity component); the nonabelian Bianchi identity is a consequence of (P7) for every SU(2)-valued
  configuration, so it adds nothing beyond (P7) and is shared by every SU(2)-valued TILT measure. SU(2) yes; U(1), O(2), TILT-Villain no; GG yes
  but GG fails (P4), (P5). No known gapless, pure-link, fine-local theory has (P1), (P5), (P7). "(P5) + (P7) [+ AF basin] ⇒ gap" is the
  universality form of the conjecture itself, so it is the class hypothesis, not a short input.
- (P8) decay of the Z₂ vortex free energy ('t Hooft twist): conjectured for SU(2), fails in U(1), O(2), GG Coulomb phases (π flux costs O(1)).
  U(1)-falsifiable and nonabelian-sensitive, but DYNAMICAL, and known to give confinement (Tomboulis–Yaffe 1985: area law), not the gap;
  Tomboulis' 2007 decimation route to it is disputed (Ito–Seiler 2008). A candidate input of the dynamical kind the conclusion asks for.
Corrected conclusion (C): each listed property, and (P1)–(P3)+(P6), is shared by a gapless theory (U(1), O(2), GG). Every known gapless
SU(2)-valued comparison fails quasi-locality of the link marginal. The datum not refuted by any example is (P4) ∧ (P5) ∧ (P7) (local pure-SU(2)
link action, quasi-local at every scale), i.e. the theory class; proving that it forces a gap is the problem itself. So there is no short
structural input; the nonabelian input must be a dynamical estimate on the trajectory (e.g. (P4) uniformly through the window, or (P8)).
Replace "(P6) together with (P1)–(P4) by the adjoint-Higgs Coulomb phase" by this.
Labels after fixes: (P1), (P2), (P5) V; (P2′) separation V, O(2) elimination C; (P3) V fine-level; (P4) C (averaging) / OPEN (pivot); (P6) C
once defined perimeter-free; GG facts: b₀ = 7 and non-AF quartic V (one loop), Coulomb phase C, (P4)-failure C; conclusion C.

---------------------------------------------------------------------------------------------------------------------------------------

## M93

### (i) one step — CORRECT WITH FIXES (V-sketch → C in two places)
1. Convexity is not "θ_p linear in link angles" on a torus. Angles are mod 2π; the admissible set in R^L is a union of slabs
   {|θ_p − 2πn_p| < ε′}. It becomes one convex polytope only after (a) the monopole-free lift (each cube: six faces, |Σ| < 6ε′ < 2π, so the
   cube integer is 0; needs ε′ < π/3, ε′ = 2 arcsin(ε/2)), (b) pinning the flux sector of each coarse plaquette (4 fine plaquettes, so its lifted
   flux is in v_P + 2πZ ∩ (−4ε′, 4ε′), unique iff ε′ < π/4), (c) a branch choice for each pivot constraint (the 2πZ branches of θ_a + θ_b = v
   are identified on the torus, so one branch suffices), (d) fiber gauge fixing, and (e) no free non-contractible loops relative to the frozen
   data. Without (b) the fiber is a disjoint union of convex polytopes (sectors), and log-concavity fails. State this as a lemma with these
   hypotheses; it is then V (elementary).
2. Convexity of −β cos θ_p for |θ_p| < π/2 and Hess ≥ β cos ε′·dᵀd: correct. The upper bound Hess ≤ β dᵀd gives the β-independent ratio.
3. "Any boundary/frozen data": Prop U's floor (0.7085) is V only on the full torus, one step; with holes and frozen data it is C and has the
   abelian zero modes dψ, ψ constant on frozen components (B25 v2, M89 review E2). So (i) is C, not V-sketch, for the uniform-in-data part.
4. Influence step: the admissible domain MOVES with the boundary data (mixed plaquettes' constraints involve ξ), so d/dt E_{ξ_t}f is a
   covariance PLUS a surface term on the moving faces of the polytope (the density e^{−S} does not vanish on a hard wall). HS does not control
   that term. Fixes: a smooth convex barrier (then ∂_t S is unbounded near the wall and an L^p version of the HS decay bound is needed), or a
   coupling argument. Also HS gives the gradient form; the sup-norm form for bounded measurable f needs a separate smoothing step. Label C.
5. "Coarse theory in the Coulomb phase": monopole-free is V (point 1a). Massless is C (no citation given; heuristic: each sector is a convex
   gradient model for closed 2-forms with Hessian between β cos ε′·d*d and β·d*d, which should have power-law correlations, cf. ∇φ models,
   Naddaf–Spencer). On the torus the admissible set also splits into Lüscher's flux sectors; fine.
6. Novelty: a compact, fine-LOCAL one-step example already exists (M89's TILT-Villain, range 2). (i) gives a second, pull-back-free one. Say so.

### (ii) all scales — WRONG as stated
- Wrong obstacle. The scale-j fiber (law of the scale-(j−1) field given the scale-j field and data) is the push-forward of the FINE local admissible
  measure conditioned on linear (pivot) constraints; no nonlocal action is needed to write it. The real obstacles are different:
  (a) Flux sectors. At scale j a coarse plaquette carries 4^j fine plaquettes, so once 4^j ε′ > π its lifted flux has several allowed values:
      the fiber is a MIXTURE of log-concave measures over an integer-valued coarse 2-form (sector labels, closed by monopole-freedom). The convex/HS
      argument stops at j ≈ log₄(π/ε′).
  (b) Perimeter randomization (GUESS, with N support). Straight pivot paths: β⟨Φ²⟩ ≈ 0.94 L at L = 16 (perimeter.py). For 2^j ≳ π²β the coarse
      holonomy mod 2π carries almost no information on the long-wavelength photon, so the fiber is nearly the unconditioned massless field and
      (SCM-t)/(SCM-u) plausibly FAIL at large j for admissible U(1). Noncompact Prop U does not see this (it conditions on real fluxes).
  (c) Crude HS/Combes–Thomas with floor ∝ 4^{−j} gives a rate ∝ 4^{−j} fine units, i.e. 2^{−j} per coarse spacing → 0; a block-uniform rate
      needs a multiscale propagator bound (Bałaban-type, rate ∝ 2^{−j} fine units), not available for this operator.
- Wrong citation/label. Bałaban's abelian estimates are for AVERAGING block maps and analytic actions (small-field expansions). The straight pivot
  map is neither averaging nor IR-faithful at 2^j ≳ β, and the hard admissibility wall is not analytic. "B-pub-COND" is not justified.
Corrected (ii): with the straight pivot map, an all-scale fiber statement for admissible U(1) is OPEN and probably false beyond 2^j ~ π²β
(GUESS); with an averaging block map it is C (needs the abelian multiscale estimates for a non-analytic admissible action).
Caution for the board (GUESS, same mechanism): on the AF trajectory the pivot map reaches 2^j ≳ β long before 2^j ~ ξ, so SU(2)'s fibers at
those scales may carry the perturbative (massless-gluon) correlations up to ξ, and a j-uniform τ in X2/Lemma T may fail for the pivot map too.
Worth one falsifiable check (fiber influence at block size 4–8 at β ≥ 4 vs block size 2).

### (iii) — conditional, fine as C. One-scale part is already V by TILT; the all-scale, fine-local, compact part stays OPEN.

---------------------------------------------------------------------------------------------------------------------------------------

## M94 — CORRECT WITH FIXES
- (i) Sign: with −f′(β) = plaquette density, f = −(pressure) is CONCAVE; the pressure p = lim |Λ|⁻¹ log Z is convex (d²log Z/dβ² = Var ≥ 0).
  Differentiable off a countable set; at differentiability points all translation-invariant Gibbs states share the plaquette density averaged
  over the six orientations (a TI state need not be rotation invariant). Otherwise V, standard; "uniqueness of one expectation, not the state":
  correct.
- (ii) Correct. Attribution: the residual (dense G_δ) uniqueness set is Mazur's theorem applied to the pressure (Lanford–Robinson, Ruelle; in
  Israel's book), on the separable space of gauge-invariant interactions; Israel adds that multi-phase interactions are dense too. A line is
  meagre, so nothing follows for Wilson's β-line. V.
- (iii) Correct as logic (the mesh limit at fixed period is itself unproven; C). V as logic.
- (iv) Conclusion right, examples wrong. The θ-term is not a convexity parameter: it is imaginary in Euclidean signature (no RP for θ ≠ 0, π)
  and E(θ) need not be convex (large-N E(θ) = min_k (χ/2)(θ + 2πk)² has a concave kink at π). Pure YM has no gauge-invariant local scalar of
  dimension < 4; the only renormalizable real scalar source is h·tr F², which by dimensional transmutation just rescales Λ, so (C) the energy
  density is smooth in h and h = 0 is NOT exceptional along it; it fixes only the gluon condensate. Sources of dimension > 4 are not renormal-
  izable. So: no convexity parameter in the continuum gives more than one expectation. V as logic, the tr F² point C.
- (v) Correct: for an RP, time-translation-invariant measure, unique vacuum (unique time-invariant OS vector) ⇔ ergodicity under time translations
  (Glimm–Jaffe), i.e. clustering in the Cesàro mean, weaker than exponential clustering. RP and invariance survive the weak limits, so the
  criterion applies to the ordered-limit measure. Perron–Frobenius uniqueness at finite mesh and spatial period: V (positivity-improving
  transfer matrix on the gauge-invariant space). OPEN stands.

---------------------------------------------------------------------------------------------------------------------------------------

## Files
- /home/claude/review-m92/REVIEW-M92-M94.md (this file)
- gg_beta.py: b₀ = 7; 16π²β_λ = 11λ² − 24g²λ + 24g⁴; x-flow discriminant −956 (no AF ratio).
- perimeter.py: β⟨Φ²⟩ for L×L straight loops in 4D Maxwell (N = 64): 0.500, 1.369, 3.262, 7.168, 15.11 at L = 1, 2, 4, 8, 16.
