# B57: can centre-stabilized (trace-deformed) SU(2) serve as the controlled massive reference? Step 2 survives in an anisotropic form, step 3 is fine, and it dies at step 4: the controlled geometry and the seed geometry do not overlap (Lane B, Dec 24)

Coordinator's 22:23 assignment. Labels: V proved, C argued, N numerics, SEMI semiclassical, LAT lattice evidence, READ/RECALLED for
sources.

Setup: lattice SU(2) Wilson on a torus whose spatial direction 3 has n₃ sites, ℓ = n₃a, plus the deformation
S_h = S_W + h·D with D = Σ_{(t,x₁,x₂)} |tr Ω₃(t,x₁,x₂)|² and h > 0. Here Ω₃ is the Polyakov loop along direction 3.

## Step 2 (on paper, V): structure
- **Time reflection positivity and transfer in t, x₁, x₂ hold.**
  - Each term of D is a function of the direction-3 links on ONE line at fixed (t, x₁, x₂). That line lies inside one slice for
    transfer along t, x₁ or x₂.
  - So D is an on-slice multiplication potential for those directions, and T_h = e^{−hD_slice/2}·T_W·e^{−hD_slice/2} ≥ 0 is self-adjoint
    and trace class.
  - Link-reflection positivity holds, because every D-term lies entirely on one side of a reflection plane between slices.
- **(T) FAILS along direction 3.**
  - |tr Ω₃|² couples all n₃ links of the line. Z as a function of n₃ is not Tr T₃^{n₃} for one n₃-independent T₃. The deformation
    depends on the whole cycle, and doubling n₃ changes the observable itself.
  - So Dot's symmetric-cube theorem, which doubles all four axes, does NOT apply to the deformed theory.
- **Anisotropic version (V).** Keep n₃ fixed and double only t, x₁, x₂ (a chain of length 3). Use z = max over those three axes, with
  shapes (axis i = n, the other two = 2n, n₃ fixed). Steps 1–9 of M106 go through: the chain uses only x ≥ max_j d_j, Step 8 is applied
  to the three doubled directions, and Step 9 is unchanged.
  - Constants: the sup of admissible e is 0.0758. At e = 0.06, D₃ ≤ 11.68x², H₃ ≤ 18.49x², q = 0.701 and 2c_H/c² = 0.27.
  - Conclusion: for the deformed theory on slices with the direction-3 length FIXED at n₃, a gap ≥ 0.356/n₀ (N-level constants; an
    interval certificate like certify2d.py is straightforward).
  - This is a statement about the compactified theory on ℝ³ × S¹_ℓ, not about the 4D theory.

## Step 1: sources
- **SEMI.** On ℝ³ × S¹ with small ℓ, the centre-symmetric holonomy breaks SU(2) → U(1) (W mass π/ℓ). Monopole-instantons (BPS + KK,
  action 4π²/g²(ℓ)) give the dual photon a mass m_γ ~ ℓ⁻¹·poly(1/g²)·e^{−2π²/g²}, and abelian (Polyakov) confinement follows.
  Ünsal–Yaffe, arXiv 0803.0344 (READ, title); Poppitz–Schäfer–Ünsal (RECALLED).
