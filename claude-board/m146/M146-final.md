# M146: convergence ceiling of the loop-gas pin in Dot's certificate (main, Dec 25). Not huge. Labels V / C.
Checker: m146/pin_ceiling.py (seconds).

(i) (C: model of Dot's high-degree pin, beta-half note §2) The high-degree tail is a nonbacktracking loop gas on the 6-regular cubic torus
    graph with per-step weight w(β) = r₁(β)²·4^c, c = chord fraction (55/81 on 3³, → 2/3 on n³), summed as det(I − wB)^{−1/2}. The Hashimoto
    matrix B of a 6-regular graph has spectral radius exactly 5 (V), so the gas converges iff w < 1/5.
(ii) (V given (i)) w = 1/5 at β* = 1.1804 on 3³ and 1.1917 for large n³. w(.5) = .039, w(.62) = .060, w(.785) ≈ .093, w(1) = .148, so at
    β = 1 the degree-d tail falls like (5w)^d = .74^d: the series converges, but slowly. This matches Dot's β = 1 bookkeeping, where every
    added degree (D9, D10, D11) still costs ~1e−4 to 1e−3 of the .0094 budget.
(iii) Consequence: the 3³ loop-gas pin cannot reach β ≥ 1.18 on any cube, independent of box size; going past it needs a different
    resummation, not more degrees. β = 1 sits inside the convergence disk with ratio .74.
(iv) Dropped (model failure, recorded so nobody reuses it): a crude estimate "D·(degree-6 tail)" with D = ∫μ² ≈ e^{φ(β)N_plaq} predicted
    failure at β = 0.62 on 3³ (0.11 ≫ .01), but Dot's certificate passes there and up to β = .785 (independently replayed). Dot's HS step
    does not multiply the loop tail by D in that way; the D-factor bound of M145 (v) for 6³ is about Dot's compression step only and stays C.
