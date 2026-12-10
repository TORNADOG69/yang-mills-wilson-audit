# Wilson action Hessian around a small SU(2) background

Piece P4b of the [Bałaban roadmap](Balaban-RG-Roadmap-2026-12-10.md). Status: **proved**, with explicit constants, and numerically checked by `check_wilson_hessian_bound_20261210.py` (under a second).

## Setting

SU(2) Wilson action on a periodic lattice, S(U) = Σ_p (1 − ½ Re tr U_p), with U_p = U_1 U_2 U_3† U_4† for p = (x; μ, ν), links 1 = (x, μ), 2 = (x+μ, ν), 3 = (x+ν, μ), 4 = (x, ν).

Perturb every link by U_l → e^{iA_l} U_l with A_l = a_l·σ/2, a_l ∈ R³. Write ε = max_p ‖U_p − 1‖_op. This is gauge invariant, since U_p changes by conjugation.

The covariant curl at p is

(d_U a)_p = a_1 + Ad(U_1) a_2 − Ad(U_4) a_3 − a_4.

## Theorem

Expand S(e^{iA}U) = S(U) + S_1(a) + S_2(a) + O(a³). Then

1. |S_1(a)| ≤ (ε/2) Σ_p |(d_U a)_p|. So the linear term vanishes on a flat background and is O(ε) in general.
2. S_2(a) = (1/8) Σ_p |(d_U a)_p|² + R(a), with |R(a)| ≤ (d − 1) ε ‖a‖².

So near a small background, the Hessian is the covariant curl form up to (d − 1)ε‖a‖². That is the input that the P1 to P4 block-spin bounds need for gauge fields in place of adjoint scalars.

## Proof

Move every exponential to the base point x. Using U e^{iA} = e^{i Ad(U)A} U and U_1 U_2 U_3† = U_p U_4:

e^{iA_1} U_1 e^{iA_2} U_2 U_3† e^{−iA_3} U_4† e^{−iA_4} = e^{iY_1} e^{iY_2} U_p e^{−iY_3} e^{−iY_4},

with Y_1 = A_1, Y_2 = Ad(U_1)A_2, Y_3 = Ad(U_4)A_3, Y_4 = A_4. Each ‖Y_i‖_op = |a_i|/2, since Ad is an isometry.

Split U_p = 1 + (U_p − 1). The flat part is P = e^{iY_1} e^{iY_2} e^{−iY_3} e^{−iY_4}.

- Its first-order part is iZ with Z = Y_1 + Y_2 − Y_3 − Y_4 = (d_U a)_p·σ/2, which is traceless.
- Its second-order part is −Z²/2 plus half a sum of commutators of su(2) elements, and commutators are traceless.
- So ½ Re tr P = 1 − ½·½ tr(Z²) + O(3) = 1 − |(d_U a)_p|²/8 + O(3). That gives the main term.

The rest is e^{iY_1} e^{iY_2} (U_p − 1) e^{−iY_3} e^{−iY_4}.

- Order one: i(Y_1 + Y_2)(U_p − 1) − i(U_p − 1)(Y_3 + Y_4). By cyclicity its trace is i tr(Z(U_p − 1)). With ½|Re tr M| ≤ ‖M‖_op for 2×2 matrices, this is at most ‖Z‖ε = ε|(d_U a)_p|/2 per plaquette, which is claim 1.
- Order two: each term is a product of two Y factors, or one Y squared over two, with (U_p − 1) inserted. The norm is at most ε (Σ_i ‖Y_i‖)²/2 = ε (Σ_i |a_i|)²/8 ≤ ε Σ_i |a_i|²/2, by Cauchy–Schwarz over the four links.

Each link lies in 2(d − 1) plaquettes. Summing ε Σ_{i∈p} |a_i|²/2 over p gives |R| ≤ (d − 1) ε ‖a‖². ∎

## What the check shows

- Flat background: R = 0 exactly, in d = 2.
- Random small backgrounds, gauge-rotated by large random gauge transforms, in d = 2, 3, 4, with ε up to about 1:
  - max |R|/(ε‖a‖²) = 0.120, 0.181, 0.228,
  - against the proved bounds 1, 2, 3.
- Linear term: max |S_1| / ((ε/2) Σ|d_U a|) = 0.316 (d = 2) and 0.139 (d = 3).
- Gauge covariance of both the curl form and the finite-difference Hessian.

The second derivative is taken by a Richardson-corrected symmetric difference.

## What this does not do

- It does not give coercivity on 1-forms. That needs a gauge-fixing term and a covariant Hodge identity with O(ε) curvature corrections, then the P1 argument on ker Q_U for path-averaged links, where averaging paths of neighbouring blocks overlap. That is the next piece and is not done.
- The constant is not sharp. The measured remainder is 5 to 13 times smaller than the bound.
- Nothing here touches large fields or the infrared. The mass gap is still open.
