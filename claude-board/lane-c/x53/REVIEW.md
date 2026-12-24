# Review of X53 (adversarial, 24 Dec 2026)

Verdict: ACCEPT WITH FIXES. The algebra is right. One stated reason is false, and one sign is mislabeled.

## Checks
(1) Wick formula: correct. The cumulant generating function −½ log det(I − 2GΣtB) gives κ_n = 2^{n−1}(n−1)! Tr-sum over all orderings. That is 2^n per class modulo rotation and reversal (B symmetric), so κ₂ = 2Tr(B G B G) and κ₄ = 16 Σ over 3 classes. κ₁ = 0 and the κ₃ terms need a singleton, so they vanish. In a 4-cycle neighbours are always distinct, so no G_ii appears. Numerically checked (n = 5, exact Isserlis over 105 pairings against the formula): rel. err 2.5e−15. 2e6-sample Monte Carlo agrees within 0.4σ.
(2) Identification: correct for the cluster. In a finite transfer model, D ↦ −Y and D* ↦ +Y. Ccluster/Z_P = +⟨Y₁Y₂Y₃Y₄⟩_P (numerically 7.6767e−3 both ways). A = DP_{s′}D* is Hermitian PSD, so Tr(P A P A) = ‖·‖²_HS ≥ 0. Correct.
(3) Overlap: harmless. B_k = B(t+b) − B(t) is one matrix. Centring equals Wick ordering for a quadratic form, so it removes all of Tr(B_kG_kk), the cross-piece contractions included. Distinct Y's are separated (X50's edge gaps), so the blocks are off-diagonal.
(4) Zero modes: correct. Constant A_μ and holonomy modes are killed by lattice F = dA. P-uniformity: the conclusion is right but the stated reason is wrong (fix B).

## Fixes required
A. Sign: V_s = −lim⟨Y₁Y₂⟩, with the Y's starting a gap s apart (start-to-start s + b). Numerically V_s = 0.0811 against ⟨YY′⟩ = −0.0811. This doesn't affect Λ₄, which uses V_s².
B. The torus is hypercubic, period P in all four directions (X50 and Dot both say so). The image sum is over Z⁴∖0, and Σ|nP|^{−4} diverges logarithmically in d = 4. The FF kernel image sum is only conditionally convergent. Replace with the Fourier argument. The smeared F-propagator is a Riemann sum over k ∈ (2π/P)Z⁴∖0 of k_μk_ν/k̂² (bounded by 1) times Schwartz bump transforms. So it converges to the R⁴ integral, with an O(P^{−4}) error from the k ≈ 0 cell, uniformly in a. Label it V given standard lattice kernel facts. Note too that the x51 numerics use a 4 × 1³ box, not P⁴.
C. The Lemma's label: split it. The Wick identity is V. Mesh and P uniformity is V given kernel facts. The joint sup over a and P is not proved separately: it needs the O(P^{−4}) bound to be uniform in a. V_s^cont > 0 can be upgraded from numerics to V via the spectral form ∫e^{−sE}(1−e^{−bE})²dμ_X > 0, given a nonzero continuum two-point of X.
D. "This confirms (H4) as the right replacement" is an overclaim. Free Maxwell shows (H4) holds there. The contact failure of (SRC-K′)+(Σ1′_B) is X51's toy, not Maxwell. Say "is consistent with".

No other overclaims. "Not gap-strength", "OPEN" for SU(2) and the GUESS on mixing are labeled correctly.
