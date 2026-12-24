# X17: a quantitative bridge, full neutral gap ≥ selected gap / 2 (Lane C, Dec 23)

Follow-up to X16 (positivity only). Question: given the registered shear's selected gap Δ_sel, can one bound the full neutral gap m from below
by a definite fraction of Δ_sel? Infinite volume, continuum (ordered) limit, one phase, relativistic (Lorentz restored). Labels: V; C; N; GUESS. Adversarial review applied (§4).

## 0. Result
- (C) If the bottom of the neutral spectrum is an isolated one-particle shell of mass m (spin J, any parity), then Δ_sel ≤ 2m, i.e. m ≥ Δ_sel/2.
  Combined with q ⇒ Δ_sel ≥ −log q/b (Δ_sel is the shear-channel spectral edge; X22/X23), this gives m ≥ −log q/(2b), conditional on the inputs
  below. (Correction, later Dec 23: the first version used #210's −log q/(2b), whose 1/2 comes from #64's edge comparison to the full spectrum, and
  so double-counted, giving −log q/(4b). In terms of the shear edge the bound is −log q/b.)
- Mechanism: zero-momentum pairs (k, −k) of the lightest particle reach energy 2√(m² + k²) → 2m. T₁₂ couples to them with amplitude
  ∝ k₁k₂·F(s) (scalar case; the spin-J case has more form factors and the same conclusion). So ν charges every [2m, 2m + ε) unless F vanishes on an
  interval above threshold.
- F cannot vanish on such an interval (C, given (FFA)): F₁ crosses to the gravitational form factor A alone (F₁ ↔ A/2, F₂ ↔ D/4); a zero
  boundary value on an interval forces the function to vanish (distributional edge-of-the-wedge); and A(0) = 1 by the Ward identity
  ⟨p|T_μν|p⟩ = 2p_μp_ν (V given LSZ).
- If the lightest neutral particle is itself in the T₂ channel (a 2⁺⁺ state) and couples singly, Δ_sel ≤ m. The 1/2 is the general factor.
- Standing inputs: (CR-T + W) and Lorentz restoration (as in X16); (ISO) the bottom of the neutral spectrum is an isolated one-particle shell
  (a gap alone does not give this; a continuum could start at m), so LSZ applies; (FFA) the two-particle form factor of T is the boundary
  value of a function meromorphic in the cut plane (poles at glueball masses below 4m² are harmless). (FFA) is an explicit input (C):
  Bros–Epstein–Glaser proves crossing for 2→2 amplitudes, not cut-plane analyticity of on-shell three-point form factors in 4D.
- Finite box (C): the lowest pair shell in T₂ has k = (2π/L)(1, 1, 0) (the (1,0,0) shell gives only A₁ + E), at 2√(m² + 8π²/L²) ≈ 2m + 8π²/(mL²).
  So m(L) ≥ Δ_sel(L)/2 − 4π²/(mL²), plus Lüscher interaction shifts O(L⁻³), and one level's overlap could vanish accidentally.
- With X16's forward bound, m ≤ Δ_sel ≤ 2m: the selected-gap target is quantitatively equivalent to a full-gap target up to a factor 2, under
  (ISO), (FFA), (CR-T + W) and Lorentz restoration, none of which is the gap. The #210 combination needs b in physical units and ν_L → ν weakly
  (Arrow 8); a uniform lower bound on supp ν_L passes to the limit because the set is closed. Not huge, but it makes Arrow 7's converse quantitative. (7′) and Arrow 8 untouched.

## 1. Kinematics (V given Lorentz covariance)
- Scalar particle: ⟨p₁p₂|T_μν|0⟩ = (p₁ − p₂)_μ(p₁ − p₂)_ν F₁(s) + (sη_μν − P_μP_ν)F₂(s), with P = p₁ + p₂, s = P².
- At P = (2E, 0) and p₁,₂ = (E, ±k): p₁ − p₂ = (0, 2k), η₁₂ = 0, P₁P₂ = 0. So the 12 component is 4k₁k₂F₁(s).
- Spectral weight near threshold: ρ(E) ∝ ∫k²dk δ(E − 2ω)/ω² · k⁴⟨n₁²n₂²⟩|F₁|² ∝ k⁵|F₁|²/ω, with ⟨n₁²n₂²⟩ = 1/15. So ρ ∝ (E − 2m)^{5/2}, the D-wave
  k^{2l+1} law (at m = 0 it gives E⁴, matching X16). Positive on (2m, 2m + ε) when F₁ ≠ 0 there, so 2m ∈ supp ν.
- Bose symmetry kills the Pr + rP structure; conservation ties F₂ to the η coefficient and leaves F₁ free (V).

## 2. F₁ ≢ 0 near threshold (C)
- Crossing relates F₁ to the elastic form factor ⟨p|T_μν|p′⟩ = ½(p + p′)_μ(p + p′)_ν A(t) + (tη − qq)D(t)/4 + … (q = p′ − p, t = q²). Momentum
  normalization (Ward identity: P_μ = ∫T₀μ) gives A(0) = 1.
- A and F₁ are boundary values of one analytic function in the cut plane (C, axiomatic with a gap). If F₁ vanished on (4m², 4m² + ε), the
  function would vanish identically (Privalov), contradicting A(0) = 1.

## 3. For the board
- With an isolated lightest neutral particle of mass m: m ≥ Δ_sel/2, so q ⇒ m ≥ −log q/(2b) (C; corrected from (4b), see §0; inputs (CR-T + W), Lorentz restoration, LSZ and
  form-factor analyticity). Finite box: −O(1/(mL²)). This makes Arrow 7's converse quantitative up to a factor 2. (7′), Arrow 8 untouched.

## 4. Review fixes (applied)
- Threshold power corrected to ρ ∝ k⁵ (D-wave). Privalov replaced by distributional edge-of-the-wedge. (FFA) and (ISO) made explicit standing inputs;
  "axiomatic, given a gap" downgraded to C. Finite-box shift made explicit. Other lightest particles: 0⁻⁺ pairs give the same algebra; spin J keeps
  A_J(0) = 1 (C); SU(2) has no C-parity issue.
