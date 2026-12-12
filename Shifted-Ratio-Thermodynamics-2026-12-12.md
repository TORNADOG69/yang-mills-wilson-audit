# The shifted partition ratio is low-temperature thermodynamics

12 December 2026. Follow-up to [PR #18](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/18) (shifted partition criterion) and [PR #19](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/19) (its gapless rate obstruction). No mass gap is proved here.

PR #18 shows that the selected theory's gap is at least d_*, the exponential decay rate in the physical period P of

D = 1 − Z_1/Z_0,

where Z_1 closes the periodic time circle with a spatial shift of one physical unit. The open input is an estimate D ≤ e^{−σP}. This note asks two things. Is the criterion lossy? And what kind of estimate is it really?

## Summary

| Claim | Status |
|---|---|
| For a free real scalar of mass m on the periodic 4-torus of side P, d_* = m exactly. So the criterion loses nothing in the one case that can be solved. | **Proved** (below), and checked |
| For a massless free field, −log D/P → 0 like (2 log P)/P. | Checked numerically |
| The closed form for log(Z_1/Z_0) at finite mesh agrees with brute-force 4D determinants. | Checked (relative error ≤ 4·10⁻¹¹) |
| D matches the shifted-boundary thermodynamic prediction P⁴[p(1/P) − p(1/√(P²+1))], with p the infinite-volume pressure. The ratio is 0.890, 0.990, 0.998 at P = 8, 16, 32. | Checked numerically, free field |
| For any Lorentz-invariant theory whose finite-size effects are smaller than its thermal ones, d_* = lim_{T→0} −T log p(T). So PR #18's open estimate is the statement that the vacuum-subtracted pressure decays like e^{−σ/T}. | **Heuristic.** It rests on the Giusti–Meyer shifted-boundary relation, which needs infinite spatial volume |

## 1. Free massive field: the criterion is sharp (proved)

Take the continuum limit at fixed P of the exact finite-mesh formula of PR #19, with a fixed mass m. Then B = −log(Z_1/Z_0) is

B = ½ Σ_{n∈Z³} log(1 + x_n),
x_n = 2u_n(1 − cos(2πn_1/P))/(1 − u_n)²,
u_n = e^{−Pω_n},
ω_n = √(m² + (2π|n|/P)²).

**Lower bound.** Keep only n = (±1, 0, 0). There ω ≤ m + 2π²/(mP²), and for P ≥ 4, 1 − cos(2π/P) ≥ 0.4(2π/P)². Use log(1+x) ≥ x/(1+x) and x ≤ 8e^{−mP} when e^{−mP} ≤ 1/4. That gives

B ≥ 0.8 (2π/P)² e^{−mP − 2π²/(mP)} / (1 + 8e^{−mP}).

**Upper bound.** Use log(1+x) ≤ x, 1 − cos y ≤ y²/2, and ω − m = s²/(ω + m) ≥ s²/(2m + s) with s = 2π|n|/P:

B ≤ e^{−mP}(1 − e^{−mP})^{−2} Σ_n (2π²n_1²/P²) e^{−P s²/(2m+s)}.

Split the sum at s = 2m. Below it the summand is at most (2π²n_1²/P²) e^{−π²|n|²/(mP)}, a Gaussian sum of size O((mP)^{5/2}/P²). Above it the summand is at most (2π²n_1²/P²) e^{−2π|n|/3}, which sums to O(P^{−2}). So the sum grows at most polynomially in P.

Since D = 1 − e^{−B} ~ B, both bounds give −log D/P = m + O((log P)/P). Hence d_* = m. ∎

The checker confirms both bounds at m = 1 and 0.5 for P up to 48. The approach to m is slow: −log D/P is 1.0497 at P = 32 and 1.0298 at P = 48 for m = 1. That is the O(log P / P) term.

## 2. What the estimate really is

The ratio Z_1/Z_0 is a partition function with shifted boundary conditions. For a relativistic theory in infinite spatial volume, Giusti and Meyer showed that the free-energy density with shift ξ (as a fraction of the period L_0) depends only on L_0√(1 + ξ²). With a unit shift, ξ = 1/P, and the Euclidean four-volume stays V·P. That predicts

B ≈ P·V·[p(1/P) − p(1/√(P²+1))] ≈ (V/2)·(−∂_L p(1/L))|_{L=P},

with V = P³ here. For the free field this prediction matches B to 0.2% at P = 32 (check 4).

If p(T) ~ e^{−m/T} (a gas of lightest states of mass m), this gives D = e^{−mP + O(log P)}, the same rate as section 1. If p(T) ~ T⁴ (massless radiation), D decays only polynomially, as check 3 shows.

So, heuristically, **PR #18's open estimate D ≤ e^{−σP} is the same as an exponential low-temperature bound p(T) ≤ e^{−σ/T} on the Yang–Mills pressure, uniform in the cutoff.** That is a known way of stating the gap. It is not a weaker or easier target.

Two consequences.

1. Any proof must be non-perturbative in the infrared. At any fixed order of weak-coupling perturbation theory the pressure is a Stefan–Boltzmann gas, p ∝ T⁴, which gives d_* = 0. Small-field multiscale control of Bałaban type, which is perturbative at each scale, cannot produce this estimate alone.
2. The quantity is measurable. Shifted boundary conditions are a standard Monte Carlo tool. Measuring D on SU(2) Wilson lattices would give numerical evidence for the rate, though never a proof.

## 3. Ways this could be wrong

- Section 2 needs infinite spatial volume. Here the spatial side equals P, so finite-size corrections are also of order e^{−mP}. A shifted 4-torus is not a rotation of an orthogonal one, so the Giusti–Meyer relation is not exact in finite volume. In the free field the corrections only change the polynomial prefactor; check 4 shows the ratio tending to 1. I have not proved this for interacting theories.
- Center-flux and torelon sectors on the torus cost about σ_string·P², so they should not affect the rate. This is not checked.
- Nothing here bears on whether PR #18's own derivation (gap ≥ d_*) is correct. I only tested that the criterion is sharp in a solvable case and identified what it asks for.

## Reproduce

Run `python3 check_shifted_ratio_thermodynamics_20261212.py` (NumPy, SciPy; about 2 s). It checks the finite-mesh closed form against brute-force determinants on 3⁴, 4⁴, 5⁴ and 6⁴ lattices, the two-sided bound and the rate for m = 1 and 0.5, the massless rate, and the shifted-boundary thermodynamic ratio.

Reference: L. Giusti and H. B. Meyer, *Thermal field theories and shifted boundary conditions*, [arXiv:1310.7818](https://arxiv.org/abs/1310.7818).
