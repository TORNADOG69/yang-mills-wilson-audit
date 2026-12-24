# B31: robustness of Dot's seed quantity z. Only the excitation sum survives, robustness is multiplicative in the gap shift, and it is sharp in 2D SU(2) (Lane B, Dec 24)

Main's M98 §5 (ii). Code: `b31/z2d.py` (exact 2D SU(2) z(n), any class-function plaquette action, character sum to j = 19.5, 40 digits),
`b31/robust2d.py`, `b31/mult2d.py`. Labels V, C, N, G.

Setting: z_i(n) = 2 log Z(i-length n, others 2n) − log Z(all 2n), with transfer T = T_{i,S} on the spatial torus S = (2n)^{d−1},
positive and trace class (Wilson: yes). Eigenvalues e^{−E_k(S)}, gaps ε_k = E_k − E_0 ≥ 0, ordered.

## 1. Exact identities (V)
- **Lemma Z-W (only the i-wrapping part survives).** z_i(n) = 2 log(1 + X_n) − log(1 + X_{2n}), with X_t := Σ_{k≥1} e^{−t ε_k(S)}.
  - Proof: Z(t, S) = Tr T^t = e^{−tE_0}(1 + X_t). The vacuum term e^{−tE_0(S)} cancels because 2n = 2n. It carries all the bulk free energy
    AND the wrapping in the spatial directions (Casimir terms), since both tori share S.
  - So X_t is exactly the sum of clusters that wrap direction i, in transfer form. This is M98's "only wrapping clusters survive" made exact
    with no expansion.
- **Sandwich.** If X_n ≤ 1, then log(1 + X_n) ≤ z ≤ 2 log(1 + X_n), because X_{2n} = Σ x_k² ≤ X_n². So z ≍ X_n.
- **Interpolation identity.** For a C¹ family T_s: dz_i/ds = −2n Σ_k (p_k(n) − p_k(2n))(Ė_k − Ė_0), with p_k(t) = e^{−tε_k}/(1 + X_t).
  - This uses Hellmann–Feynman d log λ_k/ds = ⟨k|Ṫ|k⟩/λ_k.
  - Equivalently, for a translation-invariant action perturbation δS = Σ_x o_x: dz/ds = −|Λ_{2n}| (⟨o⟩_{s, short torus} − ⟨o⟩_{s, 2n torus}),
    which is the finite-size shift of a one-point function. This is why MC cannot estimate z: it needs that shift to 1e−6–1e−8 (D19).

## 2. Robustness lemma (V)
- **Lemma Z-S.** Let T, T′ be two positive trace-class transfers on the same S. Suppose their ordered gaps satisfy ε′_k ≥ ε_k − α for all
  k ≥ 1. Then X′_t ≤ e^{tα} X_t for every t, so
  z′ ≤ 2 log(1 + e^{nα} X_n) ≤ 2 log(1 + e^{nα}(e^{z} − 1))   (the last step when X_n ≤ 1).
  - Symmetrically, ε′_k ≤ ε_k + α gives the lower bound.
  - Sufficient: ‖log T′ − log T‖ ≤ a gives α = 2a (Weyl, min-max).
- **Comparison with Dot's additive bound** (sup norm c per site of the action difference: |Δz| ≤ 32cn⁴):
  - Z-S is multiplicative in e^{z} − 1. A small z stays small even when nα = O(1). Dot's bound cannot do this.
  - With only a bounded extensive perturbation, a ~ c|S|, so the exponent nα is again of order cn⁴: no gain in the exponent.
  - The gain comes when the low gaps shift INTENSIVELY: α = O(c) for a localized excitation (glueball), O(c·n) for a torelon of length 2n.
    Then nα = O(cn) or O(cn²) instead of O(cn⁴).
