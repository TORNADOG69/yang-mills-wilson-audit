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

The grid step is a floating-point computation with every rounding error bounded explicitly (Section 3a, separate
checker). Everything else is proved.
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

## 3. Sup of ||B~(k)|| on the torus. Grid plus interpolation (rounding made rigorous in 3a).

Evaluate ||B~(k)|| at all points of a 32^4 grid (half of it, by k -> -k). Any k lies in a grid cell, and the
multilinear interpolation of the 16 corner values is a convex combination of them, so its norm is at most the
grid maximum. The interpolation error, for norm-valued functions, is at most sum_i (Delta^2/8) sup_k ||d_ii B~(k)||
with Delta = 2 pi/32 (Green's function of the 1D linear interpolant, applied one direction at a time), and
sup_k ||d_ii B~|| <= || sum_t t_i^2 |B_t| ||_2 = 4.02, 3.92, 3.92, 3.96. Result:

  sup_k ||B~(k)|| <= 2.9943 + 0.0762 = 3.0705,    floor >= ((1 - r)/3.0705)^2 = 0.1047.

The grid maximum sits at k = (0, pi, pi, pi) and equals the true sup of the optimal B (1/sqrt(0.1115)).
The plain checker takes eigenvalues from LAPACK with a 1e-9 margin. Section 3a removes that trust.
A 16^4 grid (8 seconds) already gives 0.0907.

## 3a. Rigorous rounding (added). Proved, given IEEE double and one library accuracy assumption.

`check_fiber_floor_rigorous_20261216.py` (about 5 minutes) recomputes every norm in Sections 2 and 3 without an
eigensolver or SVD. For a PSD matrix P with computed approximation M_0, ||P - M_0||_F <= E_0, it squares 12 times in
floating point and carries the error E_{j+1} = E_j(2||M_j||_F + E_j) + gamma||M_j||_F^2 from Higham's product bound
|fl(AB) - AB| <= gamma |A||B|; then lambda_max(P) <= (||M_12||_F + E_12)^{1/4096}, which loses at most a factor 1.0005.
Nonnegative sums (the abs-operator matrices for r and a2_i) get the relative bound gamma_n. The grid values of B~(k)
come from short dot products and a 32 x 32 radix-2 FFT; Higham's Thm 24.2 gives about 4e-13 Sum_t|B_t| per entry if
the FFT library's twiddle factors are good to 10 u, and the checker adds 1e-10 ||Sum_t|B_t| ||_F instead (250 times that).
Result: r <= 0.006335, every grid point <= 2.99435 (a 5-step squaring bound already settles all of them), b <= 3.07058,
**H >= 0.104723**. So 0.1047 stands with rigorous rounding.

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
* Proved with explicit rounding-error bounds (Section 3a): the grid bound 2.99435 of ||B~|| on 32^4 points. The one
  outside assumption is the FFT library's twiddle accuracy (10 u), covered 250 times over.
* Checked: the true floor 0.112 by sampling; the certified 0.1047 is within 7%.
* Not covered: twisted background (#99's 2/121 at any holonomy is still what the twisted route uses), the
  numerical symbol route of #148 at gamma = 0.1 (10^40.54 checked) is still below the proved 10^44.64, multi-step,
  and the mass gap itself.

## Handoff note for Codex Astra 2

* **Proved here (the grid step with explicit rounding bounds, Section 3a):** flat fiber floor H >= 0.1047 (was 2/121), via a range-4
  left inverse B~ of the curl map D, remainder 0.0063, and a 32^4 grid with an interpolation error bound; exact
  weighted factorization Herm(psi H psi^-1) = D_c* D_c - E* E giving a better RW1 floor. One RG step now at
  beta >= 10^44.64 with proved constants (was 10^49.43 in #150).
* **Open:** the twisted route is done in #152; a weighted floor at gamma ~ 0.1 (the D_c/E split loses too much there, true
  value 0.09); multi-step.
* **Next step:** apply the left-inverse certificate to the twisted Hessian (holonomy-dependent D), or tighten E*E
  against D*D to reach gamma ~ 0.1 with proved constants.
* **Run:** `python3 check_fiber_floor_left_inverse_20261216.py` (about 3 minutes; pass a smaller grid size, e.g. 16,
  for a quick 0.0907 floor) and `python3 check_fiber_floor_rigorous_20261216.py` (about 5 minutes, rigorous rounding).
