# F5: at weak coupling a typical unit cell can resolve the exterior up to depth of order β^{1/4}, and not with near certainty beyond (Lane F, Dec 28 2026)
Review: REVIEW-F3-F5.md (fresh hostile referee: both halves HOLD, one ε-slip and several wordings fixed here; the log-free form of Lemma 1 is the referee's).
Labels V / C / N / GUESS. NOT a gap: typical single cells only, no rate, nothing at the crossover. Closest prior work: Yates 2026 (see F2 §9). Uses F2 (Prop. E, §2). Replaces the F5 half-done note.
SU(2), d = 4, Q_n = [−n,n]⁴, s_p = 1 − Re U_p, f_p = |1 − U_p|, s = f²/2. P_ξ = Wilson measure in Q_n given the exterior ξ. Cells: q(x) = Q_1(x). TV_x(ξ,ξ′) = total variation distance
between the laws, under P_ξ and P_ξ′, of the gauge-invariant functions of the links in q(x). C, c, δ universal, β ≥ β₀.

**Theorem (V).**
(a) Forgetting. If n ≥ β^{1/4}, then for all ξ, ξ′, TV_x(ξ, ξ′) ≤ 1 − δ for at least 80% of the cells x in Q_{n/2}. δ does not depend on β, n, ξ, ξ′; the good cells may. Nothing is proved from above for a prescribed cell such as the centre.
(b) Memory. For every ε > 0 there is c_ε > 0 such that for 2 ≤ n ≤ c_ε β^{1/4} there are ξ, ξ′ (constant abelian flux θ/n², θ = θ_ε, and flat) with TV_x(ξ, ξ′) ≥ 1 − ε for at least a fraction 1 − ε of the cells Q_1(x) ⊂ Q_n.
(b′) At the centre: for small ε and 2 ≤ m ≤ c_εβ^{1/4}/2, sup_{ξ,ξ′} TV_0 ≥ 1 − ε in Q_m. (Some good x in (b) has Q_{⌊n/2⌋}(x) ⊂ Q_n; the two laws at x are mixtures over the links of X(x), and TV is jointly convex.)
So β^{1/4} (= const·g^{−1/2} lattice units) is the order of the depth from which a typical cell stops telling two exteriors apart with near certainty. TV ≤ ½ at depth Cβ^{1/4} is not shown.
(c) U(1), same d (C, sketch): flux c₀/n is remembered to depth ≥ cβ^{1/2}. The exponents 1/4 and 1/2 separate SU(2) from U(1).

## 1. Free-energy lemma (V). It replaces L = log(2+β)/β by 1/β in F2's Theorem 2
**Lemma 1.** Let S_min be the minimum of S(Q_n) for the data ξ on X_n. For κ, λ ∈ (0,1), β ≥ 1, every n and ξ: E_ξ[e^{(1−κ)βS(Q_n)}] = Z(κβ)/Z(β) ≤ exp((1+λ)βS_min + C_{κλ}n⁴).
Proof. E, V = numbers of interior links and vertices; E − V = (6n+1)(2n−1)³. Upper bound on Z(κβ): the V links (x − e₄, x), x interior, form a forest attached to X_n; by gauge invariance set them to 1. First the (2n−1)³ top vertical links (x, x+e₄), x₄ = n−1: keep the plaquette with corners
x−e₁, x, x+e₄, x−e₁+e₄ and integrate in decreasing x₁; each integration gives ∫dU e^{−κβ s(UW)} ≤ C(κβ)^{−3/2} for any W. Then every interior link in direction i ≤ 3, from the top height down, with the plaquette joining it to its translate one step lower (vertical sides are forest links or frozen).
All other weights are ≤ 1. That is exactly E − V factors. Lower bound on Z(β): fix the forest links to their values in a minimiser U⁰, let the other E − V links lie within η = β^{−1/2} of U⁰. Then f_p ≤ f_p⁰ + 4η, s_p ≤ (1+λ)s_p⁰ + C_λη², volume ≥ (cη³)^{E−V}. The powers of β cancel. ∎
Consequences. E_ξ[βS(Q_n)] ≤ (1−κ)^{−1}[(1+λ)βS_min + Cn⁴]. (1.1) In F2 §3, on every Q_r, r ∈ [n/2, n], with 𝒟 = n⁴/β, for EVERY ξ:
P_ξ(S(Q_{n/2}) > C(1 + 𝒟)) ≤ Ce^{−c(β + n⁴)} and E_ξ S(Q_{n/2}) ≤ C(1 + 𝒟). (1.2) (Union over r and the exceptional event S ≤ Cn⁴ are absorbed.) Check (N): n = 2, flat: βE S = 534 to 525 for β = 10 to 10⁵, equipartition 526.5.

## 2. Proof of (a)
β ≥ β₀, n ≥ β^{1/4}, so 1 ≤ n⁴/β. By (1.2), E_ξ[βS(Q_{n/2})] ≤ Cn⁴. So for a suitable K, at least 90% of the cells x in Q_{n/2} have P_ξ(βS(Q_2(x)) ≤ K) ≥ 3/4 (cells whose Q_2 leaves Q_{n/2} are a small fraction for large n).
Fix such x and condition on the links outside the interior of Q_2(x), on the event βS(X_2(x)) ≤ K. (This event is measurable for the conditioning and has probability ≥ 3/4.) X_2 is a fixed finite simply connected complex, so after a gauge transformation its links are within C(K/β)^{1/2} of 1.
Fix a forest in the interior to 1. The remaining interior links are exp(β^{−1/2}u), u ∈ R^N. For |u| ≤ 1, βS(Q_2) ≤ C(K+1), and the partition function in these variables is ≤ C (upper bound of Lemma 1, box of fixed size). Hence the conditional law of u has density ≥ δ₁(K) on {|u| ≤ 1}. Gauge-invariant functions of q(x) are functions of u, so their law under P_ξ is ≥ ¾δ₁ν, ν = the law induced by the uniform u, the same for all ξ. If x is good for ξ and for ξ′ (≥ 80% of cells), TV_x ≤ 1 − ¾δ₁. ∎

## 3. Proof of (b)
ξ_θ: links of the abelian field b x₁dx₂ σ₃-direction, b = θ/n², so plaquettes in the 12-plane have angle b. Let 0 < θ ≤ ¼.
Slicing inequality. For fixed (x₃,x₄) the boundary of the full 12-square at (x₃,x₄) lies in X_n and is frozen, with holonomy of angle b(2n)² = 4θ. Nonabelian Stokes in that square: Σ_{p in the square} f_p ≥ |1 − e^{4iθ}| ≥ 4θ(1 − θ²) (as 2 sin 2θ ≥ 4θ(1 − 2θ²/3)). With N_p = 4n² plaquettes
per square, Cauchy–Schwarz gives Σ s_p ≥ ½·16θ²(1−θ²)²/(4n²) per square, and more precisely Σ_{p}(f_p − f̄)² = Σf² − N_p f̄², f̄ ≥ b(1−θ²). Summing over the (2n+1)² squares, S(Q_n) ≥ 8θ²(1−2θ²)(1 + 1/(2n))², while the constant field has S ≤ 8θ²(1 + 1/(2n))². So the constant
field is minimal up to a factor 1 + O(θ²), and any U with the same data and S(U) ≤ (1+λ)S_min has Σ_{12-plaquettes}(f_p − f̄_{sq})² ≤ C(λ + θ²)θ². Therefore all but a fraction C(λ+θ²) of the 12-plaquettes have f_p ≥ b/2. (3.1)
Measure. Constants in the order ε → λ′, θ (with C(λ′+θ²) ≤ ε²/16) → κ, λ → C_{κλ} → c′ → c_ε. By Lemma 1 and Markov, for n ≤ c_εβ^{1/4} (so n⁴ ≤ c′βθ²), S(Q_n) ≤ (1+λ′)S_min off probability ε²/16 under ξ_θ, and then (3.1) holds. For flat ξ′, S_min = 0 and E Σβs_p ≤ Cn⁴.
Test event at a cell x: A_x = {f_p ≥ b/2 for a fixed 12-plaquette p of q(x)}, i.e. βs_p ≥ βθ²/(8n⁴). Averaged over cells, P_{ξ_θ}(A_x^c) ≤ ε²/8, and P_{ξ′}(A_x) ≤ Cn⁴/(βθ²) ≤ Cc′ ≤ ε²/8. Markov over cells: all but a fraction ε of the cells have both failure probabilities ≤ ε/2 (constants adjusted). ∎
Check (N, n = 2, θ = ¼): P(f_p ≥ b/2) under flux/flat = .974/.567, 1.0000/.0002, 1.0000/.0000 at β = 10³, 10⁴, 10⁵.

## 4. (c) for U(1) (C, sketch)
With b = c₀/n and n ≤ cβ^{1/2}, βS_min ≥ cβc₀²n² ≫ n⁴, so configurations are again near-minimal, and F2 §6′(a), applied to near-minimisers with θ, c₀, λ small depending on ε (monopole count, Cauchy–Schwarz defect) shows that most 12-plaquettes keep |f_p| ≥ b/2, i.e. βs_p ≥ cβc₀²/n² ≫ 1. So U(1) remembers to depth cβ^{1/2}.

## 5. What it says about the other pieces
- Any criterion that asks TV ≤ 1 − ε for an interior cell uniformly in the exterior (M155 (GI-SM), B72) needs boxes of depth ≥ c_εβ^{1/4} at weak coupling (b′). In the other direction, from that depth on, for any two exteriors most cells do overlap by a universal δ. For a prescribed cell the upper bound is open, so (a) does not feed those criteria yet.
- It does not iterate. For Q_m the overlap one gets is of order e^{−Cm⁴} (C); a contraction across shells needs whole shells, i.e. all low modes at once. That is the statement TV on Q_m ≤ C√β(m/n)² for n ≫ β^{1/4}m, still open. There n⁴ ≫ β: the fluctuation action exceeds the classical one and energy bounds no longer see the exterior.
- Depth β^{1/4} is far below the physical scale e^{cβ}. Nothing here is a mass.

## 6. Two pieces tried and blocked (C)
- A prescribed cell, upper bound. Running F2's recursion with noise r⁴/β at scale r and decay exponent α gives E βS(Q_2(0)) ≤ C min_n(βn^{−α} + n^{4−α}); α > 0 only is proved. Even with the natural α = 4 every scale contributes O(1) to the energy at the centre, so the bound is C log β at depth β^{1/4} and the overlap β^{−C},
  not a universal δ. Removing the log needs orthogonality between scales, i.e. a covariance estimate, not an energy bound.
- TV on Q_m ≤ C√β(m/n)² for n ≫ β^{1/4}m. For n ≤ β^{1/4}m the right side is ≥ 1, so the statement is empty exactly where F2's energy method works; where it has content, n⁴/β ≥ m⁴ and the interior law is governed by fluctuations. A proof needs power-law covariance bounds for gauge-invariant observables, uniform
  in the exterior, i.e. a renormalisation-group input no source on this board supplies (X75). It would still carry no gap: Maxwell with bounded exteriors satisfies it.
