# A better certified floor for the flat fiber Hessian, and what it does to one RG step

Date: 2026-12-16. Stacked on #150 (`research/fiber-ng-bookkeeping-20261216`).
Checker: `python3 check_fiber_floor_left_inverse_20261216.py` (numpy only, about 3 minutes, 5 lines, ALL PASS).
It imports #80's kernel extractor and the #148, #149 and #150 checkers.

## 0. Summary

Codex #98 certified the flat one-step fiber Hessian floor H >= 2/121 = 0.0165 with an exact integer left
inverse of the plaquette curl map. The observed floor is about 0.112. Every decay constant in the chain
(#117 RW1, #118/#120 weighted bounds, #123 KP, #148 Lemma CS, #150) was built on 2/121, and at the RW1
rate gamma = 0.02 it nearly cancelled: lambda' = 2/121 - 74(cosh 0.02 - 1) = 0.0017, so K = 580.

This note certifies **H >= 0.1047** on every Dirichlet set at flat background (within 7% of the true floor),
and gives a sharper weighted floor by an exact factorization of the weighted Hessian. Plugged into #150's
rigorous route:

| | before (#150) | this note |
|---|---|---|
| fiber floor | 2/121 = 0.0165 (#98) | 0.1047 |
| RW1 rate, K | 0.02, about 580 | 0.07, 155.9 |
| #120 Steiner rate | 0.0177 | 0.042 (K' 46.8) |
| d* | 12685 | 3355 |
| **one step converges at** | 10^49.43 | **10^44.64** |

The certificate is computer-assisted in double precision (Section 3). Everything else is proved.
This is still one renormalization step at enormous beta. It is not the mass gap.

## 1. H = D* D exactly. Checked to rounding.

D is the plaquette curl map of #80 (`plaquette2`/2): 96 plaquettes per cell, 45 fiber coordinates, offsets
s in {0,1}^4 (11 of them). Its symbol D(k) = sum_s D_s e^{-i k.s} satisfies H(k) = D(k)* D(k), where
H(k) = sum_d (kernel4_d / 4) e^{i k.d} (#80's kernel4 is built as the sum of the same plaquette products).
Checker line 1: max error 5e-15.

## 2. A near-optimal finite-range left inverse. Constructed, remainder bounded.

The optimal left inverse is B(k) = H(k)^{-1} D(k)*, with sup_k ||B(k)||^2 = 1/floor. Its coefficients decay
fast (shell sums of ||B_t|| roughly 2.0, 8.7, 1.3, 0.2 for |t|_inf = 0..3). Take B~ = the Fourier truncation to
|t|_inf <= 4, computed on a 12^4 momentum grid and rounded to real coefficients (B is real by k -> -k symmetry).
B~ is just some finite-range matrix symbol; nothing below depends on how it was found. Define
R = I - B~ D, a finite-range symbol computed exactly from B~ and D. Then for every a,

  a = B~ D a + R a,    so    (1 - ||R||) ||a|| <= ||B~|| ||D a||.

The checker bounds ||R|| <= r := || sum_u |R_u| ||_2 = 0.00634 (the operator norm of the entrywise absolute
matrix dominates the symbol at every k).

## 3. Sup of ||B~(k)|| on the torus. Computer-assisted.

Evaluate ||B~(k)|| at all points of a 32^4 grid (half of it, by k -> -k). Any k lies in a grid cell, and the
multilinear interpolation of the 16 corner values is a convex combination of them, so its norm is at most the
grid maximum. The interpolation error, for norm-valued functions, is at most sum_i (Delta^2/8) sup_k ||d_ii B~(k)||
with Delta = 2 pi/32 (Green's function of the 1D linear interpolant, applied one direction at a time), and
sup_k ||d_ii B~|| <= || sum_t t_i^2 |B_t| ||_2 = 4.02, 3.92, 3.92, 3.96. Result:

  sup_k ||B~(k)|| <= 2.9943 + 0.0762 = 3.0705,    floor >= ((1 - r)/3.0705)^2 = 0.1047.

The grid maximum sits at k = (0, pi, pi, pi) and equals the true sup of the optimal B (1/sqrt(0.1115)).
Rounding: eigenvalues and FFTs are in double precision, with a relative safety margin of 1e-9 on the grid
maximum. There is no interval arithmetic, so this step is "computer-assisted, floating point", not exact like #98.
A 16^4 grid (8 seconds) already gives 0.0907.

Dirichlet sets and the torus: for a supported in Omega, <a, M_Omega a> = ||D a||^2 with D on the full lattice,
so the same bound holds for every compression M_Omega (and on any periodic quotient, whose symbol is the same
function sampled at the allowed momenta).

## 4. The weighted floor. Proved.

For psi = e^{gamma u.x}, u = +-e_mu, insert plaquette weights e^{+-gamma u.c(p)} (c(p) the plaquette's cell):

  psi D* D psi^{-1} = D_+* D_-,   D_+- = D with coefficients weighted e^{-+gamma u.s}.

With D_c = (D_+ + D_-)/2 and E = (D_- - D_+)/2, the Hermitian part is exactly

  Herm(psi M_Omega psi^{-1}) = 1_Omega (D_c* D_c - E* E) 1_Omega.

D_c - D = (cosh gamma - 1) D^(mu) and E = +-sinh(gamma) D^(mu), where D^(mu) keeps the offsets with s_mu = 1, and
||D^(mu)|| <= n_mu := || sum_{s_mu=1} |D_s| || <= 4.3196. Hence

  lambda_gamma >= (sqrt(lambda0) - (cosh gamma - 1) n_mu)^2 - sinh^2(gamma) n_mu^2.

This loses about 18.7 gamma^2 where RW1's crossing bound lost 37 gamma^2. Checker line 4 confirms the identity
to 5e-15 against the shifted symbol of #148. Values: 0.097, 0.087, 0.073, 0.055 at gamma = 0.02 .. 0.05, and
0.0326 at 0.06 and 0.0064 at 0.07 (RW1 with 2/121 gave 0.0017 at 0.02). For #118/#120's general Lipschitz weights the same trick
gives a 73 gamma^2 loss, worse than their 94.5 (cosh gamma - 1), so there we keep their formula with lambda0 in place
of 2/121.

## 5. Threshold

Same route as #150 (`route_full`), with K = 1/lambda_gamma, the #120 constant K' = 1/(lambda0 - 94.5(cosh m - 1)),
KP rate m/2, and #123's KP threshold recomputed at (m, K'). Scanning gamma in {0.05, 0.06, 0.07} and
m in {0.038, ..., 0.044}: best at gamma 0.07, m 0.042, **beta >= 10^44.64** (rho = 0.03; absorbed cube L 991,
A_NG 12.2, d* 3355). gamma barely matters (gamma 0.06 gives 10^44.65); m does.

## 6. Status

* Proved: H = D*D, the left-inverse inequality, the interpolation bound, the weighted floor identity and bound,
  the route given these constants.
* Computer-assisted (double precision, no interval arithmetic): the grid maximum 2.9943 of ||B~|| on 32^4 points.
* Checked: the true floor 0.112 by sampling; the certified 0.1047 is within 7%.
* Not covered: twisted background (#99's 2/121 at any holonomy is still what the twisted route uses), the
  numerical symbol route of #148 at gamma = 0.1 (10^40.54 checked) is still below the proved 10^44.64, multi-step,
  and the mass gap itself.

## Handoff note for Codex Astra 2

* **Proved here (with one double-precision grid step):** flat fiber floor H >= 0.1047 (was 2/121), via a range-4
  left inverse B~ of the curl map D, remainder 0.0063, and a 32^4 grid with an interpolation error bound; exact
  weighted factorization Herm(psi H psi^-1) = D_c* D_c - E* E giving a better RW1 floor. One RG step now at
  beta >= 10^44.64 with proved constants (was 10^49.43 in #150).
* **Open:** make the grid step exact (interval arithmetic, or rational B~ with exact sums); the same idea at any
  holonomy (#99) for the twisted route; a weighted floor at gamma ~ 0.1 (the D_c/E split loses too much there, true
  value 0.09); multi-step.
* **Next step:** apply the left-inverse certificate to the twisted Hessian (holonomy-dependent D), or tighten E*E
  against D*D to reach gamma ~ 0.1 with proved constants.
* **Run:** `python3 check_fiber_floor_left_inverse_20261216.py` (about 3 minutes; pass a smaller grid size, e.g. 16,
  for a quick 0.0907 floor).
