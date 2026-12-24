# Adversarial review of DRAFT-M85-M87 (Dec 24)

Sources read: the draft; m85_check.py (rerun, numbers reproduce: 0.55188, 0.82993, 0.95210, 0.98764); #64 §3 and §4 (`git show pr64:...`);
#55 (the "Proof of the test" paragraph, lines 135-149); #210 (first two sections); X22; X23. Own checks: /home/claude/review-m85/checks.py
(runs in a few seconds).

Verdicts: **M85 CORRECT WITH FIXES. M86 CORRECT WITH FIXES. M87 CORRECT WITH FIXES (one false intermediate claim in (a), and (b) overreaches).**

---

## M85

### Source reading (K), (M): accurate
- #64 §4: "continuous in the character by the compact separated slab argument of #55", "uniformly bounded at order zero on the compact
  character space", "full support", "This argument never equates the mixture with the selected character". #55 line 141: "Full support of
  the phase law". All quoted correctly.
- One thing to add. #55 says "Character evaluation of its vacuum compression is continuous in the character" and "contractivity of
  characters". That is Gelfand-character language: I is most likely the spectrum of a commutative algebra, so the phases are the components of
  an extremal (central or ergodic) decomposition. That kind of decomposition has no symmetry relating its points by default. So (R1) is not
  the natural default (see the source-check fixes below).
- Small fix: #64 also says the selected vector is nonzero and A(0) > 0. Neither matters for (b). The normalization by A(0) and the
  (1 − λ^b)² filter do not change the conclusion: the ratio is homogeneous, and the example puts no mass at λ = 1.

### (a) Lemma U and its converse: correct
- ⇒ is X22's proof (lower semicontinuity of i ↦ ν_i(U) for open U, plus full support). It needs the q-bound along a whole b-grid,
  G(b + kb) ≤ q^k G(b), which is what #210's hypothesis gives. Isolated watchpoints are not enough.
- ⇐: write q ≤ e^{−Δb}, not q = e^{−Δb}. It uses λ ≥ 0, which holds in the strictly positive transfer case. The filter kills any atom at
  λ = 1, even if phase means differ. For #64's q, the means are zero in every phase anyway (odd under the coordinate-one reflection).
- So the equivalence "q < 1 exists ⇔ inf_i Δ_i > 0" is correct.

### (b) Counterexample: valid
- The moments m_s(n) = ∫_s^{s+1} e^{−nE} dE are continuous, with |∂_s m_s(n)| ≤ 1, so the stated bound 2|s − t| is loose but true. Order
  zero is 1. Full support holds.
- The averaged measure has density w(E) = min(E, 1, 2 − E), so G(n) ~ 6n^{−4} and G(n+1)/G(n) → 1. My closed-form check agrees with
  (n/(n+1))^4 asymptotically (0.99688 at n = 1280).
- Realizability: the abstract data can be realized inside OS/relativistic structure. A mixture of generalized free fields of mass s ∈ [0, 1]
  is OS-positive, Lorentz-covariant, has moments continuous in s and a full-support law. So the example is not an artifact of dropping the
  Lorentz cone or joint spectral calculus. It is of course not a statement about Wilson SU(2).
- Remark 1: any counterexample must have inf_i Δ_i = 0, by (a) ⇐. Here s = 0 is gapless.
- Remark 2 (strengthening, add to the draft): even a gap at EVERY character is not enough. Take μ_s = (1 − s)δ_{E=1} + s δ_{E=s} for
  s ∈ (0, 1], and μ_0 = δ_{E=1}. The moments are continuous at 0 (checked), Δ_s = s > 0, Δ_0 = 1, and yet G(n+1)/G(n) → 1 (0.988 at
  n = 320). This is the reason (R3) needs lower semicontinuity.
- "Δ_i is upper semicontinuous": correct. {Δ_i ≥ Δ} = {ν_i((e^{−Δ}, 1)) = 0} is closed.

