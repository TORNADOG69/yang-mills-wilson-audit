# B68 break pass (fresh adversarial reviewer, Dec 25)

Scope: report only. Read B68 and M106 Steps 1-9; spot-checked the seed numbers against M137-final.md, REVIEW-M137.md, B67 and
b67/REPORT-2cube-partition.md. Numerical replays in /tmp/b68chk (outside the project folder).

## Verdict: HOLDS WITH FIXES

No fatal gap. The core chain (§0 reading of M106, transfer representation, §2 algebra, passage to the limit, OS spectral argument)
is correct. One SERIOUS item: the stated scope ("every limit point of cubic periodic states") is wider than what §3 proves. A short
fix (Finding 1, Fix B) closes that, so the wide statement becomes true. Everything else is MINOR: three lower bounds rounded the
unsafe way, plus statement-level repairs.

## What I checked and found correct

- §0 vs M106. Step 6 gives D₄(x) ≤ 43x² and H₄(x) ≤ 74x² for x ≤ e. Iterating Step 7 from x₀ gives 43x_k ≤ (43x₀)^{2^k}. So
  q := 43x₀ is valid directly from Step 6's statement; nothing beyond Step 5 is needed. Then Δ(2^k n₀) ≤ (74/43²)q^{2^k}. Step 9 gives
  (λ₁/λ₀)^m ≤ 2Δ(m) < q^{2^k}, hence λ₁/λ₀ ≤ q^{1/n₀}, so m_* = log(1/q)/n₀ is right. ν_S(u) = (1−p₀)/p₀ ≤ (1−P)/P = e^d − 1 ≤ 2Δ(m)
  < q^{2^k} at u = m. Monotonicity in u holds because every ratio λ_r/λ₀ < 1. The window [m, 2m] is closed, and k ≥ 1 is needed.
  Simplicity: P > 1/2 forces p₀ > 1/2, so λ₀ has multiplicity 1 on whatever space the trace is taken over. That is the full L²,
  since Z = Tr(P_G T₀^t) = Tr(T_S^t) and T_S vanishes on non-invariant functions.
- Question 2 (kernel). With temporal links integrated, T_S = T₀P_G = P_G T₀ P_G, where T₀ = M^{1/2} K M^{1/2} is the temporal-gauge
  transfer (K = ⊗ convolutions with positive character coefficients, so T₀ ≥ 0). P_G alone is singular (an orbit average), but
  (T₀P_G f)(U) = ∫dU′ [∫dg T₀(U, U′^g)] f(U′) by gauge invariance of Haar measure. So T_S has the continuous, strictly positive kernel
  ∫dg T₀(U, U′^g), which equals ∫dV W(U, V, U′) (the temporal links are the gauge parameters). The pointwise domination
  |K_F| ≤ ‖F‖∞ T^{r_F} and ‖K_F‖ ≤ ‖F‖∞ λ₀^{r_F} are therefore correct. So is the exact factorization
  E_L[Fτ_tG] = Tr(K_F T^s K_G T^u)/Tr T^L, for gauge-invariant or non-invariant F and G alike (it is just Fubini on the product of slab weights).
- §2 algebra. The exponents add up to L. Tr(K̂_F P₀ K̂_G P₀) = ab. |Tr(AB)| ≤ ‖A‖‖B‖₁, ‖T̂^u‖₁ = 1 + ν(u) and ‖R^u‖₁ = ν(u)
  (R ≥ 0). All of u, L − r_F, L − r_G and L are ≥ m(L) when t ≤ L − m − r_G. Expanding N_FG/Z − N_F N_G/Z² gives
  e^{−m_* s}(1+ε) + 5ε (terms: abν(L)/Z², E₁/Z, aE₃, bE₂, E₂E₃ ≤ ε²), so 6 is a safe constant. ε_L = q^{L/(2n₀)} ≥ q^{2^k} because L < 2m.
  Random-matrix replay of (2.1), 3000 cases including s = 0: max |cov|/bound = 0.75.
