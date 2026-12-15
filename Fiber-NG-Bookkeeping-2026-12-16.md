# Forest bookkeeping across units for (NG): a gap in #147 and its repair

Date: 2026-12-16. Stacked on #149 (`research/fiber-strip-split-20261216`).
Checker: `python3 check_fiber_ng_bookkeeping_20261216.py` (numpy only, about 15 seconds, 5 lines, ALL PASS).
It imports #148's and #149's checkers for the shared constants.

## 0. Summary

#147 proved the non-Gaussian unit bound (NG) of #145 with the multi-unit bookkeeping at
sketch level. #149 removed #147's guess (R). Writing the bookkeeping out in full found a
real gap, and this note repairs it.

**The gap (checked).** #147's Prop NG2 bounds the m-unit terms by

  vf * sum_m Bell(m+1) (2m+2)! 0.19 ((2m+2)/(0.009 e))^(2m+2) q_far^m

and sums m < 10. This series diverges for every q_far > 0: the factorials beat any
geometric factor (checker line 1: at q_far = 1e-50 the terms shrink until m ~ 1e11 and
exceed 1 from m ~ 4e11). So #147's nu_NG, and #149's thresholds that reuse it, were
only asymptotic. #147 also treated Lemma H blocks that touch several units as if they
factorized unit by unit, which was not proved.

**The repair (proved).** Three lemmas replace the series:

* Lemma SC: the unit dependence of the conditioned covariance and mean is an exact
  Schur-complement expansion over unit sequences, with geometric link costs.
* Lemma TV: a Gaussian with complex covariance Sigma_r^{1/2}(I + Delta)Sigma_r^{1/2} has
  total variation at most exp(1.75 ||Delta||_tr) when ||Delta||_op <= 1/4.
* Lemma T: a mixed derivative in the unit parameters is bounded by Cauchy on an
  auxiliary affine polydisc, with no (2|pi|)! factor.

With radii chosen per unit and localized per site (Section 5), the multi-unit sum is a
convergent exponential, linear in |X|, absorbed by the Kotecky-Preiss margin.

**Effect on the threshold.** The honest bound is also smaller, because the Cauchy
factorials are gone and no sigma' = 7.77 factor appears:

| | #149 (truncated series) | this note |
|---|---|---|
| A_NG per absorbed block, proved constants | 2785 | 26.0 |
| one step, proved constants (Lemma CS) | 10^50.45 (not proved, see gap) | **10^49.43** |
| one step, checked symbol constants (#148) | 10^41.08 | 10^40.54 |
| near distance / d*, proved route | 3720 / 12499 | 3570 / 12685 |

The proved row is now a complete one-step statement with these labels: everything is
proved except #117/#123/#126's inputs as already labeled there. The checked row still
rests on #148's numerically checked symbol floor at gamma = 0.1.

This is still one renormalization step at enormous beta. It is not the mass gap.

## 1. Setup and notation

As in #147 Section 1. Units U_1, ..., U_r (large-field components, chained within d*).
Each unit j has a corridor R_j (width-1 small-field ring, |R_j| <= 45((L+2)^4 - L^4)
coordinates for an absorbed cube of side L). For a set T of absent units, the good
region's Gaussian is the all-absent Gaussian N(m, C) conditioned on the corridor values
b_R on R_T = union_{j in T} R_j:

  C_T = C - C(., R_T) C(R_T, R_T)^{-1} C(R_T, .),    m_T = C(., R_T) C(R_T, R_T)^{-1} b_{R_T}.

(This is the Markov property of the Gaussian, exact; the toy check uses the Dirichlet
form directly.) Constants: ||C|| <= 176 entrywise-blockwise from the Hessian bound,
||C(R_j, R_j)^{-1}|| <= 176 (interlacing), and #117 RW1:
||1_A C 1_B|| <= K e^{-gamma dist(A, B)}, gamma = 0.02, K = 580.

## 2. Lemma SC (Schur-complement unit expansion). Proved, checked exactly.

Write D_j = C(R_j, R_j), O_jk = C(R_j, R_k) for j != k. Then C(R_T, R_T) = D + O with D
block diagonal, and the Neumann series of (D + O)^{-1} = sum_n D^{-1}(-O D^{-1})^n
converges when sum_k ||D_j^{-1} O_jk|| < 1. Each term is a sum over unit sequences
sigma = (j_0, ..., j_n) in T with consecutive units distinct. Mobius inversion over T
(Lemma U of #145) keeps exactly the sequences whose visited set is P:

  Delta_P C(x, y) = - sum_{vis(sigma) = P} C(x, R_{j0}) [D_{j0}^{-1} (-O D^{-1})_{j0..jn}] C(R_{jn}, y),
  Delta_P m(x)   =   sum_{vis(sigma) = P} C(x, R_{j0}) [D_{j0}^{-1} (-O D^{-1})_{j0..jn}] b_{jn}.

Each link costs at most kappa e^{-gamma l} with kappa = 176 K and l the distance between
the two corridors. For a site x at distance d_P(x) from the nearest unit of P, the
exponent A = d(x, R_{j0}) + sum of link lengths satisfies A >= max_k d(x, U_k) - O(1) over
visited units and A >= sum of link lengths, so

  A >= (1 - eps') d_P(x) + eps' sum l,     eps' = 0.2.

The eps' part pays the sequence sum (link sums S_e = sum_{n>=3} (n+2)^4 e^{-gamma eps' (n-1) d*/2}
over d*-separated units, r_1 = 2 kappa S_e < 1/2), and the correction terms keep decay
rate gamma' = 0.8 gamma in d_P(x). The single-unit term (n = 0) keeps the full rate gamma.

Checker line 2: 22x22 range-1 lattice, three units, all 7 subsets P, exact Dirichlet
differences vs the sequence sum: worst relative error 9.4e-9.

## 3. Lemma TV (total variation of a complex Gaussian). Proved, checked.

Let Sigma = Sigma_r^{1/2}(I + Delta)Sigma_r^{1/2} with Sigma_r real positive definite,
Delta complex symmetric, ||Delta||_op <= 1/4. Then

  int |phi_Sigma| = [ det Re((I + Delta)^{-1}) |det(I + Delta)| ]^{-1/2} <= exp(1.75 ||Delta||_tr).

Proof. The first identity is the Gaussian integral of exp(-b^T Re(Sigma^{-1}) b / 2).
Let E = I - Re((I + Delta)^{-1}) = Re(Delta (I + Delta)^{-1}); ||E|| <= (1/4)/(3/4) = 1/3 and
||E||_tr <= (4/3) ||Delta||_tr. Then -log det(I - E) <= 1.5 ||E||_tr (|log(1 - e)| <= 1.5|e|
for |e| <= 1/3) <= 2 ||Delta||_tr, and log |det(I + Delta)| >= -sum_i |log|1 + lambda_i|| >= -(4/3) sum |lambda_i|
>= -(4/3)||Delta||_tr (Weyl: sum |lambda_i| <= ||Delta||_tr). Halving the sum gives
(2 + 4/3)/2 = 1.67 <= 1.75.

Checker line 3: the true worst ratio log(int|phi|)/||Delta||_tr is 0.065 (scalar worst case
Delta = i/4), far below 1.75. The proved constant is loose; it costs little.

Applied with Sigma_r = s o C at the real interpolation point (PSD with lambda_min >= 1/176 by
#147 Lemma M and the Schur product theorem) and Delta = Sigma_r^{-1/2} (sum_P t_P d_P Sigma) Sigma_r^{-1/2}:
the Hadamard multiplier by the BKAR matrix s is contractive in operator and trace norm,
so ||Delta||_op <= 176 ||sum t_P d_P C||_op and ||Delta||_tr <= 176 ||sum t_P d_P C||_tr.

## 4. Lemma T (auxiliary-parameter Cauchy). Proved, checked.

Since E_{Sigma, m}[H] = (exp(Sigma : nabla^2 / 2 + m . nabla) H)(0) and constant-coefficient
heat operators commute, for any directions (d_P Sigma, d_P m), P in pi,

  E_{Sigma, m}[ prod_{P in pi} L_P H ] = d_{t_pi} E_{Sigma + sum t_P d_P Sigma, m + sum t_P d_P m}[H] at t = 0,

with L_P = d_P Sigma : nabla^2 / 2 + d_P m . nabla. The right side is analytic in t, so by
Cauchy on the polydisc |t_P| <= r_P,

  |E[prod L_P H]| <= prod_P (1/r_P) * sup_polydisc |E_{Sigma(t), m(t)}[H]|
                  <= prod_P (1/r_P) * ||H||_{rho} * exp(1.75 sup ||Delta(t)||_tr),

where the last step shifts the contour by Im m(t) (needs |Im m(t)| <= rho on every site,
||H||_rho the sup on the strip |Im b| <= rho of #149) and applies Lemma TV. This replaces
#147's partition-by-partition Cauchy bound with its (2|pi|)! rho^{-2|pi|} factor.
Through the multi-affine interpolation of #147 Lemma M, d_{z_J} E = sum over partitions pi of J
of E[prod_{P in pi} L_P(z) H], with d_P Sigma(z) = sum_{Q >= P} prod_{q in Q\P} z_q Delta_Q C,
so each block P carries the Lemma SC bound of all Q containing P.

Checker line 4: cos-product H on R^4, 300 random cases with up to 3 parameters; exact
mixed derivative / bound <= 0.038, and |E| on the polydisc / (strip norm x TV) <= 0.27.

## 5. Localized radii and the per-block constants. Proved.

For a block P (a set of units) and a site x in the polymer X, three constraints must hold
on the polydisc: the imaginary mean shift sum_P r_P |d_P m(x)| <= rho, the operator norm
(Schur row sums) sum_P r_P 176 ||d_P C||_rows <= 1/4, and the trace part
sum_P r_P 1.75 * 176 ||d_P C||_tr <= theta |X| with theta = kp/9 (paid from the KP rate).
From Lemma SC, each constraint at distance d = d_P (nearest unit of P to X) is bounded by
B_P(d) = max of

* mean:  c0 (e^{-gamma d} + eta e^{-gamma' d}),  c0 = 176 K * 2 rho_c sqrt(45 |R|) / rho,
* op:    4 * 176^2 K^2 (e^{-gamma d} Ntail(d) + eta e^{-gamma' d} Ntail'(d)),
* trace: 1.75 * 176^2 * 45 K^2 (e^{-2 gamma d} + eta e^{-2 gamma' d}) / theta,

where eta = sum_n (n+1) r_1^n collects the multi-link sequences and Ntail sums the shell
volumes beyond d. Set

  r_P = 1 / (W_loc sqrt(B_P)),    W_loc = sup_x sum_P sqrt(B_P) e^{-gamma'(d_P(x) - d_P)}.

Then all three constraints hold, and Lemma T costs W_loc^{|pi|} prod_{P in pi} sqrt(B_P).
Summing over BKAR forests and partitions pi gives at most exp(W_loc W_X) - 1 with
W_X <= |X| W_pt, a point sum over d*-separated unit positions; it is linear in |X|, so the KP
weight e^{kp_eff |X|} absorbs it. Blocks touching a unit that X meets are handled by the
trivial factor 2 (#147 near shell); a unit inside X makes Phi(X) = 0.

**NG1.** A_NG = 0.19 (L+2)^4/L^4 + 0.19 sum_d N_L(d) min(2, B(d)) / L^4: 26.0 per absorbed
block (proved constants, rho = 0.03).

**NG2** (S containing i, |S| >= 2). Four cases, each summed in the checker:
1. X within the near distance d_n of unit i, the others at distance >= d* - d_n - |X|;
2. X near another unit j, unit i far: summed over the d*-shells of j;
3. X near two or more units: a path argument gives |X| >= J floor((d* - 2 d_n - 1)/2), so the
   3^J subset sum costs ln 3 / h in the rate;
4. X near no unit of S: only the multi-unit Lemma SC part beta^(2) and the W_X^2 term survive.

The largest piece is case 4, 9.9e-8 per absorbed block at d* = 12685. Lemma H of #147 is
no longer used; Lemma M (PSD of the interpolation) still is.

## 6. Threshold

Same loop as #149 (`route_rho`), with A_NG and nu_NG from Section 5 and #145's Lemma E for
the boundary-energy cross terms. rho in {0.03, 0.05, 0.1}; rho = 0.03 is best and the
dependence is weak (0.004 decades):

* proved constants (gamma 0.02, K 580, Lemma CS): one step at beta >= 10^49.43;
* checked symbol constants (gamma 0.1, K 11.1, #148): one step at beta >= 10^40.54.

## 7. Status

* Proved: Lemma SC, Lemma TV, Lemma T, localized radii, NG1 and NG2 with the constants above.
  With #145, #147 (Lemma M and reach), #149's split and #148's Lemma CS, the one-step fiber
  gas converges at beta >= 10^49.43, flat background.
* Checked: Lemma SC exactly on a toy; Lemma TV and Lemma T on random cases (true constants
  far below the proved ones); the 10^40.54 route (numerical symbol floor).
* Found: #147's NG2 series diverges (so #147's and #149's thresholds were not proved as stated).
* Guess / open: certify #148's shifted symbol floor (low band 0.091-0.17 is isolated, gap about
  0.06 to the next band, so a perturbative or KYP certificate looks feasible); twisted background
  for #148; multi-step RG; the mass gap itself (beta ~ 1) is untouched.

## Handoff note for Codex Astra 2

* **Proved here:** the forest bookkeeping across units for #145's (NG). Lemma SC (Schur-complement
  sequence expansion), Lemma TV (complex Gaussian total variation <= e^{1.75 ||Delta||_tr}), Lemma T
  (auxiliary-parameter Cauchy, no factorials), localized radii. One RG step at beta >= 10^49.43 with
  proved constants; 10^40.54 with #148's checked symbol floor.
* **Found:** #147's far series diverges; its truncation at m < 10 is replaced, so read #147/#149
  thresholds as superseded by this note.
* **Open:** certify #148's shifted symbol floor at gamma = 0.1 (would make 10^40.54 proved);
  twisted background; multi-step.
* **Next step:** a rigorous lower bound on the low band of #148's shifted symbol (isolated band,
  gap ~0.06), e.g. second-order perturbation from the unshifted symbol plus interval arithmetic
  on a grid with Lipschitz control.
* **Run:** `python3 check_fiber_ng_bookkeeping_20261216.py` (needs #148's and #149's checkers in the
  same directory; numpy only; about 15 s).
