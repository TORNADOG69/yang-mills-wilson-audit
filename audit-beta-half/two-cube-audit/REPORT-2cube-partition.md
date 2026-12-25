# Audit: Dot's normalized 2³ partition upper bound (3D SU(2) Wilson, period-2 torus)

Auditor scope: report only. Nothing posted, pushed or commented. Code is in code/ (originally run from a scratch folder).

## Verdict

**PROVED.** Every step checks out, and so does the directed-rounding arithmetic. The weakest steps are only weak on paper: the note states the Hölder step and the bound r_n ≤ r1^n without full proof. Both hold, with one-line proofs given below. The bounds are true upper bounds with a wide margin, and well under the downstream thresholds.

| β' | Dot's bound z3 ≤ | MC + thermodynamic integration (non-rigorous) | downstream threshold |
|---|---|---|---|
| 1.00 | 1.065142317390 | 1.02772 ± 0.00021 | n/a |
| 1.20 | 1.203696742555 | 1.06185 ± 0.00023 | 1.2919 |
| 1.24 | 1.253178508752 | 1.07166 ± 0.00023 | 1.3523 |

Convention check: the script argument is β' itself (24/20 = 1.2, 31/25 = 1.24). Here r_n = I_{n+1}(β')/I_1(β'), c0 = 2I_1(β')/β', the plaquette weight is exp(β' cos θ_p) = exp((β'/2) Re Tr U_p), and ν uses coupling 2β' with staples ≤ 4β'. So "2β = 1.2" in the brief really means β' = 1.2, and that is the case the script computes.

## 1. The proof's logic, step by step

**(a) Lattice counts.** On the periodic 2³ torus there are 8 sites, 24 links and 3·8 = 24 plaquettes. Each plaquette has 4 distinct links, and each link lies in 4 distinct plaquettes (period 2 makes x−ν = x+ν, but the two plaquettes differ in their ν-links). Each 2D slice is the 2×2 multigraph: V = 4, E = 8, every neighbour pair joined by two distinct links, no self-loops, bipartite. Split by type: 8 spatial plaquettes (4 per slice) and 16 temporal ones (8 spatial links × 2 time layers). **Verified.**

**(b) Transfer reduction.** Gauge-fix the 4 temporal links of one layer to 1; the other layer's 4 temporal links stay as a gauge integral h. Then

Z/c0^24 = z₂² ∫∫ μ₂(U)μ₂(U′) K(U,U′) K_G(U′,U) = z₂² Tr(μ₂ K μ₂ P K) = z₂² Tr G²,

with G = √μ₂ P K √μ₂. Here K = ⊗_l (convolution by f/c0 = Σ d_n r_n χ_n) has multiplier r_n on spin n. P is the gauge projector; it commutes with K and with multiplication by the gauge-invariant μ₂, and P² = P. μ₂ = ∏_p (f/c0)(U_p)/z₂ is a probability density for link Haar measure. **Valid.**

**(c) Sector split.** The Z2×Z2 centre (winding) action commutes with μ₂ and with K, so G = ⊕_ch G_ch. In the neutral sector G_0 = |u⟩⟨u| + R0, with u = √μ₂ (‖u‖ = 1) and R0 = √μ₂ (P_0K − Π_1) √μ₂. Since P_0KΠ_1 = Π_1, (P_0K − Π_1)² = P_0K² − Π_1, which is the "neutral constant omitted exactly" step (ans[0] −= 1). Then

Tr G² = 1 + 2⟨u,R0u⟩ + Tr R0² + Σ_{ch≠0} Tr G_ch². **Valid.**

**(d) Symmetric-kernel AM–GM.** For a real symmetric kernel K′, μ(U)μ(V) ≤ (μ(U)² + μ(V)²)/2 gives

∫∫ μ(U)μ(V) K′(U,V)² ≤ ∫ μ² · diag(K′²) = D₂ E_ν[diag K′²], with ν = μ₂²/D₂.

ν is the 2D 2×2 model at coupling 2β'. D₂ = ∫μ₂² = (c0(2β)/c0(β)²)⁴ z₂(2β)/z₂(β)², because f_β² = f_{2β}. **Valid.** I recomputed D₂ independently: 2.471418180658 (β' = 1), 3.474821722622 (β' = 1.2), 3.731922526086 (β' = 1.24), matching the script.

**(e) Diagonal expansion.** diag(P_ch K²)(U) = ∫dg ∏_l Σ_n d_n r_n² χ_n(U_l g_y U_l⁻¹ g_x⁻¹), keeping label sets whose odd links have winding parity ch. The facts used:
- No leaves, since ∫χ_n(Ag⁻¹)dg = 0 for n ≥ 1.
- Labels are constant along degree-2 paths, since ∫χ_a(gX)χ_b(g⁻¹Y)dg = δ_ab χ_a(XY)/d_a.
- The odd links form an Eulerian set, because the centre −1 at a vertex acts by (−1)^{Σn}.

Integrating the internal path vertices exactly gives:
- a pure cycle of length L: r_n^{2L} χ_n(H)² ≤ r_n^{2L} d_n²;
- a junction path: r_n^{2L} · F_p, with F_p(g_x,g_y) = d_n χ_n(A g_y A⁻¹ g_x⁻¹).

I checked the composition formula by hand. **Valid.** Dropping the Clebsch–Gordan constraints at junctions only adds nonnegative terms, so the relaxation goes upward.

**(f) Census (re-derived from scratch in Python, census.py, not ported from the JS).**
- No-leaf supports: **104**, including the empty set.
- Eulerian parity patterns (cycle space, dim E − V + 1 = 5): **32**, with 8 in each of the 4 charge sectors.
- (support, parity) pairs with P ⊆ S: **609**.

Every Eulerian P ⊆ S is automatically a union of whole paths (asserted in code). Max vertex degree is 4. My path-type tally over all supports (type, length: count): pure cycles (2: 8, 4: 16), junction self-loops (2: 32), deg3–deg3 (1: 128, 2: 16, 3: 32), deg3–deg4 (1: 96), deg4–deg4 (1: 32). With Dot's pins, my independent 50-digit pin sums agree with the script's to every printed digit:
- β' = 1: [5.42723729837e-4, 9.09566407568e-3, 9.09566407568e-3, 8.04025834049e-4];
- β' = 1.2: [2.13804283605e-3, 1.98829013287e-2, 1.98829013287e-2, 3.08108935843e-3];
- β' = 1.24: [2.72797824285e-3, 2.28766666430e-2, 2.28766666430e-2, 3.90602147510e-3].

**Census complete.**

**(g) Hölder/Finner junction exponents.** The inequality used is Finner's: for a product probability space and functions f_p of coordinate sets S_p,

∫∏|f_p| ≤ ∏‖f_p‖_{q_p}, provided Σ_{p∋i} 1/q_p ≤ 1 for every coordinate i.

Repeated pairs, as in a multigraph, are allowed. For a path, ‖F_p‖_q = d_n ‖χ_n‖_{L^q(Haar)}, because (g_x,g_y) ↦ A g_y A⁻¹ g_x⁻¹ pushes Haar⊗Haar forward to Haar.

Dot's assignment is q = 3 if both ends have degree 3 (pin d^{1+1/6}) and q = 4 if either end has degree 4 (pin d^{1+1/4}). Self-loops at a junction and pure cycles get the sup bound d² (q = ∞).
- **Exponent condition:** a brute-force check over all 104 supports gives a maximum vertex load Σ1/q of exactly **1**. It holds.
- **Norm facts:** ‖χ_n‖_4⁴ = Σ_k mult_k(n⊗n)² = n+1 = d, so ‖χ_n‖_4 = d^{1/4} exactly. Cauchy–Schwarz gives ∫|χ_n|³ ≤ ‖χ_n‖_2 ‖χ_n²‖_2 = d^{1/2}, so ‖χ_n‖_3 ≤ d^{1/6} for every n.
- **Numerical check:** quadrature gives ‖χ_n‖_3 = 1.1074 (n=1), …, 1.3320 (n=12), against d^{1/6} = 1.1225, …, 1.5334. Labels n ≥ 13 use the d² sup anyway.

**Valid.** The note gives neither the inequality nor these two norm facts; they should be added.

**(h) Isolated fundamental cycle (mean, not sup).** This is used only when the support is a single cycle and n = 1. Then E_ν[χ_1(H)²] = 1 + E_ν[χ_2(H)]. Under ν (coupling 2β'), the conditional law of one link given the rest is ∝ exp(c (UV)_0) with c = 2β'|S| ≤ 4β', because the staple is a sum of 2 SU(2) matrices. So E[χ_2(H) | rest] ≤ 3 r_2(c) ≤ 3 r_2(4β'), using r_2 ≥ 0 and increasing.

For a length-2 cycle (two parallel links, winding 1), I checked that the two links share no plaquette, so they are conditionally independent, which gives 3 r_2(4β')². The note says "winding-two"; it means length two. A rough MC sanity check at β' = 1.24 gives E[χ_2(H)] ≈ 0.062, against the bound 0.533. **Valid.**

**(i) Neutral Rayleigh step.** ⟨u,R0u⟩ = ⟨μ₂,(P_0K − Π_1)μ₂⟩. The spectrum of P_0K on non-constant neutral gauge-invariant functions is {∏ r_{n_l}}. A brute-force search over label sets (vertex polygon/CG condition, labels ≤ 4, total ≤ 6) gives a minimum total degree of **4** in the neutral sectors and 2 in the charged ones. The reasons:
- Total degree 2 is possible only as two parallel label-1 links. That cycle winds once, so it is charged.
- A single label-2 link is a leaf.
- Total degree 3 would need a triangle, impossible in a bipartite graph, or a label-1/label-2 pair, which violates the degree-2 equality.
- Degree 4 is reached by a plaquette, or by a parallel pair with label 2.

r_n ≤ r1^n follows from the termwise bound I_{k+1}/I_k ≤ x/(2(k+1)) ≤ x/6 for k ≥ 2. That is 0.20 and 0.207 at 1.2 and 1.24, below r1 = 0.2835 and 0.2919. The note only argues the β' = 1 case; I checked numerically up to n = 39 at all three β'. So ⟨u,R0u⟩ ≤ r1⁴ ‖μ₂ − 1‖² = r1⁴(D₂ − 1). **Valid.**

**(j) Assembly.**

z3 ≤ z₂(β)² · [1 + 2·min(r1⁴(D₂−1), √(D₂·pin0)) + D₂·(pin0 + pin1 + pin2 + pin3)].

The √HS alternative uses ⟨u,R0u⟩ ≤ ‖R0‖_op ≤ ‖R0‖_HS. My 50-digit recomputation gives 1.06514231739, 1.20369674255 and 1.25317850875, matching the script.

**Arithmetic and tails.**
- Bessel series: 41 terms plus twice the first omitted term.
- r_n ≤ (β/2)^n/(n+1)!, which is the termwise ratio bound applied repeatedly.
- The n ≥ 13 tail uses 2·14²·r13^{2L}, with geometric ratio below 0.003.
- z₂ tails use 2·r13⁴.
- D₂ takes an upper value in the numerator and z1lo in the denominator; the rest is rounded up throughout (ce/mul).

All directed correctly.

## 2. Independent numerics (non-rigorous)

Method: vectorized SU(2) heat bath on the 2³ torus (mc.py; 10,000 independent replicas × 2,000 sweeps per node). Thermodynamic integration uses d log z3/dβ' = 24(⟨P⟩ − r1(β')), with Gauss–Legendre quadrature on [0,1] (8 nodes), [1,1.2] (4 nodes) and [1.2,1.24] (3 nodes).