- §4 identity ⟨ψ, T̂^n ψ⟩ = μ(Θ(Ḡ)τ_nG) − |μ(G)|², the choice F := τ_{r_G}Θ(Ḡ) with r_F = r_G and t = n + r_G, and μ(F) = conj μ(G).
  The spectral step (σ_ψ vanishes above e^{−m_*}), the density of {[G] − μ(G)Ω} in Ω^⊥ (the image of a dense set under the
  orthogonal projection onto Ω^⊥), the invariance of Ω^⊥, and the conclusion ‖T̂_μ|Ω^⊥‖ ≤ e^{−m_*} with Ω the unique invariant vector
  are all right. Because (3.1) bounds |⟨ψ, T̂^nψ⟩|, the argument works even without T̂ ≥ 0 (use even n), so the T̂ ≥ 0 issue below
  matters only for writing H = −log T̂.
- Seed provenance (out of scope, spot check). M137-final gives z(4,8) ≤ .011402 (V) and Dot's z(4,8) ≤ .0101440608833. The latter is
  conditional on z3(1, 2³) ≤ 1.065142317390, which b67/REPORT-2cube-partition.md audits as PROVED. b67/REPORT-adversarial.md gives
  z(32,64) ≤ .004279310566. All are < .022.

## Findings

**1. SERIOUS: the scope claimed in §4/§5 is wider than what §3 proves.**
Quotes: §3 "Take any sequence of cubic sides L_j → ∞ with L_j − m(L_j) → ∞". §4 "for every infinite-volume limit point of the periodic
Wilson states at that β". §5 "for every limit point of cubic periodic states".
Problem: (2.1) needs u = L − t − r_G ≥ m(L). For L_j = 2^j n₀ + 1 (or any L_j with L_j − m(L_j) bounded), the admissible range of t
stays bounded, so (3.1) is not obtained along such sequences. Limit points are not known to be unique, so the limit points of these
sequences are not covered.
Fix A (minimal): state §4/§5 for limit points along cubic sequences with L_j − m(L_j) → ∞, or along L_j = 2^{j+1}n₀ with m = L/2.
Fix B (recommended; it removes the restriction): add the following lemma, which uses only M106 Steps 7-9 and the side-monotonicity
of f.
  Lemma. For a cube S = L³ with L ∈ [m, 2m), m = 2^k n₀, k ≥ 2, and every integer u ≥ L/2: ν_S(u) ≤ 2.732 q^{2^{k−1}}.
  Proof. By monotonicity of ν, it is enough to take L/2 ≤ u ≤ L. Then S has all sides in [u, 2u], so, as in Step 8,
  d := d_time(u, S) ≤ 2uL³[f(u⁴) − f((2u)⁴)]. Put a = m/2 = 2^{k−1}n₀. Then a ≤ u and 2u ≤ 2L < 8a, so
  f(u⁴) − f((2u)⁴) ≤ f(a⁴) − f((8a)⁴) = Σ_{i=0}^{2} Δ(2^i a)/(16(2^i a)⁴), using Δ(n) = 16n⁴[f(n⁴) − f((2n)⁴)] ≥ 0. With 2uL³ ≤ 2L⁴ < 512a⁴,
  d < 32[Δ(a) + Δ(2a)/16 + Δ(4a)/256] ≤ 32(74/43²)(1 + 1/16 + 1/256) q^{2^{k−1}} = 1.3657 q^{2^{k−1}}.
  As in Step 9, ν_S(u) = (1 − p₀)/p₀ ≤ (1 − P)/P = e^d − 1 ≤ 2d (d ≤ 1.25; for these q, d ≤ .33 already at k = 2).
