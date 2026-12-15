# The non-Gaussian unit bound (NG) for the one-step fiber gas

Date: 2026-12-16. Stacked on #145 (`research/fiber-connected-unit-repair-20261216`).
Checker: `python3 check_fiber_ng_unit_bound_20261216.py` (numpy only, about a minute, 4 lines, ALL PASS).

## 0. What this note does

#145 repaired Step 1 of #126 without the false exact locality (I1). It split the
one-step fiber partition function into units (large-field components chained
within a separation d*), proved the Gaussian multi-unit terms are tiny (Lemma W),
and left one hypothesis open:

* (NG1) the non-Gaussian part of the good-region activity costs at most A_NG per
  absorbed block, and
* (NG2) its multi-unit part (the part of log Z that is not a sum of one-unit terms)
  is at most nu_NG per absorbed block, with nu_NG small.

#145 Section 4a checked this in an exact 1D toy. This note proves (NG1) and (NG2)
in 4D, given one hypothesis (R) on the polymer bounds of #91/#123 that is labeled
a guess below. The price is a larger A_NG and a larger d*:

| | #145 (NG assumed, A_NG = 45) | this note |
|---|---|---|
| A_NG per absorbed block | 45 (assumed) | 2324 (proved given R) |
| separation d* | 6139 | 15639 |
| multi-unit nu_NG | assumed | 4.7e-8 |
| one step converges at | 10^50.15 | 10^51.67 (10^51.07 without the R cost) |

The conditional Poisson <= 16 route of #126/#145 (10^40.66) does not survive: with
honest one-body costs, small absorbed cubes pay a huge near-volume, and the best
over L is 10^54.04. So the proved route is now the only one, at 10^51.67.

This is still one renormalization step at enormous beta. It is not the mass gap.

## 1. Setup

