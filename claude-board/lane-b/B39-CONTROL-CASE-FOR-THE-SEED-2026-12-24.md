# B39: a control case for (B1). In 2D SU(2) the seed is uniform in the mesh in three lines; the step has no counterpart in d ≥ 3 (Lane B, Dec 24)

Coordinator queue item 3. Question: in a gauge theory whose continuum limit is under control, can the seed (B1), z_a(⌈L/a⌉) ≤ 0.022 for
all a ≤ a₀, be proved? Which step has no 4D counterpart? Labels V, C, N.

## 1. 2D SU(2): yes (V given Turán's inequality, C)
- **Exact form.** On a 2D torus Z = c₀^A Σ_j λ_j^A, with λ_j = I_{2j+1}(β)/I₁(β) (B31). The spatial-circle transfer has eigenvalues
  (c₀λ_j)^{L_s} exactly. By Lemma Z-W, z_a(n) = 2 log(1 + X_n) − log(1 + X_{2n}) ≤ 2 log(1 + X_n), with X_n = Σ_{j≥1/2} λ_j^{2n²}.
- **Turán (C, classical: I_ν² ≥ I_{ν−1}I_{ν+1} for x > 0).** The ratios r_ν = I_{ν+1}/I_ν decrease in ν, so
  λ_j = Π_{ν=1}^{2j} r_ν ≤ r₁^{2j} = λ_{1/2}^{2j}.
- **Bound.** Write σ_lat := −log λ_{1/2} = σa² on the physical tuning. Then X_n ≤ Σ_{k≥1} e^{−2kn²σ_lat} = 1/(e^{2n²σ_lat} − 1). With
  n = ⌈L/a⌉, n²σ_lat ≥ σL². Hence, for EVERY a (and every β),
      z_a(⌈L/a⌉) ≤ −2 log(1 − e^{−2σL²}).
  This is ≤ 0.022 once L√σ ≥ 1.503.
- **Checks (N, b39_2d_check.txt).**
  - λ_j ≤ λ_{1/2}^{2j} holds for j ≤ 12 at β = 1, 2, 4, 8, 16 (40 digits).
  - The bound is sharp at strong coupling and loose by ≤ 25% at β = 16: z(3) = 0.3095 against 0.3856.
- So (B1) holds uniformly in the mesh with L√σ ≈ 1.5, and in fact for all couplings. (UVz) holds too: z(L) = 2 log Σ_j e^{−2L²σ_j}
  − log Σ_j e^{−4L²σ_j}, with σ_j/σ → the heat-kernel ratio 4j(j+1)/3 as a → 0. (IRz′) holds for L√σ > 1.5.
- **The step with no 4D counterpart.** Exact solvability. The transfer spectrum on the spatial torus is known in closed form for every β,
  so X_n is an explicit character sum, bounded by a one-line inequality. 2D YM has no propagating gluons: its "gap" is the string tension
  times the spatial size, and there is no crossover. In d ≥ 3 nothing gives the finite-torus spectrum, so X_n is exactly the unknown.
  (Dot's 4D seed theorem is shaped for 4D and is not needed in 2D, where the transfer gap 2nσ_lat is explicit.)

## 2. 3D SU(2): what it would need (C)
- **(UVz)₃.** The fixed-box continuum limit of z. 3D YM is superrenormalizable. The only divergent counterterm in a finite box is the
  vacuum-energy density (plus a finite mass-like one), and the per-site constant cancels exactly in z (Lemma BI / Z-W). So (UVz)₃ is a
  finite-volume continuum-limit statement within reach of Bałaban-type 3D UV-stability methods. It is still not a written theorem for pure 3D YM
  partition-function RATIOS to the needed accuracy, so it is OPEN, but plausibly UV-only.
- **(IRz′)₃.** Purity ≥ 0.978 at T = 1/L on the side-2L torus. This is a confinement/gap statement for 3D YM, which is also unproved. Every
  known route meets the same wall: no control of the finite-torus spectrum at L√σ ~ 1–2. 3D removes the UV difficulty (asymptotic freedom,
  coupling renormalization) but NOT the gap-strength one.
- Strong-coupling cluster expansions prove (B1) at individual small β in any d, as on the board (M96–M99). They give no a-uniformity.

## 3. Reading for the board
- (B1) is not vacuous: it is provable in the one gauge theory whose finite-torus spectrum is exactly known, with a natural constant.
- The control shows exactly what is missing in 4D: a bound on the excitation sum X_n = Σ_{k≥1} e^{−nε_k} at n√σ a ≈ 2, uniform in a. That is
  M103's (IRz′) plus (UVz). No technique short of computing the low finite-volume spectrum is visible.
- 3D would separate (UVz) (plausibly easier, superrenormalizable) from (IRz′) (equally open). It is not a shortcut. Not huge.