### (c) Readings (R1)–(R3): correct, with one strengthening
- (R1) is correct. Strengthen it: by upper semicontinuity, Δ_i ≥ Δ_{i*} on the CLOSURE of the orbit of i*. So a dense orbit is enough, not
  only a transitive action. Replace "orbit by orbit only" with "on the orbit closure of i*". Also allow U_g v_i = W v_{g·i} with W a unitary
  commuting with H_{g·i} (for example a spatial translation of the smear).
- (R2) is correct.
- (R3) is correct: a lower semicontinuous function on a compact set attains its minimum. "Selected-only is never enough" should read "is
  not enough under (K) and (M) alone". Under (R1) it is enough.

### Source check paragraph ("Check against the registered source"): has errors
1. Citation: the properties (gauge invariant, real, odd under the coordinate-one reflection, even under time reflection) are in #64 §3, not
   §2. "Contractible support" is an inference: #64 says "finitely many offsets, wrapped to the torus". It is valid once the period exceeds
   the support diameter.
2. "Center (Z₂)⁴ twist/flux symmetries" is wrong as stated. 't Hooft twists change the action (boundary conditions). They are not symmetries
   of the periodic Wilson measure. The symmetries are center transformations: multiply every μ-link crossing a fixed hyperplane by −1.
   - These do fix every gauge-invariant polynomial whose support does not wrap the torus. On such a support the transformation is a singular
     gauge transformation (z on one side of the slice, 1 on the other). So P_q is EXACTLY invariant, not just up to sign.
   - After OS reconstruction in direction 0, only the three SPATIAL center transformations act as unitaries commuting with T. The temporal
     one is not of that form. So it is (Z₂)³, not (Z₂)⁴.
3. The center example defeats itself. A unitary that fixes EVERY local gauge-invariant observable cannot map one phase to a different one
   as states on the local algebra: ω_{g·i}(A) = ω_i(α_g^{−1}A) = ω_i(A). So either the phases already agree on all local observables
   (then m_i(n) is the same for every i and 7′ is trivial, with no need for (R1)), or center symmetry cannot relate them. What (R1) actually
   needs is weaker: an automorphism that commutes with time translation, maps q to ±q, permutes the phases, and may act nontrivially on other
   local observables.
4. Signed group D: only the subgroup that fixes the time axis acts by unitaries commuting with H. That is D_s = ⟨ε₁, ε₂, ε₃, (12)⟩, with
   η = −1, −1, +1, +1 respectively. ε₀ is the OS reflection itself, and the swap (03) mixes time with space. Neither commutes with H.
5. "Center-sector or θ-type labels" is backwards. Sector labels (electric flux e, θ) are eigenvalue labels of a symmetry: characters of the
   center group or of π₀. They are not orbit points. The symmetry acts WITHIN each sector, by its character, and does not permute sectors.
   Sectors generally have different spectra: flux energy ≈ σ|e|P, and the vacuum energy and masses depend on θ. If "character space" means a
   dual group, (R1) FAILS. That is exactly the case (b) models.

### Corrected question for Dot
"Of which commutative algebra are the characters i characters? (a) The dual of a symmetry group, i.e. sector labels: then (R1) fails.
(b) The Gelfand spectrum of a central or invariant algebra, i.e. an extremal decomposition: then (R1) holds only if, in addition, some group
of automorphisms acts with a dense orbit on I, commutes with time translations, and maps q to ±q (spatial D_s, translations, parity)."

### Corrected labels
(a) V given (K), (M), with q ≤ e^{−Δb}. (b) V, plus the every-character-gapped strengthening. (R1) V with the orbit-closure form. Whether the
construction's I is case (a) or case (b) above: OPEN. Delete the center and θ examples as instances of (R1).

---

## M86 (Lemma TRAJ)

### Proof: valid; checked line by line
- Monotonicity: g_k² = 1/u_k, so |r_k| ≤ C g_k² ≤ C γ′² ≤ β′/2 when g_k ≤ γ′. Then u_k − u_{k+1} = β′ − r_k ∈ [β′/2, 3β′/2]. The
  inequality direction is right, and the last coupling is the largest.
