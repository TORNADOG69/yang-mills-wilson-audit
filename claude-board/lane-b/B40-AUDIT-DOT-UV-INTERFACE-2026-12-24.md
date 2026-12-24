# B40: audit of Dot's UV interface (Bałaban Q1–Q8, one-loop shell/coarea, axial endpoint, scalar relative-vacuum-shape route) (Lane B, Dec 24)

Run with three specialist subagents (literature scout, RG specialist, counterexample hunter; scratch copied to b40/, b41/). Lane B checked
their key numbers independently. Files audited are on research/dot-ir-r7-20261223 at f263917. Labels: V proved, C conditional or literature,
N numerical, OPEN.

## 0. Verdict
- Dot's proved statements hold: the identities, the shooting lemma and the comparison lemmas, with one harmless slip.
- Every route here is conditional on Bałaban's small-coupling theorems, all stated for g_j ∈ ]0, γ] at EVERY scale, plus Theorem 2
  (the running-coupling trajectory). Bałaban says in print that Theorem 2's proof was unpublished, and no later proof has been located.
- The scalar relative-vacuum-shape route gives AT MOST a cutoff-uniform BOUND on d = 2 log Z_n − log Z_{2n} at a fixed terminal coupling.
  It gives neither (UVz) (existence of the limit) nor smallness (z ≤ 0.022). It stops at the terminal scale where the coupling is still
  ≤ γ. The crossover sits entirely inside the terminal finite-lattice problem. Not huge.

## 1. Per note
- **One-loop shell / endpoint interface.**
  - V: the KKT/coarea identity Z = (2π)^{(n−m)/2}|det D|^{−1/2} = det(Δ|ker Q)·det(QQ*), invariant under ηQ*Q (checked numerically). Constant
    Cartan fields are stationary. The continuum heat-kernel series 1 + 11x²/6, b₀ = 22/(3(4π)²), and g_B^{−2} = 4/g² give 8b₀ log L.
    "8b₀, not 2b₀" is Dot's own normalization (Bałaban prints no one-loop value).
  - C: the endpoint drift. It rests on an open endpoint comparison and on history-uniform bounds on β(g) − β(0).
- **Axial endpoint telescoping.**
  - V: the orbit-factor identity (2π)^{dim O/2} det(D*D)^{1/2}/|det LD|, via x = v + Dξ.
  - C, not uniform in k (as the note says): LD = ±1 and the finite-k stationary phase.
- **Q1–Q8 and the shooting lemma.**
  - V: the abstract shooting lemma (open strict set, closed endpoint, IVT). Slip: for n < K the ratio bound needs U > 2D, i.e.
    [1 + D/(U − 2D)]^{1/2}. This is harmless.
  - Its premise, cumulative drift Σd_i ≥ c(n − m) − D on every interval, is OPEN. It stands in for Bałaban's unpublished Theorem 2.
- **Literature readings (scout; scans via scispace, OCR partly illegible).**
  - CONFIRMED: the forward recursion g_{k+1}^{−2} − g_k^{−2} = −β_{k+1}(g_k); Theorem 3 assuming 0 < g_k ≤ γ for all k; "a proof of
    [Theorem 2] … will be given in a separate paper" (CMP109) and "has not been published yet" (CMP122 p355); CMP116 completes Theorem 3
    only; CMP119's choice of ε_j = g_jA₀(log g_j^{−2})^{p₀} and R_j rounded to a power of L; the unique regular critical orbit; normalized
    trace.
  - PARTLY: CMP109 (2.9)'s alternative cutoff (OCR reads g_k/γ_k·ε₁, not g_kγ_kε₁; "all couplings" is Dot's addition). CMP119 (2.6)
    (only fragments readable). CMP119 p262's E and Cor 3 (2.50): E_± "depending on g_k", but χ_k and the exact exponent are not visible.
    CMP122 (0.1): constants "independent of k, T_η, U_k".
  - NOT FOUND: CMP122 p356 (1.1)'s old-V″/new-V′_k structure (illegible); the CMP109 p298 history dependence of β_j (pages not
    accessible); the Jacobian/Haar placement in (2.12) (σ₀ sits in the normalization N_k).
  - Resting on unread text: CMP109 (0.31), CMP119 (2.6) (the second inequality needs cumulative drift), the (2.50) lower bound, CMP122
    (1.1), CMP109 pp298–301, and any one-loop value.

## 2. Does the scalar vacuum-shape route give (UVz) at a physical box size? No.
- **Proved (V).**
  - §1: log R(n) ≤ d(n), from Tr T^{2n} ≤ λ₀ⁿ Tr Tⁿ.
  - §2: the Gaussian density-ratio bound.
  - §3: cluster telescoping, under a common majorant, a common incompatibility graph and an extent margin.
  - §4: summation of d_j ≤ M_j d_{j−1} + C_j e^{−c n_j/R_j} with M_j ≤ e^{poly}.
- **Strongest correct statement (C, given Bałaban's two-sided terminal bounds, a common E convention, the activity-discrepancy recurrence for
  the actual activities, and the trajectory).**
  sup_a d_a ≤ 2|T_*|(E_+ + E_− + C log g_*^{−1}) + C V_* e^{−c n_*/R_*}
  at a fixed terminal coupling g_* ≤ γ and a fixed terminal shape. This is a bound only: no convergence (existence of z(L)) and no
  smallness. The E-sum is "small when n_*/R_* is large", but the terminal factor 2 log ℤ_n − log ℤ_{2n} is not, and §4's smallness phrase
  covers only the former.
- **Scale arithmetic.**
  - A box at L√σ ≈ 2 needs L/h ~ exp(u_*/(8b₀)) terminal cells, with 8b₀ ≈ 0.37: about e^{270} per direction at γ = 0.1, e^{30} at γ = 0.3.
  - The terminal bound C|T| is then ~e^{4·270}.
  - At the only box where n_* ~ R_* (perturbative, size ~h) the true value is z ≈ 3 × 1.943 ≈ 5.8 (RG specialist, computed).
  - Bałaban's scheme cannot be iterated into the crossover, because it needs g ≤ γ at every step.
- **Does not separate SU(2) from free Maxwell.** Every ingredient holds verbatim for Maxwell (Gaussian shape limits, wrapping cancellation,
  extensive two-sided bounds), and there d → 1.94. See B41.

## 3. Next falsifiable steps
- UV side (for Dot's trajectory premise): compute the cumulative constrained Gaussian F² coefficient C_k for the actual centred-contour block
  map on a constant-Cartan background, k = 1…6. If C_k − 8b₀k log L drifts linearly instead of staying bounded, the interval premise
  fails as formulated.
- Seed side: the scalar route cannot test the seed. Only a nonperturbative estimate of z(L) across L√σ ∈ [0.5, 2.5] can (D31's proxy:
  crossing at 2.1–2.3).
