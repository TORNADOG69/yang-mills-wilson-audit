# F5: at weak coupling a unit cell remembers the exterior to depth β^{1/4}, and no deeper in total variation < 1 (Lane F, Dec 28 2026)
Labels V / C / N / GUESS. NOT a gap: single cells only, no rate, nothing at the crossover. Uses F2 (Prop. E, §2). Replaces the F5 half-done note.
SU(2), d = 4, Q_n = [−n,n]⁴, s_p = 1 − Re U_p, f_p = |1 − U_p|, s = f²/2. P_ξ = Wilson measure in Q_n given the exterior ξ. Cells: q(x) = Q_1(x). TV_x(ξ,ξ′) = total variation distance
between the laws, under P_ξ and P_ξ′, of the gauge-invariant functions of the links in q(x). C, c, δ universal, β ≥ β₀.

**Theorem (V).**
(a) Forgetting. If n ≥ β^{1/4}, then for all ξ, ξ′, TV_x(ξ, ξ′) ≤ 1 − δ for at least 80% of the cells x in Q_{n/2}. δ does not depend on β, n, ξ, ξ′.
(b) Memory. For every ε > 0 there is c_ε > 0 such that for 2 ≤ n ≤ c_ε β^{1/4} there are ξ, ξ′ (constant abelian flux θ/n², θ = θ_ε, and flat) with TV_x(ξ, ξ′) ≥ 1 − ε for at least a fraction 1 − ε of the cells in Q_n.
So β^{1/4} (= const·g^{−1/2} lattice units) is the exact order of the depth from which one cell stops resolving every exterior.
(c) U(1), same d (C, sketch): flux c₀/n is remembered to depth ≥ cβ^{1/2}. The exponents 1/4 and 1/2 separate SU(2) from U(1).

## 1. Free-energy lemma (V). It removes the logarithm in F2's Theorem 2
**Lemma 1.** Let S_min be the minimum of S(Q_n) for the data ξ on X_n. For κ, λ ∈ (0,1): E_ξ[e^{(1−κ)βS(Q_n)}] = Z(κβ)/Z(β) ≤ exp((1+λ)βS_min + C_{κλ}n⁴ + Cn³ log β).
Proof. E, V = numbers of interior links and vertices. Upper bound on Z(κβ): the V links (x − e₄, x), x interior, form a forest attached to X_n; by gauge invariance they may be set to 1. For every interior link ℓ in direction i ≤ 3 at height x₄ keep only the
plaquette p(ℓ) joining it to its translate at height x₄ − 1, and bound the other weights by 1. The vertical sides of p(ℓ) are forest links or frozen. Integrating from the top height down, each link gives ∫dU e^{−κβ s(UW)} ≤ C(κβ)^{−3/2}. The number of such links is
E − V − (2n−1)³ (the missing ones are the top vertical links). Lower bound on Z(β): fix the forest links to their values in a minimiser U⁰ (gauge invariance again), and let the other E − V links lie within η = β^{−1/2} of U⁰. Then f_p ≤ f_p⁰ + 4η,
s_p ≤ (1+λ)s_p⁰ + C_λη², and the volume is ≥ (cη³)^{E−V}. The powers β^{−3(E−V)/2} cancel up to β^{C n³}. ∎
Consequences. By Jensen, E_ξ[βS(Q_n)] ≤ (1−κ)^{−1}[(1+λ)βS_min + Cn⁴ + Cn³ log β]. (1.1)
Using Lemma 1 instead of (3.1) in F2 §3, on every Q_r with r ∈ [n/2, n]: with D = (n⁴ + n³ log β)/β, for EVERY ξ,
P_ξ(S(Q_{n/2}) > C(1 + D)) ≤ Ce^{−c(β + n⁴)} and E_ξ S(Q_{n/2}) ≤ C(1 + D). (1.2)
(The union over r costs a factor n, absorbed since τ = 1 + D is allowed; on the exceptional event S ≤ Cn⁴.)

## 2. Proof of (a)
β ≥ β₀, n ≥ β^{1/4}, so log β ≤ Cn and D ≤ Cn⁴/β, 1 ≤ n⁴/β. By (1.2), E_ξ[βS(Q_{n/2})] ≤ Cn⁴. So for a suitable K, at least 90% of the cells x in Q_{n/2} have P_ξ(βS(Q_2(x)) ≤ K) ≥ 3/4 (cells whose Q_2 leaves Q_{n/2} are a small fraction for large n).
Fix such x and condition on the links outside the interior of Q_2(x), on the event βS(X_2(x)) ≤ K. (This event is measurable for the conditioning and has probability ≥ 3/4.) X_2 is a fixed finite simply connected complex, so after a gauge transformation its links are within C(K/β)^{1/2} of 1.
Fix a forest in the interior to 1. The remaining interior links are exp(β^{−1/2}u), u ∈ R^N. For |u| ≤ 1, βS(Q_2) ≤ C(K+1), and the partition function in these variables is ≤ C (Lemma 1's upper bound on a box of fixed size, with a forest also fixing the top vertical links through their
plaquettes; see the remark). Hence the conditional law of u has density ≥ δ₁(K) on {|u| ≤ 1}. Gauge-invariant functions of q(x) are functions of u, so their law under P_ξ is ≥ ¾δ₁ν, ν = the law induced by the uniform u, the same for all ξ. If x is good for ξ and for ξ′ (≥ 80% of cells), TV_x ≤ 1 − ¾δ₁. ∎
Remark (no log at fixed size). Near-flat data: the only non-exponentially-small part of Z comes from S(Q_2) ≤ c, where the tree gauge bounds every link: Σ_e|1−U_e|² ≤ C(S(Q_2) + K/β); so βS ≥ c|u|² − CK there, and the rest contributes ≤ e^{−cβ}. So Z ≤ C(K)β^{−N/2}.

