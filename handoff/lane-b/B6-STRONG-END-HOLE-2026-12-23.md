# B6 (self-assigned): the strong-coupling hole in the SS-M chain (Lane B, Dec 23 ~05:15 UTC)

Context: REVIEW-M7-SS-M shows SS-M fails for u = c_{1/2} < 0.062 (Wilson β < ~0.27). So the chain needs a rigorous e = 0
gap for flow weights with u up to 0.062. This is the easy end, not the wall, but without it the chain has no base.

(a) Literature (C, read from the papers' statements).
- SZZ (arXiv 2204.12737, eq. 1.3) proves the condition |β| < 1/(16(d-1)) for SU(N) with action Nβ Re Σ Tr. For d = 4, SU(2)
  that is Wilson β < 1/12 (u ≈ 0.021).
- Faizal-Shabir (arXiv 2606.19362, June 2026, unreviewed) claims a full construction, but its strong-coupling thresholds are
  existential (β₀ = 1/(2e C₀ c₁) with C₀, c₁ never computed). It gives nothing explicit, and its continuum part is
  sketch-level. Not used.
- No explicit 4D SU(2) polymer-expansion radius beyond that was found. A naive KP count (about 54^n connected plaquette sets)
  gives u ≲ 0.01, which is worse.

(b) Exact single-link Dobrushin coefficient (V for the small-β formula, N for the sup). Script lane-b/dobrushin_single_link.py.
- The conditional law of a link has density e^{β<x,w>} on S³, where w is the sum of 6 unit staples. A neighbour link changes
  one staple, which shifts w by at most 2.
- C(β) = sup TV = (4/(3π))β + O(β²) = 0.4244β. A random search over staple configurations matches this to 3 digits at
  β <= 0.25.
- There are 18 neighbours, so Dobrushin's condition is 18 C < 1, i.e. β < 0.131 (u < 0.033). That beats SZZ's 1/12.
  It covers all local functions, gauge-invariant ones included.
- For MK flow weights near the base, the same computation applies with the general class function. It is not done yet.

Remaining hole: u in (0.033, 0.062), a factor ~1.9 in β.
Candidates, all standard finite computations (none crosses the wall, they only seat the chain's base):
- a weighted Dobrushin metric;
- a 2-link or plaquette block Dobrushin-Shlosman check at β = 0.25;
- the averaged Bakry-Emery idea from B4 (typical-configuration threshold β ≈ 0.4).
Status: OPEN, low priority relative to SS-M itself.

(c) Temporal (axial) gauge improvement (V as an argument, using standard Dobrushin uniqueness).
- Fix the temporal links to 1 (exact on a finite box with free time boundaries; gauge-invariant correlations are unchanged).
- A spatial link then has 6 staples: 4 spatial-spatial ones with 3 variable links each, and 2 space-time ones with 1 variable
  link each (the parallel link one step up or down in time). That makes 4*3 + 2 = 14 neighbours instead of 18.
- Each neighbour still enters one unit staple, so C = (4/(3π))β is unchanged. Dobrushin then holds for 14C < 1, i.e.
  β < 0.168 (u ≈ 0.042). The resulting decay is uniform in volume.
- The hole shrinks to u in (0.042, 0.062), a factor ~1.5 in β (0.168 vs 0.27).
- No further bulk gauge fixing is local, so the next gain has to come from blocks: Dobrushin-Shlosman on 2-link or
  plaquette blocks at β ≈ 0.25, a finite but nontrivial sup over boundary data.

(d) Wasserstein version: the hole nearly closes (V for the formula and K; N/GUESS for the sup over w).
Script: lane-b/dobrushin_wasserstein.py.
- Use Dobrushin's condition with the geodesic metric on S³ in place of TV. Then C_ij = sup W1(law | η, law | η')/d(η_j, η'_j).
- Moving a neighbour link by geodesic δ moves its staple by δ (an isometry), so w moves by a chord of length at most δ.
- d(law_w)/dw along e is β Cov_w(f, <x,e>), so C <= β · sup_w sup_{f 1-Lip} Cov_w(f, <x,e>).
- At w = 0 the optimal f is arcsin<x,e> (transport along meridians). This gives
  K = (2/π)∫ t arcsin(t) √(1-t²) dt = 0.28294, against the TV constant 4/(3π) = 0.4244.
- For w ≠ 0, the same test function gives a smaller covariance: 0.281, 0.266, 0.223 at |w| = 1, 3, 6 (e ∥ w), and
  0.282, 0.276, 0.258 (e ⊥ w). So the sup is plausibly at w = 0 (GUESS, N-supported).
- Condition: 14 βK < 1 in temporal gauge, i.e. β < 0.2524 (Wilson u = 0.0628). Without gauge fixing it is 18βK < 1, β < 0.196.
- Compare the SS-M failure edge from the exact MK map plus the leading strong-coupling mass: ratio m(Mρ)/m(ρ) = 2 at
  β ≈ 0.275 (u ≈ 0.068). With the -3u-type correction to m(0++) it is u ≈ 0.066-0.07.
- So the strong-end hole shrinks from (0.021, 0.068) to about (0.063, 0.068), roughly 9% in u. It closes if the stopping step
  avoids that sliver, or after one block-DS refinement.
- For the actual MK flow weights near the base (adjoint coefficient ~1e-5), the effective Wilson β is about 4u (leading order).
  The same computation for general class functions is straightforward and has not been done.
Net: the strong-coupling base of the SS-M chain is essentially available from classical Dobrushin theory. The chain's real
content is SS-M itself at β ≈ 0.3-2.5.

(e) Non-Wilson MK weights at the base (answers M17 open item (ii); V for the reduction, N for the LP). Script lane-b/w1_disk_lp.py.
- For a class-function weight ρ = exp φ(q0), φ ≈ a x0 + 3c_1(4x0² - 1) + ..., the first-order Dobrushin-W coefficient of one staple is
  the W1 dual norm of g dHaar, with g = φ'(x0)·t = a(1 + b x0) t and b = 24c_1/a ≈ 6c_1/u.
- By the O(2) symmetry this reduces to the unit disk: (x0, t) has a uniform marginal, with the quotient metric
  arccos(p·q + √(1-|p|²)√(1-|q|²)). I solved it as a min-cost flow LP on a 0.04 grid.
- Calibration: g = t gives 0.2921 against the exact K = 0.2829 (+3% discretization; the graph metric overestimates distances).
- With the adjoint term, (1 + b x0)t for b = ±0.1, 0.05 and 0.2, the W1 norm is unchanged to 1e-9. The x0 t part is odd under
  x0 -> -x0 (an isometry), and it is absorbed by the optimal transport of the t part. The x0 t part alone has norm 0.067.
- So the adjoint coefficient does not raise the coefficient, at least up to b = 0.2. MK images near the base have c_1/u ≈ 0.016,
  so b ≈ 0.1. Their Dobrushin edge is set by the q0-coefficient alone: 14 K a < 1, with a ≈ 4u, giving u < 0.0631, the same as Wilson.
- Remaining caveats: higher-order (non-Haar) corrections, controlled for Wilson by the |w| monotonicity check in (d); the 9% sliver to
  the SS-M edge; and the O(u) correction to the leading 0++ mass that sets that edge.
