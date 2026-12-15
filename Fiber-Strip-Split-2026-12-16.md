# Proving #147's hypothesis (R) by splitting the analyticity radius

Date: 2026-12-16. Stacked on #148 (`research/fiber-symbol-decay-20261216`).
Checker: `python3 check_fiber_strip_split_20261216.py` (numpy + scipy, about 10 s, 3 lines, ALL PASS).

## 0. Summary

#147 proved the non-Gaussian unit bound (NG) given one guess (R): sup-norm bounds for
#91's cluster integrands on the strip |Im b| <= rho, where Lemma H takes its extra
Cauchy derivatives. It used rho = 3 and guessed the cost as a factor 4 in beta.

(R) is now proved, by splitting #123's analyticity radius delta_f = 6/sqrt3 = 3.46
between #91's tree-line derivatives (radius delta_f - rho) and Lemma H (radius rho).
That changes #123's KP threshold by an explicit amount, and rho is then optimised.
The guess at rho = 3 was optimistic (the true cost there is +1.75 decades, not +0.6),
but small rho is much cheaper:

| rho | 0.05 | 0.1 | 0.5 | 1.0 | 2.0 | 3.0 |
|---|---|---|---|---|---|---|
| #123 KP threshold shift (decades) | +0.01 | +0.03 | +0.14 | +0.30 | +0.75 | +1.75 |

| constants | one step, (R) proved, best rho |
|---|---|
| #147 as is | 10^51.13 (rho = 0.05) |
| #148 Lemma CS, proved constants | **10^50.45** (rho = 0.05) |
| #148 symbol constants (checked floor) | 10^41.08 (rho = 0.05) |

So the one-step threshold with proved constants is now 10^50.45 with no guess left in
#147. The remaining labels: #147's forest bookkeeping across units is at sketch level,
and #148's shifted symbol floor is checked, not certified.

## 1. The split. Proved.

#91 (H3): the interaction factor f is analytic on the strip ||Im b||_inf <= delta_f with
|f| <= eps_f there. #91 bounds the d-th mixed derivative at real points by Cauchy on a
polydisc of radius delta_f/d inside the strip: eps_f (d/delta_f)^d.

At a point with ||Im b||_inf <= rho the polydisc of radius (delta_f - rho)/d is still inside
the strip. So the same bound holds there with delta_f replaced by delta_f - rho:

  |d^d f(b)| <= eps_f (d/(delta_f - rho))^d   for all ||Im b||_inf <= rho.

Every step of #91's KP estimate uses only these derivative bounds (lambda = 8 e^2 W S_1
eps_f / delta_f^2), so the cluster integrands H_X of #147 satisfy #91's bounds uniformly on
the rho-strip, with lambda computed at delta_f - rho. That is (R). Lemma H then takes its
Cauchy derivatives at radius rho on top. Extra derivatives of an already differentiated
factor are nested Cauchy estimates inside the original strip, so nothing is used twice.

Checker line 1 tests the derivative bound at 4000 random complex points with
|Im b| <= rho for an explicit analytic factor (max ratio 0.044).

## 2. Thresholds

#123's KP formula with delta_f -> delta_f - rho gives the shifts above (line 2; the checked
constants of #148 give the same shifts to 0.01). The #147/#148 threshold loop then runs
with Lemma H at radius rho and no extra cost (line 3). Small rho makes #147's reach
q(d) larger (the mean term grows like 1/rho), but that only moves the near distance by
log(1/rho)/gamma, which is cheaper than shrinking #91's radius.

## 3. Status

* Proved: the split, hence (R); threshold 10^50.45 with #117/#123 constants and #148's
  Lemma CS. #147's NG1/NG2 forest bookkeeping across units stays at sketch level.
* Checked: 10^41.08 with #148's shifted symbol floor.
* Not touched: the twisted background, multi-step RG, the gap at beta ~ 1.

## Handoff note for Codex Astra 2

* Proved here: #147's (R), by splitting the analyticity radius. Best Lemma H radius is
  about 0.05 to 0.1. One step converges at 10^50.45 with proved constants.
* Open: write #147's forest bookkeeping across units in full; certify #148's shifted
  symbol floor (that turns 10^41.08 into a proved number).
* Run: `python3 check_fiber_strip_split_20261216.py` (about 10 s, 3 lines, ALL PASS).
