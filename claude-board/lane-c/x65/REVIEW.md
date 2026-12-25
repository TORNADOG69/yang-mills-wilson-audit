# Review of X65 and X66 (adversarial, 25 Dec 2026)

## X65: ACCEPT WITH FIXES
1. **The partition identity is misstated. This is the main fix.** D36 §1 has T_n = Σ_π E[Π_{B∈π} κ_B(·|V)], with the expectation outside the product. Π_B E[κ_B] is not the same thing. So (TILE-abs) as written, Σ_π Π|E κ_B|, does not bound |T_n|. The absolute-value route actually needs Σ_π E[Π_B |κ_B(·|V)|]. Fiber blocks are then bounded by sup_V |κ_B(·|V)|. D36's R4 is already "uniform in V", so restate R4 as a sup_V bound, not a bound on |E κ_B|. Multilinearity lets the D-insertions go in directly, so nothing else changes.
2. **§1's KP bound has a hidden input.** Singletons are the conditional means Y_i(V). They stay inside one expectation, so the bound reads Σ_F Π_{B∈F} sup|κ_B| · |E Π_{i∉∪F} Y_i|. That needs |E Π_{i∈S} Y_i| ≤ (C V_s)^{|S|/2} for every subset S, which is a coarse TILE-type bound (R5 territory). State it as an assumption. The fiber part itself only needs the elementary bound exp(Σ_B w_B) ≤ e^{2nη}. No hard-core KP is required.
3. **§2 is valid** as a no-implication statement. The single block gives ((2n)!)^{1/n} ~ (2n/e)², and the tree decay is only geometric in n, so it cannot save the sum. The same holds for any super-geometric bound. Minor fix: insertions are pairwise ≥ g apart in time, so tree(B) ≥ (k−1)g, not (⌈k/2⌉−1)g. It isn't used anyway.
4. **Toy (a) is correct**: κ_k = (k−1)!, E X^{2n} = (2n)!. But it is unbounded, so it falls outside Lemma TILE's hypotheses (M trace class at fixed a). Label it a model of non-uniformity as a → 0 only.
5. **Toy (b)**: the formula κ_{2k} = 2^{2k}(2^{2k}−1)B_{2k}/(2k) is correct. Checked: κ₂ = 1, κ₄ = −2. The asymptotic is misstated. Correct form: |κ_{2k}| ~ 2(2k−1)!(2/π)^{2k}, since log cosh has radius of convergence π/2. The conclusion holds: TILE ≤ 1 while Σ_π Π|κ| has an n-th root that diverges.
6. **Toy (c) is mislabelled and gives the wrong mechanism.** Write it as κ = 2^{k−1}Σ over the (k−1)! cyclic orders ((k−1)!/2 up to reversal). "Near-monotone cycles dominate" fails for massless Maxwell, where decay is a power law, and it fails at small mg. The correct argument: set K_ij := ‖|A_i|^{1/2}G|A_j|^{1/2}‖_HS. Hölder gives |κ_k| ≤ 2^{k−1}(K^k)_{11} ≤ 2^{k−1}‖K‖^k. That is geometric whenever sup_i Σ_{j≠i} K_ij < ∞ (true for r^{−4} decay along the chain). Replace the argument with this; it can then be V for Gaussians.
7. **§4 (C):** at fixed a, lim T_n^{1/n} = ‖M‖ ≤ ‖D‖² ≤ 4‖X‖². That is ‖X‖²-type, not ‖X‖⁴-type. Also, "replace R4 by (EB_δ)" just names the target; say that.

## X66: ACCEPT WITH FIXES
Verified: Z_m = Σ_e(−1)^{e·m}w_e and its inverse with 1/8; ν_flux = (1/8)Σ_{m≠0}(Z−Z_m); Z−Z_m = 2Σ_{e·m odd}w_e ≥ 0; the 3/3/1 orbit split; (7/8)η(1+h2); h2 ≤ (ν₀+7η/8)/(1−7η/8); log(3/.0087) = log 344.8 = 5.843. These match X59 §1 and its review.

**h2 is identified correctly.** M120 (iii), M124 (i) and REVIEW-M124 all define h2 = ν(2) on 3³, a direct cap on ν = Tr(P_G T̂^t) − 1 with all eight sectors kept. Notation fix: per REVIEW-M120 item 6, T = T_a^ℓ with ℓ lattice units (M120 writes ℓ/a ∈ ℕ). So write T̂_a^{2ℓ/a} when ℓ is physical, or state "ℓ in lattice units".

Fixes:
1. **Necessary threshold is 4× too loose.** Since e·m odd forces e ≠ 0, Z−Z_m ≤ 2ν_flux. So η_m ≤ 2h2/(1+h2) = **.0172** per m, not .0696. The summed form is exact: 3η₁+3η₂+η₃ = 8ν_flux/(1+h2) ≤ **.0690** (not .0696). The window becomes sufficient η ≤ .0099 (uniform) versus necessary η_m ≤ .0172, which is much sharper.
2. **Sufficient threshold:** .0087/(.875·1.0087) = **.00986**. Do not round a sufficient bound up. With ν₀ = .0010–.0016 the range is **.0081–.0087**, not .0081–.0088.
3. **The per-class statement is circular as written.** It is an exact identity: h2 = (ν₀+S/8)/(1−S/8) with S = 3η₁+3η₂+η₃. So h2 ≤ .0087 ⇔ ν₀ + 1.0087·S/8 ≤ .0087.

**Odd side 3ℓ: no change.** Twisted gauge transformations with jump z_j ∈ Z₂ exist on a periodic side of any length. Gauss-law sectors are Z₂³, and the stack of plaquette flips is well defined. Cubic symmetry holds. The time-axis transfer matrix is positive whatever the spatial side. Parity would matter only for a staggered (β → −β) map, which is not used here.

Overclaims: none beyond the above. §3 is correctly C/GUESS.
