# REVIEW-M143 (adversarial, fresh reviewer, Dec 25). Read-only; Dot's notes read as claims.
Read: DRAFT-M143.md; m137 (final, review, audit note); m106; m117; m120; m124; m134; m140; BOARD (M72b, M98 Lemma BI, X58, B67, B69 line);
Dot @ research/dot-ir-r7-20261223: mixed-aspect bootstrap, binary-escort direct, first-cross cancellation, β = 1/2 seed, finite-seeds audit,
odd3 backward grid. Numbers recomputed with mpmath (inline, not certificates).

**Overall: HOLD WITH FIXES.** The core lemma (ii) is right: log(1+h₂) = log Z(3³×2) − 2 log λ₀, κ cancels (54 = 2·27), 108ε is the correct
triangle constant, and the annealed form is exact. Two comparison claims are wrong as worded ((v) "looser than TERM", (vi) "Wilson-equivalent
β ≈ 0.6–1"), and (iv) overstates what the reference may lack.

## (i) Chain needs only (T) + seed. OK, with scope FIX
- Checked against Dot's three lemmas: the cross identity is exact algebra on any B; the binary escort extremizer and the d_r ≥ g_r(ν) bounds use
  only Z(n,S) = Tr T_S^n with T ≥ 0 at the two lengths involved; the first-step cancellation s·z + a₀ = 2log(1+h₂) − log(1+h₄) ≤ 2log(1+h₂)
  needs one T on 3³ at times 2, 3, 4. Every later bound is monotone in the input, so a cap on h₂ alone is meaningful. True for S′ with (T).
- FIX 1 (range). (T) at side 2 and 3 in EVERY axis is a nearest-neighbour, one-step-transfer property. For an action of range r in some axis,
  Z(2) on a 2-periodic direction wraps the interaction and is not Tr T² for any T; odd sides fail for r = 2. What replaces "time 2" is the
  r-scaled chain: B_r(n) := B(rn), slab transfer T_r with Z(kr) = Tr T_r^k, seed on (3r)³ × 2r, shapes r·(2,3,4,8), constant 108r⁴, ε* / r⁴.
  And T_r must be positive self-adjoint, which needs RP at slab scale; rectangle-type improved actions are generally not RP. So (i)/(ii)
  apply to S′ = an exact block marginal (which inherits (T), see (iv)) or an RP nearest-neighbour action, not to "any S′" in practice.
- FIX 2 (axes). The seed is used in every axis (cancellation "whichever coordinate doubled first"). State h₂^(i) ≤ cap for each axis i, or
  hypercubic symmetry of S′ (true for an isotropic fine lattice with a hypercubic kernel).
- FIX 3 (which chains are V). V for 2,3,4,8 (M137), the .009 grid (B67 re-ran it), odd-3³ .0087/.00875 (B66). Dot's H = .0094 template
  (backward escort linear homogeneity, mixed-grid n₀ = 8 template) is not board-audited (B69 pending): C.

## (ii) 108ε. OK, two small FIXes
- Sites: 3³×2 = 54, cylinder 27t; λ₀ = lim Z(t)^{1/t} holds for T ≥ 0 trace class (multiplicity irrelevant); sup over all t is in ε's
  definition. κ cancels. Correct and tight as a triangle bound.
- FIX 4 (sign). With δS = S′ − S − κ|Λ|, log Z′ − log Z = −κ|Λ| + O(ε|Λ|): write "+κ·27t" (and "+27κ" for λ₀), or flip κ in ε's definition.
- FIX 5 (annealed). The annealed condition is not a norm: it is exactly |Δlog Z + κ|Λ|| ≤ ε|Λ| on 3³×2 and on 3³×t for all t (or as t → ∞).
  So the annealed "neighbourhood" is a restatement of "F(S′) is within 108ε of F(S)", F := log Z(2) − 2 log λ₀. Say so.
- Finite ε at all? Sup: on compact SU(2) with a normalized kernel with bounded positive density (D37's soft map), S_eff is bounded, so ε_sup is
  finite, but its natural size is O(kernel strength) per site on rough coarse fields; asking 1e−5 uniformly over ALL coarse configurations
  (Haar-typical rough ones included, nonlocal tails included) is far stronger than needed and the "finite-range ⇒ Σ‖δS_X‖" remark does not
  apply to a nonlocal marginal. Noncompact/Gaussian (Maxwell): ε_sup = ∞ for any mismatch of quadratic forms. Annealed is always finite.
  Recommend: annealed form as the main statement, sup as a sufficient local check only for compact groups.

## (iii) Radii. Arithmetic OK; labels FIX
- Recomputed: β = 1/2, cap .0059: 1.38e−5 (.005926: 1.40e−5); β = .6, cap .009: 9.46e−6; β = .62, cap .0094: 8.52e−6; β = 1, .0063/.0094: 2.85e−5.
- FIX 6. β = .62 with .0094 uses the unaudited template (C). With the audited .009 grid: m = 5.23e−4, ε* ≈ 4.8e−6 (V given B67).
- FIX 7. β = 1/2 can use the .009 grid too (same input form, V per B67): ε* ≈ 4.2e−5, V, instead of 1.4e−5 with the float-only .0059.
- FIX 8. The β = 1 line is C (h = .0063 is M140's LO strong-coupling estimate, cap .0094 is C). The section header "V given certified numbers"
  must not cover it. h values .004402 (V, M137 + z3), .007970/.008472 (V, B67) are proved.

## (iv) Lemma BI and the RG deliverable. Logic OK; FIXes
- BI (M98 for factor 2^k; X58 for general integer l): normalized product kernel ⇒ Z_coarse(n) = C^{|n|} Z_fine(ln) on fine tori tiled by blocks;
  the per-site constant cancels in h₂ exactly as in d. (T) for the exact marginal: Z_coarse(t, S) = C^{|Λ|} Tr((P_G T_{f,lS})^l)^t, positive
  self-adjoint, every axis, every coarse side ≥ 1 (fine RP, Osterwalder–Seiler). Kernel paths that wrap on small coarse tori do not break
  normalization (product of normalized densities in V). "RP of an approximate blocked action not needed": correct.
- FIX 9 (wording). "all unions of blocks" → "all coarse tori (fine tori tiled by blocks)"; write P_G and the fine slice lS in the trace.
- FIX 10 (reference, overclaim). "The reference needs no (T) and no RP" is true only for the logic, which uses F(S_ref) ≤ log(1+h) with F defined
  from partition functions (λ₀ as a limit, or limsup). Every known certificate (Dot's G = √μ K_G √μ, interlacing, λ₀ ≥ 1) needs a positive
  ONE-STEP transfer with Wilson-type single-plaquette class-function structure (positive character coefficients). An RG output with rectangles
  or longer loops has no such certificate method. Say: "needs no RP for the logic; any Dot-type certificate needs a nearest-neighbour positive
  transfer of the reference".
- FIX 11 (quantifiers). Say whether S_ref is one action independent of a (then M117's hidden input, convergence of the exact marginals as a → 0,
  is required), a finite family, or an a-dependent family with a uniform certificate.
- FIX 12 (necessary vs sufficient). "The RG must deliver" → "a sufficient deliverable is". By BI it is a route to (B1_mix) at ℓ = l, not a
  new condition. Block size 3l√σ ≳ 3.3–3.4 is GUESS (M124 spectral model; M134 ℓ√σ ≈ 1.1–1.15), not C.

## (v) Volume factor and the comparisons. FIX (the TERM comparison is REFUTED as a strength claim)
- "Seed box's factor, not the chain's": correct (V), and it is the input-level matching that M120 (iv) flagged as new; credit M120 (iv).
- vs M120 (iv): fair (same block scale ≈ a(β = 1), Wilson-like reference); 10⁵–10⁸× looser per site stands, modulo osc vs sup (factor ≤ 2).
- vs TERM (n_c = 8): apples to oranges. TERM's 3.4e−7 is an osc(e) bound (J-density ≲ 7e−7) per coarse site at l√σ ≈ 0.25; M143's is sup/annealed
  per coarse site at l√σ ≈ 1.1, a site 375× larger in physical volume. Per unit physical volume M143 needs ≈ 7e−6–1e−5 σ², TERM ≈ 9e−5 σ²:
  M143 is ~10× STRICTER. In absolute terms M143 needs ≈ 1.5e−3 on log(1+h₂) against TERM's ≈ 0.022 margin on z. Norm order: annealed ≤ J/osc ≤ 2·sup.
  Replace "30× looser" by these statements.

## (vi) Where the obstruction went. Reasoning OK; one REFUTED number
- REFUTED: "σl² ≈ 1.2, Wilson-equivalent β ≈ 0.6–1". At LO strong coupling σa² = −log r₁(β): σa² = 1.21 ↔ β ≈ 1.27; β = 0.6–1 ↔ σa² ≈ 1.91–1.43
  (a√σ ≈ 1.38–1.19). Worse for the route (C, LO): Wilson h₂ ≈ 27u⁶ + 81u⁸ + 324u¹⁰ is .0063 at β = 1, .011 at 1.1, .026 at 1.27, so a Wilson-class
  reference crosses the .0094 cap near β ≈ 1.05 (l√σ ≈ 1.16). At l√σ ≈ 1.1 no Wilson-type reference can be certified even in principle; the
  certified ones (β ≤ .62) sit at l√σ ≳ 1.37 (box 3l ≳ 4.1/√σ, near (B1)'s 4.0–4.6). This strengthens "the reference must be the RG's output",
  and with FIX 10 that output has no certificate method.
- "Equivalently ... (FLUX-SEED)/(B1_mix)": FIX 13 → "(iv) is one sufficient route to (B1_mix); (FLUX-SEED) is a stronger sufficient form (M134)".
  The 1.5e−3 is the β = 1/2/.0059 margin; state which reference and cap the number belongs to.
- M72b's 20–40% is at l√σ ≈ 1.48 (N), not 1.1: say so.

## (vii) Falsifiers. OK, wording FIXes
- Maxwell: log 1.182 − log 1.0094 = 0.1579, /108 = 1.46e−3 per site: OK (h₂ computed directly, M120 §1, no RP needed). Note it is a consistency
  check: given (i)+(ii) are V, every gapless theory fails automatically. Z₂: "ν ≥ 7 − o(1) in large boxes" (M134's form).
- FIX 14: "no (T) on periodic exact blocks is used" is garbled; (T) on periodic exact blocks IS used. Mean: "only periodic tori are used;
  X61's twisted tori are outside the construction".

## Labels
(i) V (scope FIX 1–3); (ii) V (FIX 4–5); (iii) V for β = .5/.6 numbers, C for tolerances .0059 and .0094 and the whole β = 1 line;
(iv) V logic, GUESS block size, C reading; (v) C, rewrite; (vi) C with the REFUTED number fixed; (vii) V. Not huge: a perturbation lemma that
moves the matching to the seed box; the crossover stays.
