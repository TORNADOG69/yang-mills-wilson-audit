# M119: X62's mismatch branch, and the breaking field near a center sheet (main, Dec 25; DRAFT for fresh adversarial review)
Item: M118 §3 left OPEN the kernel-mismatch branch (X62 review: the −1 can be carried by kernel mismatch, stiffness and breaking both
∝ κ, which would cap the rate at c ≲ O(√ρ*)). Classical analysis at large β, κ; |A| = 1; abelian embedding of the −1 holonomy (C
throughout unless marked). Scripts mismatch_energy.py, branch_mix.py (N, classical minimizations). Labels V / C / N / GUESS / OPEN.

## 0. Result
(i) There is no sharp branch: per coarse sheet cell the −1 is split between a fine core (flux φ, cost 16β(1 − cos(φ/4))) and a coarse
    mismatch (angle π − φ, cost κ m_D (1 − cos)-type, m_D ≈ 1.0 for the tightest pair, ≈ (π/4) log D + 1.0 per cell for a pair at
    separation D; N). The optimum is interior: residual mismatch ψ ≈ 0.40, 0.17 rad at κ/β = 13, 32 (D = 1; similar for D ≤ 16), core
    fraction 0.87, 0.95; mismatch-dominated only for κ/β ≲ 1–2 (N, branch_mix.py). ψ ~ 5.7β/(κ m_D) at large κ/β (C).
(ii) The breaking field near a center orbit is NOT h ~ κ·d (X62's estimate): expanding the per-cell energy for V_p = −e^{iδσ·m} in the
    core-dominated regime gives an axis-dependent part −2.83βδ cos α + κδ² sin²α/2 (α = angle between the flux axis and m): a LINEAR
    term ∝ β (from the core's tension) and an easy-axis QUADRATIC term ∝ κ (C, §2). Both gap the O(3) sector.
(iii) Consequence for M118 §3: with J ~ c_J β per coarse cell, ξ_eff ≤ 1/c (coarse) outside the bad set needs
    max(2.83βδ, κδ²/2) ≳ c² c_J β, i.e. δ ≳ min(c² c_J/2.83, c (2c_J β/κ)^{1/2}). So ρ_j ~ c (β_j/κ_j)^{1/2} for large κ_j/β_j, not
    c²/C as M118 §3 wrote; still → 0 as κ_j/β_j → ∞, so κ_j ≳ c²β_j/ρ*² keeps B_j a large-field set. M118's qualitative conclusion
    (kernel must sharpen with the coupling) stands; its exponent changes.
(iv) The mismatch-dominated regime (κ ≲ 2β): axis stiffness and breaking both ∝ κ, so ρ ~ c²: a rate CAP c ≲ √ρ* ≈ 0.44, not a failure
    of R3′. It is harmless at weak-coupling steps (needed rate ≫ m a_j only if the step is near the mass scale); it would bite at the
    last steps if the needed rate is m a_K ~ O(1) there (GUESS, since the last-step placement is itself GUESS, D36).
Net: the mismatch branch adds no new obstruction for κ_j ≳ β_j; it corrects the radius of M118's bad set to ρ_j ~ c(β_j/κ_j)^{1/2}.

## 1. Mismatch energy (N, classical)
With W flat the mismatch field M is a coarse gauge transform of V (M_ℓ = g_x† V_ℓ g_y), so its minimal energy is that of V's vortex in a
"Landau gauge": in each transverse coarse plane a π-flux pair (two sheets, or one sheet's two sides on the torus). L = 64 minimization
(mismatch_energy.py) gives E/κ = 2.00, 3.36, 4.56, 5.70, 6.91 at D = 1, 2, 4, 8, 16, slope (π/2) per log D for the pair (C: continuum
half-vortex pair energy 2·(π/4) log D). Per sheet cell m_D = E/2. (The D = 24 value printed is an L-BFGS local minimum; ignore.)

## 2. Breaking field (C)
Per sheet cell, write W_p = −e^{iεσ·u} (core angle π − ε, flux axis −u), V_p = −e^{iδσ·m}. Core cost 16β(1 − cos((π − ε)/4)) ≈ const
− 2.83βε for small ε; kernel mismatch ≈ (κ/2)|εu − δm|² (harmonic, per-cell normalization absorbed in κ). Minimizing over ε:
E(α) = const − 2.83βδ cos α + (κδ²/2) sin²α − (2.83β)²/(2κ), α = ∠(u, m). At δ = 0 the axis is free (X62's O(3)); at δ > 0 the linear
term selects u = m with strength h = 2.83βδ and the quadratic term adds easy-axis anisotropy κδ². (Consistent with X63: curved abelian V
gives easy-axis anisotropy plus a linear field.)

## 3. Open
- Units: J per coarse cell vs h per cell (c_J uncomputed; X64 dropped). Quantum/entropic corrections at the window are not classical.
- The mismatch cost uses |A| = 1 and the abelian embedding; non-abelian mismatch minima not searched.
- Nothing here measures whether bad sets are rare at β 2.5 (M118 §0(iv)).
