# REVIEW-M117 (fresh adversarial reviewer, Dec 25). Overall: HOLD WITH FIXES
The core logic survives: (TERM) ⇒ (B1) is Theorem X58 with l chosen at D37c's stop scale. Nothing load-bearing is refuted. Several
sub-claims are wrong or too strong (R = REFUTED as written). Budget arithmetic rechecked: every number in budgets.txt is right.

## (1) (TERM) vs Theorem X58
- Constants: 2|S|+|L| = 16n_c⁴+16n_c⁴ = 32n_c⁴ (aspect 2), 128+128 = 256n_c⁴ (aspect 4); finite-size |L| = 16n_c⁴ / 128n_c⁴. OK.
- FIX (sharper accepted form not used). X58 break fixes 4–5, which the board has accepted (BOARD.md l.6119), say three things. A per-site
  constant in E costs nothing, so the volume form is 16n_c⁴·osc(e) (aspect 2) or 128n_c⁴·osc(e) (aspect 4). Only the one-sided ENDPOINT
  expectations are needed, since d⟨E⟩_t/dt = −Var_t E ≤ 0. Hölder replaces the integrability condition. With these, the volume-form
  budget equals the finite-size budget (3.36e−7 at n_c = 8). Since |e_S − e_L| ≤ osc, the finite-size form is the weaker hypothesis, so
  the volume form is redundant. State (TERM-a) in the osc / endpoint form, and drop "matches X58 exactly" for the 32 version.
- FIX (tori). "Λ ∈ {S, L}" is wrong. z is a max over axes i (X58 fix 3), so Λ must range over all S_i and L. In aspect 4 the doubled
  torus also depends on i (L_i = 2n_c along axis i, 4n_c on the other axes), which makes 8 tori. They reduce to 2 only if S_ref and the
  block kernel are hypercubic. Also name the kernel class: normalized, gauge-covariant, product over coarse links, torus-independent,
  fixed independent of a (Lemma BI). D37's soft κ = 32 map qualifies.
- R (quantifiers). The draft requires n_c l_K = L exactly with l_K/a ∈ ℕ. That restricts a to the discrete set L/(n_c m). So the
  conclusion holds only on that sub-family of registered meshes, which contradicts "uniform over all a ≤ a₀, not along a subsequence".
  Exact equality is not needed. Exactness needs only that the block tiles the fine tori. Take X58 fix 1: l(a) = ⌊L/(n_c a)⌋ and
  n₀ = n_c l(a). This gives (B1-min) of M111 §1 with L₂ ≤ L, which is what Theorem B uses, and m stays as written. The cost is that
  the block's physical size, l(a)a ∈ (L/n_c − a, L/n_c], varies with a and has to be absorbed into ε. The other option is to declare
  the registered sequence dyadic in l_K. Either way, state (B1-min), not (B1).
- FIX (a-independence). "Must NOT depend on a" is too strong. Finitely many references would still give a finite check. The accurate
  statement is that the reference must not depend on a for (TERM-b) to be a finite check.
- FIX. Add "Lipschitz" (needed for certified quadrature, X58 §4). The aspect-4 conclusion is (B1₄), and its plumbing into Theorem B is
  still C (M113 §3). So "(B1₄) holds ⇒ gap" is not V.

## (2) Budgets: OK. Integer n_c ≥ L√σ/0.25 forces n_c = 8 (L√σ 1.93–1.95), 9 (2.15) or 10 (2.3). So n_c = 10 must be listed
(6.87e−8 / 1.37e−7). The n_c = 7 row is not reachable under l_K√σ ≤ 0.25. "n_c ≈ 7.8–9.2" should read "n_c = 8–10".

## (3) "a₀ small, so lattice artefacts are not the issue": FIX (label C, and rephrase)
X58 needs the bound at EVERY a ≤ a₀. Shrinking a₀ removes no meshes near 0. The hypothesis is therefore a uniform-in-a statement:
(UV-conv) the exact torus-indexed, normalized block marginals at fixed physical block converge, at a rate, as a → 0, and the limit is
within ε of S_ref. (UV-conv) is OPEN for 4D SU(2) (Bałaban-type results are existential and come in a different normalization; X58 §1
caveat; Dot Q1–Q8). "They vanish if the marginals converge" assumes this OPEN UV input. List it as an assumption, not as a remark.

## (4) §3(ii) finite-size reading: FIX
- With ϕ_Λ := log Z_Λ/|Λ|, z = |L|(ϕ_S − ϕ_L) = 16n_c⁴(ϕ_S − ϕ_L) holds EXACTLY because 2|S| = |L|. It is an identity, not "≈", and
  the sign convention must be stated. For aspect 4 the factor is 128n_c⁴.
