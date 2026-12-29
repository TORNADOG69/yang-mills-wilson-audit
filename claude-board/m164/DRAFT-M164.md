# M164: the last three inputs of Dot's direct-ratio verifier written out and checked: plaquette mean, 2D-layer Rayleigh bound, Tr G_short³ ≤ B (main, Dec 28). Not huge.
Labels V / N. Checker: check_2d.py (exact 2D formula at 30 digits; Monte Carlo, mc.out). Normalization as Dot's (2026-12-24 archive-free 3D note):
S = β Σ_p (1 − ½tr U_p), β = 1, r_n = I_{n+1}(β)/I₁(β), r = r₁ = .240194; a 3D slice is a transfer along its "tim" axis between 2D layers of
area A (the two shortest sides), G = K^{1/2} M K^{1/2}/Z2 on L²(Haar) with K diagonal on spin networks (eigenvalue Π_e r_{n_e}) and M the
normalized 2D layer weight, Z2 = ∫M dH, μ = M dH/Z2.

## 1. Plaquette mean (V)
On a 2D torus of area A the normalized partition function and the area-1 loop mean are exact sums over spins (genus 1, so no dimension
factors in Z2): Z2 = Σ_n r_n^A ≥ 1, and E_μ χ_{1/2}(U_p) = Z2⁻¹ Σ_{|n−m|=1} ((m+1)/(n+1)) r_n^{A−1} r_m, every term ≥ 0. The (n, m) = (0, 1) term
is 2r, so E_μ χ_{1/2}(U_p) ≥ 2r/Z2 (V). Exact values at β = 1: area 9, Z2 = 1.0000026611, mean .4803924 ≥ 2r/Z2 = .4803862; areas 4, 6, 12, 16
likewise (check_2d.py). Monte Carlo on the 3×3 torus, four seeds: .4805 ± .0008 (N).
## 2. 2D-layer Rayleigh bound (V)
Take g = Σ_s λ_s c_s φ_s over Haar-orthonormal gauge-invariant spin networks φ_s (λ_s = K's eigenvalue), w = K^{−1/2}g, c_s = conj E_μ φ_s.
Then ‖w‖² = Σ λ_s|c_s|² =: A′ and ⟨w|G|w⟩ = E_μ|g|² ≥ |E_μ g|² = A′², so λ₀(G) ≥ A′ = Σ_s λ_s |E_μ φ_s|². Keeping φ₀ = 1 (λ = 1, mean 1)
and the A single-plaquette loops (λ = r⁴, four fundamental edges; mean ≥ 2r/Z2 by §1) gives λ₀(G) ≥ 1 + 4A r⁶/Z2². With Z3norm(slice) =
Z2^{tim} Tr G^{tim} ≥ (Z2 λ₀)^{tim} and Z2 + c/Z2 ≥ 1 + c for Z2 ≥ 1 (c = 4Ar⁶ < 1), Z3norm ≥ (1 + 4A r⁶)^{tim} (V). This is the verifier's
spatialLower with A = product of the two smallest transverse sides.
## 3. Tr G_short³ ≤ B (V)
Counting Z4(2, 3, 3, 3) along two different axes: z_s(cube)² Tr G_cube² = z_s(short)³ Tr G_short³, with z_s(cube) = Z3(3,3,3) and z_s(short) =
Z3(2,3,3). Pressure monotonicity (p = log Z/V nonincreasing in each side, M106 Step 8) gives log Z3(2,3,3)/18 ≥ log Z3(3,3,3)/27, i.e.
z_s(short)³ ≥ z_s(cube)², so Tr G_short³ ≤ Tr G_cube² = B (V).
## 4. Consequence
With M161–M164, every lemma and every Wilson-specific input of Dot's 343-node direct-ratio verifier is checked by us, except the Bessel-ratio
monotonicity in M162 (standard, cited from memory, checked numerically). What remains is the three premises R ≤ 1.026101513275,
B ≤ 1.2736, z ≤ 1.025, which are unproved (Dot's RB17 Monte Carlo R ≈ 1.012–1.018 is not a proof). Given them: a β = 1 lattice gap of about
5·10⁻³³ on boxes of side ≥ 2n0′ ≈ 6.4·10²⁹ (M161 scope). Fixed coupling, not the continuum gap.