## 3. Proof of (b)
ξ_θ: links of the abelian field b x₁dx₂ σ₃-direction, b = θ/n², so plaquettes in the 12-plane have angle b. Let 0 < θ ≤ ¼.
Slicing inequality. For fixed (x₃,x₄) the boundary of the full 12-square at (x₃,x₄) lies in X_n and is frozen, with holonomy of angle b(2n)² = 4θ. Nonabelian Stokes in that square: Σ_{p in the square} f_p ≥ |1 − e^{4iθ}| ≥ 4θ(1 − θ²) (as 2 sin 2θ ≥ 4θ(1 − 2θ²/3)). With N_p = 4n² plaquettes
per square, Cauchy–Schwarz gives Σ s_p ≥ ½·16θ²(1−θ²)²/(4n²) per square, and more precisely Σ_{p}(f_p − f̄)² = Σf² − N_p f̄², f̄ ≥ b(1−θ²). Summing over the (2n+1)² squares, S(Q_n) ≥ 8θ²(1−2θ²)(1 + 1/(2n))², while the constant field has S ≤ 8θ²(1 + 1/(2n))². So the constant
field is minimal up to a factor 1 + O(θ²), and any U with the same data and S(U) ≤ (1+λ)S_min has Σ_{12-plaquettes}(f_p − f̄_{sq})² ≤ C(λ + θ²)θ². Therefore all but a fraction C(λ+θ²) of the 12-plaquettes have f_p ≥ b/2. (3.1)
Measure. By Lemma 1 with small κ, λ and Markov: P_ξ(βS(Q_n) > (1+C(κ+λ))βS_min + C_{κλ}(n⁴ + n³ log β)·ε^{−1}) ≤ ε/4. For n ≤ c_εβ^{1/4} we have n⁴ + n³ log β ≤ c′βθ² with c′ as small as we like (if n ≤ log β, n³ log β ≤ (log β)⁴ ≪ β). So with probability ≥ 1 − ε/4, (3.1) holds with
λ, θ small depending on ε. For flat ξ′, S_min = 0 and (1.1) gives E Σβs_p ≤ C(n⁴ + n³ log β).
Test event at a cell x: A_x = {f_p ≥ b/2 for a fixed 12-plaquette p of q(x)}, i.e. βs_p ≥ βθ²/(8n⁴). Under ξ_θ, averaged over cells, P(A_x^c) ≤ ε/4 + C(λ+θ²). Under ξ′, averaged over cells, P(A_x) ≤ C(1 + (log β)/n)·8n⁴/(βθ²) = C(n⁴ + n³log β)/(βθ²) ≤ Cc′. Markov over cells gives (b). ∎

## 4. (c) for U(1) (C, sketch)
With b = c₀/n and n ≤ cβ^{1/2}, βS_min ≥ cβc₀²n² ≫ n⁴ + n³log β, so configurations are again near-minimal, and F2 §6′(a) (monopole count, Cauchy–Schwarz defect) shows that most 12-plaquettes keep |f_p| ≥ b/2, i.e. βs_p ≥ cβc₀²/n² ≫ 1. So U(1) remembers to depth cβ^{1/2}.

## 5. What it says about the other pieces
- M155 (GI-SM), B72 and any criterion with a supremum over exteriors: at weak coupling the box must have depth ≥ cβ^{1/4}, and from that depth on a single cell passes a Doeblin condition with a constant independent of β. Before this nothing uniform over exteriors was known below strong coupling (as far as this board goes).
- It does not iterate. For the set Q_m the same argument gives overlap e^{−Cm⁴}; a contraction across shells needs the overlap of whole shells, i.e. control of all low modes at once. That is the RG statement TV on Q_m ≤ C√β(m/n)² for n ≫ β^{1/4}m, still open. In that range n⁴ ≫ β, the fluctuation action exceeds the classical one and F2-type energy bounds no longer see the exterior.
- Depth β^{1/4} is far below the physical scale e^{cβ}. Nothing here is a mass.
