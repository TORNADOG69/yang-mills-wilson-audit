# What the next RG step needs from this one, and a rate condition #154's parameters fail (2026-12-16)

Stacked on #154 (`research/fiber-twist-rate-20261216`).
Checker: `python3 check_fiber_multistep_interface_20261216.py` (numpy only, about 50 s, 3 lines, ALL PASS).
It imports #148-#154's checkers.

## 0. Summary

#91-#154 prove one renormalization step (integrating the fiber at fixed coarse field) at beta >= 10^41.08,
with twist decay 0.03 per block. A second step has to start from the action that the first one produces. This
note writes down the interface between steps and checks the current parameters against it.

* **Lemma P (proved).** If the level-k action is beta W(U) + E(U), with W the Wilson action and E a local polymer
  sum analytic on a polydisc of radius R_E, then every input of the one-step proof holds with explicit changes.
  The only change that matters is that the weighted fiber floor drops by at most 90 eps_w / (beta R_E^2), where
  eps_w is E's norm with the weight e^{gamma_s ext(X)}, gamma_s = 0.1. At beta ~ 10^41 that allows eps_w up to
  about 10^35, so size is not the issue. Finiteness of eps_w is.
* **Proposition R (proved).** The one-step output is a polymer gas with KP rate kappa per level-k block. After
  blocking by 2, its weighted norm at the next level is finite when kappa > gamma_s/2 and can diverge when
  kappa < gamma_s/2. The output rate is kappa = gamma_s - delta - tau - eps, where delta is #91's slack.
* **The finding (checked arithmetic).** #154 uses delta = gamma_s/2 = 0.05, so kappa <= 0.049 < 0.05 at every tau.
  At tau = 0.03 it is 0.019. **#154's parameters do not iterate.** This is a parameter problem, not a wall:
  smaller delta fixes it, at a cost of 0.5 to 3.5 decades in beta (table in section 3).

Still open: that the one-step output can be written as beta' W(U') + E' with E' analytic in the coarse field
(Balaban's core: extracting the coarse Wilson action, the beta shift, and carrying large-field regions across
steps). Nothing here reaches beta of order 1, where the gap lives.

## 1. What one step uses from the action

Reading #91-#154 for every place the level action enters:

| | input | first used | value now |
|---|---|---|---|
| F1 | fiber Hessian floor, flat and any holonomy | #98, #99, #151, #152 | 0.1047 flat; certified |
| F2 | weighted (shifted) floor at rate gamma_s | #148, #153 | 0.069 at gamma_s = 0.1, any twist |
| F3 | Hessian upper bound and row sums | #96, #115, #117 | 176, 176 sqrt2 twisted |
| F4 | analyticity polydisc and cubic remainder | #92, #123 | R = 0.0345 per link, M t^3/(1 - t) |
| F5 | large-field cost per bad block | #93, #126 | rho^2 / 1422 |
| F6 | pivot weight product bound | #97 | K^{3 \|B\|}, K = 4.7e15 |

Nothing else about the action is used. F1-F3 come from the quadratic part, F4 from the cubic remainder on the
polydisc, F5 from the plaquette-swap lemma and F6 from left-invariance of Haar measure plus the Wilson form.

## 2. Lemma P (stability of F1-F6). Proved.

**Hypothesis (E).** S = beta W + E, E = sum_X E(X) over connected sets X of blocks, each E(X) a function of the
links in X, analytic on the polydisc |Im b| <= R_E (Lie coordinates, per link) around every small-field real
configuration, and real-bounded on all real configurations. Norms:

* eps_0 = sup over blocks x of sum_{X ni x} sup_real |E(X)| (large-field and pivot inputs);
* eps_w = sup over blocks x of sum_{X ni x} |X| sup_polydisc |E(X)| e^{gamma_s ext(X)} (ext = time extent).

**Claim.** With m = 45 fiber coordinates per block:

1. F1, F2: Herm(e^{gamma w} (H + beta^{-1} Hess E) e^{-gamma w}) >= lambda_s - 2 m eps_w / (beta R_E^2) on every
   Dirichlet set and at every holonomy. F1 is the case gamma = 0 (with eps_w at gamma = 0).
2. F3: the upper bound and row sums grow by 2 m eps_w / (beta R_E^2).
3. F4: on the polydisc of radius R <= R_E/2 the cubic remainder grows by eps_w (R/R_E)^3 / (beta (1 - R/R_E)) per
   block.
4. F5, F6: e^{-E} changes every normalization ratio by at most e^{2 eps_0} per block. So each per-block budget A
   grows by 2 eps_0, and K by e^{2 eps_0}.

*Proof.* (1)-(2): Cauchy at a real point on the polydisc of radius R_E gives |d_i d_j E(X)| <= 2 sup|E(X)| / R_E^2.
The weighted Schur test bounds the weighted operator norm by the largest weighted row sum,
sum_{X ni i} (m |X|) 2 sup|E(X)| e^{gamma ext(X)} / R_E^2 <= 2 m eps_w / R_E^2. A Hermitian perturbation of norm
q moves the floor by at most q, and compression to a Dirichlet set does not increase the norm. Holonomy only
conjugates by an orthogonal map on the seam, which the weighted Schur bound does not see. (3): Taylor remainder
of order 3 from Cauchy on the larger polydisc. (4): a pointwise factor between e^{-eps_0 |B|} and e^{eps_0 |B|}
on each integrand, used twice in a ratio. QED.

