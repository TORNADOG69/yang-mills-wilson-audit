# Adversarial review of DRAFT-M89-M91 (Dec 24)

Reviewer: subagent of main. Read: DRAFT-M89-M91.md, cell.py, BOARD.md (M50, M66, M74, M81, M85–M88, X2, X5, X29, B25, C-B25, D22),
lane-b/B25-SCM-S-WINDOW-2026-12-23.md (v2 section and §3), lane-c/crossover/X2-CONDITIONAL-MIXING-2026-12-23.md, lane-c/x29/X29-…md,
Dot's note (branch research/dot-ir-r7-20261223, "strict-stress-curl", via git show).
Checks in /home/claude/review-m89/: cell_copy.py (draft script, rerun), cell_axes.py, multicell.py, su2grad.py, fingerprint.py, u1more.py,
gauss_influence.py. Every run under 90 s, OMP_NUM_THREADS=1.

Verdicts: M89 CORRECT WITH FIXES (the conclusion of (b2) survives, its argument as written does not; (d1) is right for one cell only);
M90 CORRECT WITH FIXES; M91 CORRECT WITH FIXES.

---------------------------------------------------------------------------------------------------------------------------------------

## M89

### (a) Definition — three fixes
1. Name clash. X2's own (SCM-s_j) (X2 §3) is ALREADY uniform over all coarse data: "every boundary data outside Λ (fine variables and coarse
   V_j, including large-field V_j) … Uniformity over large-field V_j is part of it". So (SCM-u) is not a strengthening of X2's (SCM-s); it is
   X2's (SCM-s) (in influence form, see 3). The "typical-V (SCM-s)" of (a) is a NEW, weaker hypothesis (what B25's numerics probe). Rename it,
   e.g. (SCM-t), and say that X2 is not known to hold under (SCM-t) alone (X5: M50's averaging gives no decay as written; the repair needs holes,
   a Griffiths argument and a coupling form, M66/M74/X28).
2. Observables must be gauge-invariant under the fiber gauge group (and distances should be intrinsic). For non-invariant f the influence of
   boundary data related by a boundary gauge rotation never decays (C-B25 item 6). For hole/frozen-data versions, M66's (SCM-sf′) uses the
   path distance d_Λ through the free region; decay in Euclidean d is WEAKER (d_Λ ≥ d). So say "d = d_Λ(supp f, Γ)" in (a), or (b1)'s
   "(SCM-u) ⇒ (SCM-sf′)" does not follow.
3. Influence form vs covariance form. (a) is a boundary-influence (weak-mixing) bound with sup norms, uniform over ALL pairs ξ, ξ′. On a compact
   group with gauge-invariant f this implies X2's covariance form (condition on the configuration near supp g). The converse fails in general,
   and for noncompact fields the influence form is simply false (see (b2)).

