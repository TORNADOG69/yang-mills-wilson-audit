# X39: the hybrid fiber hypothesis (annealed rare holes at fine scales, uniform mixing at window scales) and X35's schedule under it (Lane C, Dec 24)

Inputs: X35 (Theorem X35, Steps 1–3, hole form), X37 (hole density), X38 (frustrated-V order), M89 (Lemma TILT, (SCM-u)), M66/M74/M75. Labels V; C; N; GUESS.

## 0. Result
- Hypothesis (HYB_{j*}): split the k steps at a scale j*: FINE steps j < j* satisfy X35's (SCM-a) in coupling form with holes of conditional density p_j < 1/(2d) (M = 1);
  WINDOW steps j* ≤ j ≤ k satisfy (SCM-u) (M89: uniform over V and data) for the pointwise velocity and resolvent.
- Theorem X39 (C; V for Steps 1–2 given (HYB) and the representation, same Step-3 caveat as X35): X2's pull-back holds under (HYB_{j*}) for any j* with k − j* = m_w window
  steps (m_w fixed as a → 0, since the window is a fixed range of couplings). The schedule now runs over fine steps only:
      S_fine = Σ_{m > m_w} τ 2^{−m}/c_{k−m} ≤ 1/2,  c_j = log(1/(2d p_j)),
  so the rate condition is τ ≤ 2^{m_w}·(min over fine steps of c_j)/2 up to the geometric tail. The window steps cost no Hölder exponent (sup bounds, r = ∞), so the window's
  large-field density no longer enters: X37's p = 0.88 is harmless if the window steps are uniform.
- Proof sketch (V given the hypotheses, the representation of X35 §2): Step 1 at a window step: ‖∂_yF_j‖_p ≤ Σ_z ‖∂_zF_{j−1}‖_p ‖Ξ_{z,y}‖_∞ (Jensen, then sup), no exponent change;
  at a fine step, X35's Hölder. Step 2 at a window step: E|Cov| ≤ Σ ‖∂F‖_p ‖resolvent‖_{sup-weighted} ‖∂F‖_p with 2/p ≤ 1, met since p ≥ 2 after the fine steps (S_fine ≤ 1/2). The
  ORDER matters and is the right one: the chain runs fine → coarse, so the exponent is spent at fine steps (where moments are cheap, p_j small) and kept at window steps.
- Is (HYB) consistent with the data? In d = 3 (N): the fine-step condition p < 1/6 holds at β₃ = 6 (p = 0.028 with c = 0 holes, X37) and fails at β₃ = 3 (0.88); the window-step
  condition (no order at frustrated V, X38) holds at β₃ = 3 and 6 and fails at 12 and 24. So there is an OVERLAP around β₃ ≈ 6 where both halves hold on the data, and j* can be
  placed there: fine steps are those with β₃ ≳ 6 (rare holes), window steps those with β₃ ≲ 6 (disordered frustrated fibers). Bracketing runs at β₃ = 4, 5 (holes) and 8, 10
  (order): see §2.
- Why the split could not be avoided (V as logic from X35/X37/X38): annealing alone fails in the window (holes dense), uniformity alone fails at fine scales (frustrated SU(2)
  fibers order at large β, X38, if confirmed). (HYB) is the weakest combination of the two that the data allow.
- What (HYB) does NOT give: coarse clustering (Lemma TILT); the window-step (SCM-u) is a sup over ALL V and data, while X38 tested one fully frustrated center pattern at typical
  data; uniform-over-V is far stronger than "disordered at one frustrated V". GUESS that the center fully frustrated pattern is the worst case (it maximizes frustration and has
  the exact SO(3)).
- Not huge.

## 1. Statement and proof details
(HYB_{j*}):
- Fine steps j < j*: X35 (SCM-a) in coupling form: off holes the coupling displacement decays at τ₁ per block, holes crossed with factor M = 1, P(block is a hole | rest) ≤ p_j.
  With r_j := c_j 2^{k−j}/τ the L^{r_j} norms decay at the needed rate τ2^{−(k−j)} (X35 §5).
- Window steps j ≥ j*: sup_{V, data} ‖Ξ^{(j)}_{z,y}‖_∞ ≤ C e^{−τ₁ d(z,y)} and the weighted sup bound for the resolvent restricted to gauge-invariant gradients.
Exponents: 1/p_j = Σ_{i ≤ j, i < j*} 1/r_i ≤ S_fine for all j, so p_j ≥ 2 throughout and p_k ≥ 2 for Step 3. Rates as in X35 Step 1 with δ_j = εm_j/j². The constants grow like X35's.
The schedule sum: τ2^{−m}/c_{k−m} summed over m > m_w is ≤ 2^{−m_w}τ·Σ_{m≥1}2^{−m}/c_{k−m_w−m}; with c bounded below by c_f on fine steps, S_fine ≤ 2^{−m_w}τ/c_f, so τ ≤ 2^{m_w−1}c_f.

## 2. Bracketing numerics (d = 3; filled in below)
Holes (x37_holes_d3.py, c = 0 holes, cube touched by a plaquette with ½tr < 0), marginal p and the neighbour-conditional P(hole | neighbour hole) (the M66 bound needs the
CONDITIONAL density, not the marginal):
| β₃ | 3 | 4 | 5 | 6 |
|---|---|---|---|---|
| marginal p | 0.881 | 0.392 | 0.113 | 0.028 |
| P(neighbour hole given hole) | 0.89 | 0.48 | 0.28 | 0.18 |
Threshold 1/6 = 0.167: the marginal crosses between β₃ = 4 and 5, the conditional only at β₃ ≈ 6 or a little above.
Frustrated-V axis order (x38, L = 8, normalised G at coarse separation (0,0,1) and (0,0,2)):
| β₃ | 3 | 6 | 8 | 10 | 12 | 24 |
|---|---|---|---|---|---|---|
| (0,0,1) | −0.002 | −0.049 | −0.091 | −0.153 | −0.215 | −0.328 |
| (0,0,2) | −0.001 | +0.008 | +0.028 | +0.058 | +0.149 | +0.379 |
The frustrated fiber's correlation length grows smoothly with β₃ and passes one coarse spacing around β₃ ≈ 10–12 on L = 8.
Overlap (N): rare holes (conditional) need β₃ ≳ 6; short-range frustrated fibers hold up to β₃ ≈ 8–10. So the split scale j* can sit at β₃ ∈ [6, 8] in d = 3 on these data,
with margins of order one in β₃ on each side. Caveats as in X37/X38 (one frustrated pattern, L = 8, crude hole definition, no finite-size scaling); in d = 4 the hole side is
expected to be harder (more plaquettes per block), which D26 plus a d = 4 hole count would settle.
