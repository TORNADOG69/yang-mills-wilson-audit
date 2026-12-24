# X31: registered source retention (S-ret) — audit, one-step transport, multi-step retention at small coupling (Lane C, Dec 24)

Coordinator queue item 1. Skeleton Step 3: (S-ret) is "V-claimed at microscopic scales L ≤ β^{1/80} (Dot, pending audit, M65), OPEN from there to the
physical scale". The registered source is the clover T₁₂ slab (X15). Inputs: Dot's far-coarse shear witness note (dot-ir branch,
2026-12-23-r7-far-coarse-shear-witness-gaussian-and-actual-laplace-interface.md, read as claims), Lane B's audit of its Gaussian core (b24/),
M37/M38/M52 (Lemma O, S = #64's B(0)), X15 (multiplicative renormalization), B-pub inputs of skeleton Step 1. Labels: V; C; N; GUESS.
Adversarial review applied: (a) holds; (b) and (c) are downgraded to HEURISTIC (GUESS), with the defects listed in §0.

## 0. Result
- (a) Audit of the parts Lane B left unaudited (chart budget, frame C², constant-F read):
  - Frame fixed point (V as arithmetic): q = 2(z + 2z/m₀)/(m₀ − z) at z = 1/32 is 0.194 (m₀ = 1), 0.197 (m₀ = 0.99), 0.211 (m₀ = 0.95). Only q < 1 is needed for
    the absorption, which holds for m₀ ≳ 0.3, and Re k = 1 − |k − 1|²/2 gives m₀ ≥ 1 − O(z²) automatically.
  - Chart error budget (V as arithmetic, inputs C): with R₀ = CR⁶√log β (taken from Dot's temporal pinned-cube note, not re-derived), the mixed
    covariance error β^{−1/2}L²² must be o(L^{−5}): needs L²⁷ ≪ β^{1/2}; at L = β^{1/80} the exponent is 27/80 = 0.34 < 0.5 (β^{1/220}: 0.12). Coarse second
    moment β^{−1/2}L²⁶ = o(1): 26/80 = 0.33 < 0.5. Fine-P error β^{−1/2}L¹⁸ → 0. All consistent.
  - Tails (C, correction): Gaussian per-link tails at radius C√log β give probability ~β^{−C²/2}, an arbitrary INVERSE POWER, not "superpolynomial".
    Inverse powers with C large suffice to beat the raw scaled β² moments, so the conclusion stands; the word should change (radius log β instead of
    √log β would make them superpolynomial at polylog cost).
  - Constant-F read (V for the identity): A_i = Σ_j B_ij x_j with B antisymmetric gives constant F_μν = −2B_μν and U_i(x) = exp(h²B_i x) solves the link
    equation exactly; since F is linear, the commutator enters only at cubic order. The Lean file is public: submissions/openai-20261028/submission/YM/
    Source/Local.lean on main of github.com/yang-mills-group/YM (the repo #64/#232 cite, via commit 1c4f654 on codex/wilson-selected-section); it defines
    partConnection, SolvesLink.unique, scaleJet, Projects. Located, not run or audited by us.
  - Verdict: with Lane B's audit, the microscopic (S-ret) claim stands at C (Gaussian core V-audited; chart and frame arithmetic consistent; R₀ input and
    Lean read unaudited). Its scope is Dot's: first blocks, L ≤ β^{1/80}, n = O(log β) repeats, total scale β^γ, original Wilson law.
- (b) One-step transport of the clover T₁₂ (GUESS/heuristic): the background-field ansatz E[O_j | V_{j+1}] = ζ_j·O_{j+1} + I_j + R_j, with
  - mixing with the identity and T₀₀ excluded by reflection signs (C);
  - the 1:1 electric/magnetic weight protected only if the coarse map V(U) commutes with the hypercubic group, including the 0 ↔ 3 swap (X15). Bałaban's
    averaging is covariant under block-preserving symmetries; Dot's temporal frame/predictor construction (axial frames, pinned cube) is unchecked
    for this. Without it ζ_j is a 2×2 matrix on {F₁₀F₂₀, F₁₃F₂₃}, i.e. a second dimension-4 channel;
  - in general ζ_j is field-dependent (dimension-8 terms) and has nonlocal pieces at the block scale;
  - I_j (dimension ≥ 6) is relatively 1/4-suppressed per step only while a_j ≪ source size; at the final steps a_j ~ source size its coefficients are O(1),
    and summability is not smallness;
  - common scale: S = #64's B(0) (M52); U_{l₀} ≤ C_U S with the trace bound (B-pub); V_s ≥ c_V S needs the retained coherent part bounded below and the
    other losses controlled.
- (c) Multi-step retention at small coupling (GUESS/heuristic):
  - Telescoping: with Φ_j defined by the coarse momentum Ward identity, ∏ζ_j = Φ₀/Φ_k is a TAUTOLOGY; the content is (W): Φ_j bounded uniformly plus summable
    Ward violations. The violations are O((a_j/ℓ)²), O(1) at the last steps. (W) is not a standard rigorous statement: Z_T is finite perturbatively
    (Caracciolo et al.) and numerically (Giusti–Pepe) for the BARE action; nothing exists for blocked nonlocal effective actions (OPEN).
  - Anomalous dimensions: a generic dimension-4 operator with one-loop γ₀ would give ∏ζ_j ~ (log 1/a)^{γ₀/(2b₀)} (convention-dependent), unbounded; the
    conserved shear avoids this at the level of (W). This is the structural reason #64 uses the conserved shear (consistent with M52).
  - Orthogonal losses: "adding in variance" is UNJUSTIFIED. R_j^⊥ ⊥ O_{j+1} does not make it orthogonal to O_k or to later remainders, and R_j^⊥ keeps
    being transported. Correlated remainders add in amplitude, Σ_j g_j² ~ log log(1/a), unbounded; the second dimension-4 channel of (b) is exactly such
    a coherent channel. ∏(1 − Cg_j⁴) is heuristic.
  - What (S-ret) at small coupling would need (not one "exact obstruction"): (Lemma O-cal) one-step relative accuracy with source radius calibrated to S
    (M52's open item); (W); cross-scale control of the remainders (no coherent accumulation); hypercubic covariance of the blocking; control of I_j at
    the last steps; and a per-stage chart. Dot's budget cannot be reset per stage: at L = 2 its arithmetic needs 2²⁷ ≪ β_j^{1/2}, i.e. β_j > 10^{16}; the
    per-stage chart is B-pub's job.
  - Where it stops: at g_j = O(1) (the crossover), (H) again.
- Flux sectors and torons (C): the source is center-neutral, so transport commutes with flux sectors at every scale where fields are small (large-field
  regions can change coarse Z₂ flux). In infinite-volume blocking
  (a_j ≪ box) torons do not enter (local statement). They enter only at the last steps a_j ~ P in a finite box, where Gaussian blocking fails (non-
  Gaussian valley) and the B20/BO valley treatment is needed; this is skeleton Step 2's territory, not new.
- Free Maxwell (V as a computation sketch): E[F_x F_y | V] = E[F_x|V]E[F_y|V] + Cov(F_x, F_y | V), the second a field-independent constant (vanishing for
  T₁₂ by the 1 ↔ −1 reflection). E[F|V] is the curvature of the conditional minimizer, so ζ_j = 1 holds modulo identifying it with the coarse slab;
  R_j^⊥ = 0. Retention passes, as it must; the test is necessary, not probative (it holds for U(1) too).
- Not huge. (S-ret) at small coupling is NOT reduced to one input: it needs (Lemma O-cal), (W), cross-scale remainder control, covariant blocking, final-step
  control and per-stage charts. The conserved shear avoids anomalous-dimension growth, which a generic dimension-4 source would not.

## 1. Notes
- The split of R_j into coherent and orthogonal parts is relative to the coarse inner product at scale j+1 (Dot's weighted Gram); the coherent part is
  absorbed into ζ_j, so (W) must hold for the full ζ_j, including that absorption.
- Dot's microscopic result fits as the j ≤ O(log β) part of (c); its §4 failure point (errors polynomial in A while A_phys ≈ e^{2.69β}, Lane B) is where
  the per-stage reset of (c) replaces the original-chart comparison.

## 2. For the board
- (a) Microscopic (S-ret): with Lane B's core audit, C (chart arithmetic consistent at L ≤ β^{1/80}; frame q < 1 automatic; tails inverse-power, not superpolynomial;
  constant-F identity V; Lean file located at github.com/yang-mills-group/YM main, …/YM/Source/Local.lean, not run or audited; R₀ input unaudited).
- (b)/(c) HEURISTIC: one-step transport ζ_j O_{j+1} + irrelevant + remainder (no identity/T₀₀ mixing; the 1:1 E/B weight needs a hypercubic-covariant coarse map, unchecked
  for Dot's temporal frames). Ward-normalized telescoping is a tautology whose content is (W), which is OPEN for blocked actions. Remainders may add coherently (Σg² ~ log log),
  so retention at small coupling needs: Lemma O-cal, (W), cross-scale remainder control, covariant blocking, final-step control, per-stage charts. The conserved shear avoids
  the (log 1/a)^{γ₀/2b₀} growth of a generic dimension-4 source. Free Maxwell passes (necessary, not probative).
