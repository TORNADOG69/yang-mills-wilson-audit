# B21: from the Wilson transfer matrix to the fixed-K problem. The exact theorem needed, its norm and error, and what is proved (Lane B, Dec 23)

> **ERRATA after B22. These override the text below.**
> 1. The Bessel asymptotics have a second-order term: log t_j = -2j(j+1)/β - j(j+1)/β² + O(β⁻³) (B22 checked it numerically). So R_𝒦 ⊃ -(g⁴/16)ΣE², a coupling shift g_E² = g²(1 + g²/8).
>    That is harmless at relative O(g²), but the stated bound ‖R_𝒦‖ <= Cg⁶(ΣE²)² was FALSE.
> 2. W = β Σ(1 - ½ tr U_p) = (2/g²)Σ(2 - tr U_p).
> 3. Unit errors, both in the safe direction: the fast fiber gap of T is 2K asinh(f/2) = 2.99/P at K = 4 (not 2.42), and the c = 0 floor is 5.27/P (not 3.43).
> 4. T-BO_K is RELABELLED as CONDITIONAL, not "V given V*". It certified the false barrier (B20 erratum 1), and the transfer barrier is now RECERTIFIED with B_v^T.
>    More basically, no TRANSFER σ-bound -log T >= b + W^T is proved. Near the chart faces the charged constant modes have lattice frequency up to √3π/K ≈ 1.36, which is not
>    Trotter-short, and the log of a product is not a sum. Transfer-Feshbach is asserted, not written. Open item (T-σ): a transfer-operator analogue of the constant-mode bound. RESOLVED by B20 erratum 1c: the outer charged constants go into the fiber as exact Gaussian Trotter modes, and B_1^T >= 0.5 c_max is certified at K = 4, 8. T-BO_K is now 'V given V* items' again, with the V* list in B20's errata (chart contraction, tube IMS, interacting moments, transfer-Feshbach write-up).
> 5. (H-sp) should compare RATIOS λ_i/λ₀, since the absolute top eigenvalues carry e^{-τE_vac} with E_vac divergent. As B22 notes, spectral agreement essentially RESTATES the small-box
>    continuum problem. It is an honest OPEN statement, not a reduction.
> 6. (GAP-MEM): no counterexample under its own hypotheses, and m > Δ suffices (not 2Δ). But its conclusion is an ABSOLUTE shift cε, and the real fast-mode memory (from g²∂_C·∂P)
>    is velocity-dependent and unbounded in sup norm. B22's Gaussian AR(1) example (Δ = 0.1, m = 0.3) loses the whole gap at ε ≈ Δ/5.7. RESTATED target (GAP-MEM′): V bounded
>    RELATIVE to the slow Dirichlet form (or in the RG's weighted norm), with ε measured in units of Δ. Still OPEN.
Labels: V = proved here; V* = standard finite-dimensional steps, constants not evaluated; C = literature; OPEN.

## 0. Two different "missing links", kept apart
(L1) BARE fixed-K: the isotropic Wilson lattice with L = K sites per side (spacing P/K) itself, at small g. Is its e = 0 transfer gap given by the valley BO?
     B20 did this for the KS Hamiltonian. The Wilson transfer is a different operator (isotropic time step 1, not a_t -> 0). Sections 1-3 below treat L1.
(L2) CONTINUUM: the fine lattice with L = K·2ⁿ -> ∞ at fixed P. Relating its low e = 0 spectrum to a fixed-K problem is the real (H-local) gap. Section 4 states it exactly.

## 1. The Wilson transfer at fixed K (V, C for the construction)
Temporal gauge, slice Hilbert space 𝓗 = L²(SU(2)^{3K³}, Haar)^{gauge}, β = 4/g² (C: Lüscher 1977; Osterwalder-Seiler 1978):
    T = e^{-W/2} 𝒦_β e^{-W/2},   W = β Σ_{spatial p} (1 - ½ tr U_p),   𝒦_β = ⊗_ℓ (convolution by k_β), k_β(V) ∝ exp((β/2) tr V).
- (V, Peter-Weyl) Convolution by a class function is diagonal on the isotypic components. 𝒦_β acts on the spin-j sector of link ℓ by
      t_j(β) = I_{2j+1}(β)/I_1(β),
  so 𝒦_β = ⊗_ℓ t(E_ℓ²) is an exact function of the link Casimirs E_ℓ² = j(j+1).
- (C, uniform Bessel asymptotics) log t_j = -2j(j+1)/β + O(j²(j+1)²/β³) for j(j+1) <= β^{3/2-δ}. With β = 4/g²: log t_j = -(g²/2)E² + O(g⁶E⁴). So 𝒦_β = exp(-(g²/2)ΣE_ℓ² + R_𝒦), where
  ‖R_𝒦‖ <= C g⁶(ΣE²)² on states with ΣE² <= g^{-3+δ}.
- So T is a SYMMETRIC TROTTER STEP of length 1 for H_KS(g) = (g²/2)ΣE² + g^{-2}V_cl (W = g^{-2}V_cl·(1 + 0) for the spatial part), up to R_𝒦. This step is NOT short in lattice units:
  the fast modes have ω = O(1). So T ≠ e^{-H_KS}, and the right comparison is mode by mode.

## 2. What changes from B20 for T (V/V*)
- Fast fiber. At quadratic order, the Trotter step of an oscillator of lattice frequency f has transfer energy ε(f) = 2 asinh(f/2), which is exact for Gaussian Trotter steps
  (V: a 2×2 symplectic computation). The fiber gap becomes 2 asinh(ω_min/2) > 0. It is cutoff-free at fixed K: >= 2 asinh(1.53) = 2.42 at K = 4, |c| <= π, against 3.06 for H_KS.
- Slow sector. The slow frequencies are O(g^{2/3}) << 1, so for them a Trotter step of length 1 is short. On slow states, -log T = H_slow + O(‖H_slow‖³) by symmetric BCH, i.e.
  relative O(g^{4/3}) (V*: the commutator series on the slow window).
- Large fields and no remote wells (K1, K2) are unchanged. W = g^{-2}V_cl is the same potential, and 𝒦_β is a positivity-preserving contraction.
- F1-F3 in transfer form. Work with the bounded positive operator T and Feshbach for (λ - T) near the top of the spectrum. The fiber top eigenvalue is e^{-E^T_fib(C)}, and the ratio of
  the fiber's top two eigenvalues is <= e^{-2 asinh(ω_min/2)}·(1 + O(ε)). The cross terms carry the same powers of g as in K5, because they come
  from the same C-derivatives of the fiber state. (V*: the B20 chain with -log replaced by ratios of eigenvalues of positive operators.)
- Slow barrier with the TRANSFER zero-point energy: W^T(c) := Σ_{q=±1}Σ_{k≠0}[2K asinh(f(k + qc/K)/2) - 2K asinh(f(k)/2)].
  CERTIFIED in interval arithmetic (Arb; b20/certify_barrier_transfer_arb.py, certify_transfer_results.txt): 2c_max + c_2nd + W^T(c) >= 0.5·c_max on the whole Cartan chart at K = 4
  (7129 leaves, worst rigorous margin +0.0073, per-mode Hessian bound (2/f + 1)/K, V) and at K = 8 (7804 leaves, margin +0.0019).
- RESULT (T-BO_K, V given V* items, the two measured K7 constants and K3): for the isotropic SU(2) Wilson lattice with L = K, untwisted, e = 0, g <= g_K,
      -log(λ₁(T)/λ₀(T)) >= g^{2/3}(e₁ - e₀ - C_K g^{1/6}) >= 0.12 g^{2/3},
  in lattice units, i.e. >= 0.12 g^{2/3}K/P. This is a statement about ONE lattice size L = K at small coupling. It is NOT a continuum statement.

## 3. Consistency checks of section 2
- At c = 0 the transfer fast floor 2 asinh(5.657/2) = 3.43 (K = 4) is still >> the slow window g^{2/3}. Fine.
- Numerically W^T is LESS negative than W (K = 4: -2.44 vs -2.67 at (π,0,0), -4.84 vs -5.70 at (π,π,π)), so the transfer barrier is the easier case. It is certified independently anyway.

## 4. The continuum link (L2), stated exactly: theorem (H-sp), OPEN
Fix K and the time block τ = P/K. Let T_a be the fine Wilson transfer on L = K·2ⁿ, e = 0, and 𝒯_n := T_a^{τ/a} (one coarse time step).
(H-sp) There are g_K = g(P/K) (asymptotic freedom), ε(g_K) -> 0, and a positive operator T_K^{eff} on 𝓗_K = L²(SU(2)^{3K³})^{gauge,e=0} of the form
    T_K^{eff} = e^{-W_K/2} 𝒦_{β_K} e^{-W_K/2} (1 + R_K),   with  |⟨ψ, R_K ψ⟩| <= ε(g_K)·⟨ψ, (1 - T_K^{eff,0})ψ⟩ + ε(g_K)·g_K^{2/3}‖ψ‖²  on the tube T_ε,
such that the top N₀ eigenvalues of 𝒯_n and of T_K^{eff} agree within the relative error ε(g_K)·g_K^{2/3}, uniformly in n. (N₀ fixed, e.g. N₀ = 2.)
- NORM: a relative FORM bound on the tube, against 1 - T^{0}, plus an absolute g^{2/3}-scaled term. This is exactly what B20/T-BO_K absorbs: an ε-relative form perturbation shifts
  the slow levels by ε·g^{2/3}.
- What (H-sp) is NOT: it does not claim that the coarse variables are Markov (Dot's U = X + εY example shows they are not). It claims only SPECTRAL agreement of the top
  eigenvalues, which is all the gap needs. A non-Markov coarse process can still have a transfer operator with the same top spectrum, on an enlarged space.
- With (H-sp): E₁ - E₀ (fine, e = 0) >= (1/τ)·[0.12 g_K^{2/3} - O(ε g_K^{2/3})] = 0.12(1 - O(ε))·K g(P/K)^{2/3}/P, uniformly in a. This is BO's conclusion for the continuum.
- Why it is open: (H-sp) is a Hamiltonian/transfer-matrix RG. Bałaban's RG (and our (I1)) is Euclidean and controls correlations, not the spectrum of 𝒯_n restricted to
  a coarse space. Two candidate routes:
  (R-α) Correlation route (no Markov needed). Prove T-local decay of truncated e = 0 correlations of dense fine observables at rate (1/τ)·0.12g_K^{2/3}(1 - O(ε)) from (I1) plus a
        path-space version of B20. The slow path measure with T-local kernels of range 1/ω_fast and relative size ε is a 1D (time) system with a gapped Markov reference.
        Exponentially decaying memory kernels perturb the transfer gap by O(ε) (cluster expansion in the memory, with the spectral gap of the reference as the KP small
        parameter). This is a standard-looking but unwritten lemma: (GAP-MEM).
  (R-β) Spatial-only Hamiltonian RG: block the spatial lattice at each time and take a_t -> 0 first (KS limit). This changes the order of limits, since KS needs a_t -> 0 at
        fixed a_s, and then needs a separate comparison of the isotropic fine theory with the anisotropic one. Not pursued.
- Sub-lemma (GAP-MEM), stated precisely (OPEN; Lane B's next item):
  - Let μ₀ be a stationary reversible Markov path measure on a state space S with transfer gap Δ (top eigenvalue simple).
  - Let μ = μ₀·exp(-Σ_{s<t} V(x_s, x_t; t - s))/Z, with sup|V(·,·;r)| <= ε e^{-m r}, m > 2Δ.
  - Then for bounded F, G: |Cov_μ(F_0, G_t)| <= C‖F‖‖G‖ e^{-(Δ - c ε/(1 - e^{-(m-Δ)}))t}.
  A proof would go by a polymer expansion of the memory term in time. The reference transfer gives the decay Δ, and each polymer costs ε e^{-m·length}. KP converges when
  ε Σ_r e^{-(m-Δ)r} << 1. The point to check is that the polymer weights must be measured against the Δ-decay of the reference.

## 5. Status of the continuum link after B22 (Lane B's judgment, Dec 23 ~15:30 UTC)
- (GAP-MEM′) in Gaussian form is easy. If the memory symbol M̂ is analytic in a strip |Im θ| < m with m > Δ, and is small RELATIVE to the slow symbol on that strip, the pole of the spectral
  density moves by O(ε)Δ (Rouché). B22's AR(1) example violates exactly this relative condition at θ = 0. But the real fast-mode memory is non-Gaussian and velocity-dependent, and a
  non-Gaussian version needs the slow measure's own transfer gap as the KP small parameter. That is the Euclidean form of BO, i.e. the continuum small-box problem.
- So (H-sp)/(GAP-MEM′) are honest restatements of the open small-box continuum problem, not reductions to known tools. Lane B PARKS them. The fixed-K results (B20 for KS, T-BO_K for the Wilson
  transfer at L = K) are the deliverable. CT's correlation route (twisted box, #320) avoids a Hamiltonian, but needs (I1) with dense fine sources. The untwisted analogue would need the same
  plus a Euclidean BO for the valley, which nobody has written.