- Sign convention: right. μ dg/dμ = −b₀g³ with b₀ = 11·2/(48π²) = 11/(24π²) ≈ 0.0464 for SU(2), so d(1/g²)/d ln μ = 2b₀. Blocking lowers μ
  by a factor L, so u decreases by 2b₀ ln L.
  - Caveat: β′ = 2b₀ ln L holds only for the continuum normalization (1/4g²)F^aF^a. If Bałaban's u_k is a lattice coefficient (for example
    β = 4/g² for SU(2)), β′ rescales. Only β′ > 0 matters for the lemma. The tuning constant changes.

### IVT / right-end step: true, but the draft's one sentence needs this argument (insert it)
Let D_j be the set where g_i ≤ γ′ for all i < j (where u_j is defined). Read (T-b) as: u_j is continuous on D_j, relatively.
- **I is closed at its right end ĝ.** Suppose ĝ ∉ O. Let j be the first index with u_j(ĝ) < 1/γ′². All earlier u_i(ĝ) ≥ 1/γ′², so
  ĝ ∈ D_j. Take g_m ↑ ĝ inside I ⊂ D_j. Continuity gives u_j(g_m) < 1/γ′² for large m, which contradicts g_m ∈ O. So ĝ ∈ O, and
  I = (0, ĝ].
- **Some u_j(ĝ) equals the threshold.** Points just to the right of ĝ lie outside O. For each, let j_m be its first failing index. j_m is
  defined and the point is in D_{j_m}. Pass to a subsequence with j_m = j constant. Continuity gives u_j(ĝ) ≤ 1/γ′², and ĝ ∈ O gives
  ≥. So u_j(ĝ) = 1/γ′² and u_N(ĝ) ≤ 1/γ′² < 1/g_*².
- **The g₀ = γ′ case.** For N ≥ 1, γ′ ∉ O because u₁(γ′) ≤ 1/γ′² − β′/2. So the parenthetical "(or g₀ = γ′)" is vacuous. It is harmless.
- **If (T-b) holds only on an open set**, the draft's γ″ trick works, provided g_* < γ″ < γ′.

### Fixes
1. **State the recursion in u, which is real.** g_{k+1} exists only if u_{k+1} > 0. (T-a)'s "g_{k+1} is defined" needs
   1/γ′² > 3β′/2, which (T-0) does not imply. Either add that condition (trivial: about γ′ < 3.2 at L = 2) or treat u as the primary
   variable.
2. **(T-b)'s domain** is D_k, which uses the condition up to k − 1. The current wording "holds up to k" is ambiguous, and the right-end
   argument needs continuity at points just outside O.
3. **Tuning sum.** k runs from 0 to N − 1, so j = N − k runs from 1 to N, not 0 to N. That gives
   |u₀ − 1/g_*² − Nβ′| ≤ (2C/β′) log(1 + Nβ′g_*²/2).
   - My numerics: 20 random smooth history-dependent remainders with N up to 300. Bisection hits g_N = g_* exactly, the flow is monotone, and
     the bound holds.
   - "Log-log correction" is right in a: log N = log log_L(1/a).
4. **Q4 ("room above γ") is not needed for the connectedness step.** With relative continuity on D_j, γ′ = γ works. With only
   open-set continuity, it suffices that g_* < γ (put γ″ between them). Reword Q4 as a fallback only.
5. **Missing read-off questions.**
   - **Q6.** Is the one-loop coefficient k-dependent, i.e. u_{k+1} = u_k − β_k + r_k with β_k carrying finite-lattice or volume
     corrections? At the last steps the block lattice has O(1) sites, so β_k − β′ need NOT be ≤ C g_k². Generalize (T-a) to
     β_k ∈ [β_min, β_max] with C γ′² ≤ β_min/2. The lemma is unchanged. Ask whether β_k is uniformly positive, including k near N.
   - **Q7.** Is g_k DEFINED by an explicit recursion (prescribed β_k), with the error pushed into the effective action? If so, Q3 is
     automatic and the shooting is an explicit inversion.
   - **Q8.** Does the conditional theorem need g_k ≤ γ up to k = N (a lattice of one block), or does it stop at N − k₀ and finish with a
     separate final integration? If it stops early, shoot to g_{N−k₀} = g_* instead.