### (b1) — CORRECT (with the distance fix of (a)2)
Given (a) with intrinsic distance and gauge-invariant f on a compact group: influence ⇒ covariance (condition on supp g's neighbourhood),
sup-norm ⇒ gradient form (‖f − c‖∞ ≤ C(|supp f|)‖∇f‖∞), so (SCM-u) ⇒ X2's (SCM-s_j) and M66's (SCM-sf′). Lemma T's term j is
E[Cov_{μ_j}(…)|V_k]; a bound uniform in V_j bounds the average, so no (LF), no Griffiths/percolation and none of X28's defects (D1), (D2) are
needed; Lemma R and Prop. A′ then get deterministic inputs (X5's other complaint). (U) and (TL) are still separate. Remark: this is a
restatement of X2's ORIGINAL theorem, which never had (LF); (LF) entered only with M50's weakening. Fine as logic, low novelty.

### (b2) — conclusion CORRECT, argument WRONG as written; replace
Errors:
- E1 (fatal for the stated example). Noncompact Gaussian U(1) does NOT satisfy (a)'s (SCM-u). The fiber is Gaussian, its covariance is
  data-independent, but its conditional mean is affine in the (unbounded, real-valued) boundary/frozen data. For a gauge-invariant bounded f
  (e.g. cos of a plaquette angle) at distance d, a boundary datum of size ~ e^{+md} shifts the mean by π and |E_ξ f − E_ξ′ f| = O(‖f‖) for
  every d. Toy check (gauss_influence.py, massive Gaussian chain): |E_ξ f − E_0 f| = 1.433 at d = 5, 10, 20, 40, with |ξ| = 1e2 … 3e12.
  What Maxwell satisfies is the COVARIANCE form (X2's form, via Gebelein, B25 v2) uniformly over V and data, and the influence form only with a
  factor |ξ − ξ′|.
- E2 (labels). B25 v2 (after C-B25): Prop U is V for ONE step on the FULL lattice/torus only; the domain-, hole- and frozen-data-uniform version
  is C (G_Λ G_Λ* ≠ compressed GG*; B25 v2 even finds extra abelian zero modes dψ, ψ constant on frozen components, so a relative Poincaré
  inequality on the enlarged quotient is needed); "every scale" is C/G (nonlocal Gaussian kernels at j ≥ 2). The draft's "uniformly over V,
  boundary data, holes and frozen data … i.e. (SCM-u)" claims the C parts as part of the V statement.
- E3 (setting). Noncompact U(1) is outside X2/X29's compact setting (C-B25 item 2; Prop. A′, the sup-norm (SCM-s), X29's "gap ⇒ (H_min)" via
  ‖AΩ‖ ≤ ‖A‖∞ all use compactness). The route "X29's equivalence ⇒ Maxwell would be gapped" applies X2 outside its setting. It is also
  unnecessary: Maxwell's coarse correlations are algebraic, so (H_min) fails for it DIRECTLY.
Corrected statement (proposed (b2)):
- Lemma TILT (V, two lines). For one step, the fiber kernels of S and of S + W∘B coincide for every coarse function W (W∘B is constant on
  each fiber). The coarse marginal changes to ∝ e^{−W}ν. Hence no property of one-step fiber kernels alone, (SCM-u) in any form included,
  can imply coarse clustering. With all scales: the full measure is (scale-k marginal) × ∏_j (fiber kernels), so the fibers at j ≤ k are
  invariant under S → S + W∘B_k∘…∘B_1.
- Compact one-step counterexample (V given a cited theorem). S = W∘B with W the coarse compact U(1) VILLAIN action at large β_W. The pivot
  map pushes Haar to Haar (skew product, Jacobian 1), so the coarse marginal is exactly the W theory; S is local (range 2 fine spacings) and
  fine-gauge-invariant (B gauge-covariant). The fiber, with any region, boundary data, holes and frozen data, is Haar on the non-pivot links:
  functions whose supports are > 2 apart are independent, so (SCM-u) holds in influence form with any τ, and (U) holds. The coarse theory is
  in the massless Coulomb phase (Fröhlich–Spencer 1982 / Guth 1980; C, not re-checked here), so (H_min) fails. So "(SCM-u) + (U) + (TL) ⇒
  (H_min)" is false for compact lattice gauge theories at one step.
- All scales: the k-fold pull-back S = W∘B^{(k)} satisfies (SCM-u) at every j ≤ k trivially, but its fine action has range 2^k fine spacings
  (local only at scale ξ). Noncompact Maxwell gives an all-scale, fine-local example in COVARIANCE form only (C: domains/holes and j ≥ 2 not
  proved). A compact, fine-local, all-scale example is OPEN (compact Coulomb U(1) fails (SCM-u) at flux-π V, B25 N). State the conclusion as:
  "(SCM-u) is a (P)-slot input only; any route to (H_min) must use the fine action beyond its fibers (V, Lemma TILT)."
Label: Lemma TILT V; compact one-step example V modulo the Coulomb-phase theorem (C); all-scale fine-local version C (covariance form,
noncompact) / OPEN (compact).

### (b3) — CORRECT WITH FIXES
- Compact U(1) at small β: (SCM-u) holds by single-site Dobrushin in the free coordinates of the fiber (log-density Lipschitz in each neighbour
  with constant O(β), finite range, uniform over V and data on a compact group), and the theory is confined (Osterwalder–Seiler). So that
  part is V for β below an explicit (small, uncomputed) threshold, C in the rest of the confined phase, not just C.
- "fails (SCM-u) ⇔ gapless cannot be a theorem": broken in the ⇐ direction by the compact example above (gapless, perfect fibers), and in the
  ⇒ direction if (d2)'s guess holds (gapped SU(2), failing fibers). Maxwell is not needed.
- Compact U(1) failure at flux π at β 1.5 is N (L = 12, 3000 sweeps; β 2.5 looked frozen), keep it N.

### (c) — fine, one caveat
Product fibers tensorize in covariance form (Cov = E Cov(·|a) + Cov(E·, E·)), so "product satisfies (SCM-u) iff SU(2) does" holds in
covariance form. In influence form the noncompact factor always fails (E1), so the R10 product never satisfies (a)'s (SCM-u). Say "in
covariance form". The endpoint remark is fine.

### (d1) — mathematics CORRECT; the model is faithful only in d = 2 (one isolated cell)
Checked:
- Bi-invariant triangle inequality π = d(1, −1) ≤ Σα_j: correct. Minimum at Σα = π (1 − cos is increasing on [0, π]); equal split is the unique
  minimizer: for x + y ≤ π, f(x) + f(y) = 2 − 2cos((x+y)/2)cos((x−y)/2) ≥ 2f((x+y)/2), and every pair on the simplex Σα = π has x + y ≤ π.
  (The draft's "minimized at π/4" needs this two-line argument, since 1 − cos is not convex on [0, π].) Value 4 − 2√2 = 1.171573: confirmed.
- Equality case: the broken path 1 → W₁ → W₁W₂ → W₁W₂W₃ → −1 has length π = d(1, −1), so it is length-minimizing, hence an unbroken great
  semicircle; all partial products lie on {exp(iθ n·σ)}, so W_j = exp(i(π/4)n·σ). Correct. (Note: "every point of S³ lies on SOME geodesic
  from 1 to −1", so equality of single triangle inequalities alone would NOT suffice; it is the minimizing-curve argument that works.)
  Numerically (cell_axes.py, 30 restarts): max(1 − n₁·n_j) = 3.7e−15, all angles = π/4.
- Minimizer set: for an isolated cell with central V the residual group is constant conjugation, so the minimizers form one SO(3)-orbit ≅ S²:
  connected. U(1): two (±π/4). Correct.
Faithfulness — WRONG beyond one cell (multicell.py, su2grad.py, u1more.py, fingerprint.py; fully frustrated center-valued V, every coarse
plaquette −1, b = 2 pivot map, M = 2 coarse sites per direction, periodic):
| d | U(1) best E / coarse plaq. (restarts) | SU(2) best E / coarse plaq. | one-cell bound | out-of-cell energy (SU(2)) | SU(2) axes collinear? |
|---|---|---|---|---|---|
| 2 | 1.17157 | 1.17157 | 1.17157 | 0 | yes (0.000) |
| 3 | 1.27833 (150) | 1.22826 (9 runs, all equal) | 1.17157 | 0.56 | no (1 − |cos| up to 1.000) |
| 4 | 1.36085 (30) | 1.28302 (2 of 3 runs) | 1.17157 | 3.36 | no (0.979) |
- In d ≥ 3 the fine Bianchi identities couple a fine cube's three in-cell faces to its three out-of-cell faces (a fine cube at a coarse site has
  in-cell faces at offset 0 and out-of-cell faces at offset 1), so out-of-cell plaquettes must carry curvature and the in-cell holonomies cannot
  all be at the one-cell optimum.
- The SU(2) fiber minimum is BELOW the U(1) (abelian) minimum (d = 3: 29.48 vs 30.68; d = 4: 123.17 vs 130.64) and its plaquette axes based at
  one site are far from collinear (gauge-invariant test): the true minimizer is a non-collinear (nonabelian) texture, not "a common axis n_P per
  coarse plaquette".
- So "SU(2) has no two-fold chirality" is proved for one isolated cell (d = 2). For the 3D/4D fiber, whether the minimizer set modulo global
  SO(3) is connected is OPEN; in d = 3, 1 of 5 equal-energy restarts had a different pair-invariant fingerprint (could be a lattice-symmetry
  image or a flat direction; not resolved). Likewise U(1)'s "θ = ±π/4 per cell" is one-cell only; the 3D/4D U(1) landscape is rugged.
Corrected label: (d1) V for one cell / d = 2; the 4D statement is N-negative for the one-cell picture, OPEN for connectedness.

### (d2) — symmetry claims CORRECT, picture needs revision, GUESS coherent
- Central V is fixed by global conjugation; residual gauge transformations at coarse sites preserving V exactly must satisfy
  g(2X) = g(2X + 2e_μ), i.e. be constant on coarse sites (a sign flip would send V → −V); combined with the fiber gauge group (arbitrary at
  non-coarse sites), the fiber has an exact global SO(3) = SU(2)/Z₂ symmetry. Correct.
- Fix: "axes" are gauge-covariant only if built from holonomies TRANSPORTED TO COARSE SITES; holonomies based at non-coarse sites rotate under
  the fiber gauge group. With that, relative invariants (n_P·n_P′, tr(W_P W_P′)) are invariant under the residual group. The observables in
  Lemma T are fully gauge-invariant, i.e. SO(3)-invariant; under spontaneous breaking with Goldstone modes these still decay algebraically
  (two-Goldstone exchange ~ r^{−2(d−2)}), so the failure of (SCM-u) would be visible to them. Coherent.
- Revision: per the numerics above, the ground states are non-collinear frames, so the order parameter is SO(3)-valued (stabilizer ≈ center),
  not S²; "4D O(3) model of axes" should be "a 4D model with SO(3)-frame (or SO(3)/H) order parameter, as in a non-collinear frustrated
  magnet". No Mermin–Wagner obstruction in d = 4; low-temperature order at large β is a GUESS (no infrared-bound/RP argument for the fiber is
  available). Add: V within ε of central break SO(3) only by O(ε), so if central V order, the (SCM-u) constants blow up on a neighbourhood
  of the central V too, not only at measure-zero data. "Center-valued flux-π V are exponentially rare at large β": fine.
- B25 v2's mechanism guess "V's own structure breaks the residual rotation, so no Goldstone mode" is wrong for central V; (d2) is right to
  overrule it there.

---------------------------------------------------------------------------------------------------------------------------------------

## M90 — CORRECT WITH FIXES

- Reading of Dot's note: accurate. Dot: "unselected ground compression algebra generated by atoms P0 A_w P0 of distinct slab words, abelian
  C*-closure, compact metric character space X with full-support representing probability; chosen phase values are exactly its character
  evaluations". That is M85's case (b) (Gelfand spectrum of an invariant algebra), not a dual group. The draft correctly flags that the Lean
  file itself was not read.
- (i) Direct-sum counterexample: legitimate within the abstract axioms (P0 two-dimensional, the compression algebra diagonal, X = {1, 2},
  any p ∈ (0, 1) a full-support representing measure, continuity vacuous; a unitary commuting with H and mapping 1 to 2 would intertwine
  the two spectra). Fixes: (a) as a LATTICE realization it needs a mixture p μ₁ + (1 − p)μ₂ of MUTUALLY SINGULAR (e.g. distinct ergodic
  infinite-volume) RP measures; for finite-volume measures (mutually absolutely continuous) the OS space of the mixture is not the direct sum;
  (b) it adds nothing beyond M85 (b1)/(b2) (which already refute 7′ under (K), (M)); say so.
- (i) First-order example: NOT a 7′ counterexample. Both coexisting phases on the Bhanot–Creutz line are confining and gapped (D22/M76), X is
  finite, so inf_X Δ > 0 and q < 1 holds (M85 (R3): every function on a finite set is lower semicontinuous). It illustrates only that (R1)
  (a symmetry orbit) can be absent while 7′ still holds. Also, whether the ordered limit at a coexistence point is a two-phase mixture depends
  on the limit procedure (periodic boxes at exact coexistence), C at best; the AF trajectory stays near the Wilson axis (M72), away from it.
- (ii): correct, including the closure step: Δ is constant on the orbit (symmetry commuting with H, q ↦ ±q), and upper semicontinuity gives
  Δ_i ≥ limsup Δ_j ≥ Δ_{i*} at every limit point (u.s.c. is the right direction here). Needs the action on X to be continuous (automatic for
  lattice symmetries mapping slab words to slab words). Add the other sufficient condition: X finite (or Δ lower semicontinuous) and every
  phase gapped (R3). Finite groups (D_s, (Z₂)³) can give a dense orbit only if X is finite.
- (iii) Errors:
  - "7′ ⇔ all phases of X share the selected gap" is too strong. 7′ (X22's form: selected gapped ⇒ all gapped, uniformly) ⇔ inf_X Δ_i > 0,
    with q ≤ e^{−(inf Δ) b} (Lemma U). Δ_i ≥ Δ_{i*} on X is sufficient, not necessary; it is what is needed only if q is to be the selected
    rate.
  - "vacuum uniqueness … would follow from the gap": a spectral gap above a degenerate P0 does not give uniqueness. It follows from exponential
    (or any) clustering of the ordered-limit state (OS: unique vacuum ⇔ clustering), which is the gap in its clustering form.
  - Note for the board: at finite mesh and finite period the gauge-invariant transfer matrix is positivity-improving, so its ground state is
    unique (standard, Perron–Frobenius); a nontrivial X can only arise in the mesh/period limits. This sharpens where (U-vac) lives (the
    ordered limit), consistent with the draft's "OPEN".
  - "spatial center symmetry unbroken at zero temperature" is a finite-period statement; in the P → ∞ limit it has no direct content. Minor.
Labels after fixes: (i) V abstract (redundant with M85), lattice example C and only an (R1)-absence example; (ii) V; (iii) C with (U-vac)
OPEN and the corrected equivalence.

---------------------------------------------------------------------------------------------------------------------------------------

## M91 — CORRECT WITH FIXES

- (i) The equivalence is right under three conditions the draft leaves implicit:
  1. q and n₀ are FIXED in advance and the same for every subsequential limit. If each limit may have its own (q_L, n₀_L), the converse fails:
     positive-transfer two-atom sequences G_L(n) = (1 − ε_L)a^n + ε_L b_L^n with ε_L → 0, b_L ↑ 1 are log-convex moment sequences; each
     satisfies the target with q_L = b_L; their closure point a^n satisfies it with q = a; yet for any fixed q < 1 and n₀, (c1′) fails (G_L
     violates G(n + b) ≤ qG(n) at n ≈ log(ε_L^{−1})/log(b_L/a)). So the statement is "(c1′) with (q, n₀) ⇔ every subsequential limit satisfies
     the target with the SAME (q, n₀)".
  2. G_p(n) must be a function of finitely many R_p(m), continuous at the limit (a finite linear combination is fine; a normalization by a
     quantity that may tend to 0, or a disconnected-part subtraction defined by n → ∞, is not covered).
  3. Compactness: uses M87 (a) (R_p(m) ∈ [0, 1] for all m, diagonal extraction over countably many m). The forward direction needs no
     compactness. Sign and limsup: correct (bounded, so the limsup is finite; a positive limsup at one n gives a sub-subsequence whose limit
     violates the target at that n). n-dependence: pointwise in n is all the target needs. With these, (i) is V.
- Naming: (c1′) is word for word M87 (c)'s (c1). The new content of M91 (i) is the equivalence, not the condition. Call it (c1).
- "Weakest": weakest among conditions guaranteeing the target for EVERY subsequential limit. "Some subsequential limit satisfies the target"
  is strictly weaker and is all X23's Lemma P∞ route needs (M87 (b)); say which notion the extraction-free target is.
- (ii): logic correct for (A8b) ⇒ (c1′) (window w(P) → ∞ covers each fixed n eventually) and (U∞) + target ⇒ (c1′) (via (i)). The #210
  sentence is a reading of #210 I did not check against #210's text.
- (iii): small-box part V by R8 (fixed P ≤ P₁); RG part C. Fine. One precision: "period-uniform decay … i.e. the gap again" — (c1′) needs the
  target ratio, which the gap gives only with X23/X24's standing inputs (gap ⇒ q for the limit G); keep C.

---------------------------------------------------------------------------------------------------------------------------------------

## Files
- /home/claude/review-m89/REVIEW-M89-M91.md (this file)
- cell_copy.py (draft script, rerun: SU(2) and U(1) min 1.171573, U(1) two minimizers), cell_axes.py (common axis, angle π/4)
- multicell.py, su2grad.py, u1more.py, fingerprint.py (fully frustrated fiber in d = 2, 3, 4: one-cell model faithful only in d = 2)
- gauss_influence.py (noncompact influence form fails: |ΔE f| = 1.433 at every d)
Not huge.
