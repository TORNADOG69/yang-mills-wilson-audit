# X34: Ward normalization (W) of the registered T₁₂ source under blocking, and the coherent-addition question (Lane C, Dec 24)

Coordinator queue item 1 (X31's needs list item (W)). Setting: finite periodic lattice, action S₀ = Wilson + small local gauge-invariant hypercubic-symmetric
remainder; a fixed hypercubic-covariant, gauge-covariant block map B (Bałaban's averaging, factor 2); registered source O = clover T₁₂ slab (X15).
Script x34_gamma.py. Labels: V; C; N; GUESS. Adversarial review applied (Lemma E and the one-loop arithmetic hold; the coherent-cancellation claim is C, not
"settled"; slab source, sign/convention and the non-covariant example corrected below).

## 0. Result
- Lemma E (exact transport identity; V). Deform the fine action, S₀(λ) = S₀ − λO, and define the coarse effective actions by the block map,
  e^{−S_{k}(V; λ)} = ∫ δ(B^{(k)}U, V) e^{−S₀(U) + λO(U)} dU. Then for every k and every coarse configuration V,
      E[O | V_k = V] = −∂_λ S_k(V; λ)|_{λ=0}.
  Proof: differentiate under the integral (finite lattice, compact group, O bounded, everything smooth in λ); divide by e^{−S_k(V; 0)}; the tower
  property makes it hold for the k-fold block map (∫δ(BV′, V)δ(B^{(k−1)}U, V′)dV′ = δ(B^{(k)}U, V) for deterministic B with Haar measure on coarse fields). ∎
  So the blocked source is EXACTLY the λ-derivative of the coarse effective action of the deformed fine action. No ansatz is involved at this level.
  - The same holds for a time-dependent coupling h(t) (the registered slab: S₀ − Σ_t h(t)Σ_x O(t, x)), with ∂/∂h(t).
  - Two-source correlators need the second derivative, ∂_{λ₁}∂_{λ₂}S_k = −(E[O₁O₂ | V] − E[O₁|V]E[O₂|V]), a conditional covariance, small only for time gaps ≫ 2^k.
  - For X9/#210's transfer-matrix use the blocks must respect the reflection plane (C).
- Definition of the Ward-normalized coherent factor: in a scheme that extracts marginal couplings (Bałaban's localization), S_k(λ) contains a marginal
  T₁₂ coupling λ_k(λ) multiplying the coarse clover O^{(k)}. Set ζ^{(k)} := ∂λ_k/∂λ|₀. Then by Lemma E
      E[O | V_k] = ζ^{(k)}·O^{(k)}(V_k) + (irrelevant local terms) + (non-local remainder),
  with the remainder measured in Bałaban's polymer norm at scale k. With a hypercubic-covariant B, the sextet argument (X15) excludes other
  dimension-4 channels, so λ_k is the only marginal direction the source feeds (C).
- Error norm (V given analyticity, M37's Lemma O): if λ ↦ S_k(λ) is analytic on |λ| ≤ r_k with PER-POLYMER norm ≤ M_k (a uniform λ makes a global norm scale
  with volume), Cauchy gives ‖∂_λS_k(0)‖ ≤ M_k/r_k and ‖S_k(λ) − S_k(0) − λ∂_λS_k(0)‖ ≤ M_k|λ|²/(r_k(r_k − |λ|)). Splitting ∂_λS_k(0) into ζ^{(k)}O^{(k)} plus a
  remainder needs a LOCALIZATION estimate (Bałaban's extraction), not Cauchy. The usable bound needs r_k CALIBRATED to the source scale (M52, OPEN).
- The coherent-addition question (C, perturbative-renormalization level; conditional as stated at the end of this bullet):
  - Convention: T_R = Z_T·O, so the physical coupling is λ_R = λ/Z_T. For the 4D-UNIFORM coupling λΣ_{t,x}O(t, x), λ_R does not run: T is a conserved current
    (lattice translation Ward identity), so its renormalization is finite and multiplicative with no anomalous dimension. Hence along the flow
    ζ_j := λ_{j+1}/λ_j = Z_T[S_{j+1}]/Z_T[S_j], ∏_{j<k} ζ_j = Z_T[S_k]/Z_T[S₀] (a tautology given the Ward normalization, as X31 said; the content is that
    each Z_T[S_j] is finite and nonzero).
  - Per-step size: Z_T[S] depends on the whole action, not on g alone. S₀ (Wilson) differs from the renormalized trajectory by O(1) irrelevant terms,
    which decay like 4^{−j}. So ln ζ_j = (d ln Z_T/dg)(g_{j+1} − g_j) + O(4^{−j}), with g_{j+1} − g_j = +b₀g_j³ ln 2 going coarse; the first term is O(g_j)·O(g_j³)
    = O(g_j⁴). So ln ζ_j = O(g_j⁴) + O(4^{−j}): the O(g_j²) per-step coherent term is ABSENT (c₁ = 0 holds on the renormalized trajectory; off it,
    c₁(j) = O(4^{−j})). Both pieces sum. (The note's first draft wrote c₁ = 0 exactly and had the sign and the ratio inverted; corrected.)
  - One-loop check (V as arithmetic of the standard LO formula, normalization γ = (g²/16π²)γ₀): γ₀_gg(n) = 2C_A[4S₁(n) − 11/3 − 4/(n(n−1)) − 4/((n+1)(n+2))] is
    EXACTLY 0 at n = 2 (the stress tensor; pure YM only) and 84/5, 166/7 at n = 4, 6 (C_A = 2; 126/5 at n = 4 for SU(3)).
  - Numbers (one-loop running to g_k² = 1, illustrative): Σ_j g_j⁴ ln 2 = 9.5, 10.5, 10.6 for g₀² = 0.1, 0.01, 0.001 (converges); Σ_j g_j² ln 2 = 24.6, 49.4, 74.2 (grows
    like ln(1/g₀²)/(2b₀)).
  - The registered SLAB source: the coordinate-change picture covers only a uniform coupling; a slab coupling h(t) is physical (ξ₂ = h(t)x₁ creates δg₀₂ = h′x₁).
    The slab is handled by LOCALITY of the multiplicative renormalization: at first order in h, [O(t, x)]_R = Z_T O(t, x) (no gauge-invariant operator of
    dimension ≤ 3 to mix with), so the same Z_T applies pointwise in t, and the slab coupling carries its canonical factor 2^{−1} per step (∫d³x T₁₂ has
    dimension 1), which must be tracked explicitly.
  - Retention needs a LOWER bound on ∏ζ, i.e. Z_T[S_k] ≠ 0 bounded below at the last small-coupling scale and beyond: perturbative at small g_k, OPEN at
    g_k² ~ 1 (non-perturbative).
  - Conditional on: approach of the blocked actions to a renormalized trajectory (Bałaban, B-pub-COND), covariant blocking, and Z_T[S_k] bounded below.
- Examples where coherent accumulation DOES appear (C):
  - A source with γ₀ ≠ 0, e.g. the twist-2 spin-4 gluon operator (γ₀ = 84/5): per step ln ζ_j ∝ g_j², and ∏ζ_j ~ (g₀²/g_k²)^{γ₀/(2β₀)} with γ₀/(2β₀) = γ₀/(32π²b₀)
    ≈ 1.15, which → 0 as a → 0. (Lattice spin-4 operators also have power-divergent mixing with lower operators; the example is about the anomalous-dimension
    mechanism only.)
  - Non-covariant blocking (GUESS, corrected): the unprotected channel C = F₁₀F₂₀ − F₁₃F₂₃ (in the continuum's (2,0)⊕(0,2) piece) is fed at O(g_j²) per step and
    transported by (g_j²/g_k²)^{γ_C/(2β₀)}. If γ_C > 0 the admixture sum converges (no log log); it accumulates only if γ_C ≤ 0; the last steps give O(g_k²) =
    O(1) admixture either way. X15's 1/ln(1/a) is a one-time admixture from fine-scale smearing, a different mechanism. γ_C not computed here.
- Remainders outside the marginal channel (C): irrelevant terms decay by 4^{−(k−j)} per later step and sum; with covariant blocking there is no second
  marginal channel. So with (i) covariant blocking and (ii) the calibrated analyticity radius, the source transport at small coupling reduces to
  Lemma E + Bałaban's flow, with a coherent factor bounded by Z_T(g₀)/Z_T(g_k).
- What is NOT proved here: the per-step form ln ζ_j = O(g_j⁴) + O(4^{−j}) for BLOCKED effective actions as a theorem (uses approach to a renormalized trajectory, C);
  Z_T[S_k] bounded below at g_k² ~ 1 (OPEN); the calibrated radius r_k (OPEN, M52). Not huge.

## 1. Proof details
- Lemma E: Z_k(V; λ) = ∫δ(B^{(k)}U, V)e^{−S₀ + λO}dU; ∂_λ log Z_k = ∫δ(…)O e^{…}/Z_k = E_λ[O | V_k = V]; S_k = −log Z_k. At λ = 0 this is the claim. B^{(k)} = B ∘ … ∘ B,
  and the conditional expectation given V_k is the iterated one (tower property). Finite-dimensional integrals; differentiation under the integral is
  justified by dominated convergence since |O| is bounded.
- One-step ζ_j as a ratio: λ_{j+1} = ζ_j(S_j)λ_j + O(λ²) defines ζ_j; with λ_R := λ/Z_T invariant, ζ_j = Z_T[S_{j+1}]/Z_T[S_j].
- Size of a binary step (going coarse): g_{j+1} − g_j = +b₀g_j³ ln 2·(1 + O(g²)), b₀ = 11C_A/(48π²) = 0.0464 for SU(2).

## 2. For the board
- Lemma E (V): the blocked registered source (uniform or slab coupling) is exactly −∂ of the coarse effective action of S₀ − λO₁₂, for every k; two-source correlators are the
  second derivative (a conditional covariance). Splitting it into ζ^{(k)}O^{(k)} + remainder needs a localization estimate; the Cauchy bound needs a calibrated radius (OPEN, M52).
- Coherent addition (C): with covariant blocking, ζ_j = Z_T[S_{j+1}]/Z_T[S_j] (conserved current, no anomalous dimension) and ln ζ_j = O(g_j⁴) + O(4^{−j}); the O(g²) per-step coherent
  term is absent, so it sums; the slab source inherits Z_T by locality (plus its canonical 2^{−1} per step). One-loop check: γ₀_gg(2) = 0 exactly. Retention still needs
  Z_T[S_k] bounded below at g_k² ~ 1 (OPEN). Accumulation does appear for a source with γ₀ ≠ 0 (twist-2 spin-4, γ₀ = 84/5, ∏ζ ~ (g₀²/g_k²)^{1.15} → 0). Non-covariant blocking: GUESS
  (depends on γ_C's sign).
