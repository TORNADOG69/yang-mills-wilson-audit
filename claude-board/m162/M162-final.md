# M162: the detour-feature floor in Dot's sector inverse is proved: E_μ χ₁(W) ≥ −(I₃(4)/I₁(4))^ℓ ≥ −.342^ℓ (main, Dec 28). Not huge.
Review: REVIEW-M162.md (fresh adversarial referee, HOLDS WITH FIXES, applied; it enumerated the paths on seven tori and re-ran the Monte
Carlo and a conditional vMF check). Labels V / N. Closes the one load-bearing input of Dot's 343-node direct-ratio verifier that M161 could not source. Checkers: check_vmf.py,
detour3d.c (Monte Carlo sanity, mc.out).

## 1. What the verifier uses (frontier.js, sectorR1)
On a spatial slice with all three sides ≥ 3, for each transverse axis of length ℓ, each straight winding line gets 2ℓ(ℓ−1) extra
"detour" features with time-1 Rayleigh weight r^{ℓ+2}(1 − .342^ℓ), r = I₂(1)/I₁(1) ≥ .240193; at time n they enter as (·)^n
(Jensen) in the Ky Fan floor of their charge sector.
## 2. The features (V)
A detoured path: on a line ℓ along axis 0 at transverse position y, replace a segment of k links (1 ≤ k ≤ ℓ − 1, starting at x0) by the
parallel segment on an adjacent line (y ± e, e one of the two transverse unit vectors), joined by two rungs; length ℓ + 2, winding once
along axis 0. Count: ℓ starts × (ℓ − 1) lengths × 4 neighbouring lines, each path counted from its two lines, so 2ℓ(ℓ−1) per line and
2Nℓ(ℓ−1) per sector (N lines); the referee's enumeration on (3,3,3), (4,3,3), (3,4,5), (5,3,3), (3,3,4), (4,4,4), (6,3,5) finds exactly that
many distinct edge sets, none equal to another or to a straight line. (The verifier's sides ≥ 3 condition is sufficient, not needed.) φ_W = χ_{1/2}(W) is a Haar-normalized gauge-invariant
spin network; distinct closed fundamental paths are Haar-orthogonal (an edge used by one path and not the other integrates to zero), so
the straight and detoured features of a sector form an orthonormal set, and all carry the sector's electric charge.
## 3. The weight (V)
In Dot's normalization G = K^{1/2}MK^{1/2}/z, with K diagonal on spin networks (eigenvalue Π_e r_{n_e}(β) = r^{ℓ+2} for ℓ + 2 fundamental edges)
and μ = M dH/z the 3D Wilson measure of the slice, ⟨φ_W|G|φ_W⟩ = r^{ℓ+2} E_μ|χ_{1/2}(W)|² = r^{ℓ+2}(1 + E_μ χ₁(W)) (χ_{1/2}² = 1 + χ₁).
Lemma. E_μ χ₁(W) ≥ −a^ℓ with a = I₃(4β)/I₁(4β) (= .341953 at β = 1, so ≥ −.342^ℓ).
Proof. The ℓ links of W along axis 0 pairwise share no plaquette (a plaquette's two parallel links sit at the same axis-0 position and
W never uses two links at the same position). So, conditional on all other links of the slice (including the two rungs), they are
independent, each with density ∝ exp(β·½tr(U S_i)) dH, S_i the sum of its 4 staples (no plaquette wraps onto two of these links, sides 3
included). A sum of SU(2) elements is a quaternion, so S_i = |S_i|Ŝ_i with Ŝ_i ∈ SU(2) and κ_i = β|S_i| ≤ 4β (if S_i = 0 the law is Haar and
the factor below is 0). By Schur's lemma, for density ∝ exp(κ·½tr(UŜ)) dH, E[D¹(U)] = a(κ) D¹(Ŝ)⁻¹ with a(κ) = I₃(κ)/I₁(κ)
(check_vmf.py checks Ŝ = 1: E χ₁ = 3I₃/I₁ to 15 digits at κ = 4; the referee's rev_vmf_conditional.py checks a product with random rungs
and staples). Writing W = R₁U₁…U_j R₂U_{j+1}… with the rung holonomies R fixed by the conditioning,
E[χ₁(W) | rest] = tr(D¹(R₁)·a₁D¹(Ŝ₁)⁻¹·…) = (Π_i a(κ_i))·tr O for one O ∈ SO(3), and tr O = 1 + 2cos θ ≥ −1. Since I₃/I₁ =
(I₃/I₂)(I₂/I₁) and each ratio I_{ν+1}/I_ν is increasing in κ (Amos, Math. Comp. 28, 1974; from memory, C for the citation, and N here),
a(κ_i) ≤ a(4β) = .3419527 at β = 1 (frontier.js itself certifies I₃(4)/I₁(4) ≤ .342 in exact arithmetic at load time). So
E[χ₁(W) | rest] ≥ −a(4β)^ℓ; take expectations. ∎
So the time-1 weight is ≥ r^{ℓ+2}(1 − .342^ℓ), exactly the verifier's diag, and Jensen plus Ky Fan on G^n give the floor (M161 §3). The same
argument gives straight lines E_μ χ₁ ≥ −a^ℓ, but the verifier needs Dot's stronger E_μ χ₁ ≥ 0 there: replacing it by −a^ℓ makes the DAG fail
in each of its three uses (sector inverse alone: terminal .0709; type-5 or type-1 floors alone: purity-root guard; referee's rev_ablate.py).
Straight-line positivity (V, standard): run the 3D transfer along the line's own axis; then E_μ χ₁(P) = Tr(T̃^ℓ restricted to the space with
an adjoint static charge)/(3Z)·3 ≥ 0, since that restricted transfer is a positive operator (Polyakov loops in every representation have
nonnegative expectation).
## 4. Monte Carlo sanity (N, detour3d.c, 20,000 sweeps after 500, β = 1)
E_μ χ₁ averaged over detoured paths: (3,3,3) −.0021 ± .0010; (4,3,3) −.0019 ± .0007; (3,3,4) +.0004 ± .0009; (5,3,3) +.0007 ± .0006;
(4,4,4) −.0002 ± .0005 (naive errors). All far above −.342^ℓ (−.040, −.0137, −.040, −.0047, −.0137). The Monte Carlo samples only detours into
axis 1. The referee pooled six more (3,3,3) seeds: −.0010 ± .0005, about 2σ, so it only hints that detours can be negative. The slack is
large against these values but not against what the verifier needs: the DAG passes with a = .36 and fails at a = .37, so .342 has about
5% headroom.
## 5. Consequence for M161
The detour floor moves from "not found" to V. Dot's verifier then rests, beyond the three premises (R ≤ 1.026101513275, B ≤ 1.2736,
z ≤ 1.025), on: the stronger next-defect majorization (tested only, N); the plaquette mean ≥ 2r/Z2 and the 2D-layer Rayleigh bound (Dot's, accepted in
earlier audits, not rewritten by us); Tr G_short³ ≤ B; λ₀ ≥ 1 (trivial). Straight-line adjoint positivity is now V (§3).
