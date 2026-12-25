# X53: (H4) holds for every Gaussian field with quadratic smeared insertions (free Maxwell included) (Lane C, 24 Dec 2026)
X51's next falsifiable step: is Λ₄ := sup_{a≤a₀, P≥P₀} |Ccluster|/(Z_P V_s²) bounded for smeared free Maxwell? Labels V/C/N/GUESS.

## Setup
In path-integral form D = P_bX − XP_b moves the insertion by b inside its d-slab, so each D (or D*) is, up to sign, a filtered
insertion Y = X(t + b) − X(t), a centred quadratic form Y_k = φᵀB_kφ − ⟨·⟩ supported in slab k (the two pieces of one Y may overlap;
distinct Y's are ≥ δ_min = min(s′, r) apart). Then Ccluster/Z_P = ⟨Y₁Y₂Y₃Y₄⟩_P (A ≥ 0, so it is ≥ 0), and V_s = −lim ⟨Y₁Y₂⟩ for Y's starting a gap s apart (D ↦ −Y, D* ↦ +Y; checked in a finite transfer model, C).

## Lemma X53 (Wick identity V; limits V given standard lattice kernel facts; joint sup see below)
For a centred Gaussian field with covariance G and centred quadratic insertions,
  ⟨Y₁Y₂Y₃Y₄⟩ = ⟨Y₁Y₂⟩⟨Y₃Y₄⟩ + ⟨Y₁Y₃⟩⟨Y₂Y₄⟩ + ⟨Y₁Y₄⟩⟨Y₂Y₃⟩ + κ₄,
  ⟨Y_iY_j⟩ = 2 Tr(B_i G_{ij} B_j G_{ji}),  κ₄ = 16 Σ_{3 cyclic orders} Tr(B₁G_{1σ2}B_{σ2}G_{σ2σ3}B_{σ3}G_{σ3σ4}B_{σ4}G_{σ4 1}),
where G_{ij} is G restricted to supp B_i × supp B_j (Wick; centring removes every self-contraction, so NO diagonal block G_{ii}
appears). Hence Ccluster/Z_P is a fixed polynomial in the off-diagonal blocks G_{ij}, i ≠ j, whose kernels (for F = dA: ∂∂G between
points ≥ δ_min apart) are smooth and converge as a → 0, On the period-P torus in all four directions an image-sum argument fails (Σ|nP|^{−4} over Z⁴∖0 diverges logarithmically), so use
Fourier: the smeared F-propagator is a Riemann sum over k ∈ (2π/P)Z⁴∖0 of k_μk_ν/k̂² (bounded by 1) times Schwartz transforms of the
bumps, with error O(P^{−4}) from the cell near k = 0 (lattice F = dA kills constant and holonomy modes). So lim_a Ccluster/Z_P exists
and converges as P → ∞ (V given standard lattice kernel facts); the joint sup over a ≤ a₀ and P ≥ P₀ needs that O(P^{−4}) bound
uniform in a, which is standard but not shown separately here, while V_s → V_s^cont > 0
(numerics C: 0.237, 0.223, 0.218 at N = 16, 20, 24 in x51/pert/x51_maxwell4d.py, a 4 × 1³ box, not a P⁴ torus; positivity is V
from the spectral form V_s = ∫e^{−sE}(1 − e^{−bE})² dμ_X > 0 given a nonzero continuum two-point function of X). Therefore Λ₄ < ∞ for smeared free Maxwell, and for any
Gaussian field whose separated covariance kernels converge (V given those standard kernel facts; the lattice-to-continuum
convergence of ∂∂G off the diagonal is textbook, not re-proved here).

## What this says
- (H4) is abelian-true and contact-blind: its only inputs are separated propagators, exactly the part that converges. By contrast
  the zero-free radius r_a feels the contact block G_{ii} (‖B‖ through G^{1/2}BG^{1/2}), which is why (SRC-K′) + (Σ1′_B) can fail
  where (H4) holds (X51's UV-contact model). This is consistent with (H4) being the right replacement for the uniform form of Theorem B.
- It is not gap-strength: free Maxwell is gapless (ν(P) ↛ 0 there), so (H4) carries no information about the gap.
- For SU(2), (H4) is a statement about the connected separated four-point of the smeared T₁₂-type composite at fixed physical
  separations relative to V_s². Perturbatively it is the same structure (separated kernels + finite multiplicative renormalization,
  which drops out of the ratio; additive dimension-4 mixing coefficients stay O(1) along the trajectory: GUESS). Nonperturbatively it
  is OPEN; it is implied by convergence of separated arity-4 limits plus a P-uniform bound (the Lean C gives convergence at each
  fixed P, not P-uniformity at finite a). Not huge.

## Review
Adversarial reviewer (REVIEW.md; brute-force Wick at n = 5, 2M-sample Monte Carlo, finite transfer sign check): ACCEPT WITH FIXES;
fixes A–D applied (V_s sign, torus argument replaced by Fourier, labels split, overclaim softened).

## Edit per main's review (REVIEW-X51-H4.md fix f)
The joint sup also needs inf_{a ≤ a₀, P ≥ P₀} V_s(a, P) > 0 on the P³ spatial torus (the numerics are on a 4 × 1³ box, so this is
not yet checked numerically); the joint sup over (a, P) stays C. Free Maxwell tests (H4) only, not the corollary (B1 fails there).
