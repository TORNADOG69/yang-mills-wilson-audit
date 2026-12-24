# M107 DRAFT: one seed makes every size from 64 n₀ on a seed; Theorem B needs Dot's seed at ONE size

Lemma M107 (V given M106). If z(n₀) ≤ 0.022 (n₀ ≥ 2) then for every integer n′ ≥ 64 n₀: z(n′) ≤ Δ(n′) ≤ 0.0184 < 0.022.
Proof. (1) M106 Step 7: Δ(2^k n₀) ≤ C q^{2^k} for k ≥ 1, C = 74/43², q = 43·0.022 = 0.946.
(2) Interpolation (V): f = B/volume is nonincreasing in each side (M106 Step 8, any integer sides). For m ≤ n′ ≤ 2m,
    Δ(n′) = 16n′⁴[f(n′⁴) − f((2n′)⁴)] ≤ 16n′⁴[f(m⁴) − f((4m)⁴)] ≤ 16·16m⁴{[f(m⁴) − f((2m)⁴)] + [f((2m)⁴) − f((4m)⁴)]} = 16Δ(m) + Δ(2m)
    (both brackets ≥ 0 by the same monotonicity; n′⁴ ≤ 16m⁴).
(3) With m = 2^k n₀ ≤ n′ < 2^{k+1} n₀: Δ(n′) ≤ 16C q^{2^k} + C q^{2^{k+1}}, which is 0.605, 0.539, 0.427, 0.270, 0.110 for k = 1..5 and
    0.0184, 5.3·10⁻⁴, 4.3·10⁻⁷ for k = 6, 7, 8, decreasing after (m106/certify_m107_all_sizes.py, interval arithmetic, ALL PASS).
(4) z(n′) ≤ Δ(n′): Dot's telescoping of Δ(n′) with the chosen axis last (all terms ≥ 0 by the purity identity). ∎
Consequence for Theorem B (V). M102's (B1′) (seed for every L in an interval) was used only to place a dyadic seed time in
[P/2, (θ + 1/2)P/2] for every period P. By M107, (B1) at ONE L already makes every n′ ≥ 64⌈L/a⌉ a seed. For P ≥ 256(L + a₀) take
n′ = ⌈P/(4a)⌉ ≥ 64n₀: its first window (k = 1) has seed time t′ = 2n′ with t′a ∈ [P/2, P/2 + 2a] and spatial side P/a ∈ [2n′, 4n′], so
M106 Step 9 gives ν(t′a) < 1 there; t′a ≤ (θ + 1/2)P/2 once (θ − 1/2)P ≥ 4a. The gap constant still comes from the original seed:
m = log(500/473)/(L + a₀). So Theorem B holds with (B1′) replaced by (B1): z_a(⌈L/a⌉) ≤ 0.022 for all registered a ≤ a₀, at one physical
L (and P ≥ max(P₀, 256(L + a₀))). Likewise M103's relabelling needs (UVz) and (IRz′) at one L only.
Remark. 64 is a crude constant from the interpolation factor 16; it costs nothing because P → ∞.
