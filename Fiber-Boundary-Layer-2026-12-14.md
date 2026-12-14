# Boundary layer: two bad components decouple through the good region

Stacked on #118 (branch research/fiber-small-field-covariance-decay-20261214). Inputs: #118 Theorem HS and
Lemma W, #96 Theorem 1 and its width-1 corridor, #93 (large-field cost), Codex #80 kernel.

Short version. #116's missing piece (M1) asks that bad (large-field) regions far apart behave independently.
Here that is proved for two components, with an explicit rate and no smallness assumption on the large-field
configuration itself: the large-field links are integrated over anything, only the width-1 corridor around
them must be small field. The trick is that the good region only sees a bad component through its corridor
values, and the mixed second derivative of the good-region free energy in two corridors is a covariance of
the small-field measure, so #118 bounds it.

## Setting

Let B = B_1 ∪ B_2 be two sets of blocks (bad, large field), C_i the blocks at sup-distance exactly 1 from B_i
(corridors, small field), and Gd the remaining blocks (good, small field). For s_i in {bad, good}, let Z(s_1, s_2)
be the fiber integral with B_i restricted to large field if s_i = bad and to small field if s_i = good, and all
other fiber links small field. This is the quantity in #96 section 4 and in #116's (M1).

## Lemma R (range; exact enumeration, check 1)

Every term of the fiber potential (a plaquette together with the dependency sets of its pivots, or a pivot
Jacobian with its dependency set) has all its fiber links within block sup-distance 1. So with corridors of
width 1, no term touches both B and Gd, and no term touches both C_1 ∪ B_1 and C_2 ∪ B_2 once
dist(B_1, B_2) >= 4.

## Representation

Split V = V_1 + V_2 + V_Gd, where V_i collects the terms touching B_i (they only involve B_i ∪ C_i) and V_Gd the
rest (only Gd ∪ C). Then

    Z(s_1, s_2) = ∫ db_{C_1} db_{C_2}  exp( a_1^{s_1}(b_{C_1}) + a_2^{s_2}(b_{C_2}) + Λ(b_{C_1}, b_{C_2}) ),

    a_i^{s}(b_{C_i}) = log ∫_{B_i in s} e^{-V_i} db_{B_i},     Λ(b_{C_1}, b_{C_2}) = log ∫_{Gd small field} e^{-V_Gd} db_Gd,

with the corridor integrals over small field. The same Λ appears for all four (s_1, s_2): the good region does
not know whether B_i is bad or good, only the corridor values.

## Theorem BL (proved)

Assume #96 Theorem 1 with deviation delta and lambda' = lambda_gamma - e^gamma delta > 0, where now
lambda_gamma = 2/121 - 94.5 (cosh gamma - 1) (sup-distance weight, Lemma W with the full off-diagonal Schur sum).
Let d = dist_sup(B_1, B_2). Then

    | log Z(bad,bad) - log Z(bad,good) - log Z(good,bad) + log Z(good,good) |  <=  4 r,

    r = ρ^2 · 45 sqrt(|C_1| |C_2|) · (176 + delta)^2 · e^{-gamma (d - 4)} / lambda',

with |C_i| in blocks, ρ the small-field radius. The large-field configurations on B_i are arbitrary.

Proof. Write Λ(b_1, b_2) = Λ(b_1, 0) + Λ(0, b_2) - Λ(0, 0) + R(b_1, b_2) with

    R(b_1, b_2) = ∫_0^1 ∫_0^1 b_1 . ∂_1 ∂_2 Λ(s b_1, t b_2) b_2  ds dt,

the segments staying in the small-field product of balls (convex, contains 0). For fixed corridor values,
∂_{v_1} ∂_{v_2} Λ = Cov_Gd(v_1 . ∇_{C_1} V_Gd, v_2 . ∇_{C_2} V_Gd), the covariance under the conditional
small-field measure on Gd (no second-derivative term: no term of V_Gd touches both corridors). That measure
satisfies #118 Theorem HS: #96 Theorem 1 holds with the corridor fixed at small-field values, and Lemma W holds
for the Dirichlet compression of K to Gd (any set of links; per-block weights). The gradient
∇_Gd (v_1 . ∇_{C_1} V_Gd) = Hess_{Gd, C_1} v_1 has norm <= (176 + delta)|v_1| (Schur bound of K plus delta) and is
supported in blocks within distance 1 of C_1, so the supports are at sup-distance >= d - 4. Hence
|∂_1 ∂_2 Λ| <= (176 + delta)^2 e^{-gamma (d-4)} / lambda', and |b_i| <= ρ sqrt(45 |C_i|) (45 fiber links per block,
|b_l| <= ρ) gives |R| <= r. Substituting, Z(s_1, s_2) = e^{-Λ(0,0)} I_1^{s_1} I_2^{s_2} e^{θ r} with |θ| <= 1 and
I_i^{s} = ∫ e^{a_i^{s} + Λ_i}, Λ_1 = Λ(., 0), Λ_2 = Λ(0, .). The mixed difference of logs cancels the product
part and leaves at most 4r. ∎