Then (2.1) holds for every cubic L ≥ 4n₀ and r_F ≤ t ≤ L/2 − r_G, with ε′_L := 2.732 q^{2^{k−1}} → 0 (use L large so that ε′ ≤ 1).
This covers every cubic sequence L_j → ∞, so §4/§5's "every limit point of cubic periodic states" becomes true. The dyadic special
case and the L − m(L) → ∞ condition in §3 can then be dropped.

**2. MINOR: three certified lower bounds are rounded the unsafe way.**
Quotes: "m_* ≥ log(1/.43619)/4 = .2075", "log(1/.49029)/4 = .1782", "z(32,64) ≤ .004279: m_* ≥ log(1/.18400)/32 = .0529".
Exact values (30 digits): 43·.010144 = .436192, which gives m_* = .207418. With the actual bound .0101440608833, q = .4361946 and
m_* = .207417. 43·.011402 = .490286 gives m_* = .1781916. The actual z(32,64) bound is .004279310566, so q = .1840104 (> .18400) and
m_* = .0528989 < .0529. The values .43619 and .18400 also round q down.
Fix: write m_* ≥ .2074 (Dot's input), ≥ .1781 (M137's own), ≥ .0528 (β = 0.6, 0.62). Write q ≤ .43620, ≤ .49029, ≤ .18402.
Apply the same correction in §5.

**3. MINOR: the s = 0 case of the expansion.**
Quote: "Expanding T̂^s = P₀ + R^s". This holds for s ≥ 1 only: T̂^0 = I, while P₀ + R^0 = P₀ + I. s = 0 occurs when t = r_F, which
(3.1) allows and §4 uses at n = 0.
Fix: set R^{(0)} := I − P₀ (norm 1 = e^0). The bound for E₁ only uses ‖R^{(s)}‖ ≤ e^{−m_* s} and keeps the trace norm on T̂^u, so (2.1)
is unchanged.

**4. MINOR: the trace-class justification is a non sequitur.**
Quote: "T^u is trace class for u ≥ 1 since Tr T^L = Z_L < ∞". Tr T^L < ∞ does not imply Tr T < ∞.
Fix: Tr T = Z(1, S) = ∫ T(U, U) dU < ∞, because T ≥ 0 has a continuous kernel on a compact space (Mercer). This is also M106's
hypothesis (T).

**5. MINOR: weak limits and bounded measurable observables.**
Quote: §1 "A local observable F is a bounded measurable function of finitely many links". Weak convergence of measures gives
μ_j(F) → μ(F) only for continuous F, so the limit step in §3 is justified only for continuous cylinder functions as written.
Fix: for a finite link set A, the conditional density of U_A given the rest is ≤ e^{2βN_A}, where N_A is the number of plaquettes
meeting A (each plaquette action lies in [0, 2β]). So every torus marginal on A has Haar density ≤ e^{2βN_A}, uniformly in L.
Approximating F in L¹(Haar^A) by continuous functions then gives μ_j(F) → μ(F) for every bounded measurable local F.
Alternatively, state (3.1) for continuous F and G and extend it by Lusin approximation, using translation invariance for the τ_tG factor.

**6. MINOR: the identification of torus measures with measures on ℤ⁴ is vague.**
Quote: "identified with periodic measures on ℤ⁴ restricted to cylinder sets inside the torus".
Fix: use the periodic pull-back π_L^*E_L on SU(2)^{E(ℤ⁴)} (compact metrizable product space). It is exactly ℤ⁴-translation invariant
and hypercubic invariant, and it agrees with E_L on every cylinder function whose support embeds in the torus.

