# REVIEW-M149 (adversarial reviewer, fresh; did not write the draft). Dec 25.
Read: m149/DRAFT-M149.md, m149/scale.py (run, output reproduced), M143/M144/M145/M146 finals, M121 (+ M124 erratum), BOARD.md M72/M72b/M98/M99,
PROOF-SKELETON.md, theorem-b/CONDITIONAL-THEOREM-B.md on /home/claude/pr-tb/conditional-theorem-b-2026-12-24, lane-b B68 and B69.
Side computation (not a file in the repo): σa² = −log u − 4u⁴ with u = I₂/I₁ (first strong-coupling correction; coefficient 4 from memory, C).

## Overall: HOLD WITH FIXES
The bottom line survives: no present result turns a fixed-β Wilson seed into (B1) uniform in a, and the missing piece is the crossover.
But one stated direction of error is wrong (REFUTED, (ii)), the bridge (R) is stated in a stronger form than the board needs (so (iii)'s
"radius" count measures the wrong thing), the rectangle/self-adjointness item misreads M145 (v), and several labels are too strong.
Fixes 1 to 13 below. None of them changes "not a gap proof, not huge".

## Per-claim

### (i) (R) as the only bridge: FIX (claim "only" not shown; (R) stated too strongly)
- What (B1) is about (checked in CONDITIONAL-THEOREM-B §2): z_a(⌈L/a⌉) = max_i[2 log Z_a(n, 2n, 2n, 2n) − log Z_a((2n)⁴)] for the FINE
  Wilson measure at β(a). It is not a statement about approximate RG outputs. By Lemma BI (M98, V; X58 for general l) it equals z of the
  EXACT unnormalized block marginal, which is a torus-indexed family of non-local marginals, not one coarse action, and which satisfies (T)
  by itself (M143 (iv), M145 (vii)). The draft's "family of effective measures μ_a produced by the UV steps" and "the effective action of
  μ_a on the seed box" blur this. FIX 1: say "(B1) is about fine Wilson; via Lemma BI it is the same number for the exact block marginal;
  there is no single effective action, only marginals on each torus the chain uses, with shape-independent normalization (M98's warning:
  a wrapping-dependent normalization shifts z at its own order)".
- The seed box is not (B1)'s box. Dot's 3³ × 2 entry feeds the chain, which gives (B1_mix) (M120/M121), which implies (B1). FIX 2: name
  (B1_mix) as the intermediate, or the reader thinks a 3³ seed is (B1) directly.
