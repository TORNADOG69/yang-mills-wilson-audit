# AUDIT-M110: cold referee audit of CONDITIONAL-THEOREM-B.md (Dec 24)

Auditor: cold subagent. I had not seen any drafts. I formed this view from the primary texts first: #64, #209, #210 (local clone, `git show`), X9, X46, X47,
X49, M106 (with both certify scripts re-run), M107 (BOARD.md line 3766), M102, M101, M103. Only after that did I read REVIEW-M101 and
REVIEW-M107 and grep the other reviews. Nothing on the board was edited except this file.

Checks run (not on the board; script at /tmp/audit_m110_scripts/check_steps.py):
- certify_dot_seed_constants.py: ALL PASS. certify_m107_all_sizes.py: ALL PASS, k = 1 bound **0.605108** (above 0.605).
- mpmath: log(500/473) = log(1/0.946) = 0.0555127; 16C q² + C q⁴ = 0.6051083 (C = 74/43², q = 0.946); e^{0.6051083} − 1 = 0.83145.
- 3,999 random positive transfers (dimension 3 to 11, random gap m, random Hermitian X, random b, s ≤ l₀, l − b ≥ l₀, random δ ∈ [0, l₀]). Checked
  D* = −D, step (b), step (c) and step (d) with C_δ computed exactly. 0 failures; max (b) LHS/RHS = 0.978.

Labels: OK (correct as written), FIX (correct after the given replacement), REFUTED (false). Nothing is REFUTED.

## Findings

**1. §1 object, transfer, H, trace (OK).** Z = Tr(P_G T^t) on the gauge-invariant space, with all electric-flux sectors kept. T is Lüscher's
positive self-adjoint trace-class transfer. H = −a⁻¹ log(T/λ₀). F is #64's full periodic expectation, so it is one positive trace form over every
sector, and no phase or sector selection enters at finite (a, P). D* = −D and D*Ω = (1 − T^b)XΩ ⊥ Ω both need X = X*. That is part of the C
identification (P_q real, time-even about its anchor, h radial), and §1 says so.

**2. §1 hidden identifications (FIX, wording).** Three things the proof uses sit unstated inside "C, as #64/#209/#210 state it":
- (a) the torus is hypercubic, with spatial side equal to time period P. Step (d) uses it: the cube of side N = P/a lies in [m′, 2m′]. #64 says
  only "periodic isotropic Wilson" with period index p.
- (b) the integrality conditions (M101 had them; this file dropped them).
- (c) the explicit arms. "l, s fixed physical offsets" is not enough to check (e).