**7. MINOR: reflection positivity, and T̂_μ ≥ 0.**
Quotes: §3 "reflection positive with respect to time reflections through lattice planes (RP of the Wilson action on even tori,
Osterwalder–Seiler ...)". §4 "a positive self-adjoint contraction (RP + translation invariance)".
Problems:
(a) Site-plane RP gives self-adjointness and the contraction property, but T̂ ≥ 0 also needs RP for reflections between lattice planes.
(b) §3's alternative sequences ("any L_j with L_j/m(L_j) ≥ 1 + δ", and every L under Fix 1B) include odd L, where torus RP is not the
standard statement.
Fix: derive both properties for the limit directly from the transfer representation, for any L. For F of extent [0, r], time
reversal of the slab weights gives K_{ΘF̄} = K_F^†. Then:
  E_L[Θ(F̄)·F] ∝ Tr(K_F^† K_F T^{L−2r}) ≥ 0, and
  E_L[Θ(F̄)·τ₁F] ∝ Tr(K_F^† T K_F T^{L−2r−1}) = Tr(T^{1/2} K_F T^{L−2r−1} K_F^† T^{1/2}) ≥ 0.
Both pass to the limit, giving site RP and ⟨ψ, T̂ψ⟩ ≥ 0. Cite Osterwalder–Seiler 1978 / Seiler LNP 159 for both reflection types
if a citation is preferred.

**8. MINOR (statement-level): H_μ = −log T̂_μ needs ker T̂_μ removed.**
Quote: "H_μ := −log T̂_μ has Ω as a simple ground state (eigenvalue 0) and spec(H_μ) \ {0} ⊂ [m_*, ∞)".
With 𝔄₊ containing non-gauge-invariant observables, ker T̂_μ ≠ {0}. Example: G = (U_ℓ)₁₁ for a spatial link ℓ at time 0. The limit μ
is invariant under local gauge transformations, and a transformation at the site (x, 1) leaves Θ(F̄) untouched, so
⟨[F], T̂[G]⟩ = μ(Θ(F̄) τ₁G) = 0 for all F. Yet ‖[G]‖² = μ(|U₁₁|²) > 0. So −log T̂_μ is not a self-adjoint operator on all of ℋ_μ.
Fix: state the theorem as spec(T̂_μ|Ω^⊥) ⊂ [0, e^{−m_*}], which is what is proved, and define H_μ on ℋ_phys := (ker T̂_μ)^⊥. Or build
ℋ_μ from gauge-invariant observables only (Osterwalder–Seiler's choice) and still restrict to (ker T̂)^⊥, unless triviality of the
kernel is proved. The gap claim is unaffected.

**9. MINOR: what §5 should say.**
- "for every limit point of cubic periodic states": true only after Fix 1B (otherwise use Fix 1A's wording).
- The numbers need Fix 2.
- The "V" label for β = 1/2 at .2075 (corrected: .2074) rests on Dot's z3(1, 2³) ≤ 1.065142317390. B67's two-cube audit says PROVED,
  but M137-final still lists that input as conditional and G1 (Dot's replay scripts not on any branch). Cross-reference B67's audit
  in M137, or keep the label as "V given B67's audit".
- Novelty: infinite-volume clustering plus an OS gap from a uniform finite-volume transfer gap is a standard step. Any novelty lies
  in the explicit β and the constants, not in §§1-4. Before calling β = 1/2 new, check the explicit strong-coupling regimes in the
  literature beyond OS 1978 / Seiler LNP 159. From my recollection (not verified here), candidates include recent explicit-β
  strong-coupling and area-law work for lattice Yang-Mills, e.g. Chatterjee; Adhikari-Cao; Cao-Nissim-Sheffield.

## Bottom line
After Fixes 1-8, B68 proves the following. At β = 1/2 (gap ≥ .2074 on Dot's input as audited in B67, ≥ .1781 on M137's own input)
and at β = 0.6 and 0.62 (gap ≥ .0528), every infinite-volume limit point of cubic periodic SU(2) Wilson states (all such limit points
under Fix 1B) clusters exponentially at rate ≥ m_* in every lattice direction. Its OS transfer operator satisfies
‖T̂_μ|Ω^⊥‖ ≤ e^{−m_*}, with Ω the unique invariant vector. Nothing about β = 1, (B1) or the continuum, as B68 itself says.
