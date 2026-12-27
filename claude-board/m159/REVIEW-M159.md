# REVIEW-M159 (hostile independent referee, Dec 27)
Read: m159/DRAFT-M159.md (all), theorem-b/CONDITIONAL-THEOREM-B.md §§2–6, m124/M124-final.md, m157/M157-final.md, and for numbers
m113/M113-final.md, m113/CONTROL-WINDOW.md, m113/WILD-SEEDS.md, BOARD.md (Lane C 16:08 UTC Dec 27). No edits to the note, nothing posted or pushed.

## Verdict: HOLDS WITH FIXES
The things that hold: §8(a) and (b) as logic, the λ₀ cancellation, the one-loop coefficient and its sign, and free Maxwell's z being
constant. The things that do not hold as written: two claims labelled V or "V as logic" are false (§7's "B1 alone gives the target";
§3's step count). (e) and the closing interval carry a factor-2 error in L√σ and the wrong van Baal window. The closing "sharp finite
statement" (strict decrease z(2L) < z(L)) is not sufficient, and the comparators themselves show why. The headline no-go is
universal in form but was checked on three couplings only. That has to become a statement about those three.

## Findings

1. §7, "B1 alone already gives the target (Theorem B)", and the chain "⇒(Theorem B, PR #321) the target" (labelled V as logic).
   FALSE. Theorem B needs (B1) and (EB_δ) (§3 of CONDITIONAL-THEOREM-B, "V given (B1), (EB_δ)"). B′ drops (EB_δ) but needs (B1_ev),
   (A4), (P) and (S3), and it gives only #210's order. B″ needs (H4). On its own, (B1) gives only Theorem B(i): a mesh-uniform lattice gap
   on tori of side ≥ 2(L + a₀) (§6: "On its own it already implies conclusion (i)").
   Fix: "B1 together with (EB_δ) (Theorem B), or (H4) (B″), or (A4), (P), (S3) (B′, #210's order) gives the target. B1 alone gives (i)."
   Then the gap still has to go through #210/#64 and their hypotheses. The chain's last arrow must name the extra input.

2. §3, "the recursion u ↦ u + c₀u² leaves [ε, u₀] in ≤ 1/(c₀ε) + 1 steps" (inside a V section).
   WRONG constant. From 1/u_{n+1} ≤ 1/u_n − c₀/(1 + c₀u_n), the bound is ≤ (1 + c₀u₀)(1/ε − 1/u₀)/c₀ + 1. Finiteness survives.
   Fix: correct the bound.
   §3 also uses hypotheses it never states:
   (E) the continuum u(L) exists for every L in [L_start, L*]. This is the scheme's own (UV) problem, at least as open as (UVz).
   u(L) > 0.
   (P) holds as a limit statement, so that some u(L) ≤ u₀ exists. "By asymptotic freedom" assumes the continuum theory.
   Hypothesis (S) (single-valued, continuous σ) is never used. Drop it, or say that §3 works directly in L.
   Fix: state (E) and positivity as hypotheses. Label §3 "V given (SS), (SC), (E)".

3. §2 (SC), "or equivalently LB holds for the registered reading at that scale".
   No equivalence between the seed and M156's LB is proved anywhere. Fix: "or alternatively LB". Say what LB then gives, and cite it.
   Also, (SC) as stated in §2 lacks "uniformly in the mesh". §7 needs that, because (B1) quantifies over every registered a ≤ a₀.
   Fix: put it in §2.
   "(flux part from u ≥ u_c ...)" asserts something nobody has. The SF coupling has Dirichlet time boundaries and no electric-flux
   sectors at all. TPL lives on a twisted torus, and Theorem B §6 excludes twisted boxes and non-periodic boundary conditions.
   Fix: mark it as part of the open content. State that (SC) must also cross geometries (SF/twisted to periodic hypercubic).

4. §5, "(ii) control of the constant (toron) modes, which in finite volume make the expansion non-analytic (van Baal)", said of the SF/TPL
   perturbative window.
   WRONG target. The SF and single-plane-twist TPL schemes are built so that there are no toron zero modes. For SF, the classical
   minimum is isolated. For SU(2) with a twist in one plane, the commutant of two anticommuting twist-eaters is the centre, so no constant
   modes survive. Their expansions are in g². The toron non-analyticity belongs to the periodic torus, i.e. to z in §8, not to SF/TPL.
   Fix: move this caveat to §8.

5. §4, "the torus scheme's finite constants differ but not the sign".
   Understated. For any scheme satisfying (P), the u² coefficient of σ is universal: s₀ = 2b₀ log 2 exactly. Scheme dependence starts
   two orders higher. b₀ = 11·2/(3·16π²) = 11/(24π²) and the sign are correct.
   Fix: "the u² coefficient is scheme-independent; only higher coefficients differ".

6. §1, "twisted free energies are O(1), not O(1/g²)".
   The existence statement is right. A twist in one (0, i) plane admits twisted flat SU(2) connections: two anticommuting holonomies,
   with the commutant central, so the other two are ±1. The order is not shown. The twisted flat connections are isolated points. The
   untwisted flat connections form a 4-dimensional abelian valley, and its zero-mode measure carries powers of 1/g. So Z(k)/Z(0) is
   plausibly a power of g, and the free energy is O(log 1/g). That is a referee's estimate and has not been checked.
   Fix: "not O(1/g²) (at most logarithmic in 1/g, unchecked)". The conclusion that the ratio is not a perturbative coupling survives.
   The tunnelling suppression of the electric-flux energies is right qualitatively: zero to all orders (Lüscher 1983), with van
   Baal–Koller tunnelling at e^{−S/g}. Note that Z_e/Z_0 at T = L is not controlled by ground-state flux energies, because many levels
   contribute at tE ~ g^{2/3}.

7. §1, "The TPL coupling is a bounded ratio".
   Unproved. It is a ratio of two Polyakov-loop correlators, and nothing bounds the numerator by the denominator a priori. Saturation
   at large L (twisted ≈ untwisted when confining) is physics (C).
   Fix: "believed to saturate (C)".
   §1's citation "Lüscher, Narayanan, Sommer, Weisz, Wolff, SU(2), Nucl. Phys. B389, 1993" conflates two papers. The SF definition is
   Lüscher, Narayanan, Weisz, Wolff, Nucl. Phys. B384 (1992). The SU(2) running coupling is Lüscher, Sommer, Weisz, Wolff, Nucl. Phys.
   B389 (1993). This is my recollection; check before quoting.

8. §5 "the gap gives u(L) → ∞"; §7 "The middle statement is cheap given the gap: in any scheme with u → ∞ ... it holds"; §5 "The gap is
   equivalent only to the iterated conclusion".
   None of these is shown. An infinite-volume gap does not give a finite-box SF/TPL coupling diverging or exceeding u_c without
   finite-volume control of that scheme's geometry. "Equivalent" needs both directions: (∃L*) ⇒ gap needs (SC) plus Finding 1's
   inputs, and gap ⇒ (∃L*) is the unshown claim just named.
   Fix: "believed (C)"; delete "equivalent".

9. §5, "(SS) is strictly stronger than needed", and §8(b), "strictly stronger than the gap alone".
   "Strictly" needs a model with the gap where the stronger statement fails. None is given. Theorem B §6 says only that the converse
   is not shown. The natural witnesses (deconfined Z₂ gauge theory: gapped, degenerate torus vacua, z → log 8) have no simple top
   eigenvalue, so they are not "the gap" in Theorem B's sense.
   Fix: "not known to follow from the gap". Also, §8(b)'s "(B1) implies the gap (Theorem B)" should read "(B1) implies Theorem B(i), a
   mesh-uniform finite-volume lattice gap", not the gap.

10. §8(b), "Conversely the gap plus finite-volume convergence plus a flux-energy lower bound ... gives z(L) → 0 (C)".
    Missing hypothesis. ν(L) = Σ_k e^{−L E_k(2L)} needs a density-of-states bound in the side-2L box: multi-glueball and torelon
    counting, so that the sum → 0. Theorem B §6 and M103 say exactly this ("finite-volume spectral and density-of-states control").
    Fix: add it. The flux bound needed is L·E_e(2L) → ∞.

11. §8(b), "for this coupling every iterable target is gap-strength plus confinement-strength; there is no weaker one-step version hiding
    inside".
    Vacuous or false. Any family of one-step inequalities whose iteration reaches 0.022 implies (B1) by construction, so it is trivially
    at least as strong. Single steps are weaker, and (d) says so itself ("needs only a rate of order g²").
    Fix: "any iteration that reaches the threshold implies (B1); single steps do not".

12. §8(c), "z(L) tends to a constant, so a strict decrease fails (C for U(1) and 5D, V for free Maxwell ...)".
    Non sequitur. A strictly decreasing z can tend to a constant. What fails on the comparators is a fixed-δ decrease and reaching 0.022.
    The note never says the comparator constant lies above 0.022. I computed the nonzero-mode free photon on the side-2L torus:
    log Z(L) = 0.985, log Z(2L) = 0.026, so z = 1.94 ≫ 0.022. Put this in.
    The V for free Maxwell holds only with the model specified:
    - Compact continuum U(1) on T³ (flux sectors kept, spectrum ε_k/L_s with fixed e²): z is constant exactly.
    - Noncompact Maxwell with constant modes kept: the constant-mode sector has continuous spectrum and Tr e^{−tH} = ∞, so z is undefined.
    Fix: state which model, and give the value.

13. §8(d), "E ∝ g^{2/3}(1/L)/L ... N(E) ~ (EL/g^{2/3})^k ... z(L) ≈ k log(c/g^{2/3}) ... rate ≈ (k/3)·2b₀ log 2·g²".
    The g^{2/3} scaling is Lüscher's for the lowest levels only. ν(L) at t = L is dominated by levels up to E ~ 1/L. There the
    wavefunctions spread along the abelian valley, where free motion has spacing ~ g²/L_s, not g^{2/3}/L_s. That is the edge of the
    effective Hamiltonian's validity, since nonzero momenta start at π/L. So the exponent and the k/3 factor are unreliable. Also k is
    never fixed, and the box scale should be the spatial side 2L throughout.
    The robust part needs none of this: z ≥ log(1 + ν(L)) because ν is nonincreasing, and ν(L) → ∞ as L → 0, so z → ∞.
    Fix: use that bound, and keep the rate formula as GUESS with the valley caveat.

14. §8(e), "z crosses 0.022 near L√σ ≈ 4.2 (2L ≈ 8.4/√σ on the spatial side)".
    FACTOR-2 ERROR. M124 (iii)'s 4.20 is M, the spatial side. M113 l.15: time extent L√σ ≈ 1.95–2.15, spatial side 2L√σ ≈ 4.0–4.6.
    WILD-SEEDS l.78: time extent 2.098, spatial ≈ 4.2/√σ. Theorem B §2: "at L√σ ≈ 2".
    Fix: L√σ ≈ 2.1, 2L√σ ≈ 4.2.
    "(L√σ ≈ 0.5–1, van Baal; C)" is also off. The board's own CONTROL-WINDOW, read from van Baal–Koller's paper (V), gives the
    semiclassical window at spatial side l√σ ≈ 0.32 (0.53 conjectured). In z's L (= l/2) that is L√σ ≈ 0.16–0.27. The 0.7–1.3 range
    there is the SF/TPL Monte Carlo coupling window (spatial), not van Baal.
    Fix: 0.16–0.27 → 2.1 is about 3–4 doublings, not "two or three". The closing interval "[≈ 0.7, ≈ 4.2]" becomes "[≈ 0.16–0.27, ≈ 2.1]"
    (time extent).

15. Closing, "The useful output is a sharp, finite statement of what the crossover needs: z(2L) < z(L) for L√σ ∈ [...]".
    WRONG statement. Strict decrease on a finite window does not reach 0.022: the comparators decrease weakly or tend to 1.94 and above.
    What is needed is that the decrements add up to z(L_start) − 0.022. Given (UVz), that is just z(L*) < 0.022 at the far end,
    i.e. (IRz′) itself. The doublings add nothing unless a quantitative start value is proved.
    Size: the nonzero-mode free SU(2) gas alone gives z ≈ 5.8 on this geometry (my computation, 6 transverse dof, same torus), plus the
    toron term. So the decrements must total ≳ 6 over 3–4 doublings, ≳ 1.5 per doubling, against a perturbative rate of order 0.1.
    Fix: restate as "z(L_start) ≤ Z₀ (small volume) and Σ decrements ≥ Z₀ − 0.022 across the window". Say that this is (IRz′) plus a
    start bound, not a weaker target.

16. Verdict, "no single-coupling step-scaling inequality removes the gap-strength content".
    OVERCLAIM. It is universally quantified over couplings, but only SF, TPL and z were examined. §7 itself leaves "look for a scheme
    whose large value bounds the seed ... or show none exists" open, and M157 does not forbid one (§7).
    Fix: "for SF, TPL and the seed coupling z, the gap-strength content sits in (SC) (SF/TPL) or in (IRz′)/(SS) across the crossover (z);
    whether some other scheme makes (SC) provable from u is open". Keep the (C) label, and do not phrase it as a no-go.

17. §5/§7, "one number u(L) cannot control the whole block-spin effective action ... the seed is a statement about that action (a mixing or
    purity bound on a box)" and "the seed bounds a mixing quantity of the blocked measure over a whole box (h₂ ≤ E with Dot's 3³ template)".
    Inconsistent with §8. (B1)'s seed is z_a, a single partition-function combination: one number, and §8 uses it as a coupling. h₂
    with the 3³ template is Dot's β = 1 cap seed, a different object.
    The real obstruction for SF/TPL is different: another observable on another geometry, with no inequality linking it to the
    periodic purity.
    Fix: drop the "one number" argument and name the correct obstruction.

18. §6, "(SS) are finite-dimensional statements about one coupling", and §6/§7, "the perturbative window and (SS) are new".
    Each value u(L) is one number, but establishing it needs the continuum measure at scale L. That is infinite-dimensional, and its
    existence is open.
    Step scaling in the perturbative window is the standard ALPHA/LSWW programme, so it is not new as a statement. Only a rigorous proof
    would be.
    Fix both wordings. "In principle provable" (§6) should be GUESS: no constructive result gives the continuum SF coupling or a
    quantitative remainder bound on u ≤ u₀.

19. §5, "Dot, Gemini B56: ~9× over the cap".
    The number checks out: #323 @2b06783, Batch 56, .1332 = 9.05× the .014634589613 cap (BOARD, Lane C, 16:08 UTC Dec 27). But "B56"
    collides with Lane B's B56 (the X58 break pass).
    Fix: write "Gemini Batch 56 (#323 @2b06783)".

20. §8 definitions: checked, correct.
    Z_a(axis i = n, others 2n) = Tr_S T^n and Z_a(all 2n) = Tr_S T^{2n} on the same spatial cube S of side 2n. So
    2n log λ₀ − 2n log λ₀ = 0, the volume-extensive vacuum energy cancels, and z_a = 2 log(1 + ν(n)) − log(1 + ν(2n)) on spatial side 2n.
    The transfer direction is the short axis (extent n).
    Minor: max_i is redundant on the hypercubic lattice, since the four terms are equal by symmetry. And 2⌈L/a⌉a ≠ 2L before the limit.
    (a) is correct as relabelling. (b)'s ⇔ is correct up to strictness.
    Add the two-sided bound log(1 + ν(L)) ≤ z ≤ 2 log(1 + ν(L)). It also gives z ≥ 0 and replaces (d)'s heuristic for z → ∞.

21. §4 filter.
    The free Maxwell, compact U(1)₄ Coulomb (σ(u) − u is nonperturbatively small, so c₀u² fails) and 5D weak-coupling (g₅²/L decreasing)
    statements are fine as C.
    Note that passing M157's filter is a necessary condition only. M157 filters proof steps, and §4 applies it to the target. A target
    false on the comparators passes trivially, and this says nothing about provability. Say so.
    Also, §8 needs the explicit remark that z is not admissible under §1: it violates (P) (z → ∞ logarithmically, not u = g² + O(g⁴)),
    so §3's c₀u² iteration does not apply to it. (c) and (d) re-pose (SS) in a decreasing form with a rate → 0, and §3's count must be
    redone for that form.
