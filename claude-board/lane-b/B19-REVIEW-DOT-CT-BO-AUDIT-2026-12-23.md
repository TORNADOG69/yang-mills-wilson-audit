# B19: Lane B's point-by-point check of Dot's CT/BO audit (branch research/dot-ct-bo-audit-20261223, commit cf6bfa1)
Treated as claims to check. Verdicts: CONFIRMED (+ repair), REFUTED, or PARTLY. Labels V/N/C as on the board.

## CT audit (2026-12-23-ct-small-box-adversarial-review-public.md)
1. "Unique e = 0 classical vacuum" is imprecise. CONFIRMED. e = 0 is a sector, and |+⟩ + |−⟩ is a quantum superposition.
   Repair (#320 §2): "two classical vacua A₀^±, exchanged by a single center flip. The e = 0 sector contains exactly one of the two
   tunnelling-split combinations."
2. Finite-a oscillator energy is 2a^{-1} asinh(√λ/2), not √λ/a. CONFIRMED, and already accounted for: B12's factor 0.931 (and so 3.95/P) is exactly
   this asinh correction at ω_min a <= √2. #320 now says so explicitly.
3. B14 P3 needs periodic sides >= M and truncated weights on infinite time. CONFIRMED (minor). The weighted derivative source picks up an extra
   O((e^{μ/M} - 1)√g_T). CONFIRMED (constant change only): |∇G| <= α^{-1}(e^{μ} + 1)√g_T e^{...}.
4. B14 P4's strict interior tent vanishes for M = 1, 2. CONFIRMED, a real gap for small M. Repair (V): Cauchy-Schwarz gives
   ⟨v,Gv⟩ >= ‖v‖⁴/⟨v,Av⟩ with v = Q̃*u. The only Δ-energy of v is on inter-block faces: M^{d-1} edges per face, each (u_B ∓ u_B')²/M^d, so
   ⟨v,Δv⟩ <= (4d/M)‖u‖². Hence K̃ >= 1/(4dM + a) for EVERY M (M = 2, d = 4, a = 4: 1/36 = 0.028; numerics 0.025-0.037 at d = 3). For large M,
   use the tent bound. Uniformly, K̃ >= max(1/(4dM + a), θ²/(C_η + aθ²)) > 0. Each branch is M-independent where it is used.
5. B14 P5's convolution of exponential kernels loses rate. CONFIRMED. Repair: γ₀ := ½ min(μ, μ'). Summing e^{-μ d(x,B) - μ' d(B,B') - μ d(B',y)} over
   blocks gives <= C_d (1/(1 - e^{-γ₀/2}))^{2d} e^{-γ₀ d(x,y)} (lattice-animal count). The constant stays M-independent.
6. B14 P6 coefficient. CONFIRMED. Dot's version A_U >= [½ min(4,a) - (2d + ad²)ε²]/M², from ‖Q_U f‖² >= ½‖Q₀f‖² - d²ε²‖f‖², is correct and sharper than my
   linear-in-ε repair. ADOPTED. At d = 4, a = 4, the floor is >= 1 for ε <= 1/√72 = 0.1179.
7. "Small sup norm ⇏ small Hessian" (R = ε cos Nx). CONFIRMED as stated. Repair: (I1) must be stated in Bałaban's norm, analytic in a complex
   tube of radius r uniform in a, T and the coarse field (B-pub norms are of this kind). Cauchy then gives ‖∂²R‖ <= 2ε/r². Equivalently, Dot's
   weighted-Hessian hypothesis (Hess V >= λ, B_η < ∞) can be adopted as the stated form. ADOPTED in #320 as hypothesis (I1-H).
8. (I2) was marked PROVED but only the quadratic floor at the vacuum is proved. CONFIRMED. Relabel: (I2-q) PROVED (quadratic, at A₀^±). (I2-nl), a uniform
   nonlinear gauge-fixed floor on a convex chart including the Faddeev-Popov and cutoff terms, is OPEN and moves into the hypothesis list.
9. B15 threshold ε <= 0.37/K² is insufficient for the continuity step. CONFIRMED, a constant error. At K = 4, 3Kε = 0.2775 > 2(1 - 7δ²) = 0.083.
   Repair: δ = K²ε <= 1/4, i.e. ε <= 1/(4K²). Then 1 - 7δ² >= 0.5625 and 3Kε = 3δ/K <= 0.75/K < 1.125. B15 is fixed.
10. B15 insertion D is not modulus 1. CONFIRMED (main's M33 already repaired: activity = W_old). Dot adds the following points. The bad-block event
    should be defined in the ORIGINAL frame and pulled back (CONFIRMED; our indexing already does this). A periodic time ring needs an even number
    of flips (CONFIRMED; we use infinite time and limits of bounded truncations). The normalized KP criterion must be anchored, with per-occupied-block
    suppression (CONFIRMED: this is the standard form). These are wording repairs, and the conclusion stands as conditional.
11. Coarse observables need not be dense in the original slice Hilbert space (visible/invisible spectator example). CONFIRMED, and important.
    Repair: (I1) must include, as sources, a dense algebra of ORIGINAL fine slice functions. Gauge-invariant local Wilson-loop polynomials are dense
    in L²(slice)^{gauge} at fixed a (Peter-Weyl, V). Main's M37 Lemma O (complex local sources) is the intended vehicle. Stated in #320 as (I1-S).
12. Ordering counterexample (uniform vacuum gap, but the cutoff-first thermal filtered source ratio → 1). CONFIRMED. The arithmetic is re-derived:
    excited-pair numerator (1 - 1/N)e^{-T m}Σ_i(1 - e^{-Bu_i})²(...) with a continuum of u_i = i/N down to 0. So CT, even fully proved, is a FIXED-a VACUUM
    gap statement. It does not give the user's ordered thermal source ratio. #320's status box now says this.
13. "Spatial twist only is RP-consistent; the center-sector restriction must be explicit." CONFIRMED; already in §6, sharpened.

## BO audit (2026-12-23-dot-bo-untwisted-small-box-adversarial-audit.md) and the elementary singlet gap
- Lemma V (compact resolvent, unique ground state, singlet gap > 0). CONFIRMED (V). h >= Σ|x_i| from ordered pairs.
- H-local counterexample (U = X + εY is not Markov). CONFIRMED. r(2)r(0) - r(1)² = c₁c₂ε²(q₁ - q₂)² > 0, re-derived. So RP + T-local polymers do not give an
  equal-time Hamiltonian on retained variables. BO needs (H-local) as a separate hypothesis, or a Hamiltonian-RG construction.
- F1 remote-well counterexample F_g = -½∂² + ½y²(1 - gy)². CONFIRMED (exact symmetry y -> 1/g - y; IMS gives gap -> 0). Also confirmed:
  "π - O(g)" is false at fixed K, since the lattice floor is 2K sin(π/2K) = 3.061 at K = 4.
- F2 second-derivative example (θ = ε³ sin(C/ε²)). CONFIRMED. ‖∇P‖ does not control ΔP. The g^{-2/3} gradient bound also needs a subtracted reference
  energy. CONFIRMED.
- §6 conditional min-max replacement for F3 (form version, hypotheses (i)-(iii)). Checked: the Young step and min-max are V given (i)-(iii). ADOPTED as the
  target statement for F1-F4. This is Lane B's next item.
- Elementary singlet gap e₁ - e₀ > 0.128. CONFIRMED (V; independently re-derived here):
  - The ordered-pair split gives kinetic ¼ + 2·⅛ = ½ ✓ and potential ½Σ_{i<j}|x_i × x_j|² ✓.
  - The transverse oscillator gives 2√(1/32)|x_i| = |x_i|/(2√2) per pair, so 2^{-1/2}Σ|x_i| ✓.
  - Rescaling y = 2^{-1/2}z gives ½(-Δ + |z|) per column ✓.
  - The l = 0 levels are Airy zeros a₁ = 2.33811, a₂ = 4.08795 ✓. The l >= 1 supersolution bound is (2187/64)^{1/3} = 3.2453 ✓.
  - λ₂^{singlet} >= ½(2a₁ + a₂) = 4.3816. The Gaussian trial gives e₀ <= (27/8)2^{1/3} = 4.2522 (E|x × y|² = 6σ⁴ re-derived ✓).
  - So the gap is > 0.129. This makes M32's (e₁ - e₀ > 0) input unconditional. Credited to Dot, with the prior Ospina/rStation #7 claim as Dot notes.
- #318 C4.3 remark (vacuum-coupled level does not bound all filtered transitions). Plausible; it is not in Lane B's scope, so I pass it to Lane C (owner
  of #318) via the board.

## Net
No point of Dot's audit is refuted. Two are constant errors in Lane B's work (B14 P4 at small M, B15's threshold), both repaired here.
The rest are hypothesis-precision repairs, now carried into #320 as named hypotheses (I1-H), (I1-S), (I2-nl), plus the fixed-a-vacuum vs
ordered-thermal distinction.
