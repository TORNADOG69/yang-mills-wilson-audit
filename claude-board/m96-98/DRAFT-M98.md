# M98 DRAFT: a finite-box criterion for (H) at a fixed blocked scale

## 1. Is one already on the board? Yes, for a single lattice measure: Dot's purity seed (M60)
Dot's criterion (dot-ir branch, 2026-12-23-r7-four-dimensional-purity-doubling-robust-seed-criterion.md; core steps V in M60; §7 refinement):
if Z(t, S) = Tr T_{i,S}^t with a positive self-adjoint trace-class transfer in every direction i, and
    z(n₀) = max_i d_i(shape axis i = n₀, others 2n₀) ≤ 0.022,   d_i(n) = 2 log Z(n) − log Z(D_i n),
then on every periodic slice with sides ≥ 2n₀ the lattice log gap is ≥ log(500/473)/n₀ and the top eigenvalue is simple. The hypothesis is one
finite inequality between partition functions of two finite tori. So the board does have a precise finite-box gap criterion with a proved
implication. What it lacked (M60): a version for the blocked class (its robustness is only per-site sup norm, c < η/(32 n₀⁴), and Bałaban's
effective actions are not in such a neighbourhood), a U(1) check, and an honest cost for the window.

## 2. New: the seed is exactly invariant under blocking (V)
Lemma BI. Let B be any block map (pivot, averaging, Bałaban's), factor 2^k, and μ_c the exact coarse marginal of the fine Wilson measure on a
fine torus of shape 2^k n, with any field-independent normalization constant c per coarse site. Then for every coarse shape n and direction i,
    d_i^coarse(n) = d_i^fine(2^k n),   hence z_coarse(n₀) = z_fine(2^k n₀),
and the coarse theory has the positive transfer T_c = T_f^{2^k} in each direction.
Proof. Z_coarse(n) = ∫ρ_c = Z_fine(2^k n) because ρ_c is a marginal; the constants change log Z by c|n|, and 2c|n| − c|D_i n| = 0. In the
time direction Z_coarse(t, S) = Tr T_f^{2^k t} = Tr (T_f^{2^k})^t. ∎
Consequences.
(a) A "finite-box criterion for (H) at a fixed blocked scale" in seed form is the fine seed at physical size L = n₀ l_B. Blocking changes
    nothing in the hypothesis; it can only help to COMPUTE or CERTIFY z.
(b) No RP of the block map and no acceptance class are needed for the implication: positivity comes from the fine transfer matrix.
(c) (H) in seed form: z_a(L/a) ≤ 0.022 for all a ≤ a₀ (M97's Σ2′) ⇒ a cutoff-uniform physical gap ≥ 0.055/L (V given Dot's theorem).

## 3. Weak-coupling U(1) fails it at every size (V for free Maxwell; C for compact Villain)
For free lattice Maxwell (two transverse polarizations, exact Gaussian transfer dispersion sinh²(ω/2) = Σ sin²(k_i/2)), the vacuum energy
cancels in d and each mode adds 2·(−log(1 − e^{−nω})) + log(1 − e^{−2nω}) ≥ 0. On the shape (time n, space (2n)³):
    d = 5.59, 3.27, 2.17, 2.04, 2.00 at n = 2, 4, 8, 12, 16;  continuum limit d_∞ = 1.943 (n ω_k = π|m|, scale invariant).
(m96-98/u1_seed.py; PASS.) So z ≥ 1.94 ≫ 0.022 at every n: the criterion is FALSE for the photon at every box size, as it must be. Compact
Villain at weak coupling adds holonomy and flux sectors, which only add nonnegative terms, so it fails too (C: monopoles neglected, which
are exponentially rare there). The SU(2) ⊗ U(1) product of R10 fails as well (d adds over independent factors). So the seed sees the
neutral sector and escapes M96 class (a).

## 4. Box size and cost, honestly
- Box: the threshold is scale-free: it is met at L√σ ≈ 4.2 (m·n₀ ≈ 7.5–8 with the real spectrum; M57 §3, D19, heuristic). Fine lattices:
  n₀ ≈ 12 at β = 2.5 (tori 12·24³ and 24⁴, ≈ 3·10⁵ sites), ≈ 40 at β = 3.0 (≈ 4·10⁷), ≈ 520 at β = 4 (≈ 10¹²). By Lemma BI a coarse lattice
  at l_B has n₀ ≈ 4.2/(l_B√σ): 4–5 at l_B√σ ≈ 1, i.e. ≈ 10⁴ coarse sites.
- Certification of one instance: log Z on (2n₀)⁴ to absolute accuracy ≈ 0.01. D19 (V): every non-wrapping cluster cancels exactly in d, so z
  is a sum over clusters wrapping axis i; where a cluster expansion converges this is cheap and certifiable. That is strong coupling only:
  n₀ = 2 at β ≲ 1.2 (D19, optimistic). Dot's §8 gives exact seeds for anisotropic couplings (two matched plane orientations), not the
  isotropic theory. At β = 2.5 Monte Carlo can ESTIMATE z (it is a small finite-temperature pressure, p/T⁴ ≲ 1.4e−3, D19's reading) but
  cannot certify it: the replica/swap estimator of Z(D)/Z(n)² has variance growing like e^{c(2n₀)³}, and no certified 4D tensor contraction
  at 3·10⁵ sites with absolute error 1e−2 is known (GUESS: none feasible).
- On the coarse lattice (10⁴ sites at l_B√σ ≈ 1) the instance would be small, but the coarse action there is strongly coupled and known only
  through the RG at O(1) coupling (M96 row 17), and using a reference action needs per-site accuracy c < η/(32 n₀⁴) ≈ 5·10⁻⁵ η.
- Uniformity in a: Σ2′ is a countable family. Reducing it to finitely many checks needs the blocked measures at one l_B to converge as a → 0
  in per-site sup norm with c(a) below that threshold: RG control at l_B√σ ~ 1, which is the crossover.
So the criterion is finite and certifiable in principle at every β, implies the gap, fails for U(1), and is RG-invariant; but its only
certifiable instances today are at strong coupling, and its uniform-in-a form needs the crossover. It does not close the window.

## 5. Next item from M97
M97's honest gap is "one coupling where both UV control and a certified finite criterion hold". Two concrete, falsifiable items follow:
(i) (Lane D, N) estimate z_a(n) by Monte Carlo at β = 2.3, 2.5, 2.7 for n = 4–16 (shapes n·(2n)³ and (2n)⁴, via the D19 wrapping/thermal
    reading: the aspect-2 finite-temperature excess), to measure where z crosses 0.022 in units of √σ and test M57's L√σ ≈ 4.2 heuristic. If
    the crossing L√σ drifts with β, Σ2′'s form is wrong.
(ii) (main or Lane C, C/V) a sharper robustness lemma for z: since non-wrapping clusters cancel (D19), the change of z under a local
    perturbation of size c per site should be ≤ C c n₀³ e^{−τ n₀}·(stuff) whenever the perturbed and unperturbed measures both have convergent
    wrapping expansions, instead of 32 c n₀⁴. Falsifiable on 2D SU(2) (exact). If it holds only with convergent expansions, it does not help
    in the window; record that.
