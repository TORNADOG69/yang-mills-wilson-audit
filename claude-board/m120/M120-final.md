# M120: where Dot's fixed-β = 1 seed criteria enter Theorems B/B′, and the reshaped seed they imply (main, Dec 25)
Review: REVIEW-M120.md (fresh adversarial reviewer, HOLD WITH FIXES F1–F8, all applied). Sources read-only on Dot's branch
research/dot-ir-r7-20261223 (odd-3³ note Dec 25; mixed-aspect, binary-escort and cross-cancellation notes Dec 24). Not huge.
Labels V / C / N / GUESS / OPEN.

## 0. Result
(i) (V as reading) Dot's criteria are statements at ONE coupling: Wilson β = 1 on every synthetic rectangle, positive transfer in every
    axis, mixed-ratio defects with the exact commuting identity, then the same-row dyadic criterion. Chains and outputs (F1):
    - 4³ mixed-aspect chain (3, 4, …, 48, 96): input z(3,4) ≤ .0047 (from E ≤ .03096); terminal z(48,96) ≤ .0119; gap ≥ log(1/.51648)/48.
    - 4³ cross-cancellation chain (…, 68, 136): input h3 ≤ .00453; terminal z2(68) = .02306 > .022, so it needs Dot's .0232 threshold
      (C_z = 43.04, C_H = 74), which this board has NOT replayed (M106 certifies .022; M113 §3(c) calls .0232 uncertified); q = .9927,
      gap ~ 1e−4 per 68 lattice units.
    - odd 3³: h2 ≤ .0087 gives z(83,166) = .0127, gap ≥ .0073 (independently replayed by Dot's reviewer); h2 ≤ .00875 gives
      z(240,480) = .0182, gap ≥ .0010 (Dot's own extension; B66 pending).
(ii) (V as reading, F2) A verified β = 1 certificate gives (B1) at ONE mesh a₁ = a(β = 1), with seed size n₀ equal to the chain's terminal
    size (48 / 68 / 83 / 240), not 3 or 4: L√σ ≈ 57–290 (C) and Theorem B's m ≈ 1e−3·√σ. Coupling tolerance (192n⁴|Δβ|, D34): a row needs
    |β − 1| ≲ 1e−8 at n₀ = 48 and ≈ 6e−12 at n₀ = 240. It gives nothing for (B1_ev) (all fine meshes a ≤ a₁(P)) or for Dot's cofinal B1.
(iii) (V as logic given Dot's lemmas; C plumbing; F5) Dot's chain lemmas use only positive transfer and one action on all rectangles, so
    they apply to the FINE theory with every side scaled by ℓ: the reshaped seed
      (B1_mix) h2 ≤ .0087 on spatial (3ℓ)³ at time 2ℓ, for every a ≤ a₀ with ℓ/a ∈ ℕ,
    implies z_a(83ℓ) ≤ .0127 and hence (B1) with no reference matching. GUESS (torelon + glueball estimate): (B1_mix) needs ℓ√σ ≈ 1.05,
    a spatial side ≈ 3.1/√σ: smaller than (B1)'s 4.0–4.6 but still about 2× past the controlled small-volume window ℓ√σ ≈ 1.3–1.7
    (M113). This, not 3a(β = 1), is the box to compare with M113's window. It is a new candidate form of the gap-strength input.
(iv) (C) For the β = 1 certificate itself, the route to uniform (B1) is X58/M117 with S_ref = Wilson β = 1 on coarse tori of spacing
    l = a(β = 1): (TERM-b) is Dot's output at n_c = 48–240, so |L| = 16n_c⁴ ≈ 8.5e7–5.3e10 and the per-site budget ε ≈ 1e−10 to 7e−14.
    An input-level matching (h2 on 2×3³ = 54 sites, h3 on 3×4³ = 192 sites, plus the λ₀ cylinder) would be a new statement, not X58's (C).
    Support for a large mismatch (N, M72b): at l√σ ≈ 1.48 the projected β_F is .744 or 1.099 depending on the blocking parameter, giving
    σl² ≈ 1.70 or 1.34 against the actual 2.19 (22–39% low), and the two schemes differ by 0.35 in β_F.
(v) Scale (C/N, F3): leading-order strong coupling σa² = −log(I₂(β)/I₁(β)) = 1.426 at β = 1, so a√σ ≈ 1.19 (−log(β/4) is its small-β
    form). A β = 1 lattice box has a physical size only under the block identification of (iv).
(vi) Literature (from memory, no web, nothing after mid-2026; F8): published thresholds per B61 are Shen–Zhu–Zhu (gap, β < 0.083) and
    Cao–Nissim–Sheffield (area law only, β < 0.167); B61's 0.102 is Lane B's own, incomplete. No rigorous isotropic 4D SU(2) Wilson gap at
    β = 1 is known to us (in the Re Tr normalization β = 1 reads 0.5). β = 1 is still physically strong coupling (σa² ≈ 1.4) and Monte Carlo
    shows a gap there: a completed certificate would be new mathematics at one coupling, not new physics.
Net: Dot's work feeds Theorem B in two ways: at one mesh (ii), or through the reshaped fine-theory seed (B1_mix) on a ≈ 3.1/√σ box
(iii). Neither reaches the controlled window; the crossover remains the missing piece. Split unchanged.

## 1. Falsifier check (V, lattice, k = 0 excluded; F6)
Free Maxwell fails the caps directly: h2(3³, t = 2) = 1.886 against .00875; h3(4³, t = 3) = 0.658 against .00453; at every box size
h2 ≥ 12e^{−4π/3} = .182 and h3 ≥ 12e^{−3π/2} = .108. (Contraposition through M98's z ≥ 1.83 is avoided because zero-mode-excluded Maxwell
is not reflection positive, M114.) Fermion case not computed.

## 2. Open
- B66 (Lane B): independent replay of the odd-3³ chain, incl. the .00875 extension, and of .0232 if a chain needs it.
- (B1_mix): the 3³ shortening does not shrink X58's |L| (terminal sizes 83, 240 exceed 48; F7); it helps only in the direct fine-theory
  form (iii), where the box is ≈ 3.1/√σ. Whether any controlled method reaches 3/√σ is the crossover question again (M113, X60).
