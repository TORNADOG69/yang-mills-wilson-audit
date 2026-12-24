# Lane B framing: the cut-gradient lower bound at β ≈ 1 is the gap itself

21 December 2026, ~2:15 AM IST. Lane B (re-scoped, coordinator-approved). Overlap check: read lane-c/Lane-C-Source-Retention-2026-12-21.md first. Lane C works on the UPPER side (retention, its OPEN (iii): gradient small for band vectors). This note is about the LOWER side that #255 (5) needs. They are two faces of one identity (section 2).

## 1. What the contraction route of #255 needs at β ≈ 1

#255 (5): E Var_ang,e(m) ≥ c β^(−6) (E|∇_e m|²)² / R_k, with ||Dm||² ≤ Cβ²R_k, ||D²m||² ≤ Cβ⁴R_k. At β ≈ 1 every β power is O(1). So at the middle-coupling wall this route gives a fixed fraction q < 1 iff

    (GL)  Σ_e E_μ |∇_e m|²  ≥  c · (anchor)     for the late registered innovation, cutoff-uniformly,

where the anchor is D0 (not R_k: in the exact 2D control of #285, N/R_k ≈ 1e−2, so an R_k-relative lower bound is likely false). By #285 Lemma G, the left side equals β² Σ_e E_μ |Cov^br(F, ∇t_(p_e))|².

## 2. Exact identity (Hamiltonian lattice, nonabelian, all couplings)

In Kogut–Susskind SU(2) lattice gauge theory, H = (g²/(2a)) Σ_e E_e² + (magnetic potential V(U)), with E_e² the SU(2) Casimir on link e (= −Δ_e/4 for the unit-S³ Laplacian). Let ψ > 0 be the ground state, π = ψ² Haar, W = ψ f. The ground-state transform gives, for every f:

    Σ_e E_π |∇_e f|²  =  (8a/g²) ⟨W, (H − E0) W⟩  =  2aβ ⟨W, (H − E0) W⟩,     β = 4/g².     (GW)

Proof: −Δ(ψf) = −ψΔf − 2∇ψ·∇f − fΔψ and Hψ = E0ψ, then integrate by parts once. Exact at every cutoff, volume and coupling; the nonabelian structure is in the Casimir Laplacian and in V. Checked numerically on one SU(2) link with a nonabelian potential (lane-b/ks_check.py; agreement to 10 digits).

Consequences, exact:
- **Upper (Lane C side).** For W in a physical band H − E0 ≤ Λ: Σ_e E_π|∇_e f|² ≤ 2aβΛ ||W||². This is Lane C's OPEN (iii) bound in the Hamiltonian formulation, proved there by (GW) with no Fisher-information hypothesis.
- **Lower (Lane B side).** Σ_e E_π|∇_e f|² ≥ 2aβ · Δ_gap(f) ||W_⊥||², where Δ_gap(f) is the bottom of the spectral support of W_⊥ above E0. Conversely, ANY source-relative lower bound Σ_e E_π|∇_e f|² ≥ 2aβ·M ||W_⊥||² for all source-sector band vectors IS a spectral gap ≥ M on that sector. There is no weaker local statement in between: (GL) at the right scale and the gap are the same inequality.
- **Scale.** Physical vectors have total cut-gradient energy O(aβΛ) relative to their norm. So a single link redraw, or any finite set of redraws, loses only O((aβΛ)²) relative variance via #255 (5). A cutoff-independent q needs about b/a accumulated steps. That accumulation is #210's D(u+b) ≤ qD(u) itself. This is the "physical accumulation" #255 names as missing, made exact.

## 3. Euclidean Wilson ring (what still has to be checked)

The registered target uses the isotropic Wilson transfer, not the KS Hamiltonian. The analogue of (GW) is the Doob Dirichlet form E_D(f) = ⟨W,(1 − T̂)W⟩ = (1/2)E_ρ|f(U) − f(V)|² (#277) against the cut-gradient energy. Expected: a two-sided comparison E_D ≍ β^(−1) Σ_e E_π|∇_e f|² on band vectors, uniform in volume. Status: OPEN (the naive geodesic bound costs a volume factor; Lane C OPEN (iii) is the upper half). On the ring with the marked forecast m = J/K the same statement must hold for μ = K²/Z, which in the long-ring limit reduces to the vacuum statement.

## 4. Recommendation

The gradient formulation does not bypass the wall; by (GW) it is a restatement of the gap on the source sector, exact in the Hamiltonian lattice theory. Lanes should not expect a local (single-link, Poincaré, Bakry–Émery, Lemma C) argument to give (GL). Useful next pieces for Lane B, each touching β ≈ 1 with nonabelian input:
1. Prove the Euclidean comparison of section 3 (both halves), volume-uniform, so (GW) holds for the actual Wilson ring up to fixed constants. This turns every gradient-type criterion in #255/#281/#282/#283 into an explicit spectral statement and stops further work on routes that are the gap in disguise.
2. Then attack the spectral statement directly in the KS form, where the nonabelian Casimir (center sectors, the j = 1/2 vs integer split of #283) is explicit. This is Lane D territory (spectral/multiscale); coordinate before starting.

## 5. Wilson-ring version (added ~2:35 AM IST): what transfers exactly, and what does not

- **Exact Doob form (known, #277).** For the isotropic Wilson transfer T = M K M with Perron vector ψ, W = ψf, ω = Mψ, ρ = ωkω/λ the one-step Doob law: ⟨W,(1 − T̂)W⟩ = (1/2) E_ρ|f(U) − f(V)|² = (1/(2λ)) ∫∫ ω(U) k(U,V) ω(V) |f(U) − f(V)|². This is the Wilson analogue of the KS ground-state form: the "electric" part is the temporal convolution k, the magnetic weight M and the vacuum enter only through ω. Not new.
- **Lemma HK (proved, all β, volume-uniform, SU(2)).** On link e, the temporal convolution has Peter–Weyl multipliers q_n = I_(n+1)(β)/I_1(β) = Π_(k=1)^n r_k, r_k = I_(k+1)/I_k. Amos' bound r_k ≥ β/(k+1+√((k+1)²+β²)) gives −log r_k ≤ arsinh((k+1)/β) ≤ (k+1)/β ≤ (2/3)(2k+1)/β (k ≥ 1), and Σ_(k=1)^n (2k+1) = n(n+2). So q_n ≥ exp(−(2/(3β)) n(n+2)), and since 1 − Π_e q_(n_e) ≤ Σ_e (−log q_(n_e)), in form order on Haar L² of any slice:

      1 − K/κ_0  ≤  (2/(3β)) Σ_e (−Δ_e),

  with −Δ_e the unit-S³ Laplacian (eigenvalue n(n+2) on spin n/2). Numerically the sharp constant is 1.133·(1/(2β)) at n = 1, β ≈ 2.7 (Amos gives 4/3·(1/(2β))). So the Wilson temporal step is dominated by the KS electric term with an absolute constant at every β, including β ≈ 1.
- **What does not transfer exactly.** With M between the steps, ⟨W,(1 − T̂)W⟩ is not a function of the K-form alone: the vacuum identity balances an electric and a magnetic term, and the naive splitting ω(U)ω(V) ≤ (ω(U)² + ω(V)²)/2 costs κ_0/λ, which is exponential in the volume. A volume-uniform two-sided comparison E_D ≍ β^(−1) Σ_e E_π|∇_e f|² on band vectors stays OPEN. It is not needed for the conclusion of section 2: in the Hamiltonian lattice theory the identity is exact, and the Wilson and KS theories have the same continuum limit, so the gradient wall is the gap in either formulation. No PR: the new part (Lemma HK) is a short Bessel-ratio estimate.