Pipeline check: the same code and nodes on the 2D 2×2 torus reproduce the exact log z₂ = log Σ r_n⁴ within 1σ (0.00346 ± 0.00013 vs 0.00333; 0.00660 vs 0.00645; 0.00740 vs 0.00724). The 3D value at β' = 1 also matches the leading strong-coupling estimate 1 + 6r1⁴ + 32r1⁶ + … ≈ 1.026.

Results: z3(1) = 1.0277, z3(1.2) = 1.0618, z3(1.24) = 1.0717, each ± 0.0002. Dot's bounds are loose (Tr G² is about 1.048 against the bound 1.188 at 1.2), mainly from the D₂ factor in the AM–GM step and the sup pins. They are true upper bounds.

## 3. Other confirmations

- z₂ for the 2×2 torus equals Σ_{n≥0} r_n⁴ (genus-1 formula Σ d^{2−2g} r^P with P = 4). This is confirmed numerically by the 2D MC above.
- The D₂ formula is as in (d).
- Shipped scripts re-run with node v22: check_r7_two_cube_Z3_upper.js and the rational script with args 20/20, 24/20, 31/25 and 25/20. They print exactly the values in the shipped JSON/TXT: valid = 104, par = 32, count = 609, Z3 = 1065142317390, 1203696742555, 1253178508752 (×1e-12).

## Weakest step

There is no invalid step. The weakest links are documentation gaps:
1. The note asserts the junction exponents α = 1/6 and 1/4 "via Haar Hölder" without stating Finner's inequality, its exponent condition, or the norm facts ‖χ_n‖_4 = d^{1/4} and ‖χ_n‖_3 ≤ d^{1/6}. All three hold, as shown above.
2. It justifies r_n ≤ r1^n only at β' = 1. The same termwise argument covers 1.2 and 1.24.
3. It calls the isolated length-2 cycle "winding-two"; it means length two.

None of these changes a number. This is a 3D period-2 auxiliary bound only. As the note itself says, it is not a 4D partition bound.

Files: code/census.py, checks.py, assemble.py, mc.py, integrate.py, polycheck.py, mcout/, mc2d/, nodes.json.
