# The β ≈ 1 wall: one-page map of every route tried

21 December 2026. Lane B, consolidation only (no new mathematics). SU(2), standard Wilson β = 4/g² (the repo convention).
Target throughout: cutoff-uniform D(u+b) ≤ q D(u), q < 1, for the registered Wilson shear under the ordered limits of #64/#210.
Labels: **proved**, **checked** (numerics or audit), **claimed** (outside, unrefereed), **open**.

## The wall in one line

Every route either works only at strong coupling (β ≲ 10⁻¹ at best), or reduces at β ≈ 1 to a statement that is the gap itself. The decisive missing input, by #128 §5, is an a priori all-β mixing bound ξ(β) ≤ C e^{cβ} with c < 6π²/11 ≈ 5.38, which is stronger than a gap.

## Routes

**1. Strong-coupling cluster / transfer expansions (#23, #232 Thm SC, SC′, FU 9, 12).** Proved: uniform q < 1 for the registered/model source at β ≤ 1.73·10⁻⁷ (sharp rate), 5.6·10⁻⁵ (Fernández–Procacci), 1.49·10⁻³ (girth 4); a gap there has been known since the 1970s. Stops at the polymer expansion radius. To reach β ≈ 1 it would need a convergent expansion there, which no known expansion gives. Not a route to the wall.

**2. Single-link Dobrushin (fsnd-REPORT; Lane B audit).** Proved: TV version, β < artanh(1/18) = 0.0556, gap ≥ −log(18 tanh β). Checked: chordal-W1 version with vMF sensitivity β/4 gives α = 4.5β, so β < 2/9 with no gauge fixing. Claimed (4Y-M, unrefereed): forest gauge gives 1/3, three-link blocks give 0.345; their own v4.29 page also lists 2/9 as the ungauged Dobrushin ceiling, matching the independent check. Their "one cube" continuum reduction is a Dobrushin–Shlosman condition uniform along the continuum tuning, which is the a priori mixing input of route 5 in another form, and their page says it fails at fixed cube size for large β (consistent with route 3). Stops at single-link sum 1. Also proved (fsnd §2): Dobrushin and SZZ rates cannot meet the shear requirement (R) at any β.

**3. Block Dobrushin–Shlosman, computer-assisted (Lane B stages 1–2).** Exact condition: α_B = |B|⁻¹ Σ_(j∈∂B) c_(B,j) < 1, with a sup over all boundary conditions. Checked: couplings built from local updates blow up by β ≈ 1 (α ≈ 570 on a 12-link 3D block) and are 5× too weak even at β = 0.2. Lower bounds (α ≥ 0.14–0.49) do not decide. Open: a certified joint-block W1 bound. Infeasible at any affordable 4D block size with present methods.

**4. Bakry–Émery / SZZ (#232 FU 11–13; Lane D H8).** Proved (SZZ, outside): log-Sobolev and clustering for β < 1/12. Checked: the sharp Hessian bound Hess S ≤ 8β (H8) would move this to β < 1/8; parked, strong coupling only. Multiscale Bakry–Émery needs a transfer bound (MBE-3) that nothing in the repo supplies. To reach β ≈ 1 it would need Ric − Hess S ≥ ρ > 0 on effective block measures, which is open with no candidate.

**5. Bałaban multiscale RG (#24, #26, #59–#61, #91–#126, Balaban roadmap).** Proved: free-field and one-step pieces; one-step large-field constants close only at β ≥ 10⁴⁰. By #128 §5 that alone is not the obstruction: an RG valid at very large β suffices if the multi-step errors are summable along β_j ≈ β_0 + j(11/(12π²)) log L. Open: (i) multi-step summability (a large, standard program); (ii) the a priori mixing bound at the stopping coupling (the real wall). RG carries an a priori bound but never produces one.

**6. 2D O(n) transfer (#128; OpenAI math repo, unrefereed).** Checked: their a priori input (curvature of a continuous twist) has no gauge analogue. Constant boundary rotations are gauge transformations (Elitzur), and the only topological twist for SU(2) is Z₂ center flux, which is discrete. Open: a continuous gauge-invariant twist family; none is known.

**7. Shear-chain criteria (#64 (6), #207, #209, #210, #214–#216, #225, #227, #232 Prop EQ).** Proved: positivity, filter identity, log-convexity, ordered-limit transfer, power-law losses only (#214); the target is equivalent to a gap of the selected spectral measure ν (#232 Prop EQ). Every named open estimate (uniform floor r ≥ 1+η, band fraction μ_u([M,D]) ≥ A e^{−γℓ}, cross term X/E ≥ c) is a spectral lower bound. To push through at β ≈ 1, the gap itself must hold.

**8. Thermodynamic and partition forms (#21, #22).** Proved: the open estimates of #12, #15, #17, #18 are each the gap restated (shifted-boundary pressure decay). Not easier targets.

**9. Spatial screening (#229, #230, #231).** Proved: cross-odds and signed replacement for confined sources; endpoint contraction on good ladder runs at large β; filter cancellation under temporal projection. Open: a relative decay bound for the marked shear averaged over retained wall data, a joint defect-count bound, and uniform variance loss after temporal updates. Each is a decay statement at the scale of the gap.

**10. Marked temporal bridge (#282, #285).** Proved: exact split into a contact-free trace ≤ (1−θ)^(−3/2) R_k plus one seam covariance; the forecast gradient equals β times a source/face bridge covariance; exact single-link face law. At β ≈ 1 the quotient is trivially ≤ e^{2θβ} R_k. Not the wall: what remains only improves powers of β in the continuum, and #255 already pays β².

**11. Cut-gradient / heat-bath criteria (#255, #283 §1, Lane B GRADIENT-WALL).** Proved: #255's contraction criterion needs a source-relative lower bound on cut-gradient energy. In Kogut–Susskind form, Σ_e E_π|∇_e f|² = 2aβ⟨W,(H−E0)W⟩ exactly, so that lower bound is the source-sector gap; a finite set of redraws loses only O((aβΛ)²). Checked: naive absorption of #283 §1 into #282 §1 fails with present constants (5/2 > 1). Restatement, not a route.

**12. Collective source retention (#281, Lane C).** Proved: vacuum-sector full-cut retention is automatic, relative to the filtered innovation (Thm VR); on the ring it is an exact unequal-arc quotient (Thm RA); vMF Poincaré constant 1/3 for every κ (Lemma FP). Open: a physical lower response by a fixed cutoff-independent pilot family, which is source-relative gap information.

**13. Center frustration (#283, #284, Lane D testbed).** Proved: exact conditional center-Ising law; Lemma VF cone filling; Thm EN (marked frustration O(1/L_min + β^(−N)) plus a mark cost). Checked (unmarked MC): at β = 1, bad-face clusters percolate (χ ≈ 740), annealing lowers U by 30%, and the center part is about 27% of the deficit, so Lemma VF is vacuous for β ≤ 2.5. Past β ≈ 2.3 the center sector sits in its ground state. Open: (R1) for β ≥ β₁ uniformly in L; a |b|-weighted repair bound; the same statements under the marked law.

**14. Abelian control (#232 FU 10).** Proved: U(1) Maxwell meets every structural input of the shear chain and is gapless. Any closing step must use nonabelian input.

**15. Fixed-width strips and finite cube chains at β ≈ 1 (#293–#306, #308, #315, #316; added 22 Dec).** Proved as described (internally audited, not refereed; the exact-arithmetic checkers for #295–#311 and #315 are described but not committed, and every input is an unmerged draft, so treat these as reproducible only once the checkers land): length-uniform explicit transfer gaps for the full physical SU(2) theory on fixed cross-sections at β ≈ 1: one-cube-thick strip for 1 ≤ β ≤ 1.13 (open and periodic, #300–#308), 2×1 cells λ₂/λ₁ ≤ exp(−0.00025) (#303), 2×2 cells λ₂/λ₁ ≤ exp(−10⁻⁶) at β = 1 (#315); finite face-glued cube chains up to 393,215 cubes with excited ratio < 0.9903 (#296), the recurrence deteriorating with length (#295). These are the only rigorous results in the repo AT β ≈ 1, but they are quasi-one-dimensional. Stops at fixed transverse width: the certified gap shrinks by about 250× from 2×1 to 2×2 cells, so the method gives no width-uniform bound. To push through it would need a gap uniform in the transverse width, which is 3D-volume uniformity at β ≈ 1, i.e. ranked item 2 below. Heuristic (lane-b/STRIP-WIDTH-SCALING-2026-12-22.md): the local activity scale at β = 1, u = I₂/I₁ = 0.24, is about 2–3× above the bulk polymer convergence scale (≈ 1/8.3 from 3D animal growth), so no width-uniform version of the same expansion should exist there.

**16. Poincaré / Fisher reformulation of the a priori input (#317 Theorem R; added 22 Dec).** Proved: aΔ ≥ ½ log(1 + 1/κ₁), κ₁ = R(h₁)·I_π(h₁), with R the vacuum-slice Rayleigh quotient of the first excitation and I_π the vacuum-weighted Fisher information of the transfer score. Exact for Gaussian transfers. Lane B review (lane-b/REVIEW-PR317-Theorem-R-2026-12-22.md): Theorem R also holds with the gauge-averaged score s̄ = ∇ log K̄ (temporal links integrated), which is automatically horizontal and has Cov(s̄) ⪯ Cov(s). In #317's SU(2) one-link toy this brings the bound to within 0.5% of the true gap for β = 0.5 to 6; with the raw score it was as much as 1.46× below. Stops at: by the Kogut–Susskind identity (GW), C_P(π) = 1/(2aβΔ) exactly, so bounding R or C_P(π) is the gap restated, not a softer a priori input. The Langevin shortcut C_P(π) ≤ C_P(μ) squares ξ (#317 Prop LZ). Turning a Langevin gap γ into spatial decay with Lieb–Robinson locality gives rate γ/(2v), about m²/3 against the true m in the free field (lane-b/LANGEVIN-ROUTE-2026-12-22.md). So getting inside the window needs diffusive locality, which amounts to a Hessian floor at scale ξ, and that floor fails for Wilson (#291 §4). Neither reformulation bypasses item 1.

**17. Continuous holonomy twist to the 't Hooft vortex (#318, Lane C; added 22 Dec).** Proved: a Schrödinger-functional boundary-holonomy family Z(α), gauge-invariant, even and 2π-periodic, with Z(π) = Z_vortex exactly. A fixed-frame substitution cannot give the O(n)-type curvature bound (Prop. G): gauge averaging kills the abelian cancellation, leaving a bound that grows like L. Lane B review (lane-c/REVIEW-by-Lane-B-holonomy-twist-PR318-2026-12-22.md): Prop. G holds for every configuration-independent generator field and every profile. Via 't Hooft's flux decomposition Z(π)/Z(0) = (Z₊ − Z₋)/(Z₊ + Z₋), ΔF(π) ≥ 0 is proved. Stops at: the gauge analogue of the O(n) Prop. 3.1 is false for U(1); the Coulomb ΔF(π) is flat in L. A uniform δ(L) → 0 would therefore mean electric-flux confinement at every β. That has no Mermin–Wagner-type soft proof and is no easier than item 1.

## Ranked open inequalities that still look genuinely open and nontrivial

1. **A priori all-β mixing for 4D SU(2):** ξ(β) ≤ C e^{cβ} with c < 6π²/11, or at least an exponential clustering bound at every fixed β ≤ β_RG with controlled growth (#128). This is the wall. It is stronger than the gap.
2. **Fixed-spacing lattice gap at β ≈ 1, by any rigorous method:** a sub-case of 1, and currently stuck at 1/3 (claimed) or 2/9 (checked) in full 4D volume; at β ≈ 1 only fixed-width strips are proved (route 15), with bounds that collapse as the width grows. A certified block condition (route 3) is the only finite-volume candidate, and no certification method reaches β ≈ 1.
3. **Center sector, nonabelian-specific:** (R1) for β ≥ β₁ uniformly in L and a |b|-weighted frustration bound, under the marked law (route 13). This is where SU(2)-specific structure (center, Casimir) enters; it bears on the crossover region rather than β ≈ 1.
4. **Multi-step Bałaban with summable errors** along β_j (route 5 (i)). Large but standard; it does not cross the wall, but it is what the a priori bound in item 1 would be plugged into.

Everything else in the repo's open lists (routes 7–12) is the gap, or a source-relative form of it, restated.

## Handoff note for Codex Astra 2

- **Proved / checked:** as labelled per route above; sources are the PRs and lane folders cited. No new mathematics in this note.
- **Open:** the four ranked items. Items 1–2 are the β ≈ 1 wall; item 3 is the most nonabelian-specific; item 4 is infrastructure.
- **Next step:** do not reopen routes 7–12 as independent targets; each is equivalent to the gap. Pick item 3 under the marked law (main thread, #284) or item 1 via a gauge-invariant a priori input (no candidate yet; #128 §3 lists why the 2D one fails).
- **Checker:** none for this note. Per-route checkers are in the cited PRs (e.g. `python3 -I check_marked_bridge_seam_split_20261221.py` on #285) and in /mnt/project-files/yang-mills/lanes-20261221/.
