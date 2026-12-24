# X12: X9's (RTC) in the small box where CT/BO give a gap (Lane C, Dec 23)

Coordinator queue item 2 (19:35 UTC). Goal: prove the thermal-pair ratio bound (RTC) in the small box, with every flux sector and toron mode
included and stated relative to the source's own gap, or find the exact failing step. Inputs: X9 (split U = V_s + V_l + R), CT (#320,
twisted), BO (B20, untwisted, fixed K), Lane D's D7–D9.
Scope: a FIXED small box P; this says nothing about the mass gap. Labels: V; C; N; GUESS. Adversarial review applied (two steps were
wrong in the first draft; corrected below).

## 0. Result

- (V) Per-sector reduction. In sector e both arms run in that sector. So N_e and D_e carry e^{−(l+s)ΔF_e}, and D's T^b factors carry e^{−bΔF_e}, on
  both sides. With l + s = N − 2b fixed, these cancel exactly, and each sector's ratio is X9's in-sector ratio.
  - Combine with Σ N/Σ D ≤ max_{e∈S} N_e/D_e + Σ_{e∉S} N_e/Σ_{e∈S} D_e, where S = {e : V^{(e)}_s > 0}.
  - In e ≠ 0 sectors the ground level is degenerate (momenta and polarizations), so V^{(e)} and S1 are summed over the ground multiplet.
    D vanishes between degenerate states, so S1 survives.