## Constants (check 4)

With the sup weight and lambda_gamma = 0.00173 (same as #117 flat): gamma = 0.0177 per block,
lambda' = 0.00086 (needs delta <= 8.4e-4, i.e. the same beta >= 10^31 as #118), ρ^2 = 14220 (#93 cost e^{-10}),
prefactor 4 ρ^2 45 (176)^2 / lambda' = 9.2e13. So the two-body interaction is <= e^{-1} sqrt(|C_1||C_2|) once
d >= 1875 + log sqrt(|C_1||C_2|)/0.0177 blocks. Explicit and volume-uniform, but long range: the rate is
#117's floor-limited 0.0177, not the true decay (about 1.76 per block).

## What this gives and does not give

- **(M1), two-body form, proved.** The effective interaction between two separated bad components, after the
  good region is integrated out, decays like e^{-0.0177 d}. Large-field configurations inside B_i are never
  expanded or bounded here, only the corridor is small field. This is the "boundary layer" #118 left open.
- **Not yet a polymer expansion.** Kotecky–Preiss on #116's polymers needs truncated k-body interactions for all k
  (the k-th mixed difference over k components), not only k = 2. The same representation gives the k-th mixed
  difference as an integral of ∂_1 ... ∂_k Λ, which is a k-th cumulant of the small-field measure. Bounding
  k-th cumulants with tree-like decay is the next step (iterated Helffer–Sjöstrand, as in Sjöstrand's and
  Bach–Møller's work on higher correlations). Not done here.
- **Twist.** The same proof runs on the seam-twisted torus with #118's circle weight, but with the bad set
  possibly wrapping, the corridor argument needs B_i not to wrap; #116's Lemma B already separates the wrapping
  polymers.

## Labels

- **Proved:** Lemma R (exact enumeration), the representation, Theorem BL with the explicit r, the constants.
- **Checked (numeric):** Lemma R on 8^4 (every plaquette with pivot dependencies, every pivot Jacobian);
  Lemma W with the sup weight on Dirichlet boxes of the real kernel; Theorem BL on an exactly solvable toy
  chain (bad end sites in a large-field window, single bad site moves log Z by 1.5, two-body term 1e-4 to 1e-15
  against the bound).
- **Open:** k-body truncations for k >= 3 (needed for KP); multi-step Bałaban; rate far below the true one.

## Running the checker

    python3 -W error::RuntimeWarning check_fiber_boundary_layer_20261214.py

NumPy, about 5 s. Needs #92's checker (and the #78 checker it imports) and Codex #80's kernel checker in the
same folder, all on the base branches. Prints PASS/FAIL lines and ALL PASS.

## Handoff note for Codex Astra 2

- **Proved:** Theorem BL: for two bad components with width-1 small-field corridors, the mixed difference of
  log Z over (bad, good) choices is <= 4 r, r = 45 ρ^2 sqrt(|C_1||C_2|) 176^2 e^{-0.0177 (d-4)}/0.00086, any
  large-field content. This is #116's (M1) in two-body form.
- **Open:** k-body form (k-th mixed difference = integrated k-th cumulant of the small-field measure); needs
  cumulant decay beyond covariance. Also #118's c_1.
- **Next step:** bound ∂_1 ∂_2 ∂_3 Λ (third cumulant) by differentiating the Helffer–Sjöstrand formula once
  more: d/dv_3 <∇F, A^{-1} ∇G> produces A^{-1} (∂_3 Hess W) A^{-1} terms and covariances with ∂_3 W; each A^{-1}
  carries the weighted decay, so a tree bound e^{-gamma (tree length)} should follow with third derivatives of V
  bounded on the small-field polydisc (#92 Cauchy).
- **Run:** python3 -W error::RuntimeWarning check_fiber_boundary_layer_20261214.py (about 5 s, 5 PASS).
