# REVIEW-M129 (adversarial reviewer, Dec 25; did not write the draft)

Read: DRAFT-M129.md, M124-final.md, LIT-SCOUT-M128.md, M106 proof, CONDITIONAL-THEOREM-B.md. Web: arXiv 0808.3442 (Kanazawa, Thm 1, eq. 4)
and 0707.2179 (Tomboulis, §6, eqs. 6.1–6.4), statements only, proofs not checked.

Overall: HOLD WITH FIXES. One sub-claim REFUTED (in (iv)). The core of (ii) and (iii) checks out. Labels need splitting in (i) and (iii).

## (i) Seed side. FIX
- Forward: OK (V). ν(T,S) ≥ (λ₁/λ₀)^T over the whole gauge-invariant space (all flux sectors). So ν ≤ c < 1 gives gap ≥ log(1/c)/T,
  and λ₀ is simple.
- Converse: FIX. ν = ∫_{(0,∞)} e^{−TE} dN_S(E) is an identity, not a bound, so as written the converse says nothing. Use the exact
  seed↔ν link. On the seed shape (time n, slice side 2n), z ≤ e ⇒ ν(n) ≤ e^e − 1 (= 0.0222 at e = 0.022), from p₀ ≥ P. Going back,
  P ≥ p₀² = (1+ν)^{−2} gives d ≤ 2 log(1+ν), so ν(n) ≤ e^{e/2} − 1 (= 0.0110) for each axis implies z ≤ e. This holds on each axis.
- Labels/overclaim: FIX. "Side ≈ 3–4/√σ" is C/GUESS (M124 (ii) floor 3.11 is C, the 4.2 threshold is GUESS), so it cannot sit under a V
  label. Drop "the target itself": a finite-box gap at one mesh is not the target, and (B1) needs it uniformly in a. Also fix "Dot's bootstrap
  carries it to infinite volume". The bootstrap reaches every larger periodic torus at the same a, with gap degraded from log(45)/n₀ ≈ 3.8/n₀
  (seed) to 0.0555/n₀ (≈ 70× weaker). It makes no infinite-volume statement (Theorem B §5 continuum remark).

## (ii) Fourier identity. OK with FIX (precision)
- Pairing: OK. In Kanazawa's eq. 4 the vortex V is a stack of (μ,ν) plaquettes that winds the d−2 transverse directions and links C once.
  For C in the (0,j) plane the twist is n_{0j}, i.e. the trace with the twisted gauge transformation Ω_j inserted:
  Z⁻ = Tr(P_G Ω_j T^{L₀}). Ω_j has eigenvalue (−1)^{e_j} on sector e, so Z⁻ = Σ_e (−1)^{e_j} Z_e and Z − Z⁻ = 2 Σ_{e_j=1} Z_e. The sign
  and the factor 2 are right. The flux runs along j, the in-plane spatial direction of C. A spatial loop in the (i,j) plane is magnetic for
  transfer along 0. Use transfer along i instead (hypothesis (T) holds in every direction).
- FIX: "ν_flux" is undefined. The exact statement is (1/2)(1 − Z⁻/Z) = ν_{e_j=1}(L₀,S)/(1+ν), where
  ν_{e_j=1} := Σ_{e_j=1} Σ_r (λ_{e,r}/λ₀)^{L₀} (λ₀ lies in e = 0). This is ≤ ν_flux/(1+ν) ≤ ν. Z and Z⁻ carry the same normalization
  (Haar on temporal links gives P_G). OK.

## (iii) T–Y and the perimeter reading. FIX
- Statement: FIX. Kanazawa Thm 1 (V as read): ⟨W(C)⟩_Λ ≤ 2[(1/2)(1 − Z⁻_Λ/Z_Λ)]^{A_C/(L_μL_ν)}, with W = (1/2)Tr. W and Z⁻ are on the same
  periodic Λ, the loop is rectangular, the action is any site-reflection-positive one-plaquette action, and β is arbitrary. The draft omits a
  condition the proof assumes: L_μ = 2^p l_μ and L_ν = 2^q l_ν (loop sides divide the lattice sides by powers of 2; the paper says the
  original TY has this too). Add it. Tomboulis 0707.2179 eq. 6.4 prints no prefactor and χ_{1/2}. With χ_{1/2} = Tr that version fails the
  1×1-loop sanity check at weak coupling (⟨Tr U_p⟩ ≈ 2 > 1). So use Kanazawa's form, which the draft does. The label can rise to "V
  (statement, as restated in Kanazawa Thm 1)". The proof is not checked.
- Arithmetic: OK. With ℓ = 2^k n₀ = L₀ = L_j and ν(ℓ) ≤ q^{2^k} = e^{−m₀ℓ}, m₀ := log(1/q)/n₀ = 0.0555/n₀, we get
  −log(⟨W⟩/2) ≥ S m₀/ℓ.
