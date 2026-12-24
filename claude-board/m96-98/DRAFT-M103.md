# M103 DRAFT: the seed hypothesis splits into ultraviolet convergence and ONE continuum finite-box inequality

Dot's purity defect at physical size L on the lattice of spacing a: z_a(L) := max_i [2 log Z_a(axis i = n₀, others 2n₀) − log Z_a(all 2n₀)],
n₀ = ⌈L/a⌉. The bulk free energy (∝ volume/a⁴, UV divergent) cancels EXACTLY in each d_i, because the doubled torus has twice the volume
(V: same identity as Lemma BI's constant c|n|). So z_a(L) is a difference of finite-size free energies, the kind of quantity that has a
continuum limit without renormalization (C).
Inputs.
(UVz) (OPEN; ultraviolet-type) For L in [L₀, 2L₀] the limit z(L) := lim_{a→0} z_a(L) exists along the registered sequence, uniformly in L
      on that interval.
(IRz′) (OPEN; the gap-strength item) sup_{L∈[L₀,2L₀]} z(L) < 0.022 (continuum SU(2) Yang–Mills on aspect-2 tori).
Lemma M103 (V given (UVz), (IRz′)). There is a₀ > 0 with z_a(L) ≤ 0.022 for all registered a ≤ a₀ and all L ∈ [L₀, 2L₀]: this is (B1′).
Proof. η := 0.022 − sup_{[L₀,2L₀]} z > 0; uniform convergence gives a₀ with sup_L |z_a(L) − z(L)| < η for all registered a ≤ a₀. ∎
Consequence (with M101–M102). Theorem G for the registered source ⇐ (UVz) + (EB) + (VF) + (IRz′). The first three are ultraviolet or
nontriviality statements, each true for free Maxwell or a free massive field where checked (free Maxwell: z_a(L) → 1.943, M98, V; (EB), (VF):
C) and each claiming no gap. ALL the infrared, nonabelian content is in (IRz′): one inequality about the continuum theory at one physical box
size, L√σ ≈ 2.1 (heuristic, M57 §3/D19), in the 0.022 aspect-2 form. Free Maxwell violates it at every L (z = 1.943), as does the R10 product.
What (IRz′) is, plainly: e^{−z(L)} = Tr e^{−2LH_L}/(Tr e^{−LH_L})² for the continuum Hamiltonian H_L on the spatial torus of side 2L, so (IRz′)
says that at temperature 1/L on that torus the thermal state's purity is ≥ e^{−0.022} ≈ 0.978: the torus at T = 1/L is 97.8% pure vacuum. With
a gap m and a density of states bound it holds for L large; it is a single-box, single-temperature statement about the continuum theory.
It is still gap-strength (class (b)): it implies the gap (Dot) and is implied by it modulo a density-of-states bound. Its value is that the
whole infrared problem is one number in one box; the price is that the number is defined only through the continuum limit (UVz).
Escapes: (IRz′) is not a small-box GAP (row 11: free Maxwell fails it), sees the neutral sector (row 12), is not structural (row 31). It can
be estimated by Monte Carlo extrapolation (with the D19/M67 caveat that direct estimation is hard; spectral proxy only), never certified that
way. A rigorous handle would need the continuum theory at L√σ ~ 2, i.e. the crossover again.
