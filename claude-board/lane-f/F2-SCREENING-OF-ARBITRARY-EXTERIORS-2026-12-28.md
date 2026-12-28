# F2: universal interior action bound for SU(2) in d = 4, for every exterior field (Lane F, Dec 28 2026)
Review: REVIEW-F1-F2.md (fresh hostile referee: theorems HOLD; the d = 5 claim, the U(1) table and several wordings FAILED and are corrected here).

Labels: V proved here, C cited/argued, N numerical, GUESS. NOT a mass gap and not a step inside the crossover window; what it
does and does not give is in §7. Constants C, c, K, α are universal (independent of box, exterior, β) and are not computed.

Notation. SU(2) = unit quaternions in ℍ = R⁴, |·| the norm of ℍ. s_p = 1 − Re U_p = ½|1 − U_p|², f_p = |1 − U_p|. S(R) = Σ_{p ⊂ R} s_p.
Q_r = [−r, r]⁴ ∩ Z⁴ as a cubical complex, X_r = its boundary (a 3-complex, all links and plaquettes lying in the faces). "Exterior" =
every link not interior to Q_n; X_n's links are frozen.

## 1. Statements
(Update, F5 Lemma 1: L = log(2+β)/β can be replaced by 1/β everywhere below, so the critical depth is β^{1/4}. Prior work: §9; the method of §5 and three-dimensional versions of Theorems 1 and 2 were posted by B. Yates on Dec 22 2026.)
**Theorem 1 (minimisers).** Let U minimise the Wilson action in Q_n among configurations with the given links on X_n. Then
S(Q_m) ≤ C (m/n)^α for all 1 ≤ m ≤ n/2, for EVERY boundary configuration. In particular S(Q_{n/2}) ≤ C and s_p ≤ C n^{−α} at the centre.

**Theorem 2 (the conditional Wilson measure).** Let β ≥ 1, L = log(2 + β)/β, τ > 0. For every n and EVERY exterior configuration ξ,
P( S(Q_m) > C[(m/n)^α + τ + n⁴L] for some 1 ≤ m ≤ n/2 | ξ ) ≤ C n e^{−cβτ}, and
P( S(Q_{n/2}) > C(1 + n⁴L) | ξ ) ≤ C e^{−c(β + n⁴ log(2+β))}.
So from depth n* ~ (β/log β)^{1/4} on, the mean action density is ≤ C log β/β whatever the exterior (equilibrium up to the log).

**Prop. 3 (U(1) fails).** For U(1), d = 4, there are boundary data (flux b = c₀/n per plaquette, n ≥ n₀(c₀)) for which every minimiser has interior action ≥ c c₀² n² → ∞.
So the statement passes the Maxwell and compact-U(1)₄ parts of M157's filter. It does NOT separate SU(2)₄ from SU(2)₅ (§6′(b)): there the same construction screens too, up to power counting n^{d−4} and a log.

Everything rests on one filling estimate.

**Prop. E (filling).** For every r ≥ 1 and every configuration a on X_r, with M = S(X_r), there is U on Q_r with U = a on X_r and
S(Q_r; U) ≤ C min{ rM, 1 + (rM)^{3/4} }.
(For U(1) in d = 4 the exponent 3/4 is false: constant flux needs exponent 1.)

## 2. Prop. E ⇒ Theorem 1
Let U be a minimiser and E(r) = S(Q_r). For r ≤ n the restriction to Q_r minimises for its own data on X_r (replace the inside), and
S(X_r) ≤ E(r) − E(r−1) =: D_r, since plaquettes in X_r lie in Q_r and not in Q_{r−1}. So E(r) ≤ C₀(1 + (rD_r)^{3/4}).
(i) E(n/2) ≤ C. If E(n/2) > 2C₀ then for r ∈ [n/2, n], E(r) ≥ 2C₀ gives rD_r ≥ (E(r)/2C₀)^{4/3}, so E(r−1) ≤ E(r) − (c/n)E(r)^{4/3}.
With y = E^{−1/3}: y(r−1) ≥ y(r)(1 − (c/n)E(r)^{1/3})^{−1/3} ≥ y(r) + c/(3n) (the bracket is positive because E(r−1) ≥ 0; if E(r−1) = 0 we
are done). Summing n/2 steps, E(n/2) ≤ (6/c)³. No information on E(n) is used.
(ii) For r ≤ n/2, E(r) ≤ C₁ (take C₁ ≥ C₀, C₂ ≥ 1): if rD_r ≤ 1 then E(r) ≤ C₀ rD_r, else E(r) ≤ C₁ ≤ C₁ rD_r. So E(r−1) ≤ (1 − 1/(C₂r))E(r), and the product gives
E(m) ≤ C(m/n)^α, α = 1/C₂. ∎

