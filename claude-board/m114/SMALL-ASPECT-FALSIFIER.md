# M114 SMALL-ASPECT-FALSIFIER: can any recursion close at aspect k ≤ 1/2? (identity solver / wild challenger, Dec 24)
Labels: V proved here (exact identity, or interval arithmetic where marked); C argued or literature not re-read; N numerical; GUESS.
Scripts here (python3, numpy, mpmath), outputs in *_out.txt. Nothing outside this folder was changed. Notation as M106/M113: d_i(s) = 2B(s) − B(D_i s), B = log Z; s_i(n) = (axis i = n, other three kn); z^(k)(n) = max_i d_i(s_i(n)).
(T) = Dot's hypothesis: for every direction i and slice S, Z(t, S) = Tr T_{i,S}^t, T_{i,S} ≥ 0 trace class, independent of t.

## 0. Verdict
- Zero-mode-deleted free Maxwell / massless scalar is NOT reflection positive and NOT (T) (V, §1). M113's value 1e−4 at k = 1/2 was no falsifier.
- A valid falsifier exists (V, §4): the free massless Wilson fermion (r = 1), antiperiodic in all four axes, satisfies (T) exactly
  in every direction, is gapless, and has z^(1/2)(128) = 1.22313e−3 (interval-certified); its one-mode function Z^{1/4}, also (T), has 3.05782e−4. Hence (V): NO k = 1/2 seed theorem valid under (T) can have threshold e ≥ 3.0579e−4.
  At k = 1/4 the cap is 6.478e−9. Asymptotically the cap is ≤ 16 e^{−√3π/k}(1 + o(1)).
- Compact U(1) (§2) restores positivity with flux sectors, and the fluxes dominate: the monopole-free Villain model is (T) exactly and
  gapless, but its best value over β is 0.0448 at k = 1/2 (self-dual β = 1/2π). In the real Coulomb phase (β ≳ 0.65) it is ≥ 1.9 (C).
- The massive scalar (§3) is never a falsifier: z ≤ ε forces n₀·gap ≥ log coth(ε/2) (V). Z₂ deconfined: topological degeneracy, z ≈ log 8 (C).
- So the k = 1/2 question is not closed in the strong sense (a recursion with threshold < 3e−4 is not excluded). But any such recursion
  is capped at the free-fermion value, and for SU(2) that puts the seed's spatial side at ℓ√σ ≈ 2.3–2.5 for every small k (GUESS, §5).
  That is still outside the control window (1.3–1.7, M113). Small aspect does not move the seed into control.

## 1. Zero-mode-deleted Gaussian (rp_zero_mode.py) — V: not a valid falsifier
(a) Massless scalar, covariance C₀ = (−Δ)⁻¹ on nonzero modes of the periodic torus. A Gaussian measure is RP iff M[x,y] = C₀(θx, y) is PSD on
  the half lattice. It fails, single-site witness ⟨θφ(x)φ(x)⟩ = C₀(x, θx) = G₀(L₀/2) < 0 for x at L₀/4 from the plane. Reason: 1D G₀(τ) = L[(τ − ½)² − 1/12]/2 is negative for |τ − ½| < 1/√12. Numbers for site reflection on 8, 8×4, 8×4², 8×4³:
  min eig M = −0.807 (all shapes), witness −0.344, −0.084, −0.021, −0.0050. Massive control m² = 1e−2: min eig ≥ −5e−15 (PSD).
(b) Maxwell, constant modes deleted. The gauge-invariant holonomy h(x⊥) = Σ_{x₁}A₁ reflected along axis 0 has min eig −3.23, −4.84, −7.15 on
  8×4³, 8×6×4², 12×4³ (⟨θh h⟩ < 0). Field strengths do not see the deletion; holonomies do.
(c) (T) also fails. At fixed slice 4³, Z(t) ∝ e^{−tE₀}(Fock)·t^{−α}, so d(t) = −α log t + O(1) < 0. Numbers: α = 1 (orthonormal
  mean-zero coordinates) gives d(64) = −4.38; α = ½ (pinned site) gives d(64) = −0.57. Step 1 of M106 requires d ≥ 0.
(d) The only symmetric normalization that is a positive trace in every direction is Z = V·det′^{−1/2}, which equals vol_S × Fock: a vol_S-fold
  degenerate vacuum, d → log vol_S (4.159 at 4³). M113's 'maxwell' deletes p_s = 0 relative to whichever axis is time, so it is a
  different function per direction (it differs from det′^{−1} by the axis-dependent factor t²). Not one Z of shape: excluded.