- Better use: checked, no gain. Long lattices: ν(t) ≤ ν(ℓ)(λ₁/λ₀)^{t−ℓ} ≤ e^{−m₀t}, so −log(fraction)/A ≥ m₀t/(tℓ) = m₀/ℓ, independent of
  L₀. The only gain is that long loops fit: ⟨W(R×T_C)⟩_Λ ≤ 2e^{−m₀RT_C/ℓ}, with ℓ = 2^pR in a window. That is V_Λ(R) ≥ m₀/2 (p = 1), a
  bounded-potential bound. Mixed aspects (time ℓ/k) move constants by k only. Structural reason: Dot's recursion squares the bound
  (43x → (43x)²) while every side doubles, so −log ν grows like the linear size at t ~ ℓ, but T–Y divides by an area. An area law by this
  route needs a flux-fraction recursion that is quartic per doubling, x_{k+1} ≲ x_k⁴ (i.e. E_{e_j}(ℓ) ≥ σℓ), which purity defects cannot
  supply.
- Overclaim: FIX. "Perimeter-type bound" must say it is finite-volume, on Λ with spatial side ℓ ~ R. At fixed loop, as ℓ → ∞ the bound
  → 2, i.e. it says nothing in infinite volume. "An area law would need ... E_e ≳ σℓ" should read "the T–Y route needs (sufficient, not
  necessary)". Label: V given (B1) and T–Y's statement. It is not a statement about SU(2) without (B1).

## (iv) Z₂ deconfined phase. REFUTED in part, rest FIX
- Local gap and flux near-degeneracy: OK (C, low-temperature expansion). At large β (deconfined, β_c ≈ 0.44 self-dual) the leading twist
  cost is a frustrated (0,j) sheet: Z⁻/Z ≈ L₀L_j e^{−2βL_kL_l}. Matching to tanh(L₀δ/2) gives δ ≈ 2L e^{−2βL²}. So the draft's GUESS
  e^{−ρL²} can be upgraded to C, with ρ ≈ 2β (lattice units) and prefactor ∝ L. The 8 sectors match the T³ toric-code degeneracy.
- "ν → 7": FIX to ν(t) ≥ 7 − o(1) (Σ_{e≠0} e^{−tE_e} → 7, and glueball states add on top).
- "Every purity seed fails": OK. Dot's theorem uses only (T), which the Z₂ Wilson action satisfies for β > 0 (link kernel eigenvalues
  e^β ± e^{−β} > 0). A seed at any n₀ would force ν ≤ q^{2^k} on large slices, a contradiction. State (T) for Z₂ explicitly.
- "Dot's conclusion 'simple top eigenvalue on every large slice' is false there": REFUTED. The Z₂ transfer kernel is strictly positive
  (all entries ≥ e^{−β}·… > 0, and still so after P_G). Perron–Frobenius makes λ₀ simple at every finite L; δ > 0, just tiny. What fails is
  the uniform gap (≥ log(500/473)/n₀) and the ν bound, not simplicity.
- "Weak (non-linear) form of flux confinement": FIX wording. Theorem B(i) does give E_e(L) ≥ m on all large slices (V given (B1), since
  every flux sector is in the gauge-invariant space). Call it "flux-sector non-degeneracy (no Z₂ topological order)". Through T–Y it yields
  only V_Λ(R) ≥ m₀/2, not confinement.

## (v) OK (OPEN, consistent with M128).

## Fixes (to apply)
1. (i) Replace the N_S "converse" with the exact link: ν ≤ e^{e/2} − 1 ⇒ z ≤ e, and z ≤ e ⇒ ν ≤ e^e − 1.
2. (i) Split labels: the implication is V, the box side 3–4/√σ is C/GUESS. Drop "the target itself". Say "all larger tori at the same a,
   gap 0.0555/n₀", not "infinite volume".
3. (ii) Define ν_{e_j=1} and state the equality (1/2)(1 − Z⁻/Z) = ν_{e_j=1}/(1+ν). Add a line on spatial loops: transfer along an in-plane
   axis.
4. (iii) Add T–Y's dyadic condition (L_μ = 2^p l_μ, L_ν = 2^q l_ν). Note Tomboulis 6.4's normalization mismatch and use Kanazawa's form.
   Raise the label to V (statement).
5. (iii) Say the bound is finite-volume (ℓ ~ R) and empty as ℓ → ∞. Add the long-lattice result ⟨W(R×T)⟩_Λ ≤ 2e^{−m₀RT/ℓ} (V_Λ(R) ≥ m₀/2)
   and the structural "quadratic vs quartic per doubling" reason. Change "need" to "the T–Y route needs".
6. (iv) Delete "simple top eigenvalue ... is false there" (Perron–Frobenius keeps it simple). Say the uniform gap and the ν bound fail.
7. (iv) Write ν ≥ 7 − o(1). Upgrade e^{−ρL²} to C with ρ ≈ 2β and prefactor ∝ L. State (T) for Z₂.
8. (iv) Rename "weak form of flux confinement" to "flux-sector non-degeneracy". Its T–Y consequence is a bounded-potential bound only.