## 3. Prop. E ⇒ Theorem 2
Fix r ≤ n and condition on all links outside the interior of Q_r. Let S_min be the minimal action of Q_r for the data on X_r. Moving every
interior link of a minimiser by at most η = β^{−1/2} changes f_p by at most 4η, so s_p ≤ 2s_p⁰ + 16η², and the set of such configurations has
Haar measure ≥ (cη³)^{#links}. Hence Z_r(β) ≥ exp(−2βS_min − C r⁴ log(2+β)). As Z_r(β/2) ≤ 1,
E[e^{βS(Q_r)/2} | X_r data] = Z_r(β/2)/Z_r(β) ≤ exp(2βS_min + C r⁴ log(2+β)), so
P( S(Q_r) > 4S_min + 2C r⁴L + τ | · ) ≤ e^{−βτ/2}. (3.1)
Union over r ≤ n: off an event of probability ≤ n e^{−βτ/2}, S(Q_r) ≤ C(min{rD_r, 1 + (rD_r)^{3/4}} + Δ), Δ = n⁴L + τ, for all r, D_r as in §2
(now random). Case Δ ≤ 1: §2(i) gives S(Q_{n/2}) ≤ C, and for r ≤ n/2, S(Q_r) ≤ C₂ rD_r + CΔ, so Y = S(Q_r) − CΔ satisfies
Y_{r−1} ≤ (1 − 1/(C₂r))Y_r when Y_r > 0, giving S(Q_m) ≤ C(m/n)^α + CΔ. Case Δ > 1: §2(i) with 1 replaced by 1 + Δ gives, if
S(Q_{n/2}) > 2C₀(1 + Δ), the same differential inequality, hence S(Q_{n/2}) ≤ max(2C₀(1+Δ), C). For the second bound take
τ = 1 + n⁴L in (3.1) (τ > 1 is allowed): failure ≤ n e^{−(β + n⁴ log(2+β))/2} ≤ C e^{−c(…)}. ∎

## 4. Proof of Prop. E, step 1: averaged frames on small-curvature balls
Charts. If ρ ≤ c₁r, a ball of radius ρ in X_r meets only faces {σ_i x_i = r}, i ∈ J, through one corner, and there X_r coincides with
{max_{i∈J} σ_i x_i = r}. Projection along Σ_{i∈J}σ_i e_i maps the vertices bijectively onto a lattice ≅ Z³, linearly on each face, with
universal bi-Lipschitz constants. "Ball", "segment" are taken in this chart (convex); S(KB) is the action in the K-fold ball.

**Lemma 1.** There are ε₀, K, C: if λ ≤ c₁r, B = B(x₀, λ), λS(KB) ≤ ε₀, there is h: B → SU(2) such that, with a^h(xy) = h(x)a(xy)h(y)^{−1} and
δ_e = |1 − a^h(e)|, one has δ_{xy} ≤ C Σ_{p ⊂ KB} f_p (1 + |x − p|)^{−2}. Consequently ‖δ‖_{ℓ⁶(B)} ≤ C S(KB)^{1/2} and
λ Σ_{e⊂B} δ_e⁴ ≤ C(λS(KB))².
Proof. Paths: fix N = ⌈Kλ⌉ and a rounding R of the chart R³ to vertices; γ(x, z) visits R(x + (j/N)(z − x)), j = 0..N, consecutive points being joined
by a path c(u, v) depending only on (u, v), length ≤ K. For a loop filled by plaquettes, |1 − holonomy| ≤ Σ f_p (nonabelian Stokes).
(a) If y is a neighbour of x, the loop x→z→y→x is a ladder with rungs of length ≤ K, filled by plaquettes within K of the segment [x, z]; steps at which neither rounded point changes are trivial, and a segment has O(1) changes near any p, so each p is used O(1) times.
The number of z ∈ B with p within K of [x, z] is ≤ Cλ³(1 + |x − p|)^{−2} (a cone). So the average over z ∈ B of |1 − hol(x,y,z)| is
≤ C Σ_p f_p(1 + |x−p|)^{−2}.
(b) Let T(x; z, z′) be the loop γ(x,z)γ(z,z′)γ(x,z′)^{−1}. With w_0..w_N the vertices of γ(z,z′), T is a product of the ladders (x; w_i, w_{i+1}). At
time j the two rounded points agree unless x + (j/N)(w_i − x) lies within Cj/N of the discontinuity set of R (locally finitely many planes).
For fixed p and j the number of w with |x + (j/N)(w−x) − p| ≤ K and that property is ≤ C(N/j)² (points of a lattice of spacing j/N in a slab
of thickness Cj/N and bounded area), and it is 0 unless j ≥ c|x−p| − K; j = 0 contributes nothing beyond a bounded neighbourhood of x (count
≤ C N², put j = 1). For (z,z′) uniform in B², P(w_i = w) ≤ Cλ^{−3}. So the average of |1 − hol T| is at most
Σ_p f_p · N · Cλ^{−3} · Σ_{j ≥ c|x−p|−K, j≥1} C(N/j)² ≤ C Σ_{p⊂KB} f_p/(1 + |x−p|) ≤ C(λS(KB))^{1/2} by Cauchy–Schwarz (three dimensions).
(c) Put n_z(x) = a(γ(x₀,z))a(γ(x,z))^{−1} and m(x) = average of n_z(x) over z ∈ B, a quaternion. |n_z − n_{z′}| ≤ |1 − hol T(x;z,z′)| + |1 − hol T(x₀;z,z′)|,
so if ε₀ is small, some z′ has |m(x) − n_{z′}(x)| ≤ 1/4, hence |m| ≥ 3/4 and h = m/|m| is in SU(2). By (a),
|h(x)a(xy) − h(y)| ≤ 3|m(x)a(xy) − m(y)| ≤ C Σ_p f_p(1+|x−p|)^{−2}. The ℓ⁶ bound is the discrete Hardy–Littlewood–Sobolev inequality
(order 1 in dimension 3, ℓ² → ℓ⁶); Hölder on ≤ Cλ³ links gives the last claim. ∎
Discrete Morrey (3 < 6): if g on B has |g(x) − g(y)| ≤ ζ_{xy}, then osc_B g ≤ Cλ^{1/2}‖ζ‖_{ℓ⁶}. (4.1)
For two such frames h, h′ on overlapping balls of comparable size, g = h h′^{−1} has |g(x) − g(y)| ≤ δ + δ′, so osc g ≤ Cε₀^{1/2}.

## 5. Step 2: a global gauge bounded at a variable scale. This is where SU(2) and d = 4 enter
Scale function. Let 0 < ε ≤ ε₀ (fixed below), K₁ ≥ 8K (constants are fixed in the order K, K₁, K₂, c₁, δ, then ε = δ² ≤ ε₀/8). λ₀(y) = the largest dyadic λ ≤ c₁r with λS(B(y, K₁λ)) ≤ ε, and λ₀(y) = 1 if there is none.
ρ(x) = min_y [λ₀(y) + |x − y|/K₂], K₂ large. Then 1 ≤ ρ ≤ c₁r, ρ is 1/K₂-Lipschitz, and where ρ(x) > 1, ρS(B(x, K₁ρ)) ≤ ε (ρ(x) > 1 forces λ₀(x) ≥ 2 to be a
genuine scale, the left side is increasing in λ, and ρ ≤ λ₀). Every x with ρ(x) < 8 is a centre of the cover below. For r < 1/c₁ Prop. E's first bound is trivial.
Counting. Σ_x ρ(x)^{−3} ≤ C(1 + ε^{−3/4}(rM)^{3/4}). (5.1)
Proof. If the minimising y has λ₀(y) maximal (≥ c₁r/2), ρ(x) ≥ cr and these x contribute ≤ C. Otherwise λ₀(y) ≤ ρ and 2λ₀(y)S(B(y, 2K₁λ₀(y))) > ε, so
2ρS(B(x, K₃ρ)) > ε, i.e. ρ(x)^{−4} ≤ (C/ε)·𝑀s(x), 𝑀s the Hardy–Littlewood maximal function of the plaquette density s on X_r. 𝑀 is weak (1,1), so by
Kolmogorov's inequality Σ_x (𝑀s)^{3/4} ≤ C|X_r|^{1/4}‖s‖₁^{3/4} ≤ C r^{3/4}M^{3/4}. ∎
Cover. Take a maximal family of disjoint balls B(x_i, ρ_i/8), ρ_i = ρ(x_i). Then the B(x_i, ρ_i/2) cover X_r, the B(x_i, 8ρ_i) overlap at most K times with
comparable radii (Lipschitz), and #{i} ≤ C Σ_x ρ^{−3}. Let η_i(x) = ζ(|x−x_i|/ρ_i), ζ = 1 on [0, ½], 0 on [1, ∞), Lipschitz. Call i bad if ρ_i = 1 and the
curvature condition fails there; then η_i is supported on the single vertex x_i and h_i(x_i) := 1. Otherwise h_i is the frame of Lemma 1 on B(x_i, 8ρ_i).
Generic section. Let v_i be independent and uniform in the unit ball of ℍ, ψ(x) = Σ_i η_i(x) h_i(x)^{−1} v_i ∈ ℍ.

**Lemma 2.** For suitable universal δ and ε = δ², there is a choice of (v_i) with |ψ(x)| ≥ δ at every vertex.
Proof. Let A_j = {|ψ(x)| < δ for some x ∈ B(x_j, ρ_j/2)}. At any x some η_i(x) = 1, so given the other v's, P(|ψ(x)| < t) ≤ t⁴ (volume in ℍ = R⁴).
If ρ_j ≤ 1/δ, there are ≤ Cδ^{−3} vertices, so P(A_j) ≤ Cδ. If ρ_j > 1/δ, all i touching the ball are good with comparable ρ_i; take a net of ≤ Cδ^{−3}
points at spacing δρ_j. In the frame h_j, ψ varies by ≤ Cδ over the spacing because of the η_i and by ≤ Cε^{1/2} = Cδ because of the transition functions h_j h_i^{−1}
(4.1). So A_j forces |ψ| < C₂δ at a net point, P(A_j) ≤ Cδ^{−3}(C₂δ)⁴ = C₃δ. A_j depends on boundedly many v_i, so the Lovász local lemma applies once δ is small. ∎
**Where the group enters:** ψ takes values in R^k, k = dim ℍ = 4. A zero-free section needs k > d − 1; averaging over the v_i instead gives E ρ|A|⁴ ≤ Cρ^{−3}(1 + log ρ) for k = 4 in any d, and a power loss for k < 4 (U(1): k = 2).
So the real threshold is k ≥ 4 (no monopoles), and d = 4 only removes the log here (it is also used in Lemma 1: HLS and Morrey on a 3-dimensional slice).
Global gauge. g = ψ/|ψ| ∈ SU(2), h = g^{−1}: |1 − a^h(xy)| = |g(x) − a(xy)g(y)| ≤ (2/δ)|ψ(x) − a(xy)ψ(y)| ≤ C(1/ρ(x) + Σ_{i good, x,y∈B_i} δ^i_{xy}). (A bad i has
η_i ≠ 0 at one vertex only; there ρ = 1 and 1/ρ covers it.) Write a^h(e) = exp A_e, |A_e| ≤ π. By Lemma 1, (5.1) and xy ≤ x² + y²,
J := Σ_e (ρ^{−1}|A_e|² + ρ|A_e|⁴) + Σ_{p⊂X_r} ρ s_p ≤ C Σ_x ρ^{−3} + CΣ_i(1 + ε²) ≤ C(1 + (rM)^{3/4}). (5.2)

## 6. Step 3: filling, and the small case
Let W be the lowest-order cubical Whitney 1-form on X_r with ∫_e W = A_e; |W| ≤ C max|A_e|, |dW| ≤ C max|(dA)_p| on each cell, and |(dA)_p| ≤ f_p + C max|A_e|².
Let P: {r/2 ≤ |x|_∞ ≤ r} → X_r, P(x) = r x/|x|_∞, B = χ P*W, χ(x) = ζ((r − |x|_∞)/ρ(Px)) (0 for |x|_∞ < r/2), U(e) = exp ∫_e B. On X_r, U = a^h. For a plaquette,
|1 − U_p| ≤ |∮_p B| + C(Σ_{e⊂p}|∫_e B|)² ≤ C max(|dχ||W| + |dW| + |W|²) over the cells near P(p), and |dχ| ≤ C/ρ. Each cell of X_r is seen by boundedly many plaquettes
at each depth t, and only for t ≤ ρ + C. So S(Q_r; U) ≤ C Σ_cells ρ(ρ^{−2}|A|² + |A|⁴ + f²) ≤ CJ. Undo the gauge h, extended by 1 to interior vertices.
This is the bound 1 + (rM)^{3/4}. (Interior vertices are free, so no winding condition on h appears.)
Small case rM ≤ ε₁. Then S ≤ C rM: use the scaled image of a fixed finite cover of ∂[−1,1]⁴ by chart balls of radius ρ₀ = c₁r with simply connected nerve, frames h_i.
By (4.1) the transitions are constant up to Cη, η = (rM)^{1/2}; the constants form a cocycle up to Cη, so they are c_j c_i^{−1} + O(η). With a partition of unity,
ψ = Σ η_i h_i^{−1}c_i has |ψ| ≥ ½ and |ψ(x) − a(xy)ψ(y)| ≤ C(η/ρ₀ + Σδ^i_{xy}); Lemma 1 gives ρ₀^{−1}Σ|A|² + ρ₀Σ|A|⁴ ≤ Cη². For the finitely many r < 1/c₁, use a tree
gauge. For ε₁ ≤ rM ≤ 1 the first bound suffices. ∎

## 6′. Proof of Prop. 3, and d = 5
(a) U(1), d = 4, n ≥ n₀(c₀). Boundary: links of θ = b x₁dx₂, b = c₀/n, c₀ small. Filling by the same field costs ≤ ½b²·16n⁴(1+o(1)) ≈ 8c₀²n²; so a minimiser has S ≤ Cc₀²n².
Plaquette angles in (−π, π]; a cube with nonzero monopole charge has a plaquette with angle ≥ π/3, so there are ≤ CS ≤ Cc₀²n² charged cubes. Let Φ(x₃,x₄) be the sum of the
12-plaquette angles over the full 12-square at (x₃,x₄). On x₃ = ±n it is 4bn² = 4c₀n. Moving x₃ by one changes Φ by 2π·(charge in between), the side plaquettes at
x₁, x₂ = ±n being flat in the 13, 23 planes. So Φ < (1−θ)4c₀n at some x₃ needs ≥ cθc₀n charged cubes in that x₄-slice; this happens for ≤ Cc₀n/θ slices, a fraction Cc₀/θ. For the other
slices Φ ≥ (1−θ)4c₀n for all x₃. If the inner region |x_i| ≤ n/2 carried less than half its share Φ/4 of the flux for half of its (x₃,x₄), Cauchy–Schwarz on inner and outer
parts of each square would push the total quadratic action above (1 + c′)·½b²·16n⁴, against minimality once θ and then c₀ are small. (Replacing 1 − cos f by f²/2 on |f| ≤ κ costs a factor 1 − O(κ²);
plaquettes with |f| > κ number ≤ Cc₀²n²/κ² over ~4n² squares, so they carry O(c₀²/κ²) flux per square on average; by Markov, discard the few squares with more.) So the inner action is ≥ c c₀² n² → ∞. ∎
(b) SU(2), d = 5. Among connections smooth inside, the static self-dual abelian field B(x₁dx₂ + x₃dx₄)σ/2 is an absolute minimiser for every B (calibration by tr F∧F on slices) (V). On the lattice it is not: point defects that absorb
instanton charge are allowed and cost no more than their layer, so §§5–6 give a filling of cost ≤ C n⁴B^{3/2}(1 + log 1/B) ≪ B²n⁵ once n√B ≫ log(1/B) (referee, V for this field). Numerics agree (review/screen5.c, side 12, B = .8: inner 7490 → 20.3; B = .4: 1949 → 210).
My first version used (b) as evidence that d = 4 matters. That was wrong. ∎

## 7. What it gives and what it does not
- For the actual conditional Wilson measure at large β it bounds S(Q_{n/2}) uniformly over ALL exteriors by C(1 + n⁴L); the earlier uniform bound was the trivial Cn⁴. So in "sup over all boundary configurations" criteria (M155 (GI-SM), B72) and
  in one RG step, an extreme exterior cannot force a large interior field beyond depth ~ n*.
- It bounds the action only. It says nothing about the DIFFERENCE of the interior laws for two exteriors, which is what Dobrushin–Shlosman-type criteria use.
- It is a concrete group-dependent input: U(1)₄ has a conserved flux with continuous values that carries exterior data inwards at small field; SU(2) has none.
- It is NOT exponential forgetting. Below the bound the field is a small perturbation, and at tree level a small non-abelian field remembers the exterior by a power law, like Maxwell. The mass must come from
  fluctuations. Probably (GUESS) SU(2) theories with conformal matter (X76's F5) share it, so it cannot be a sufficient input for m* > 0.
- At β ~ 1–2.5 the constants make it empty. The crossover is untouched.
- Constants: universal but not computed; α is the inverse of the linear filling constant (the expected true rate is 4, GUESS).

## 8. Numerics (N, f2/screen.c, f2/review/u1start.c; out_*.txt). Box side 2n = 16, constant 12-flux B frozen on the boundary
Free action (frozen plaquettes excluded) / inner-half action; local minimisation, so upper bounds on the minimum. U(1): best of three starts (constant field, links 1, random).
| B | constant field | SU(2) | U(1) |
|---|---|---|---|
| .05 | 72.0 / 6.48 | 70.9 / 4.44 | 72.0 / 6.48 |
| .1 | 288 / 25.9 | 234 / 3.27 | 288 / 25.9 |
| .2 | 1148 / 103 | 674 / 2.5 | 1148 / 103 |
| .4 | 4547 / 409 | 1780 / .50 | 4026 / 44.6 |
| .8 | 17470 / 1572 | 4253 / .54 | 6485 / .63 |
SU(2)'s inner action stays below 5 for this flux (self-dual flux: 16.0 at B = .2, 4.9 at .4; side 12: 17.7, 10.6). U(1) keeps the full field up to B = .2 and screens only once lattice monopoles are affordable (B ≥ .4), as Prop. 3 leaves open.
Referee: for random and Haar-random boundaries, sides 8 to 16, action/(1 + (rM)^{3/4}) stays between 2.0 and 4.5.

## 9. Related work
Harmonic-map analogue: interior energy of minimisers bounded independently of boundary data for simply connected targets (Hardt–Kinderlehrer–Lin, AIHPC 5, 1988; Hardt–Lin). Controlled global
SU(2) gauges and extensions in four dimensions, with exponential dependence on the energy: Petrache–Rivière, arXiv 1302.5659. 
**Closest and earlier: Brandon Yates, Zenodo preprints of Dec 22 2026 (abstracts read on an index page, papers not opened, proofs unchecked by us).** "Action-minimizing SU(2) lattice gauge fields on ℤ³ are flat" (10.5281/zenodo.25556470): minimisers in a cube of half-side L have central |1−W| ≤ CL^{−2} for any boundary links, by averaging
local gauges with independent random rotations (the idea of §5), and a conditional Wilson-measure bound uniform in the far links. "Interior action bounds and free energies for lattice gauge fields, uniform in arbitrary boundary values" (…25556391): d = 3, expected inner action ≤ C(h + h³/β). "How deep can boundary conditions frustrate …" (…25552799): general compact groups, d = 3.
"An interior curvature estimate for critical points …" (…25556263): d = 3, 4, small scale-invariant energy gives curvature ≤ CR^{−2}·E^{1/2}. So F2 must be described as a four-dimensional counterpart found independently, NOT as new in method. Whether those papers contain d = 4 of Theorems 1 and 2 is not known to us.
If …25556263 is right, it upgrades Theorem 1's exponent to the natural α = 4 (C): once S ≤ C(m/n)^α is below its threshold at some fixed ratio, s_p ≤ Cn^{−4} at the centre.