Checker line 1 tests the Cauchy/Schur bound on random polymer families: the true weighted norm is at most 0.14 of
the bound. At beta = 10^41.47 and R_E = 0.0345, the floor stays above lambda_s/2 for eps_w <= 1.3e35.

## 3. Proposition R (rate across a step). Proved. And the thresholds.

The one-step output (the log of #154's cluster expansion, as a function of what the next step integrates) is a
polymer gas on level-k blocks with KP norm sup_x sum_{X ni x} |E'(X)| e^{kappa |X|} <= r. Its rate kappa is the
smallest rate the proof reserves:

* good clusters: gamma_s - delta - tau - eps (#91's slack delta, #154's twist reservation tau, #154's eps = 0.001);
* inter-unit terms: gamma_s - tau;
* large-field units: of order rho_c^2 / 1422 per bad block, enormous.

So kappa = gamma_s - delta - tau - eps.

**Proposition R.** Block by 2. A level-k polymer X with time extent e <= |X| has level-(k+1) extent at most e/2 + 1
and meets at most |X| level-(k+1) blocks; each level-(k+1) block holds 16 level-k blocks. Hence

    eps_w(level k+1) <= 16 e^{gamma_s} r sup_s s e^{-(kappa - gamma_s/2) s} = 16 e^{gamma_s} r / (e (kappa - gamma_s/2))

for kappa > gamma_s/2. For kappa < gamma_s/2 thin polymers along time make it diverge. Checker line 2 computes the
thin worst case exactly: it diverges at kappa = 0.03 and 0.049, and is 7.9 (bound 6505) at 0.051.

So the condition for Lemma P at the next level is **delta + tau + eps < gamma_s / 2 = 0.05.**

#154 took delta = m1/2 = gamma_s/2 (from #91/#123's lref), which fails for every tau >= 0. Retuning delta (checker
line 3; same route as #154, with #91's slack as a parameter in #123's KP threshold):

| delta | tau | output rate kappa | iterates | flat | twisted |
|---|---|---|---|---|---|
| 0.05 | 0.03 | 0.019 | no | 10^40.78 | 10^41.08 |
| 0.05 | 0 | 0.049 | no (by 0.001) | 10^40.69 | 10^40.99 |
| 0.04 | 0 | 0.059 | yes, margin 0.009 | 10^41.17 | 10^41.47 |
| 0.035 | 0 | 0.064 | yes, 0.014 | 10^41.46 | 10^41.76 |
| 0.03 | 0.01 | 0.059 | yes, 0.009 | 10^41.81 | 10^42.11 |
| 0.02 | 0.02 | 0.059 | yes, 0.009 | 10^42.72 | 10^43.02 |
| 0.01 | 0.03 | 0.059 | yes, 0.009 | 10^44.27 | 10^44.57 |

The cost comes from #123's KP threshold, which scales like delta^-5 through the tree sums. The twist reservation
tau is needed only at the step where the twist observable is read off. Intermediate steps can use tau = 0, so
an iterable one-step theorem costs about 0.5 decades: 10^41.47 at any twist.

## 4. Status

* Proved: Lemma P (stability of F1-F6 under a local analytic correction); Proposition R (rate condition across a
  step with block factor 2); the threshold table (the same KP arithmetic as #154, labels as there).
* Found: #154's parameters (delta = gamma_s/2) don't satisfy the rate condition. The fix is delta <= 0.04 at tau = 0.
* Open, and this is the real wall: (O1) write the one-step output as beta' W(U') + E' with E' satisfying (E) in the
  coarse field: analyticity of the activities in the coarse background (not just the fiber), extraction of the
  coarse Wilson action and the beta shift (one-loop running, about -0.26 per doubling at large beta; stays near
  10^41 for an astronomically long run of steps); (O2) carry large-field regions across steps (Balaban's
  hierarchical large-field regions); (O3) the gap at beta of order 1, which no induction starting at 10^41 reaches.

## 5. Next

* (O1) at the Gaussian level first: background dependence of the fiber covariance. #99/#152 give the floor at
  every holonomy; what is needed is analyticity of the covariance in the coarse links on a polydisc, with a
  radius in coarse Lie coordinates. That is a Combes-Thomas-type estimate in the background, not in space.

## Handoff note for Codex Astra 2

* Proved here: Lemma P (the one-step inputs F1-F6 survive a local analytic correction E; the floor drops by
  2 m eps_w / (beta R_E^2)) and Proposition R (after blocking by 2 the correction's weighted norm is finite iff
  its KP rate exceeds gamma_s/2).
* Found: #154's choice delta = gamma_s/2 gives output rate <= 0.049 < 0.05, so it does not iterate. delta = 0.04,
  tau = 0 iterates at 10^41.17 flat / 10^41.47 twisted.
* Open: (O1) the one-step output as beta' W + E' with E' analytic in the coarse field; (O2) large fields across
  steps; (O3) the gap.
* Next step: background analyticity of the fiber covariance (polydisc in the coarse links), Gaussian level.
* Run: `python3 check_fiber_multistep_interface_20261216.py` (3 lines, ALL PASS, about 50 s).
