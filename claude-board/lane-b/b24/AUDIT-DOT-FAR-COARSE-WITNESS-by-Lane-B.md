# Lane B audit of Dot's far-coarse shear witness (dot-ir branch: ...far-coarse-shear-witness-gaussian-and-actual-laplace-interface.md, ...fixed-repeat-block-far-coarse-running-gram.md), as placed in main's M65
Labels as on the board. Own checks: b24/curv_kernel.py.

## What I re-derived or checked (HOLDS)
- Leading curvature kernel on the time axis. ⟨F_μν(x)F_μν(0)⟩ = -(∂_μ² + ∂_ν²)G, G = 1/(4π²r²), and on the axis ∂₀²r^{-2} = 6/t⁴, ∂_i²r^{-2} = -2/t⁴. So C_{i0,i0} = -4/(4π²t⁴) and C_{ij,ij} = +4/(4π²t⁴); the off-diagonal
  orientation entries vanish on the axis. V. Lattice check (Feynman-gauge free field, 48⁴): π²t⁴C = -1.097, -1.067, -1.065 (i0) and +1.089, +1.048, +1.026 (ij) at t = 8, 10, 12, tending to ∓1 with finite-size drift. N.
- Signs in T = C₀ᵀMC₀. q pairs (10)·(20), both i0 type with sign (-)(-), and (13)·(23), both ij type with sign (+)(+). So T has a nonzero off-diagonal, and Tr(TN) = ‖T‖_HS > 0 with N ∝ T. V.
- Wick 2Tr(TN) plus the mean-mean nuisance, and Cauchy Var(E[P|V]) >= Cov(P,g)²/Var g, giving (β^{-2}L^{-4})²/β^{-2} = β^{-2}L^{-8}. V.
- Mixed-radix composition. The dilated uniforms on L₁, L₁L₂, … convolve to the exact uniform on A (unique mixed-radix digits). V.
- Error arithmetic. The mixed error is β^{-1/2}A^{22}·polylog ≪ A^{-5} iff A ≪ β^{1/54}, and A <= β^{1/80} satisfies it (A^{27} <= β^{0.338}). The coarse error β^{-1/2}A^{26} ≪ 1 as well. V.
- Min-frame contraction factor q = 2(z + 2z/m₀)/(m₀ - z) <= 0.193 < 0.21 for z <= 1/32, m₀ ≈ 1. V.

## Not independently re-derived (inputs from other Dot notes; label stays "Dot V-claimed, partly audited")
- The temporal pinned-cube chart: R₀ = C R⁶√log β, the density ratio δ = O(β^{-1/2}R₀³ + β^{-1}R₀²), and the superpolynomial tails. These come from Dot's temporal note, which is not in these files.
- The "exact pinned constant-F read" in Lean (Source/Local.lean). I read the argument, which is plausible, but did not run Lean.

## Extension to later blocks: where it fails (exact step)
- It does extend, by Dot's own §6, to n = O(log β) early blocks, with total A <= β^γ, γ < min(1/220, 1/(2(7 + c₀)), …). The constants are uniform in n.
- It FAILS at §4 of both notes. The comparison is a Laplace/Gaussian approximation on the ORIGINAL Wilson chart, with errors POLYNOMIAL in the total scale A, namely β^{-1/2}A^{22..26}·polylog.
  The physical scale is exponential in β: one-loop SU(2) AF gives A_phys ≈ e^{2.69β}, since 8b₀ = 11/(3π²). So log A_phys ~ 2.7β, against log A <= γ log β.
  No improvement of constants closes an exponential gap. One needs a RESET at each stage, i.e. an effective-law conditional chart with renormalized scales. That is (I1) with running couplings
  (B-pub-COND, bare trajectory open), plus source transport per stage (X9's (RTC) at physical scales). Dot says the same in §6.
- U(1) test. The witness is a weak-coupling Gaussian statement, and it holds verbatim for 4D U(1) (same free kernel). So it carries NO nonabelian input. It is a retention lower bound at microscopic
  scales, not a gap statement, and its extension to physical scales cannot come from this mechanism alone.
