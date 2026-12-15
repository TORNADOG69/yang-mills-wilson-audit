# Sharper decay and row-sum constants for the flat one-step fiber

Date: 2026-12-16. Stacked on #147 (`research/fiber-ng-unit-bound-20261216`).
Checker: `python3 check_fiber_symbol_decay_20261216.py` (numpy + scipy, under a minute, 4 lines, ALL PASS).

## 0. Summary

Every one-step threshold since #117 rests on one pair of constants: the
Combes-Thomas rate gamma = 0.02 and K = 1/lambda_gamma = 579 from #117's RW1 bound
lambda_gamma = 2/121 - 74 (cosh gamma - 1). Two separate losses sit on top of that pair:

1. **Volume sums.** Every l_inf row sum (Poisson kernel, mean shift, #123's d0) was
   bounded by summing the pointwise decay K e^{-gamma d} over the lattice, which costs a
   factor ~ 384/gamma^4 = 2.4e9. Cauchy-Schwarz against the weighted l_2 bound costs only
   the square root of that (Lemma CS). This is proved and uses only #117's constants.
2. **The rate itself.** RW1 subtracts the whole crossing norm 74 from the certified floor
   2/121, so it dies at gamma = 0.021. The exact Hermitian part of the shifted symbol stays
   above 0.09 out to gamma = 0.1 (and positive to about 0.17 in the worst direction). With
   linear weights, that full-lattice floor transfers to every Dirichlet set (Lemma LW,
   proved). The value of the floor at gamma = 0.1 is checked numerically, not certified.

| | #147 as is | + Lemma CS (proved constants) | + symbol constants (checked) |
|---|---|---|---|
| Poisson row sum | 1.29e16 | 8.54e9 | 2.01e7 |
| #123 Poisson p, d0 | 4.64e15, 2117 | 1.85e10, 1415 | 3.15e7, 187 |
| #123 small-field KP threshold | 10^34.15 | 10^34.15 | 10^28.75 |
| #145 Gaussian separation | 6139 | 6139 | 962 |
| near distance (#147) | 5247 | 3508 | 531 |
| A_NG per absorbed block | 2321 | 2353 | 631 |
| separation d* | 15579 | 12059 | 1942 |
| one step converges at | 10^51.67 | **10^50.98** (10^50.38 without R) | **10^41.60** (10^41.00 without R) |

Still one renormalization step at enormous beta. Not the mass gap. The twisted
background (#115/#116) is not covered by Lemma LW and keeps #117's constants.

## 1. Lemma LW (linear weights transfer to every Dirichlet set). Proved.

Let M be the flat fiber Hessian on Z^4 x C^45 (Codex #80's integer kernel, block range 1,
K_{-d} = K_d^T), with symbol M^(k) = sum_d K_d e^{i k.d}. For a direction mu and a sign,
put W = e^{gamma x_mu}. Then W M W^{-1} is translation invariant with symbol
sum_d K_d e^{i k.d} e^{gamma d_mu}, and its Hermitian part has symbol

  H_{gamma,mu}(k) = sum_d K_d e^{i k.d} cosh(gamma d_mu).

Define lambda(gamma) = min over mu and k in [0, 2pi]^4 of lambda_min H_{gamma,mu}(k).

**Lemma.** For every Dirichlet set Omega (any set of blocks, finite or infinite) and either
sign, Re <v, W M_Omega W^{-1} v> >= lambda(gamma) |v|^2 for all v supported in Omega.

*Proof.* M_Omega = P M P is a principal submatrix, W is diagonal, so W M_Omega W^{-1} =
P (W M W^{-1}) P and the numerical range of a compression lies in that of the operator,
which is the union over k of the spectra of H_{gamma,mu}(k). QED.

Consequences, exactly as in #117 (the weighted resolvent is the inverse of the weighted
operator, whose real part is >= lambda):

* ||e^{gamma x_mu} C_Omega e^{-gamma x_mu}||_2 <= 1/lambda for each mu and sign.
* Pointwise: ||C_Omega(x, y)|| <= e^{-gamma d(x,y)} / lambda with d the l_inf block distance
  (pick mu and the sign realizing the maximum of |x_mu - y_mu|).
* Range-1 complex perturbations E with Schur norm eta keep Re >= lambda - e^gamma eta, so the
  analyticity domain of #117 carries over with the new lambda.
* Torus: periodic lift, as in #117 (the lifted domain is a Dirichlet set of Z^4).

Checker line 1 tests the lemma on the 2^3 x 6 box (transverse period 2, open along mu = 0)
and 7 random Dirichlet subsets: the Re numerical range is >= 0.0913 >= 0.09, and every
block entry satisfies ||C(x,y)|| <= 0.5 e^{-0.1 |x_0 - y_0|}/0.09.

## 2. The shifted floor at gamma = 0.1. Checked, not certified.

Grid 10^4 per direction plus Nelder-Mead from the 6 lowest grid points:

| mu | 0 | 1 | 2 | 3 |
|---|---|---|---|---|
| min_k lambda_min H_{0.1,mu}(k) | 0.09089 | 0.10999 | 0.10849 | 0.10793 |

We use lambda_s = 0.09, so K_s = 11.1 and gamma_s = 0.1. For comparison the unshifted
floor is about 0.112, while the certified floor of #98 is 2/121 = 0.0165.

Why not certified yet: the lowest band is nearly flat (lambda_min < 0.2 at every sampled
k, gap to the next band ~0.16), while the other bands reach 111. A grid certificate with
a Lipschitz or second-order remainder needs cells of side ~1e-2 in 4D, about 1e10 cells.
Section 6 lists better routes.

## 3. Lemma CS (row sums by Cauchy-Schwarz). Proved.

For any weight psi with W C W^{-1} bounded by 1/lambda in l_2 (RW1: any 1-Lipschitz psi;
Lemma LW: the 8 linear weights +-x_mu) and any set S of sites,

  sum_{y in S} |C(x_i, y_j)| <= sqrt( w * 45 * sum_{blocks y in S} e^{-2 gamma d(x,y)} ) / lambda,

with w = 1 for distance weights and w = 8 for linear weights (split S into the 8 cones
where +-(y_mu - x_mu) = d(x,y), Cauchy-Schwarz in each, then sum sqrt over cones <=
sqrt(8 * total)). The lattice sum is T_{2gamma}(d) ~ 384/(2 gamma)^4 instead of
T_gamma(d) ~ 384/gamma^4 for the crude bound, and the decay rate in d is unchanged.

Applied to:

* the Poisson row sum of #147 (harmonic extension of corridor data, operator norm of the
  weighted crossing coupling <= 176 e^gamma by Schur): 1.29e16 -> 8.54e9 (proved);
* #123 Prop L's Poisson constant p and the absorption distance d0 = log(4p)/m:
  4.64e15 -> 1.85e10, d0 = 2117 -> 1415 (proved);
* #147's mean-shift tail sum_{d(x,y) >= d} |C(x,y)| and covariance reach c(d).

The true l_inf norm of C on the test domains is 20.8 (#123 found ~16 on its sets), so even
the CS bound is far from sharp.

## 4. Thresholds

Same loop as #147 (#126 large-field cost, Haar entropy, #145 Lemmas J/W, #147 NG1/NG2 and
Lemma E), with:

* (P) #117/#123 constants and Lemma CS: **one step converges at beta >= 10^50.98**
  (10^50.38 without #147's (R) cost). Proved, given #147's (R).
* (C) symbol constants gamma_s = 0.1, K_s = 11.1 in #91's (H1), #123's KP formula (shift
  -5.40 decades), #145's Lemma W separation, #147's reach and KP rate gamma_s/2:
  **10^41.60** (10^41.00 without R). Checked.

Checker lines 3-4. Line 4 also reproduces #147's 10^51.67 from the old constants.

## 5. Status

* Proved: Lemma LW, Lemma CS, threshold (P) 10^50.98 given #147's (R).
* Checked: the shifted floor lambda(0.1) >= 0.09 (numerical minimum 0.0909), threshold
  (C) 10^41.60.
* Not covered: twisted backgrounds (#115/#116 keep RW1); the gap at beta ~ 1.

## 6. Next

* Certify lambda(gamma_s) >= lambda_s. Ideas: (a) reduce along mu by the matrix
  Fejer-Riesz / KYP lemma (degree-1 trigonometric polynomial in k_mu) and certify a
  45x45 Riccati solution on a 3D k' grid; (b) a local sum-of-squares certificate on a
  2^4 window in the style of #98, with the shifted coefficients; (c) certify a smaller
  gamma (say 0.05, floor 0.106) first, where the margin over 2/121 is large.
* With a certified floor, (C) becomes the proved threshold.

## Handoff note for Codex Astra 2

* Proved here: Lemma LW (full-lattice linear-weight floor -> every Dirichlet set) and
  Lemma CS (Cauchy-Schwarz row sums). With #117's proved constants the one-step threshold
  drops from 10^51.67 to 10^50.98.
* Checked: the shifted symbol floor 0.09 at gamma = 0.1 (min over k 0.0909, direction 0).
  With it the threshold is 10^41.60.
* Open: certify that floor (Section 6), then rerun line 4 of the checker.
* Run: `python3 check_fiber_symbol_decay_20261216.py` (under a minute, 4 lines, ALL PASS).