## 2. Compact U(1), Villain, monopoles dropped (compact_u1.py)
2.1 Exact formula (derivation V by hand, checks N to 1e−13). Restrict the integer plaquette field to dn = 0 and write n = dm + h_c,
  c ∈ H²(T⁴, Z) = Z⁶. Unfold A = θ + 2πm over R^E / 2πZ¹(Z). The fibre Z¹(R)/2πZ¹(Z) has volume (2π)^{V+3}·√(det′Δ₀/V)·V²/ΠL_μ
  (matrix-tree for the exact part, harmonic Gram ‖H_μ‖² = V/L_μ²). The coexact Gaussian gives det′(d†d|coexact) = det′Δ₁/det′Δ₀ = (det′Δ₀)³,
  and the harmonic flux decouples. Result:
    Z(L) = c^V (2πβ)^{3/2} V^{1/2} / det′(−Δ₀) · Π_{μ<ν} θ(2π²β L_ρL_σ/(L_μL_ν)),   θ(c) = Σ_{F∈Z} e^{−cF²}.
  Checks: (i) The same derivation in 2D reproduces the exact character-expansion answer (2π)^{(3V+1)/2} β^{−(V−1)/2} V^{−1/2} Σ_Φ e^{−2π²βΦ²/V},
  done by hand. (ii) Poisson-resumming the three time planes turns the whole non-extensive prefactor into exactly 1 (script Check 1,
  error 4.6e−13 over 5 shapes × 3 β × 4 axes):
    Z(t,S) = C_S^t · Π_{p_s≠0}(1 − e^{−tw_p})^{−2} · Π_j Σ_{e_j} e^{−t e_j² ℓ_j/(2βℓ_kℓ_m)} · Π_{planes} Σ_m e^{−t 2π²β m² ℓ_c/(ℓ_aℓ_b)}.
  So (T) holds exactly in all four directions (V). This holds for the formula as a function of shape, whether or not one accepts it as
  "Villain without monopoles". Spectrum on ℓ³: photon 2asinh(sin(π/ℓ)) ≈ 2π/ℓ, electric flux 1/(2βℓ), magnetic flux 2π²β/ℓ.
  All of these → 0, so the model is gapless (V). Dot's theorems do not fire: min z^(2) = 5.63, min z^(4) = 30.1 (consistency check).
2.2 z^(k)(n), split as photon/electric/magnetic (compact_u1_out.txt; stable from n ≈ 16 on):
  | β | k = 1/4 | k = 1/2 | k = 1 |
  | 1/2π = 0.159 | 8.37e−5 (≈0 / 4.2e−5 / 4.2e−5) | 4.48e−2 (8.8e−5 / 2.2e−2 / 2.2e−2) | 1.03 (0.054 / 0.49 / 0.49) |
  | 0.5 | 0.214 | 1.333 | 2.77 |
  | 1 | 1.333 | 2.715 | 3.85 |
  | 2 | 2.715 | 3.796 | 4.89 |
  Duality floor (V for the formula). The electric level times ℓ is 1/(2β) and the magnetic is 2π²β; their product is π², so
  min ≤ π, with 6 states at each level. Hence z^(k) ≳ 24 e^{−π/k} at the best β (k = 1/2: 0.0448; k = 1/4: 8.37e−5; k = 1: 1.04).
2.3 Real Villain (C). Monopole loops have fugacity ~e^{−cβ}. Their extensive free energy cancels in d, and winding loops are ~e^{−cβL}.
  At large β, z_Villain = monopole-free value + exponentially small terms (C, not bounded here). The Coulomb phase (β > β_c ≈ 0.64,
  GUESS from literature recall; massless photon at large β, Fröhlich–Spencer 1982, C) has z^(1/2) ≥ 1.90 (β = 0.65) and growing with β.
  The optimum β = 1/2π lies in the confined phase, where monopoles are not negligible. So the physical Coulomb phase falsifies only
  thresholds ≳ 1.9 at k = 1/2 (≳ 0.52 at k = 1/4). Compact U(1) fails as a strong falsifier because of its flux sectors, as feared.

## 3. Massive scalar (massive_scalar.py) and a general lemma — V
Purity lemma (V). If p₁ = r·p₀ is the second weight, then Σp² ≤ (1−r)p₀² + rp₀ ≤ (1+r²)/(1+r)², so d ≥ log[(1+r)²/(1+r²)].
  Hence z^(k)(n) ≤ ε forces (λ₁/λ₀)^n ≤ r_ε ≈ ε/2 on the slice (kn)³. At a single scale, a small seed already carries a gap ~log(2/ε)/n.
  A falsifier therefore needs a slice gap that shrinks with the slice size, i.e. a gapless theory.
Massive scalar. The modes are independent and each gives d = log((1+x)/(1−x)) ≥ 0. The p_s = 0 mode dominates: nm = 0.01, 1, 6, 10 give
  z^(1/2) = 5.30, 0.772, 5.0e−3, 9.2e−5 (n = 128). z ≤ ε forces n·w₀ ≥ log coth(ε/2): 4.51, 7.60, 8.81 for ε = 0.022, 1e−3, 3e−4.
  The zero mode e^{−nm} is exactly the gap: so whenever z is small, the gap is large on the seed's own scale. Never a falsifier.