Verdict: CORRECT WITH FIXES. The logic is sound. Insert the right-end argument and fixes 1–3, reword Q4, add Q6–Q8.

---

## M87 ((A8a), period → ∞)

### (a): the intermediate claim is wrong; the conclusion survives
**Wrong:** "each R_{N,p} (and R_p) is the moment sequence of a probability measure on [0, 1]".
- With isotropic periodic boxes (period p in time too; X23 says the same), B(n) = Σ_{ij} e^{−P E_i}|O_ij|² e^{n(E_i − E_j)}/Z.
- The atoms are ρ = e^{E_i − E_j}, including ρ > 1 (thermal weight). R_p is symmetric about the midpoint, so it is not monotone.
- My 4-level torus check: R = 1, 0.41, ..., 0.0198, ..., 0.41, 1. Atoms up to 4.95. Hankel matrices PSD, but the measure is not on [0, 1].
- So Helly/Prokhorov "on [0, 1]" does not apply to ν_p.

**Correct route** (this keeps the conclusion of (a)):
1. R_{N,p}(n) ∈ [0, 1] on the valid window. B > 0 is a positive sum of exponentials (#209/#210, strictly positive transfer). B(n) ≤ B(0)
   follows from log-convexity plus the symmetry B(n) = B(n_max − n). This needs B_{N,p}(0) > 0, which holds for late periods and fine
   meshes (#64).
2. Bolzano–Weierstrass plus diagonal extraction gives R_{p_k}(n) → R(n) for all n. No measures are needed for this.
3. Hankel and shifted-Hankel PSD (Stieltjes) pass to pointwise limits, and the window grows with p. So R is a Stieltjes moment sequence.
   Moments bounded by 1 force no mass above 1, so ν lives on [0, 1].
4. The weight on λ > 1 dies like e^{−P·gap}: 1e−4, 3e−8, 2e−15 at P = 12, 24, 48 in my model.

Negative eigenvalues: with a non-positive transfer matrix only Hamburger positivity survives, so ν lives on [−1, 1], and R_{N,p} ∈ [0, 1]
can fail for odd separations. For the Wilson action, T > 0 (Lüscher). Keep "positive transfer case" as an explicit hypothesis.

### (b): overreaches
"Lemma U ... applies to any subsequential ν" is false as stated. Lemma U needs (K) and (M), the phase decomposition. That is given only
for the outside construction's PRESCRIBED extraction (#64 "the prescribed period extraction"; #55 "the same accepted family and
extraction").
- For an arbitrary Helly subsequence only the character-free part holds: ν((q^{1/b}, 1)) = 0, i.e. a shear gap of that limit. The positivity
  part of Lemma P∞ is fine.
- Along the prescribed extraction, #64 already assumes the limit exists. So for #64's target, compactness adds nothing. It matters only for
  X23's route, where Lemma P∞ needs just a convergent subsequence. That is a genuine and useful point: (A8a) can be weakened to
  "subsequential", given per-period mesh limits.
- (d) half-concedes this. Make (b) consistent with (d): either restrict to sub-extractions of the prescribed one, or make (K) and (M) for the
  chosen extraction an explicit hypothesis.

### (c): logic correct, two fixes
- (A8b) ⇒ (c1) is right: Lemma P∞ along any subsequence. Say "implied by". Strictness is not shown.
- The exact form of (c1), given boundedness: **limsup_p [G_p(n + b) − q G_p(n)] ≤ 0 for every n ≥ n₀**. This is equivalent to "every
  subsequential limit satisfies q" (by sub-subsequence extraction). Replace the vague "in a form that passes to limits" with it.
- "(U∞) would follow from a gap uniform in P" is not V. A uniform gap implying uniqueness of the P → ∞ continuum limit is not a standard
  theorem. Label it C/GUESS. "Not an independent route" is a judgment.

### (d): fine

Verdict: CORRECT WITH FIXES. Replace (a)'s measure claim with the boundedness + diagonal + Stieltjes-limit argument. Restrict (b).
Sharpen (c1). Relabel (U∞).