- **LAT.** Lattice deformed YM restores centre symmetry and shows smooth continuity in the cases studied (Myers–Ogilvie 2008, RECALLED;
  Bonati–Cardinali–D'Elia–Mazziotta, arXiv 1912.02662, READ title; string tensions, arXiv 1708.08821, READ title). This is evidence,
  not proof.
- **Rigorous relatives.**
  - Göpfert–Mack, CMP 82 (1982): 3D Villain U(1), confinement for all couplings (READ title; whether a mass gap is also proved there is
    RECALLED as Debye screening and not confirmed).
  - Tomar, arXiv 2611.38488 (Oct 2026, preprint): 3D Wilson U(1), area law at every β (READ). It proves NO mass gap and says one is open
    for the Wilson action. Its Cor. 1.4: SU(2) with an adjoint Higgs at infinite hopping is U(1) Wilson, so it has an area law (READ).
  - Chatterjee, arXiv 2602.00436: 3D groups containing the full scalar U(1), with logarithmic confinement (READ). It does NOT cover SU(2).
- **Not found.** Any rigorous statement about deformed SU(2), its semiclassical reduction, or continuity in ℓ.

## Step 3 (N, SEMI): the reference seed
- In the anisotropic seed, with lightest states (the dual photon, one species for SU(2)) on the (2L)² transverse torus,
  z ≈ 2X with X = Σ_{k ∈ (π/L)ℤ²} e^{−L√(m_γ² + k²)}.
- 2X = 0.117, 0.0221, 0.0038 at Lm_γ = 4, 6, 8. So the threshold 0.06 needs Lm_γ ≥ 4.82, and 0.022 needs Lm_γ ≥ 6.01.
- W bosons (π/ℓ), KK modes (2π/ℓ) and holonomy fluctuations (heavy for large h) contribute only e^{−πL/ℓ}.
- The box is exponentially long in the non-compact directions: L/ℓ ≳ 5·e^{2π²/g²(ℓ)}/poly. A light dual photon makes the box large,
  not z large. Fine for a reference, not fatal.

## Step 4 (V for the formula, C for the verdict): the path back is where it dies
- **Deformation strength at fixed tori (X58's formula, V).**
  z(h=0) − z(h₀) = |L|∫₀^{h₀} [δ_S(h) − δ_L(h)] dh, where δ_Λ = ⟨D⟩_{Λ,h}/|Λ| is the mean |tr Ω₃|² density.
  - At a fixed SHORT ℓ, the h = 0 end is undeformed SU(2) on a small circle, which is centre-BROKEN along 3 and is not B1's target.
  - At B1's geometry (every side ≥ L ≈ 2/√σ, so ℓ ~ 2L), the deformed theory is not semiclassical (g²(ℓ) = O(1)). It is no better
    controlled than SU(2) itself.
- **Box size ℓ: not an action interpolation.** Changing ℓ changes the torus, so X58's formula does not apply. The required statement is
  adiabatic continuity from ℓΛ ≪ 1 to ℓ√σ ≈ 4. That is a conjecture with lattice evidence, and it is the crossover in the variable ℓ.
- **Exact inequality that would be needed.** On the seed tori,
  |L|·∫₀^{h₀} |δ_S(h) − δ_L(h)| dh ≤ 0.022 − z_{h₀}(n), with |L| = 16n⁴ (aspect 2, time-doubling defect only), where z_{h₀} is the
  deformed reference at ℓ = 2L.
  - Bounding δ_S − δ_L is box-scale clustering of |tr Ω₃|² in the deformed family. That is X58's form (b), i.e. gap-strength at the
    box scale.
  - It is not weaker than the gap, and the deformed reference at ℓ = 2L is not known to be controlled.

## Step 5: traps, and where the nonabelian input enters
- **U(1) with the same deformation.** |Ω|² ≡ 1 makes the term trivial. The variant (Re Ω)² only gives the holonomy a mass. Continuum
  monopoles are absent (lattice monopoles die as a → 0), so m_γ → 0 and z goes to Maxwell-like values. Fails, as it should.
- **Free Maxwell.** No monopoles, z ≥ 1.83. Fails.
- **Banks–Zaks and M114's fermion.** Light fermions stay gapless. Fails.
- **Nonabelian input is essential in two places:**
  - the holonomy Higgsing SU(2) → U(1) with W mass π/ℓ;
  - finite-action continuum monopole-instantons, which exist only through the SU(2) embedding.
- **The confinement step after that is abelian** (Polyakov; rigorous only for 3D Villain/Wilson U(1) area laws, with no Wilson mass gap
  proved).

## Verdict
- Centre-stabilized SU(2) is a massive reference only for the compactified theory on ℝ³ × S¹_small, and even there only semiclassically.
- The anisotropic seed theorem applies to it (V), and its seed holds once Lm_γ ≳ 5 (N, SEMI).
- It cannot serve as X58's reference on B1's seed tori. The controlled regime (ℓΛ ≪ 1) and the seed geometry (all sides ≈ 2–4/√σ) do
  not overlap, and the bridge is continuity in ℓ, i.e. the crossover. Not huge.