- θ = |L|ε′/(e_k − z_ref) < 1 is just the condition rewritten. It is a fraction of the MARGIN, not of z_ref, and the margin is an
  absolute number ≤ 0.022. Also, (2.1) makes the finite-size form a sup-strengthening of z_eff ≤ e_k written relative to a reference.
  So it is (B1) relabelled, which is X58 §4's own verdict. Say so; it is not a new reduction.
- Comparing ε′ with "3.4e−7 per site" is meaningful only as |L|·|e_S − e_L| against the margin. A per-site accuracy of 1e−7 is the
  wrong mental model here.
- R (§3(i) arithmetic). Errors of 1e−2 to 1e−3 against 1.7e−7 are factors of 6e3 to 6e4. At the 1e−3 end that is inside 10⁴, so
  "none is within a factor 10⁴" is false. Say "10^3.8 to 10^4.8". Better, replace this GUESS with a V statement: by monotonicity,
  e(0) − e(1) equals the symmetrized relative entropy (Jeffreys divergence) per site. So the volume form forces J(μ_ref, μ_eff)/|Λ| ≲ 2ε,
  a bulk quantity.
- R (citation). "No printed SU(2) running coupling at l√σ ≈ 0.25–0.5" contradicts M113, which lists ḡ²_TP = 8.20 at L√σ ≈ 0.50. M113's
  "none located" was for 1–2. Also, these are box couplings, not block couplings.

## (5) §4 falsifiers: FIX
- R (ε = ε′ = 0). The exact block marginal of lattice Maxwell or the fermion at mesh a depends on a. Taking it as S_ref breaks the
  draft's own a-independence rule, and with S_ref = S_eff the test is vacuous (X58 fix 7). The correct version takes S_ref = the
  continuum (a → 0) blocked Gaussian, which is explicit. Then ε, ε′ → 0 as a₀ → 0 (V for Gaussians, given the rate), and z_ref is the
  continuum value (Maxwell 1.943 > e₂). The conclusion survives.
- The coarse value equals the fine z by Lemma BI. This holds for Maxwell with a normalized Gaussian kernel, and for the fermion with a
  normalized Berezin kernel. OK. But the coarse families are NOT positive-transfer (X58 fix 2: no coarse transfer). Positivity holds for
  the fine fermion (M114) only. Zero-mode-deleted Maxwell is not (T) (M114 §3). For Grassmann integrals, (2.1) is algebraic, the
  monotonicity of fix 4 fails, and Z_t ≠ 0 along the segment must be checked.
- R (value). z^(2) ≥ 1.54 belongs to M114's one-mode function Z^{1/4}, which has no block marginal and is not a lattice field theory.
  The antiperiodic Wilson fermion itself has min z^(2) = 6.18 (SMALL-ASPECT-FALSIFIER l.72).
- FIX. The twisted free models (z ≥ 1.28, M113 §2) violate positivity (Dot's Step 1 fails), and they are seeds on twisted tori, not
  (TERM)'s periodic tori. They are a comparison, not a falsifier of (TERM). Drop them or relabel. X61 is a twisted R²×T² paper with no
  seed overlap (X61 §3), so do not cite it as a falsifier source.

## (6) Labels and overclaims: FIX
- §1 states source retention "with no loss per coarse spacing until a_K ≈ 0.25/√σ" in the indicative. D37/D37c are N, for one and two
  soft steps at β 2.5, averaged over V, plaquette observable only. The stop scale is a GUESS. Uniformity in a → 0, in V, R4 and the
  smeared T_12 are OPEN (D36 R3–R5). D37c itself puts 0.25/√σ at about the β 2.4–2.5 lattice spacing, so "below a_K" is at most one
  block step at the window. "RG-controlled below a_K" is GUESS (source) / OPEN (seed). The choice l = a_K is a design choice (C);
  Theorem B's (B1) and (H4)/(EB_δ) are independent inputs and need not share a block.
- Novelty: this is X58 §3's first bullet (terminal block near the β 2.5 spacing, there n_c ≈ 11–12) re-instantiated at 0.25/√σ.
  Say so in the title or line 1.
- §5 "the obstruction is exact" is too strong. It is "no known method" (C/GUESS), not a no-go theorem.
- §6 next step is not executable as written. E = S_eff − S_ref needs the nonlocal exact marginal pointwise, and M98 §4 says Monte Carlo
  cannot estimate z directly. The statistics also do not reach the scale: resolving |L|Δe ≈ 0.02 needs ~1e7+ configurations. Also,
  a large sup-form value kills only the sup sufficient condition, not (2.1)'s integral. Replace it with a fiber/two-replica estimator
  of the endpoint J-divergence density, or with X58 §6(i) (z_ref(4) by Monte Carlo of the reference alone).
- Nothing restates the gap as proved. The labels on (TERM) ⇒ (B1) are fine once (B1) becomes (B1-min) and (UV-conv) is listed.
