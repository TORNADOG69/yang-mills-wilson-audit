# F1: a gap of local dynamics gives decay at the square root of the gap; correction to R1 / M96 row 1 (Lane F, Dec 28 2026)
Review: REVIEW-F1-F2.md (HOLDS WITH FIXES, applied). Labels as on the board. The quantum/frustration-free form is Gosset–Huang (PRL 2016); its use for detailed-balance Markov dynamics (z ≥ 2) is Masaoka–Soejima–Watanabe, arXiv 2406.06415. Not new as a principle;
the self-contained version below covers heat bath on blocks and Langevin on SU(2) links, for sources supported on a whole time slice.

## Theorem (V)
μ: a finite-volume lattice gauge (or any finite-range) Gibbs measure on compact-group links.
(a) Block heat bath. Blocks b with P_b = E_μ[· | links outside b]; P_b, P_{b′} commute unless b, b′ are neighbours; each b has ≤ κ non-commuting partners; g colour classes; diameter + range ≤ R.
If Var f ≤ K Σ_b E Var_b f on the gauge-invariant functions, then for gauge-invariant f, g ∈ L²(μ) whose supports are at distance D,
|Cov(f, g)| ≤ 2 σ(f)σ(g) exp(−2√δ ⌊D/(2gR)⌋), δ = 1/(1 + Kκ²).
(b) Langevin. If Var f ≤ C_P Σ_e E|∇_e f|², the same with δ ≥ c/(1 + βC_P), one link per block.
(P_b and e^{−sL_e} map gauge-invariant functions to gauge-invariant functions.) The supports may be arbitrarily large (e.g. a whole slice), the constants do not see them. With reflection positivity, K (or C_P) uniform as P → ∞, and f, g on slices, the transfer gap is ≥ c√δ/(gR).

Proof. (a) Order all blocks class by class; u_0 = f (mean 0), u_k = P_k u_{k−1}, D f = u_N. Drop: ‖f‖² − ‖Df‖² = Σ_k‖(1−P_k)u_{k−1}‖². For b: (1−P_b)u_b = 0, and for k > b, ‖(1−P_b)P_k w‖ ≤ ‖(1−P_b)w‖ if P_b, P_k commute,
and ≤ ‖(1−P_b)w‖ + ‖(1−P_k)w‖ always. So ‖(1−P_b)Df‖ ≤ Σ_{k non-commuting with b}‖(1−P_k)u_{k−1}‖ and Σ_b‖(1−P_b)Df‖² ≤ κ²(‖f‖² − ‖Df‖²). With the hypothesis ‖Df‖²(1 + 1/(Kκ²)) ≤ ‖f‖².
So Q = D*D has spectrum in [0, 1−δ] on mean-zero functions (δ = 1/(1+Kκ²)) and Q1 = 1. Q^k is a product of 2gk layers. P_b g = g if g does not depend on b, so in Q^k g every P_b
farther than 2gkR from supp g can be deleted; the remaining ones fix f if 2gkR < D, so moving them to the left, ⟨f, Q^k g⟩ = ⟨f, g⟩. Hence ⟨f, p(Q)g⟩ = ⟨f, g⟩ for polynomials p of degree
k with p(1) = 1, and Cov(f,g) = ⟨f₀, p(Q)g₀⟩ ≤ σσ sup_{[0,1−δ]}|p|. The rescaled Chebyshev polynomial has sup ≤ 2e^{−2k√δ}.
(b) Replace P_k by e^{−sL_k}, L_k the single-link generator (self-adjoint in L²(μ), commuting with ∇_b if b, k share no plaquette, [∇_b, L_k] = (∇_b∇_kS)·∇_k bounded by hβ otherwise). With d_k = ‖u_{k−1}‖² − ‖u_k‖² = 2∫₀^s‖∇_k w_τ‖²dτ:
‖∇_b u_b‖ ≤ (d_b/2s)^{1/2} (‖∇_b e^{−τL_b}w‖ is nonincreasing in τ), and each non-commuting k adds ≤ hβ(s d_k/2)^{1/2}. With s = 1/β, Σ_b‖∇_b Df‖² ≤ C β Σ_k d_k. Then as in (a). ∎

## Consequences
- R1 ("Lieb–Robinson turns γ into a spatial rate only linearly, so a square is lost") is a fact about that method, not an obstruction. IF γ ≥ cβ(am)², the rate is ≥ c′am; whether that hypothesis holds is another matter (below). M96 row 1's reason should be replaced by the two items below.
- Physical-block form: if (BP_ℓ) Var f ≤ K Σ_B E Var_B f holds for blocks of fixed PHYSICAL size ℓ with K uniform in a, volume and period, on gauge-invariant functions, then m ≥ c/(ℓ√K) in every channel, the shear included. UV scales inside a block cost nothing.
  For Maxwell the theorem forces K ≥ c(L/ℓ)² → ∞, as it must. (BP_ℓ) is sufficient; it is gap-strength (C).
- What must NOT be asked for: the bare-link inequality at the physical scale, C_P ≤ K/(βa²), which is what a Polchinski/Bakry–Émery multiscale criterion for the bare Dirichlet form would deliver (C). It is false in a gapped gauge theory:
  **Prop. (V), 2D U(1) Wilson on a torus of fixed physical size, β = 1/(e²a²)**: the transfer gap is e²L/2·(1+o(1)) > 0 in physical units, while C_P ≥ c a² e^{cβ}. Test function F = 1[Q ≥ 1]·ζ(max_p|f_p|), Q = Σf_p/2π the topological charge
  (locally constant where all |f_p| < π; constants depend on e²·area), ζ a cutoff from 1 at π/2 to 0 at 3π/4: E|∇F|² ≤ C P(max_p|f_p| ≥ π/2) ≤ C a^{−2}e^{−cβ}, Var F ≥ c. For SU(2)₄ the same mechanism is expected (C/N): a charge change must pass an instanton of size ~ a, weight per volume
  a^{−4}(aΛ)^{22/3}, i.e. relaxation ~ (aΛ)^{10/3} ≪ (aΛ)² (GUESS; with Wilson-action dislocations of action fraction s it is (aΛ)^{22s/3−4}, which beats (aΛ)² only for s > 9/11, unknown here); measured charge autocorrelation in SU(3) grows about as a^{−5} (Schaefer–Sommer–Virotta 2010, from memory, C). So a proof of the bare inequality at physical scale may prove something false; aim at (BP_ℓ) instead.
