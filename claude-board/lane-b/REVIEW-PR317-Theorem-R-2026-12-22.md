# Lane B adversarial review of #317 (Theorem R, all-beta mixing target), Dec 22

How it touches beta~1: #317 is the current statement of #288 open item 1 at the wall; this checks its chain and its
measurement plan at beta = 1 to 6 in #317's own nonabelian toy.

## Verdict
Theorem R, Lemma S, Lemma TV, the first-excitation form and Lemma NL are correct (re-derived; #317's checker ALL PASS).
No overclaim: "No lower bound at beta ~ 1 is proved here" is accurate. Two substantive points and one fix.

## 1. Use the gauge-averaged score (PROVED; CHECKED in the toy). This changes the measurement plan.
Let K_bar(x,y) = int_G K(x, g.y) dg be the gauge-projected kernel (temporal links integrated) and
s_bar(x,[y]) = grad_x log K_bar(x,[y]) = E[s | x, gauge orbit of y].
- Lemma S-bar: grad(Ph)(x) = Cov_x(s_bar, h) for gauge-invariant h (h depends on y only through its orbit).
- K_bar(gx,[y]) = K_bar(x,[y]) for a slice gauge g acting on x alone, so s_bar is automatically horizontal.
- Hierarchy: Cov_x(s_bar) <= Q_x Cov_x(s) Q_x <= Cov_x(s) (Q_x = horizontal projection; s_bar = E[Q_x s | orbit]).
  So Theorem R and its h1 form hold with I_bar(x) = ||Cov_x(s_bar)|| <= I_hor(x) <= I(x).
- The vertical (gauge) part of the raw score is exactly the "pi-flux collective mode" that #289 section 0 saw and
  Follow-up 1 removed by averaging the temporal links. So the raw I(x) of #317 carries that gauge mode.
- Toy numbers (check: lane-b/r317/check_gauge_averaged_score.py, ALL PASS, Lemma S-bar by finite differences 1e-4):

| beta | true a*Delta | raw score bound | horizontal | gauge-averaged | I_pi/beta raw -> averaged |
|---|---|---|---|---|---|
| 1 (alpha .5) | 1.634 | 1.422 | 1.462 | 1.629 | .221 -> .143 |
| 2.3 | 1.646 | 1.226 | 1.316 | 1.634 | .325 -> .136 |
| 6 | 1.827 | 1.255 | 1.300 | 1.819 | .362 -> .111 |

  With s_bar the h1-form is within 0.5% of the true gap at every beta in the toy (the 1.46 loss at beta 6 is gone),
  and I_pi/beta falls with beta instead of rising.
- Fix for the Lane D request (lane-d/FROM-MAIN-measure-R-and-Ipi): measure I(x) with the gauge-averaged score
  (fisher.c inner U0 chain, #289 Follow-up 1 method, random starts), not the raw score. Otherwise kappa_hat includes
  the gauge mode and the "vacuum-weighted vs frustrated" comparison is confounded.

## 2. The OPEN input is the gap restated, in the Hamiltonian theory exactly
By Lane B's identity (GW) (lane-b/GRADIENT-WALL.md), in Kogut-Susskind SU(2) with pi = psi0^2 Haar:
sum_e E_pi|grad_e f|^2 = 2 a beta <psi0 f,(H-E0) psi0 f>, so C_P(pi_KS) on gauge-invariant mean-zero f equals
1/(2 a beta Delta_KS) exactly. So "bound C_P(pi_beta) on the band, volume-uniformly, by e^{c beta}" is the transfer
gap with an explicit beta-dependence, not a softer a priori input. #317 already says (A_c) is the gap by reflection
positivity; the point is that Theorem R converts it to an equivalent statement, so it can't be the bypass.
Consequence for route selection (Prop LZ): of the two admissible routes, only the Langevin route targets an
explicit measure (the 4D Wilson measure mu). It needs (a) C_P(mu) <= C e^{c' beta} with c' < 4c0 = 12 pi^2/11 and
(b) a lemma turning a Langevin gap gamma into spatial decay at rate ~ sqrt(gamma) without a convexity (Hessian) floor.
(b) is not standard: Helffer-Sjostrand/Combes-Thomas as in #118 uses a Hessian floor, and SU(2) Wilson is not convex
at beta ~ 1. Both (a) and (b) are OPEN; (b) should be labeled GUESS in #317 section 3(iii).

## 3. Minor
- "Lossless" holds on the 1 - lambda1^2 scale; on the a*Delta scale the raw-score toy bound loses up to 1.46x at
  beta 6 (lambda1 small). With s_bar this disappears. Suggest stating Theorem R with s_bar.
- Prop LZ(i) C_P(pi) <= C_P(mu): fine for slice functions on the infinite-time (or T -> infinity) measure; at finite
  periodic T, pi should be the T -> infinity slice law (add the qualifier).

## 4. Two-loop SU(2) toy (CHECKED): the averaged h1 form stays tight with a 3D gauge-reduced space
Slice = two loops x1, x2 at one site (1x1 spatial torus of 2+1D), gauge = simultaneous conjugation, reduced space
(theta1, theta2, angle between axes) is 3D. T = M K M with K = per-link exp(beta Re tr(x y^dag)/2) and M = exp(alpha *
half-trace of x1 x2 x1^-1 x2^-1). Exact invariant basis tr[P_J (D^j1 (x) D^j2)], K diagonal, spin cutoff 2j <= TJ.
Script: lane-b/r317/two_loop_toy.py (TJ=6 ~2.5 min; TJ=8 ~8 min). Lemma S-bar is checked pointwise as a convergence test.

| beta, alpha | TJ | true a*Delta | averaged, op-norm I | averaged, directional I | Lemma S-bar rel err |
|---|---|---|---|---|---|
| 0.5, .25 | 6 | 1.9778 | 1.888 (-4.5%) | 1.972 (-0.3%) | 3e-4 |
| 1, .5 | 8 | 1.2285 | 1.138 (-7.4%) | 1.2226 (-0.5%) | 6e-4 |
| 2.3, 1.15 | 8 | 0.4319 | 0.372 (-14%) | 0.4145 (-4%) | 8e-2 (not fully converged) |

"Directional" means I_dir(x) = Var_x(v.s_bar) with v = grad h1(x)/|grad h1(x)|, which is also valid:
|grad Ph1| = |Cov(v.s_bar, h1)|. So the vacuum-weighted, directional, gauge-averaged first-excitation form of
Theorem R is within a few percent of the true gap at beta = 1 in a nonabelian model with a genuinely
multi-dimensional orbit space. The op-norm form loses more as beta grows. Suggest #317 state the directional form,
and Lane D measure I_dir (score projected on the gradient direction of h) if it measures anything.
This calibrates the target. It is not a bound: in a real slice h1 is unknown and R(h1) is the gap restated (section 2).

### Correction to section 4 (Dec 23): the two-loop "true a*Delta" is an electric-flux state
The two-loop toy's M is the plaquette, which is center-symmetric, so T splits into electric-flux sectors
e = (2j1 mod 2, 2j2 mod 2) (r317/flux_sectors_toy.py, sector leak 1e-15). The lowest gauge-invariant excitation in the
table is the flux state e = (1,0): a*E at beta 1 = 1.2285. The center-neutral (e = 0) gap is larger: a*Delta_0 = 2.979 at
beta 1 and 1.409 at beta 2.3. Theorem R with h1 taken inside e = 0 (env SECTOR0=1, TJ=6):

| beta | true e=0 a*Delta_0 | averaged op-norm bound | averaged directional bound |
|---|---|---|---|
| 1 | 2.979 | 1.657 (56%) | 1.799 (60%) |
| 2.3 | 1.409 | 0.842 (60%) | 0.948 (67%; TJ=6 not fully converged) |

So Theorem R is nearly tight on winding/flux excitations, which are linear in the link variables, but it loses about
40% in a*Delta on the center-neutral first excitation. That fits Lemma NL: center-neutral excitations are at least
quadratic, so the pointwise Cauchy-Schwarz in Lemma S is lossy for them. #317's one-link toy has M = exp(alpha cos)
and no center symmetry, so its 0.5% figure stands as stated, but it does not test the e = 0 (glueball) channel.