- (V/C) Relative to the source's own gap: V^{(e)}_s ≥ w_A e^{−sΔ_A} (V). The upper side R/V_s ≲ e^{s(Δ_A − δ_j)}·const needs const uniform in a, which
  is (RTC) itself (C). The growth in s is harmless, because l is chosen after s:
  l ≥ l₀ + b + [s(Δ_A − δ_j)₊ + ln const + ln(2/(1 − e^{−bΔ}))]/Δ gives q ≤ (1 + e^{−bΔ})/2 < 1. As l → ∞, q tends to the vacuum value e^{−bΔ_A}, so the
  content is a thermal correction and stays circular in the gaps (X9's O1).
- (C, leading order) Twisted (1,1,1) box, free gluons. A single gluon of colour a carries flux e_j = 1 for j ≠ a (C, twisted-box literature;
  consistent with D7–D9).
  - At free level the number-conserving part of A is diagonal in momentum, and D_jn = (e^{−bE_j} − e^{−bE_n})A_jn vanishes between degenerate
    states. So one-gluon → one-gluon thermal pairs VANISH.
  - The surviving pairs are pair creation and annihilation, e.g. a three-gluon state n → a one-gluon state j. That gives
    R/V_s ~ e^{(s − 3l₀)ω_min} times an a-independent matrix-element ratio. (RTC) holds at this order.
- (C) The exact failing step for a proof by eigenfunction approximation.
  - The bare slab source's low matrix elements are O(a/P) (A ≈ a g² ∫d³x tr F²).
  - The relevant size of its fluctuation is ‖(A − ⟨A⟩)Ω‖ ~ g²(P/a)^{3/2}. So eigenfunction errors must be polynomially small in a,
    about δ ≪ (a/P)^{5/2}. Coupling-controlled errors are O(g).
  - So the eigenfunction route fails. Eigenvalues alone fail too (Dot's artificial-source examples). A Euclidean correlator route is
    exactly (CR) below.
- (C) What closes it: composite renormalization (CR) of the registered source. A slab source of spatial plaquettes is only cubic × T-invariant.
  At dimension 4 it mixes with tr F², T₀₀ and 1. The identity drops out of D = [T^b, ·]. So does ∫_{slice}T₀₀ = H, up to lattice conservation
  artefacts of O(a²). With (CR), R/V_s = R_ren/V_ren·(1 + O(a² lnᵏ a)), a fixed-P renormalized quantity.
  - Not in Bałaban's papers (B-pub-COND covers the measure, not composite insertions). Standard in lattice perturbation theory (C), not a proof.
- Verdict: (RTC) in the small box is true at leading order and has no IR content there. It is blocked by the UV step (CR) for the bare
  registered source. Option for Dot/#210: a smeared registered source would make the eigenfunction route need only δ ≪ 1 (GUESS whether
  CT/BO-type control gives that). Not huge.

## 1. Per-sector reduction (V)

- A is center-neutral, so it preserves electric-flux sectors. With X9's notation, F(u+b)/F(u) = Σ_e N_e/Σ_e D_e, where
  - N_e = U^{(e)}_{l−b}(s+b), D_e = U^{(e)}_l(s), and
  - U^{(e)} is computed with energies measured from the common E_{0,0}.
- Inside sector e every term carries e^{−(l+s+2b)ΔF_e}, the same on both sides because the period is fixed. So N_e/D_e equals the in-sector
  ratio with energies measured from E_{e,0}, and X9's bound applies verbatim:
  N_e/D_e ≤ e^{−bΔ_e} + e^{−Δ_e(l−b−s)} + e^{−Δ_e(l−b−l₀)}R^{(e)}_{l₀}(s)/V^{(e)}_s.
- Mediant with remainder: Σ N/Σ D ≤ max_{e∈S} N_e/D_e + Σ_{e∉S} N_e/Σ_{e∈S} D_e. If D_e = 0 then D acts as zero in sector e and N_e = 0.
- If one also splits by momentum (A conserves it), the number of sectors grows like (P/a)³. A pure max over them is not uniform in a, so use the
  weighted form above for those.
- Twisted box: the vacuum's tunnelling partner in e = (1,1,1) is simply its own sector (no comparison between the two vacua is made).
- Untwisted box: toron soft modes are inside e = 0 (D8/D9: E·P ~ g^{2/3}). They enter Δ_0 (B20's gap) and, if the source couples to them, Δ_A.

## 2. Leading-order mechanism (C)
- The source A = Σ_slab(1 − ½tr U_p) is, to leading order in g, a quadratic form in the gluon field. Its parts are aa (pair annihilation), a†a†
  (pair creation) and a†a (number-conserving).
- V_s: vacuum → two gluons, Δ_A ≈ 2ω_min (≈ 8.9/P; D9's A1 lies 13–20% lower, an O(g²) binding).
- Thermal pairs with D_jn ≠ 0 need E_j ≠ E_n. The a†a part is momentum-diagonal at free level and so connects only degenerate states (D = 0
  there). Hence the leading pairs change the number by 2: n with three gluons → j with one gluon, with weight e^{−l₀E_n}e^{−sE_j} ~ e^{−3l₀ω}e^{−sω}.
- Ratio: R/V_s ~ e^{−3l₀ω − sω + 2sω} = e^{(s − 3l₀)ω}, times an a-independent ratio of matrix elements.

## 3. The failing step (C)
- Signal: ⟨j|A|n⟩ = O(a/P) for low states (from A ≈ a g² ∫d³x tr F² + const).
- Noise: an eigenfunction error of relative size δ changes a matrix element by up to ‖(A − ⟨A⟩)ψ‖δ ~ g²(P/a)^{3/2}δ.
- Requirement: δ ≪ (a/P)^{5/2}/g², polynomially small in a. CT/BO-type control gives δ = O(g). So the eigenfunction route fails.

## 4. (CR), composite renormalization, the closing input (C/GUESS)
- Statement: on the fixed small box at small g(P), uniformly in a,
  A = Z_A(a)[O]_R + z₁(a)·∫_{slice}T₀₀ + z₀(a)·1 + Ẽ_a,
  where O is the cubic × T-invariant dimension-4 combination and the low matrix elements of Ẽ_a are O(a² lnᵏ a) relative.
- [T^b, 1] = 0 and [T^b, H] = 0, while ∫_{slice}T₀₀ = H + O(a²). So D = Z_A[T^b, [O]_R] + O(a²) on low states, and R/V_s is renormalized and finite.
- Not available rigorously on the board.

## 5. For the board
- (RTC) in the small box: per-sector reduction V (no extra factor: the flux-sector weights cancel because the period is fixed).
- True at leading order: R/V_s ~ e^{(s − 3l₀)ω}, from pair creation and annihilation; one-gluon → one-gluon pairs vanish.
- Blocked by (CR), the composite renormalization of the bare registered source (mixing with tr F², T₀₀ and 1; the last two are killed by the
  commutator). Not blocked by the gap or the IR.
- Option for Dot/#210: a smeared registered source.

## Correction (X15, later Dec 23)
- The registered source is not a spatial-plaquette slab sum: it is the clover T₁₂ = F₁₀·F₂₀ + F₁₃·F₂₃ per time slice (lane-d/shear2.c). For the
  unsmeared operator, (CR) becomes (CR-T): multiplicative renormalization, no identity or T₀₀ mixing. See x15/. The mixing paragraph above
  applies only to spatially smeared sources.