- (R) is a sufficient bridge, not the bridge. M143 (ii) states the actual condition: |F(μ_a) − F(A*)| ≤ log((1 + cap)/(1 + h₂(A*))) on
  3³ × 2 (and the cylinder 3³ × t), with F = log Z − 2 log λ₀. The per-site sup norm is "far stronger than needed" (M143's own words), and
  M98 (b) says an approximate reference needs no RP and no admissibility, only |z_exact − z_approx| ≤ η. Bulk (per-site constant) changes
  cancel exactly. FIX 3: state (R) in this F form, with the sup-norm version as one sufficient condition.
- Other forms the draft omits, each a genuinely different way a Wilson seed could enter:
  (a) quantifiers (M143 (iv)): one reference independent of a (needs convergence of exact marginals, M117's hidden input), a finite family,
      or an a-dependent family with a uniform certificate. (R) as written allows only the first.
  (b) kernel freedom: the block map is a choice. M72b shows it moves the projected coupling a lot (at l√σ ≈ 1.48 from β 2.3: (0.744, +0.023)
      at w = .25 against (1.099, +0.017) at w = .5). So "the" effective action in (R) needs "for some admissible kernel".
  (c) seed transport (M99): a per-step inequality z_{φ(β)}(2n) ≤ z_β(n) + ε along the AF-tuned flow, with a Wilson seed as base case. M99
      did not kill the AF-tuned SU(2) scheme. Each step is again a marginal-vs-Wilson comparison (M96 row 6), so it reduces to (R)-type
      F comparisons scale by scale, but it is a different bridge in form and uses Wilson references throughout.
  (d) (UVz) + (IRz′) (Theorem B §2): continuum limit of z and its value; a Wilson seed does not touch it.
  FIX 4: replace "only through (R)" and "Without (R) the seed gives nothing uniform in a" by "every bridge on the board ((R) in F form,
  its a-dependent and kernel-dependent variants, M99 transport) is an F/z comparison between the exact block marginal and a certified
  reference at the block scale; none is supplied". Drop the V label from that sentence (it is C: a survey of the board, not a theorem).
- Answer to the brief's question (1): yes, B1 refers to a different measure than Dot's seed (fine Wilson at β(a), equivalently the exact
  marginal), but no alternative identification makes a Wilson-β seed connect without an F comparison. The draft's conclusion holds once
  (R) is weakened to F form.

### (ii) Leading-order scale: REFUTED in one sentence (direction), FIX in the rest
- Numbers reproduced: u(1) = .2402, σa² = 1.426, a√σ = 1.194; a√σ = 1.1 at β = 1.270 (scale.py, OK). Convention S = β Σ(1 − ½tr), so
  β = 4/g² is the standard SU(2) β and u = I₂/I₁ is right (same as M146).
- REFUTED: "higher orders lower σa², so the true β is somewhat larger". If the true σa²(β) lies below leading order and both decrease in β,
  the true curve reaches the target σl² = 1.21 at a SMALLER β. With the first correction −4u⁴ (C, from memory; the sign is robust, since
  surface deformations add positive terms to W and so lower σ): a√σ(1) ≈ 1.189, and a√σ = 1.1 at β ≈ 1.23, not above 1.27.
  FIX 5: "the true β is somewhat smaller (≈ 1.23 with the u⁴ term)".
- Size of corrections: the u⁴ term shifts σa² by 0.9% at β = 1, 2.6% at 1.27, 14% at 1.9. Against Monte Carlo (from memory, C): the
  strong-coupling series is reliable up to roughly the roughening point β_R ≈ 1.9 for SU(2), and fails above it (e.g. β = 2.2: LO+u⁴
  gives a√σ ≈ .76, MC ≈ .47). So a√σ ≈ 1.19 at β = 1 is reasonable to about 1%; OK with the label C.
- The block scale is a GUESS, not "l√σ ≈ 1.1". M121 puts the threshold at ℓ√σ ≈ 1.05; M124's erratum moves the box to ≈ 3.43/√σ, i.e.
  ℓ√σ ≈ 1.14; and h₂ is sharp in ℓ (5% in ℓ moves h₂ ~2×). The matched β moves a lot: ℓ√σ 1.05 → β ≈ 1.37–1.44; 1.10 → 1.23–1.27;
  1.14 → 1.12–1.14 (LO+u⁴ to LO). FIX 6: quote the range and the GUESS label (M121/M124) wherever "l√σ ≈ 1.1" appears, including (i),
  whose "(V, definitions)" label currently covers it.
- "β = 1 is ~10% coarser than the block": with the range it is 4–13% (1.19 against 1.05–1.14). FIX 7.
- "Dot's β = 1 target is the right scale": acceptable as C only if it says "matched on σ alone". M143 (vi) shows σ-matching does not match
  h₂: Wilson's leading-order h₂ on 3³ is .0063 at β = 1 and crosses the .0094 cap near β ≈ 1.05, while the continuum spectral model at
  the same σ-scale sits below the cap; and M72b says single-plaquette projections of the RG output miss σl² by 20–40%. FIX 8: add this caveat.

### (iii) The three failure counts: FIX (and the heading's V label)
- Label: the heading says "(V, from M143–M145)", but the radius is C, the coupling sizes are C from memory, the rectangle point is C
  (Lüscher–Weisz from memory). And "(R) fails" is an overclaim: nothing shows (R) false; it is not supplied. FIX 9: "(C) (R) is not
  supplied at the present certificate scope, for three reasons".
- Radius count: FIX. 2.85e−5 per site (C, M143 (iii), uses the .0094 cap and M140's LO h ≈ .0063) is a sup/annealed bound on δS per
  coarse site. "O(10⁻²–10⁻¹) per site in adjoint and rectangle couplings" is a coupling size, not a per-site action norm, so the comparison
  mixes units. In sup norm the mismatch is worse (a rectangle coupling δc moves the per-site action by up to ~12·2·δc, about .24 at
  δc = 1e−2). In the F form that the bridge actually needs (fix 3) it is far milder: at LO, dh₂/dβ ≈ .05 near β = 1 (from M143 (vi):
  .0063 → .011 over Δβ = .1), so the margin .0094 − .0063 tolerates a fundamental-coupling mismatch of order .06, about 2000× the sup
  radius. The real failure is the size of the actual mismatch, not the radius: M143 (vi)/M72b's 20–40% miss of σl² by single-plaquette
  projections corresponds to Δβ of order .3, which moves h₂ past the cap (.026 at 1.27). Also cite the board's own N data rather than
  memory: M72b |β_A| ≤ .06 (sign depends on the kernel parameter w), M72 link-sharing (chair/rectangle-type) correlations 2–9× Wilson's at
  l√σ .74–1.48, absolute .01–.05 of Var P. If the "1e−2–1e−1" figure stays, label it C (from memory; e.g. RG-derived Iwasaki action has
  c₁/c₀ ≈ −.09) and say "relative to the plaquette coupling".
- Shape count: FIX (misreading of M145 (v)). (a) With temporal rectangles there is no one-step transfer at all (M144 §4); the object is
  the two-step slab transfer T₂. (b) The problem is positivity, not self-adjointness in the standard form: M145 (v) says T_r* = ΘT_rΘ,
  self-adjoint only in an indefinite form, so T² need not be positive. (c) It depends on the sign (C, Osterwalder–Seiler argument, literature
  from memory): for reflection through a plane of sites, every time-extent-2 rectangle that crosses the plane is symmetric, of the form
  tr(A·θ(A)†), so a NONNEGATIVE rectangle coefficient (same sign as the plaquette) keeps site reflection positivity and gives a positive
  T₂; then M143 (i)'s r-scaled chain (r = 2) applies. NEGATIVE rectangle coefficients, which is the improved and RG-derived sign (tree-level
  Symanzik −1/12, Iwasaki −.331, DBW2 −1.41), break the criterion; Lüscher–Weisz found a non-positive transfer for such actions, and
  Iwasaki/DBW2 runs show short-time effective-mass oscillations. Link reflection fails for any rectangle coefficient. (d) Most important:
  by Lemma BI (M143 (iv), M145 (vii)) the bridge itself needs no (T) for the reference; the obstruction is that no certificate METHOD for
  F(A*) exists for references with rectangles or negative adjoint parts (M144 §5). FIX 10: rewrite the item as "no certificate method
  covers a reference with negative-sign rectangles or β_A < 0 (M144, M145 (v)); with nonnegative rectangles site-RP survives (C), but the
  RG output has the other sign".
- UV count: OK as content ((R) in F form needs uniform-in-a control of the exact marginal down to the block, M117's hidden input;
  board's one-step bounds start at β ≥ 10^44.6, BOARD.md line ~4692). Write 10^44.6 to match the board; PR range #126–#151 not re-checked.

### (iv) What a β = 1 seed gives: FIX (conditional mood, route-dependent gap, overclaim)
- No β = 1 seed exists. Certified: β = .5 (V), .6 and .62 (V), .76–.78 (C, B69). β = 1 is a target with LO h ≈ .0063 (M140, C), and
  M146 (ii) says Dot's β = 1 bookkeeping is spending the .0094 budget degree by degree. FIX 11: "would give".
- "with an explicit number": B69 shows the number depends on the threshold route. E ≤ .009 → audited .009 grid → gap ≥ .0528 (lattice
  units) on window slices of side ≥ 64, infinite volume by B68. .009 < E ≤ .0094 → template route → gap ≈ 4e−32 on sides ≳ 8e28. A β = 1
  certificate near the .0094 cap would be the second kind. Also convert: .0528/a ≈ .044√σ at a√σ ≈ 1.19, two orders below the physical
  0⁺⁺ mass. State both.
- "the strongest fixed-coupling input available and the right target action": REFUTED as worded. It is not available, and M143 (vi)/M144 §5
  say the reference at the block must essentially be the RG output, not single-plaquette Wilson. Keep "the natural Wilson target on the
  σ scale" at most.

### (v) Shortest route: OK with one edit
- (a) and (b) agree with M143 (iv)/(vi) and M144 §5. Add the F form from fix 3 to (b) ("F of the exact marginal lands within the
  certificate margin"), and "≥ 2 parameters" should name the sign problem (negative rectangles, small negative β_A), since that, not the
  parameter count, is what defeats the present transfer framework. "(b) is the mass-gap problem's core and is not touched by any seed":
  say "by any fixed-coupling seed".

### Checker m149/scale.py: OK, FIX 12 (small)
Runs and reproduces the draft's numbers. Add the u⁴ term (labelled C, coefficient from memory) and the ℓ√σ range 1.05–1.14, so the
direction of the β shift and its sensitivity to the GUESS threshold are printed, not asserted.

### Header and labels: FIX 13
"Labels V / C" should be "V / C / GUESS" (the block scale is GUESS). The Inputs line says M143 (vi) is "no Wilson-type reference
certifiable at l√σ ≈ 1.1"; M143 (vi) is C, say so.

## Answers to the brief's five questions, in one line each
1. B1 is about fine Wilson at β(a) (= the exact block marginal by Lemma BI); (R) is not the only bridge in form, but every bridge is an
   F/z comparison at the block scale and none is supplied. Weaken (R) to F form.
2. LO scale is right to ~1% at β ≈ 1; higher orders LOWER σa², so the matched β is SMALLER (≈ 1.23 for ℓ√σ = 1.1), not larger.
3. Radius count compares units wrongly and uses the over-strong sup norm; shape count misreads M145 (v) (positivity, sign-dependent, and
   irrelevant to the bridge logic, relevant only to certifying the reference); UV count OK; "1e−2–1e−1" is C from memory, replace with
   board N data.
4. Not robust: with M124's corrected threshold (ℓ√σ ≈ 1.14) the matched β is ≈ 1.12–1.14, below 1.18. The binding constraint is M143
   (vi): LO h₂ on 3³ passes the .0094 cap near β ≈ 1.05, so the loop-gas ceiling is not what stops a matched Wilson reference.
5. Overclaims: "(R) fails", "only through (R)" (V), "strongest input available", "right target action", "with an explicit number",
   "(V, definitions)" covering a GUESS scale.