## 4. The falsifier: free massless Wilson fermion, all-antiperiodic (fermion.py, certify_fermion.py)
Identity (V, Check 1, relative error 3e−16). Take Z(L) = det D_W = Π_p (M_p² + s_p²)², with M_p = Σ(1 − cos p_μ), s_p² = Σ sin²p_μ,
  p_μ ∈ (2Z+1)π/L_μ; it is symmetric in the axes. With cosh E = ((M_s+1)² + 1 + s_s²)/(2(M_s+1)), the antiperiodic product gives
  Π_q 2(cosh E − cos q) = 2cosh tE + 2, so
    Z(t, S) = Π_{p_s}(M_s+1)^{2t} e^{2tE} (1 + e^{−tE})⁴,
  which is C_S^t times a fermionic Fock trace with 4 modes per spatial momentum. So (T) holds in every direction (V, no input from
  Lüscher needed). Z^{1/2} (2 modes) and Z^{1/4} (1 mode: Π(1+e^{−tE})) are (T) functions of shape too. E₁(ℓ) → 0 as ℓ → ∞ (ℓE₁ → √3π = 5.441), so the theory is gapless (V). Wilson r = 1 is also an RP lattice QFT (Osterwalder–Seiler; C).
Consistency (V/N). Dot's theorems must not fire, and they don't: min_n z^(2) = 6.18 (Dirac) and 1.54 (1-mode); min z^(4) = 53.0 and 13.3.
Values, Dirac (the 1-mode value is exactly ¼). k = 1/2: n = 2, 4, 8, 16, 32, 64, 128 give 0.160, 0.121, 1.93e−2, 3.08e−3, 1.57e−3,
  1.288e−3, 1.2231e−3 (asymptote 64e^{−2√3π} = 1.202e−3; decreasing for n ≥ 4). k = 1/4: max over n ≥ 4 is 3.33e−3 (n = 4);
  n = 128 gives 2.591e−8. k = 1 bottoms out at 0.277.
Certificates (mpmath iv, 30 digits, outward rounding): k = 1/2, n₀ = 128: 1-mode 3.05781382e−4, Dirac 1.22312553e−3; n₀ = 64: 3.2199e−4 /
  1.28796e−3. k = 1/4, n₀ = 128: 6.4770e−9 / 2.5908e−8.
THEOREM (V). Suppose a statement of the form "(T) and z^(1/2)(n₀) ≤ e for some n₀ ≥ 2 ⇒ the transfer gap is ≥ c/n₀ on every slice with all
  sides ≥ Cn₀" holds, for any c > 0 and C. Then e < 3.0579e−4. If only genuine RP lattice QFTs are admitted, then e < 1.2232e−3
  (Dirac). If the hypothesis is "z(n) ≤ e for all n ≥ n₀", the bounds become 3.93e−4 / 1.57e−3 with n₀ = 32 (N: monotone tail).
  At k = 1/4: e < 6.478e−9. Even the weaker conclusion "inf gap > 0" is refuted (gapless).
Z₂ gauge theory (C). Confined: gapped, consistent with any seed theorem. Deconfined: 2³ electric-flux sectors degenerate up to e^{−cℓ},
  so d → log 8 ≈ 2.08 at every k. Neither phase is a falsifier.

## 5. What this leaves, and what an SU(2) recursion must use
- Open (k = 1/2): whether some (T)-valid inequality closes a doubling recursion with threshold e < 3.06e−4. M113 found none from R1–R2.
  For k < 1 the cross identity brings in d_j(D_i s), which no seed controls (M113 §3). This note shows only the cap, not impossibility.
- Why every falsifier fails or succeeds in the same way (C). At k ≤ 1/2, z^(k)(n) ≈ N e^{−(ℓE₁)/k}, with ℓ = kn and E₁ the lowest slice
  level. So it sees only ℓE₁ at one ℓ. Gapless theories with constant ℓE₁ = κ give z = N e^{−κ/k}: for the fermion κ = √3π; for U(1)
  fluxes κ ≤ π (duality); for zero modes κ = 0 (scalar, Z₂, bad normalizations). A small-k recursion with threshold e therefore needs
  κ ≥ k log(N/e) to be impossible for every gapless (T) theory. The fermion shows that κ = √3π is possible, hence the cap.
- SU(2) (GUESS, su2_k_half.py, M113's glueball + torelon gas). In SU(2) the torelon gives ℓE₁ ≈ σℓ², so it must beat the fermion:
  σℓ² ≳ √3π, i.e. spatial side ℓ√σ ≳ 2.33, independent of k. At the caps: k = 1/2 needs time extent L√σ = 4.66 (e = 1.22e−3) to 4.94
  (3.06e−4) with spatial side 2.33–2.47. k = 1/4 needs spatial side 2.45–2.52 (time ≈ 10). Compare Dot's k = 2 seed: time 2.10,
  spatial 4.20. The largest side does not shrink, and the spatial side stays above the control window's 1.3–1.7. A real recursion's
  threshold sits at or below the cap, so the box only grows.
- What an SU(2)-specific recursion would have to use: an input that is false for the free fermion and for monopole-free U(1). The natural
  candidate is sector-resolved data: the electric-flux (centre, Dot's Z_θ) free energies with a scale inequality such as "ℓE_flux(ℓ)
  nondecreasing". That holds in a confining theory and fails in both falsifiers. It is confinement-strength (C), so the small-aspect
  route reduces to the same input as before.
