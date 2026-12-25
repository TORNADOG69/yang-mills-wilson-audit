# X66: the flux part of (B1_mix) as temporal twisted ratios: an exact two-sided statement (Lane C, 25 Dec 2026)
Main's M122 item. Labels V / C / N / GUESS. (B1_mix) (M120): h2 := ν(2; 3³) = Tr(P_G T^2) − 1 for T = T̂_a^ℓ (ℓ in lattice units; i.e. T̂_a^{2ℓ/a} if ℓ is physical) ≤ .0087 for all a ≤ a₀ (T̂ the
normalized transfer on the gauge-invariant space of the periodic spatial torus (3ℓ)³, all Z₂³ electric-flux sectors kept, M124 (i)).

## 1. Exact identity (V given the lattice 't Hooft twist identity, X59 §1 / reviewed)
On the Euclidean torus (3ℓ)³ × 2ℓ, let Z = Tr T̂^{2ℓ} = 1 + h2 and Z_m = Tr(Ω_m T̂^{2ℓ}), m ∈ Z₂³, the partition function with a temporal Z₂
twist (plaquette sign −1 on one stack of (0, j) plaquettes for each j with m_j = 1). With w_e = Tr_e T̂^{2ℓ} (vacuum in e = 0):
  Z_m = Σ_e (−1)^{e·m} w_e,   w_e = (1/8)Σ_m (−1)^{e·m} Z_m,
  h2 = ν₀ + ν_flux,   ν₀ = w₀ − 1 ≥ 0,   ν_flux = Σ_{e≠0} w_e = (1/8)Σ_{m≠0}(Z − Z_m),   Z − Z_m = 2Σ_{e·m odd} w_e ≥ 0.
By the cube's symmetry Z_m depends only on |m| ∈ {1, 2, 3}: ν_flux = [3(Z − Z₁) + 3(Z − Z₂) + (Z − Z₃)]/8.

## 2. The inequality directions (V)
- Sufficient (twisted ratios bounded BELOW): if Z_m/Z ≥ 1 − η for all m ≠ 0, then ν_flux ≤ (7/8)η(1 + h2), so
     h2 ≤ (ν₀ + (7/8)η)/(1 − (7/8)η),  and h2 ≤ .0087 ⇐ ν₀ + (7/8)η ≤ .0087·(1 − (7/8)η).
  With ν₀ = 0 this needs η ≤ .00986 (not rounded up); with M124's GUESS flux share 0.82–0.88 at threshold (ν₀ ≈ .0010–.0016) it needs
  η ≲ .0081–.0087.
  Exact per-class form (an identity, not a condition): with S := 3η₁ + 3η₂ + η₃, η_k := 1 − Z_k/Z, h2 = (ν₀ + S/8)/(1 − S/8), so
  h2 ≤ .0087 ⇔ ν₀ + 1.0087·S/8 ≤ .0087.
- Necessary (twisted ratios cannot be far from 1): Z − Z_m = 2Σ_{e·m odd} w_e ≤ 2ν_flux (e·m odd forces e ≠ 0), so h2 ≤ .0087 ⇒
  1 − Z_m/Z ≤ 2h2/(1 + h2) ≤ .0172 for every m ≠ 0 (corrected per review; the first draft's .0696 was 4× too loose); summed,
  S = 8ν_flux/(1 + h2) ≤ .0690. Window: sufficient η ≤ .0099 versus necessary η_m ≤ .0172.
- So a vortex-free-energy (twisted-ratio) bound enters (B1_mix) as a LOWER bound Z_m/Z ≥ 1 − η with η ≈ 1e−2, uniformly in a ≤ a₀ on
  (3ℓ)³ × 2ℓ, plus a separate neutral bound ν₀ ≲ 1e−3. Twisted ratios close to 1 are the confinement signal (Tomboulis–Yaffe direction);
  this is the finite-box, quantitative version.
- In energies (V, M124 form): w_e ≥ e^{−2ℓE_e}, so h2 ≤ .0087 ⇒ 3e^{−2ℓE₁} ≤ .0087, i.e. 2ℓE₁ ≥ log(345) = 5.84.

## 3. Remarks (C)
- Measurability: η_k ~ 1e−2 is a ratio of partition functions near 1 at the 1e−3 level; X64's precision objection applies at ν_flux ~ 1e−3
  accuracy, but deciding η ≲ 1e−2 to ±3e−3 is closer to Kovács–Tomboulis' achieved precision (GUESS).
- No rigorous lower bound on Z_m/Z at O(1) coupling exists (X60; Tomboulis 2007 not accepted). Main's M129 (converse Tomboulis–Yaffe in a
  finite box) is the natural next statement; this note gives it the exact target inequality.
- An odd side 3ℓ changes nothing: Z₂ twisted gauge transformations and plaquette-flip stacks exist for any side, cubic symmetry
  holds, the time transfer is positive (V per review).
- Falsifiers: free Maxwell (no Z₂ flux sectors in the noncompact theory; its h2 = 1.886 is all neutral); small-volume SU(2) (η ≈ 1).

## Review
Adversarial reviewer (x65/REVIEW.md covers both): ACCEPT WITH FIXES (necessary bound tightened 4×, sufficient threshold not rounded up,
per-class form stated as the exact identity, notation for ℓ). All applied.