Fix the large-field set B (union of the units U_1, ..., U_r of #145) and the width-1
small-field corridor around it (#96, #123 Theorem G). Conditioned on the corridor
values b_corr (|b| <= rho_c per coordinate), the good region Omega splits into
connected pieces, and on each piece #123 Theorem G writes

  Z_Omega(b_corr) / Z_Omega^Gauss(b_corr) = exp( sum_X Phi(X) )

where the cluster activities Phi(X) come from the analytic good gas (#91 small-field
cluster expansion, #123 strip cutoff). Each Phi(X) is, by the BKAR forest formula,
an average over forests F and parameters s in [0,1]^F of

  E_{Sigma_K, m_K}[ H_X ]

where H_X is a product of local, strip-analytic polymer factors, Sigma_K = s o C_Omega
is the Hadamard product of the BKAR interpolation matrix with the Dirichlet
covariance of Omega, and m_K is the harmonic (Dirichlet) extension of b_corr.

Two facts carry over unchanged from #117/#118:

* Sigma_K is PSD with lambda_min >= 1/176 (Schur product theorem: the BKAR matrix is
  PSD with unit diagonal).
* |C_Omega(x, y)| <= K e^{-gamma |x - y|} with K = 578.6, gamma = 0.02 (#117 RW1, any
  domain, torus by universal-cover periodization).

The Gaussian part is #145 Lemma W. What is left is how Phi(X) depends on the parts
of B that X does not touch, and how big Phi(X) is near B.

## 2. Lemma M (multi-affine interpolation stays PSD). Proved, checked.

Let J index a set of units. For each subset S of J let (Sigma(S), m(S)) be the
covariance and mean seen by X when exactly the units in S are present. Define
Sigma(z), m(z) on [0,1]^J by multi-affine interpolation of the vertex values.
Then Sigma(z) is a convex combination of PSD matrices, so it is PSD, and the
Moebius mixed difference over J equals the integral of the mixed derivative:

  Delta_J g = integral over [0,1]^J of d_J g(z) dz,   g(z) = E_{Sigma(z), m(z)}[H].

Checker line 1 tests PSD at 1500 random interpolation points.

## 3. Lemma H (heat-equation partition formula). Proved, checked.

Because Sigma and m are multi-affine, every second derivative in a single z_j
vanishes. The Gaussian heat equation d_Sigma E[H] = (1/2) E[D^2 H], d_m E[H] = E[DH]
and Faa di Bruno give

  d_J g = sum over set partitions pi of J of
          E[ prod over blocks P of pi of ( (1/2) d_P Sigma : D^2 + d_P m . D ) H ].

H is analytic on the strip |Im b| <= rho (rho = 3, half the #123 strip). Cauchy
estimates for |pi| first-order and second-order operators give

  |Delta_J g| <= ||H||_rho  sum_pi (2|pi|)! rho^{-2|pi|} prod_P ( (1/2)||d_P Sigma||_1 + rho ||d_P m||_1 ).

Checker line 1 compares this to exact values for H = prod_c (1 + 0.5 cos b_c) at
rho = 1, where every Gaussian expectation is a closed-form sum of characteristic
functions. Over 300 random examples (2 or 3 interpolation coordinates, random
vertex covariances and means), the ratio |exact| / bound is at most 0.001.

## 4. Lemma reach (how far a unit is felt). Proved.

Let d be the block distance from a cluster site to a unit. Two things change when
the unit is switched on or off.

* Covariance. Switching a unit changes the Dirichlet domain, and by #117 RW1 the
  change at a site at distance d is at most
  c(d) = min(60.5, K sqrt(T_2(d))),  T_a(d) = sum_{d' >= d} shell(d') e^{-a d'}.
* Mean. The conditional mean of the good field is a harmonic extension of the
  corridor data (Markov property: given the corridor, the inside does not see
  anything else). Its change is at most
  mu(d) = 45 * 2 rho_c * K * T_1(d) * rowS,
  with the crude Poisson row sum rowS = K' * T_1(0) = 1.29e16 (#123's 4.6e15 bound
  redone with this note's K').

Per block of the cluster, Lemma H then charges

  q(d) = 45 * 176 * c(d)^2 / rho^2 + 2 mu(d) / rho

for each unit at distance d. Because the mean term is linear in rho_c and rowS is
crude, q(d) stays above 2 out to about 5247 blocks at rho_c = 3.4e10. Call this the
near distance. It is the main cost of this note.

## 5. Prop NG1 (one-body cost). Proved given (R) and the #91/#123 representation.

For a unit of absorbed cube side L, the one-unit non-Gaussian term is at most

  A_NG(L) * L^4,   A_NG(L) = 0.19 + sigma' sum_{d >= 1} N_L(d) min(2, q(d)) / L^4,

with N_L(d) = (L+2d)^4 - (L+2d-2)^4 the number of blocks at distance d from the cube
and sigma' = 0.19 / (0.009 e) = 7.77 the #123 cluster sum per site at KP rate 0.009.
The min(2, .) is the trivial bound |Delta| <= 2 sup |Phi| at sites where Lemma H is
worse than doing nothing, together with min(2, a+b) <= min(2, a) + min(2, b).

At the proved absorbed side L = 4233 (#126's d0 = 2116), A_NG = 2324 per absorbed
block. Most of it is the near shell where the crude mean-shift term is large.

## 6. Prop NG2 (multi-unit terms). Proved given (R).

Units are d*-separated (#145), so any site is within d*/2 of at most one unit, and
at most (n+2)^4 units sit in the shell of radius n d*/2 around a given unit.
Two routes connect units, and both are summed:

* Far route: a cluster touches one unit and feels the others through Lemma H.
  With q_far = sum_{n >= 1} (n+2)^4 q(n d*/2), the m-unit terms sum to
  vf * sum_m Bell(m+1) (2m+2)! 0.19 ((2m+2)/(0.009 e))^(2m+2) q_far^m,
  where vf = 1 + sum_d N_L(d) min(2, q(d)) / L^4 is the near-volume factor.
* Bridge route: one cluster spans from the near region of one unit to the near
  region of another. Its activity decays at the KP rate 0.009 per block over the
  gap d* - 2 * (near distance), giving vf * 4 * 0.19 * e^{-0.009 (d* - 2 d_near)}.

d* is raised until both together are at most 1e-7 per absorbed block. At the proved
route this gives d* = 15639 and nu_NG = 4.7e-8. The factorials in the far series
are beaten by the geometric decay of q_far in d*; the bridge route is what sets d*.

## 7. Lemma E (boundary-energy cross terms). Proved.

The Gaussian normalization at fixed corridor data carries a boundary energy
(1/2) <b_corr, (Dirichlet-to-Neumann) b_corr>. Its one-unit part is >= 0 and only
helps. Its multi-unit part is a cross term between corridors of different units,
bounded by

  94.5^2 * 45 rho_c^2 * K * T_1(d*) * K'

per corridor block, which is 3e-84 at the proved route.

## 8. Hypothesis (R). Guess.

The cluster representation of #91/#123 is stated with bounds on the strip
|Im b| <= 6 in the norms used there. Lemma H needs sup-norm bounds of the polymer
factors H_X on the half-strip rho = 3. I expect this to follow by redoing #123
Prop H3 at radius 3, at the cost of the small-field threshold growing by about a
factor 4 in beta (the #123 smallness condition is quadratic in the strip radius).
The checker reports the threshold with this cost (10^51.67) and without it
(10^51.07). (R) is not proved here.

## 9. Threshold

The #126/#145 threshold loop with A = n_b + alpha + A_G + A_NG + nu_NG + E_bd per
absorbed block, the #93 large-field cost, the Haar entropy, and the entropy of
unit positions at separation d*, converges at

* beta >= 10^51.67 (with the R cost), 10^51.07 (without it). Checker line 3.

The #126 shortcut (Poisson <= 16, absorb L^4 with reach 3) needed a small one-body
cost at small L. With the near shell of Section 4, small cubes pay roughly the
whole near volume per absorbed block, and the best over L in {3, 101, 1001, 2001,
4001, 8001} is 10^54.04 at L = 3. Checker line 4. So the conditional 10^40.66 of
#145 is withdrawn: it rested on A_NG = 45, which is not what the honest bound gives.

## 10. Status

* Proved: Lemma M, Lemma H, Lemma reach, Lemma E.
* Proved given (R) and the #91/#123 cluster representation: Prop NG1, Prop NG2.
  The write-up of NG1/NG2 is at sketch level for the bookkeeping of forests across
  units (standard BKAR plus Lemma H per forest term).
* Checked: Lemma M and Lemma H numerically, all constants and thresholds.
* Guess: (R) and its factor-4 cost.
* Withdrawn: #145's conditional threshold 10^40.66 (it assumed A_NG = 45).
* Not touched: multi-step RG and the gap at beta ~ 1.

## Handoff note for Codex Astra 2

* Proved here: #145's open (NG) hypothesis, given (R). Units now need separation
  d* = 15639; one step converges at beta >= 10^51.67 (10^51.07 without the R cost).
* Open: (R), sup-norm polymer bounds on the half-strip |Im b| <= 3. Route: redo #123
  Prop H3 at radius 3 and track the constant.
* Biggest lever: the near distance (about 5247 blocks) comes from the crude Poisson
  row sum 1.29e16 in the mean shift. The true Poisson constant is about 16 on tested
  sets (#123 commit 12cf197). A proved row sum of size O(K) would shrink the near
  shell to a few hundred blocks and bring the threshold down by several decades.
* Run: `python3 check_fiber_ng_unit_bound_20261216.py` (about a minute, expect 4 lines
  and ALL PASS).