Replace the last sentence of the first paragraph of §1 ("in X9's notation … and the period.") with:
> In X9's notation F(u) = U_l(s) = Tr(e^{−lH} D e^{−sH} D*), D = [T^b, X], with s = u − b and l = P − u − b − c₀, where c₀ ≥ 0 is the fixed
> physical time thickness carried by the two thick slabs (c₀ = 0 in X9's thin convention; a padding X → T^εXT^ε only changes c₀). U_l(s) =
> U_s(l) because D* = −D. Integrality (C, part of the identification): P/a, b/a, u/a ∈ ℕ along the registered sequence (P ranges over #64's
> "suitable" periods), and l₀ = θP is rounded down to the lattice. The torus is hypercubic: spatial side = time period = P (C; used in §4(d)).

**3. §1 target vs #210's hypothesis (FIX, needed for the claim "in #210's quantifier order").** #210's sufficient hypothesis is a *finite*
statement. For every k ≥ 1, on all sufficiently late extracted periods (depending on k) and all sufficiently fine meshes at each, there must be
one valid aligned watchpoint u ≥ b + kb, before the midpoint, with F(u) > 0 and F(u+b)/F(u) ≤ q, with the same q < 1.
- A limsup bound ≤ e^{−bm} gives this for every q ∈ (e^{−bm}, 1), not for q = e^{−bm}. The finite bound in (e) is e^{−bm} plus a strictly
  positive term.
- The proof gives more than a limsup: a bound uniform in a ≤ a₀ for each P ≥ P₁(u).
- #210 needs b to be a positive integer (physical) and u ∈ bℕ.
- The rest checks. Taking u_k = (k+1)b gives "aligned, u ≥ b + kb". u ≤ (1−θ)P − 2b < P/2 − 2b gives "before the midpoint". F(u) ≥ V_s > 0
  gives "positive F(u)". "Extracted periods" is covered because the bound holds for all large suitable P.

Replace the "Target" sentence of §1 with:
> Target (#210's sufficient hypothesis for this object; Theorem G): a q < 1 such that for every k ≥ 1 there is P_k with: for every suitable
> period P ≥ P_k (in particular every late extracted period of #64) and every registered a ≤ a₀ with P/a ∈ ℕ, the aligned watchpoint
> u = (k+1)b (b a positive integer, physical) has F(u) > 0 and F(u + b)/F(u) ≤ q. (Mesh first at fixed period, then period → ∞; volume = period.)

Replace Theorem B (ii) with:
> (ii) for every fixed physical u ≥ 2b in bℕ: limsup_{P→∞} sup_{a ≤ a₀} F(u + b)/F(u) ≤ e^{−bm}; hence #210's sufficient hypothesis holds with
> every q ∈ (e^{−bm}, 1), in #210's quantifier order (watchpoint u_k = (k+1)b, period late depending on k, all registered a ≤ a₀ at that period).
> Through #210 and #64 (their hypotheses, not ours) this gives a selected gap ≥ sup_q (−log q)/(2b) = m/2.

**4. §2 (B1) (OK) and its "Equivalently" (FIX).**
- (B1) is OK as stated. L > a₀ gives n₀ = ⌈L/a⌉ ≥ 2. The max over i is trivial by hypercubic symmetry. Bulk and Casimir terms cancel exactly,
  because both tori have 16n⁴ sites.
- The equivalence claim is wrong. (UVz) + (IRz′) ⇒ (B1), after shrinking a₀. (B1) does not imply (UVz): it says nothing about the existence of
  lim_a z_a. M103 and REVIEW-M103 themselves say "given (UVz), (B1′) ⇔ (IRz′) up to strictness".

Replace "Equivalently (M103, a relabelling): (UVz) … ≥ 0.978)." with:
> Implied by (M103, a relabelling, not a reduction): (UVz) the fixed-box continuum limit z(L) = lim_a z_a(⌈L/a⌉) exists along the registered
> sequence (true for free fields; at L√σ ≈ 2 it carries the crossover) and (IRz′) z(L) < 0.022 (purity e^{−z} of the thermal state at T = 1/L on
> the side-2L torus > e^{−0.022} ≈ 0.978, hence vacuum weight p₀ > 0.978). Conversely, given (UVz), (B1) ⇔ (IRz′) up to strictness.

**5. §2 (EB_δ): quantifiers of δ, θ and the growth condition (FIX, clarity).**
- The δ quantifier is ambiguous: "a physical δ ≤ (θ − 1/2)P/2" with P free. X46 has a fixed δ.
- C_δ(P) is nonincreasing in δ, since e^{−(δ′−δ)H/2} commutes with P_{≥1} and has norm ≤ 1. So any δ(P) up to l₀ − ⌈N/2⌉a may be used. Say so,
  because §4(d) needs it.
- P_{≥1} presupposes the simple top eigenvalue from (i).
- The growth condition limsup (1/P) log C_δ(P) < m(1 − θ) is stronger than the proof needs. X46's C_δ(P)e^{−m(1−θ)P} → 0 suffices, since
  u and b are fixed. So it is not "the weakest form".
- V_s > 0 at fixed (a, P) is V (M108, X49: e^{−sH/2} is injective and 1 − T^b kills only ℂΩ, so V_s > 0 iff XΩ ∉ ℂΩ). XΩ ∉ ℂΩ for the actual
  slab is itself a C/V* claim. Keep V_s > 0 in the hypothesis or cite it.

Replace the (EB_δ) entry with:
> (EB_δ) Source input (OPEN; X46's form). V_s := ‖e^{−sH/2}D*Ω‖² > 0 at every (a, P), and for each fixed physical s there are θ = θ(s) ∈ (1/2, 1)
> and δ = δ(s, P) ∈ (0, (θ − 1/2)P/2] (a fixed δ is allowed) with
>     C_δ(P) := sup_{a ≤ a₀} ‖e^{−sH/2}D*e^{−δH/2}P_{≥1}‖²/V_s < ∞ and C_δ(P)e^{−m(1−θ)P} → 0 as P → ∞
> (P_{≥1} = 1 − |Ω⟩⟨Ω|, defined by (i); C_δ is nonincreasing in δ; sup_a may be relaxed to limsup_{a→0}). A convenient sufficient form is
> limsup_P (1/P) log C_δ(P) < m(1 − θ). Implied (M102) by (EB) ‖X′(1 + H)^{−k}‖ ≤ C_X V_{s₀}^{1/2} uniformly in a and P (padded X′ = T^εXT^ε) plus
> (VF) V_s ≥ c(s)V_{s₀}, with C_δ ≤ 4C_X²c_k(δ)/c(s).

**6. §3 (i) (OK).**
- M106 Steps 1–9 re-checked by hand: purity, doubling bound, cross identity, the four-step chain, homogeneity, iteration, interpolation, gap and
  thermal factor. Constants re-run.
- n₀a < L + a ≤ L + a₀ gives physical gap ≥ log(500/473)/(L + a₀) = m.
- Lattice side ≥ 2(L + a₀)/a > 2n₀ puts every such cube in a window [2^k n₀, 2^{k+1}n₀] with k ≥ 1. The gap is a property of T_S alone, so it
  holds for all such S.
- The gap is on the whole gauge-invariant space (all flux sectors), because Z = Tr(P_G T^t). Flux-sector ground states are therefore ≥ m above
  Ω. X9's per-sector split is not needed.

**7. §4(a) (OK).** As in 6.

**8. §4(b) (OK).**
- Re-derived: V_{s+b} ≤ e^{−bm}V_s (D*Ω ⊥ Ω, gap); X_n(s+b) ≤ X_n(s); e^{−(l−b)E_n} ≤ e^{−m(l−b−l₀)}e^{−l₀E_n} for n ≥ 1; U_l(s) ≥ V_s.
- Here l is the denominator's arm. See finding 11 for the clash with (e).
- Optional sharpening: the n ≥ 1 sum is U_{l₀}(s) − V_s, so K may be replaced by K − 1.

**9. §4(c) (OK).** U = V_s + V_{l₀} + R. The overlap is only at D₀₀ = 0. The j = 0 terms sum to V_{l₀} because |D_{n0}| = |D_{0n}| (Hermiticity).
V_{l₀} ≤ e^{−m(l₀−s)}V_s ≤ V_s for l₀ ≥ s (true for P ≥ s/θ).

**10. §4(d) (FIX).** The proof is right but two statements in it are wrong.
- (i) "l₀ − δ = m′a" contradicts (EB_δ)'s δ ≤ (θ − 1/2)P/2. With l₀ ≈ θP and m′a ≈ P/2, equality forces δ ≈ (θ − 1/2)P. The correct step is
  an inequality plus monotonicity of ν: l₀ − δ ≥ θP − a − (θ − 1/2)P/2 = P/2 + (θ − 1/2)P/2 − a ≥ ⌈N/2⌉a when (θ − 1/2)P ≥ 3a. The file's 6a
  suffices.
- (ii) "Δ(m′) ≤ 0.605" is false at the stated precision: the k = 1 bound is 0.605108. Use 0.6052. ν ≤ e^{0.6052} − 1 ≈ 0.8316 ≤ 0.832 is
  unaffected.
- The rest checks. R ≤ Σ_{n≥1}e^{−(l₀−δ)E_n}‖e^{−sH/2}D*e^{−δH/2}|n⟩‖² ≤ ν(l₀ − δ)C_δV_s (dropping the left P_{≥1} only enlarges). N ∈ [m′, 2m′].
  m′ ≥ P/(2a) ≥ 2(L + a₀)/a > 2n₀ for P ≥ 4(L + a₀). M106 Step 8 gives d_time(m′, S) ≤ Δ(m′). M107's interpolation, with k ≥ 1 and the bound
  decreasing in k, gives Δ(m′) ≤ 0.6052. Step 9 (p₀ ≥ purity) gives ν(m′) ≤ e^{Δ} − 1.

Replace (d) with:
> (d) R_{l₀}(s) ≤ ν(l₀ − δ)·C_δ(P)·V_s by (EB_δ) (X46: R ≤ Σ_{n≥1} e^{−(l₀−δ)E_n}‖e^{−sH/2}D*e^{−δH/2}|n⟩‖²). With l₀ = θP rounded down,
> N = P/a and m′ = ⌈N/2⌉: l₀ − δ ≥ P/2 + (θ − 1/2)P/2 − a ≥ m′a once (θ − 1/2)P ≥ 6a (3a suffices), and ν is decreasing, so
> ν(l₀ − δ) ≤ ν(m′a). The cube of side N lies in [m′, 2m′] and m′ ≥ 2n₀ (P ≥ 4(L + a₀)), so M106 Step 8 and M107's interpolation (k ≥ 1;
> bound decreasing in k) give d_time(m′, S) ≤ Δ(m′) ≤ 0.6052, and Step 9 (only p₀ ≥ purity is used) gives ν(m′) ≤ e^{0.6052} − 1 < 0.832.

**11. §4(e) (FIX).** "With l = P − u − 2b" clashes with (b)'s convention. In (b), l is the denominator's arm. X9 gives F(u) = U_{P−u−b}(u−b), so
l = P − u − b (thin slabs) and l − b = P − u − 2b. Plugging the file's l into (b)'s exponent would give (1 − θ)P − u − 3b, not the stated
(1 − θ)P − u − 2b. M101 used l for the numerator arm; the file mixes the two conventions. The conclusion is unaffected because only fixed
offsets change.

Replace (e) with:
> (e) With s = u − b, l = P − u − b − c₀ (so l − b = P − u − 2b − c₀) and P ≥ P₁(u) := max(4(L + a₀), s/θ, (u + 2b + c₀)/(1 − θ), 6a₀/(θ − 1/2)):
> for every registered a ≤ a₀ with P/a ∈ ℕ, F(u + b)/F(u) ≤ e^{−bm} + [2 + C_δ(P)]e^{−m((1−θ)P − u − 2b − c₀)}. By (EB_δ) the second term → 0
> as P → ∞, uniformly in a. Hence limsup_P sup_{a ≤ a₀} F(u+b)/F(u) ≤ e^{−bm}, and for every q ∈ (e^{−bm}, 1) the finite inequality ≤ q holds
> for all P ≥ P_q(u) and all a ≤ a₀. F(u) ≥ V_s > 0. ∎

**12. Order of limits and uniformity (OK after 3 and 11).**
- a → 0 at fixed P, then P → ∞: respected, and in fact the bound is uniform in a ≤ a₀ at each P.
- Constants that must be uniform are uniform. m depends only on (L, a₀). The 0.832 bound depends on nothing. C_δ(P) is a sup over a.
- θ, δ, P₁ may depend on s = u − b, hence on k. That is allowed, because #210 takes periods late depending on k.
- No constant depends on a.

**13. No input used twice under two names (OK).**
- (B1) is used twice, openly: the gap in (b) and ν < 1 in (d).
- (EB_δ) is stated relative to (B1)'s m and P_{≥1}, so the two are not logically independent as written. That is harmless, but worth one
  sentence (finding 5's replacement says it).
- The earlier (VF), (B2) and (RTC) are absorbed into (EB_δ). They are not used again.

**14. No hidden input (OK with 2).**
- Used: Lüscher's positive transfer on the gauge-invariant space and OS reflection positivity (external, standard), and Hermiticity of X, the
  thick-slab representation, the hypercubic torus and integrality (all C, §1 after fix 2).
- Not used in the proof of (i)–(ii): infinite-volume limits, existence of any continuum limit, uniqueness of an infinite-volume vacuum (only
  finite-lattice simplicity, which is proved), OS reconstruction, flux splitting, small coupling, the asymptotic-freedom property of the tuning
  (only "registered a ≤ a₀" enters).

**15. §5 "Not used" (FIX).** It is true for the proof of Theorem B. It is misleading about what the conclusion buys.
- #210's step from its hypothesis to a gap uses #64's ordered limits R(n). Those limits use #55's selected OS, spectrum, covariance, tensor
  and derivative hypotheses, and #64's (1) m ≥ m₁₂/2.
- (CR-T) does not enter the proof, but sits inside the open (EB_δ) through (SRC-K′)(i).
- "REG (u fixed while P → ∞)" reads as if REG were used.

Replace "Not used: …" with:
> Not used in the proof of (i)–(ii): Ward normalization (W), composite renormalization (CR-T) (ratios are normalization-free), Lorentz
> restoration, OS/LSZ, Arrow 7′ (one full positive trace form, so phases of the limit do not enter), REG (not needed because u stays fixed while
> P → ∞), flux-sector splitting, any small-coupling expansion, any infinite-volume or continuum limit. Two of these return elsewhere: (CR-T) sits
> inside the open source input (via (SRC-K′)(i)), and turning (ii) into a gap through #210 uses #64's and #55's hypotheses (existence of the
> ordered mesh-then-period limits, the selected OS theory, #64's (1)), which this theorem does not supply.

**16. §5 "certifiable today only at strong coupling, β ≲ 1.2" (FIX, honesty).** This reads as if (B1) were partly certified. (B1) needs the bound
for every registered a ≤ a₀, that is, for all β ≥ β(a₀) up to ∞. A strong-coupling certificate at single β values says nothing about that. I
did not verify the number 1.2 (it comes from M96–M99).

Replace with:
> (B1) (gap-strength; z_a(n₀) ≤ 0.022 can today be certified only at individual strong couplings (β ≲ 1.2, M96–M99); (B1) needs it at one
> physical size for every registered a ≤ a₀, i.e. for all β ≥ β(a₀), which no available method gives)

**17. §5 source paragraph (FIX, labels).**
- X47 labels the free-field check of (SRC-K′) C ("sketch, not written out in full"). The file states it unlabeled.
- X47's derivation also needs Σ1′. X49 folds Σ1′ into κ_s = inf_a r_a²V_s > 0, which the file does state.

Replace "abelian-true (free fields satisfy it), not gap-strength" with:
> abelian-true (C: free Maxwell and the massive free field, Gaussian sketch in X47, not written out), not gap-strength

**18. §5 continuum remark (FIX, honesty).** "Every continuum limit that exists has OS gap ≥ m" drops M101's own caveats (M101 remark (iii),
REVIEW-M101).
- On the torus, thermal corrections to vacuum correlations involve the observables' operator norms, which are not a-uniform for bare local
  observables. ν < 1 alone does not control them.
- A clean route takes the time period to infinity first at fixed a and spatial box. There the gap of (i) gives exact clustering at rate m,
  uniform in a and box.
- Normalized limits must exist and be nonzero.

Replace with:
> Continuum remark (C): any subsequential continuum limit of normalized gauge-invariant Schwinger functions that exists, taken with the time
> extent sent to infinity first at fixed a and spatial side ≥ 2(L + a₀) (or with (EB_δ)-type thermal control for the observables used), has
> clustering rate ≥ m in that box, uniformly in the box; existence and nontriviality of such limits are not supplied. Through #210/#64
> (their hypotheses) the registered-shear route itself gives m/2, not m.

**19. Title and status line (OK).** "This is NOT a proof of the mass gap" and "V given (B1), (EB_δ), §1's identification" are accurate, once
fix 2 places the hypercubic torus and integrality inside the identification.

## Overall verdict: HOLD WITH FIXES

Every proof step (a)–(e) is correct and the constants hold:
- m = log(500/473)/(L + a₀) is right.
- ν ≤ 0.832 is right.
- P ≥ 4(L + a₀) suffices.
- (θ − 1/2)P ≥ 6a suffices (3a is enough).

No step is refuted, and no hidden input is used beyond those §1 names or should name (fix 2). The fixes needed before the file can claim
"#210's sufficient hypothesis in #210's quantifier order" are these:
- (F3) the q in (ii) must be any q ∈ (e^{−bm}, 1), stated in finite, a-uniform form;
- (F10) "l₀ − δ = m′a" must become "≥", with monotonicity;
- (F11) the arm convention in (e) must be repaired.

The other fixes are honesty and precision repairs:
- F4: "Equivalently" becomes "implied by".
- F5: the δ quantifier and the weakest growth condition.
- F10: 0.605 becomes 0.6052.
- F15–F18: the "not used" list, strong coupling, the C label, the continuum remark.

## Proposed section, ready to paste (new §6)

## 6. What this theorem does not give
- Not a proof of either input. (B1) is gap-strength. On its own it already implies conclusion (i), a uniform-in-a spectral gap on every
  spatial torus of side ≥ 2(L + a₀). The reverse needs more (finite-volume spectral and density-of-states control, M103). (EB_δ) is an open
  source-regularity bound. Neither is known for SU(2)
  on any registered sequence a → 0, and every route on the board to (B1) runs into the β ≈ 1 crossover.
- Not the existence of a continuum theory. No continuum limit of any Schwinger function (at fixed period, in infinite volume, or along a
  subsequence) is constructed or assumed. (ii) is a statement about finite-(a, P) ratios only.
- Not the OS (or Wightman) axioms, OS reconstruction, a continuum Hilbert space or a continuum Hamiltonian.
- Not uniqueness. Nothing about uniqueness of the continuum limit (independence of the registered sequence, the extraction or the phase), or
  of the infinite-volume vacuum. Simplicity of the top eigenvalue is proved only at each finite (a, P).
- Not Euclidean rotation or Lorentz invariance, and not their restoration in the limit.
- Not a mass gap in the Clay sense. That requires a constructed quantum Yang–Mills theory on ℝ⁴ satisfying the axioms, with a positive gap. Even
  granting both inputs, turning (ii) into a gap goes through #210 and #64. Those use their own hypotheses (#55's accepted family; existence of
  the ordered mesh-then-period limits on extracted periods; the selected OS, spectrum, covariance, tensor and derivative hypotheses; #64's
  (1)), and they give a selected gap ≥ m/2 for that theory only.
- Not a physical value. m = log(500/473)/(L + a₀) ≈ 0.0555/(L + a₀) is a lower bound in the registered units. It is far below any expected
  glueball mass, and nothing here estimates the true gap.
- Not the converse. Neither a gap, nor the target, nor #210's hypothesis is shown to imply (B1) or (EB_δ) (X48: the converse needs more than
  (F3-single)).
- Not other sources. The conclusion is for #64's smeared P_q only: its fixed local section, the mass-one radial bump of radius 1/4, one Hermitian
  thick slab. Other insertions, polynomials, smearings, renormalized composites, the retired zero-momentum clover slab and non-Hermitian
  insertions each need their own (EB_δ).
- Not other geometries or actions. It does not cover non-hypercubic tori (spatial side ≠ period), twisted boxes, non-periodic boundary
  conditions, other gauge groups, or actions without a positive transfer matrix. It also does not cover raw (unfiltered) finite-period
  ratios: #209's counterexample shows that a good filtered ratio does not certify a raw one.
- Not a constant better than e^{−bm}. #210's hypothesis is met for every q ∈ (e^{−bm}, 1), not for q = e^{−bm} itself.