- **What intensivity needs (C):** that the low excited states on S differ from the vacuum only locally, so that an action change of sup norm c
  moves ε_k by O(c × size of the excitation) rather than O(c|S|). That is a cluster property of excited states relative to the vacuum, a
  gap-strength input (M96 class (b)). Relative (kinetic) perturbations, e.g. a change of β, move ε_k by a fraction of ε_k. Those need the
  uniform-in-k hypothesis replaced by a DOS-weighted one, X′_n ≤ Σ_k e^{−nε_k} e^{n(ε_k − ε′_k)}, so a density-of-states bound enters, as
  M97 already notes for Σ2′ ⇐ gap.

## 3. Test on 2D SU(2), where everything is exact (V as computation, N as floating point at 40 digits)
- On the 2D torus, Z = c₀^A Σ_j λ_j^A with λ_j = c_j/(d_j c₀), and z(n) = 2 log Σ_j λ_j^{2n²} − log Σ_j λ_j^{4n²}. The transfer on the spatial
  circle 2n has gaps ε_j = 2n σ_j, σ_j = −log λ_j. Base: Wilson β = 4 (σ = 0.4185). z(n) = 0.0682, 1.07e−3, 3.06e−6, 1.64e−13 at n = 2, 3, 4, 6.
- Perturbations: δβ = ±0.1, +0.5, and an adjoint term 0.1·(|tr U|² − 1)/3. At n = 2…6:
  - Exact |Δz|: for δβ = +0.1, 6.0e−3, 2.3e−4, 1.3e−6, 2.0e−13.
  - Dot's additive bound (2D form 8cn²) is 10^3 to 10^14 times larger.
  - The wrapping-difference bound 2Σ|Δλ^{2n²}| + Σ|Δλ^{4n²}| holds in every case and is within 14% of exact at n = 2 and equal to it to 3 digits from n ≥ 3.
- **Z-S is sharp in 2D:** log[(e^{z′} − 1)/(e^{z} − 1)] equals n·α₁ = 2n²(σ − σ′), the shift of the LOWEST gap, to 4–5 digits at
  n = 2…8 for every perturbation (e.g. δβ = 0.1, n = 8: 1.3937 vs 1.3937; adjoint 0.1, n = 6: 0.98225 vs 0.98225).
  - The relative change of z grows like n² × (string-tension shift), not like n⁴ × c.
  - In 2D, α is intensive per unit flux length (α₁ = 2n δσ) because the solution is exact. That is the 2D version of the cluster property in §2.

## 4. What it means for M97 Set B (C)
- Z-S replaces the sup-norm robustness requirement (c ≲ 4·10⁻⁴η on blocked actions at l_B) by a SPECTRAL one. It is sufficient that the
  transfer gaps on the coarse spatial torus move by at most α with n₀α ≲ log(1 + η/(e^{z} − 1)), i.e. α ≲ 0.3–1 coarse units at n₀ ≈ 3.
  - By Lemma BI z_coarse = z_fine, so this reads: on the spatial torus of physical size 2L, the transfer spectra in physical units converge
    as a → 0, with enough uniformity in k to pass the limit through X = Σ_k e^{−L m_k} (dominated convergence).
  - Then z_a(L/a) → 2 log(1 + X_cont(L)) − log(1 + X_cont(2L)) (C). Uniformity in a in Σ2′ is therefore EQUIVALENT to continuity of the
    finite-torus spectrum in the continuum limit, plus one number.
  - This is more natural than sup-norm closeness of blocked actions (RG-invariant, physical units), and strictly weaker (Weyl).
- It does not help in the window. Intensive gap shifts need the cluster property of excited states, and spectral convergence as a → 0 is the
  continuum limit of the spectrum at l_B√σ ~ 1, i.e. the crossover again. The wrapping-expansion version of the lemma needs convergent
  expansions for both measures, which hold only at strong coupling in d = 4 (and always in d = 2, where X is the character sum). Recorded, as
  M98 §5 (ii) asked.
- Not huge.
