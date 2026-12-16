# Twist free energy of one RG step decays at rate 0.03 per block (2026-12-16)

Stacked on #153. This redoes #124's twist bound with the current chain (#145-#153) and without twist
derivatives.

Result: at beta >= 10^41.08, for every seam twist phi and time extent n (in blocks),

    |log Z(phi) - log Z(0)|  <=  C n L^3 e^{-0.03 n},

where L^3 is the spatial volume in blocks. #124 had e^{-0.004 n} at 10^51.82, and that was a sketch. The wrapping
part here is proved; the image part (Lemma I) is a sketch with a checked input. This is a bound for one RG step.
It is not a string tension, not a multi-step statement and not the gap.

## 1. Why the rate was small before, and why it isn't now

#116 Theorem A turns a Kotecky-Preiss (KP) bound with an extra weight e^{tau |Y|} into twist decay at rate tau.
#124 took tau from the good-cluster KP rate (0.009 then, 0.004 left after the cluster bookkeeping).
Since then the cluster rate went to gamma_s/2 = 0.05 (#148 rate, #153 floor), so there is room.

The other two kinds of pieces in #145/#150's unit gas are cheap to charge:

* **Units.** Each large-field component carries an absorbed cube of side L = 2 d0 + 1 (L^4 blocks, each
  paying #150's per-block budget A). Charging tau per absorbed block costs tau per block in A. A unit is a chain
  of components with gaps up to d*, so its time extent is at most sum (L + 2 d*) over components. Charging
  tau (2 (L + d*) + 1) per bad block covers the gaps. Both are tiny next to rc^2/C_bad.
* **Inter-unit terms (hyperedges).** Their bounds B(d) are built from e^{-gamma_s d} and tail sums. With
  gamma_s - tau in place of gamma_s, each bound is at least e^{tau d} times the old one, so the same sums
  with the reduced rate carry the e^{tau d} weight.
* **Good clusters.** KP is run at rate gamma_s/2 - tau - eps instead of gamma_s/2 (eps = 0.001 pays
  Lemma I's |Y| factor, and absorbed blocks pay tau + eps each). #91/#123's cluster decay is
  m1 - delta = 0.05 >= tau, so #123's threshold formula is unchanged.

## 2. Theorem A0 (no twist derivatives). Proved.

Suppose Z(phi) = sum over compatible families of prod A_phi(Y_i), with

* (L1') a split A_phi(Y) = A_0(Y) + I_phi(Y) for non-wrapping Y, with |I_phi(Y)| <= i(Y);
* (L2') KP: with b0(Y) = sup over real phi of |A_phi(Y)| and weights a(Y) >= tau ext(Y) (ext = time extent),
  sup_x sum_{Y ni x} b0(Y) e^{a(Y) + |Y|_KP} <= r (Ueltschi's form, |Y|_KP the incompatibility count).

Then |log Z(phi) - log Z(0)| <= 2 n L^3 ( r e^{-tau n} + sup_x sum_{Y ni x, not wrapping} i(Y) e^{a(Y) + |Y|_KP} ).

*Proof.* The cluster expansion converges absolutely for every real phi under (L2'). Clusters with no wrapping
polymer and no I-term are equal at phi and 0. Split each remaining cluster at its first wrapping polymer or
I-term, and use Ueltschi's bound sum_{clusters ni Y} |phi^T| prod b0 <= b0(Y) e^{a(Y) + |Y|_KP} on the root. A
wrapping polymer has ext >= n, so e^{a} >= e^{tau n} and its share is <= r e^{-tau n} per root block. There
are at most n L^3 root blocks, and the factor 2 counts phi and 0. QED.

This needs only bounds on A_phi that are uniform in real phi, which #152 provides (Lemma S, polydisc R/sqrt2).
#116 Theorem A needed phi-derivatives (#116 Lemma B item 3, a sketch). A0 avoids them.

Checker line 1 runs it on an exactly solvable ring gas.

## 3. Lemma I (image term). Sketch.

For a non-wrapping Y, A_phi(Y) differs from A_0(Y) only through the Dirichlet covariance of the good region, which
wraps and so sees the twist. In the e_+- sectors of #152 Lemma S the difference of inverses between x, y in Y
must wind, so by Lemma LW (#148) at rate gamma_s it is at most K e^{-gamma_s (n - d_t)}, with d_t <= ext(Y) < n.
#150's Lemma TV bounds the change of a Gaussian expectation by e^{1.75 ||Delta||_tr} - 1 times the strip norm,
and ||Delta||_tr <= 45 |Y| K e^{-gamma_s (n - ext(Y))}. So

    i(Y) <= c |Y| b0(Y) e^{-gamma_s (n - ext(Y))},   c = 1.75 * 45 K (1 + o(1)).

The reservation means KP holds with a'(Y) = a(Y) + tau ext(Y), where a is the weight the KP condition itself
uses. In Theorem A0 the root of an image cluster costs i(Y) e^{a(Y) + |Y|_KP}. Since ext(Y) < n and
tau <= gamma_s, -gamma_s (n - ext) <= -tau (n - ext), hence

    i(Y) e^{a(Y)} <= c |Y| e^{-tau n} b0(Y) e^{a'(Y)},

and |Y| is paid by the per-block slack eps = 0.001 (|Y| e^{-eps |Y|} <= 1/(e eps) = 368). So the image sum is
<= 368 c r e^{-tau n} per root block, the same rate tau as the wrapping part. One reservation covers both.

What is not written out: the activity of #150 as a Gaussian expectation with every covariance dependence in
Lemma T form. That is why this is a sketch. Checker line 3 (checked): on a ring of n blocks at fixed transverse
momentum, the twist-dependent part of the inverse on a two-block set decays at 1.76 to 1.80 per block, far
above gamma_s = 0.1, and stays below K e^{-0.1 (n - 1)} by a factor of at least 2e4.

## 4. Thresholds

#153's route with the reserved rate (checker line 2; every charge of section 1 and eps = 0.001 included):

| tau | flat | d* | A_NG |
|---|---|---|---|
| 0 | 10^40.69 | 2282 | 41.4 |
| 0.01 | 10^40.71 | 2605 | 55.8 |
| 0.02 | 10^40.74 | 3047 | 78.9 |
| 0.03 | 10^40.78 | 4701 | 118.3 |
| 0.04 | 10^40.86 | 46193 | 185.0 |

Twisted (polydisc R/sqrt2), which is what b0 = sup over phi needs: 10^41.08 at tau = 0.03.

## 5. Status

* Proved: Theorem A0; the reserved-rate thresholds (KP arithmetic, given #145-#153 with their labels).
  Wrapping-polymer part of the twist bound at rate 0.03 at beta >= 10^41.08.
* Checked: the image term's input (twisted vs flat covariance on a non-wrapping set decays at 1.76 per block).
* Sketch: Lemma I (the image half of the bound).
* Open: multi-step (Balaban's full program), the gap at beta of order 1. Nothing here is the gap.

## 6. Next

* Write #150's activities as Gaussian expectations with the covariance dependence in Lemma T form, which
  turns Lemma I into a proof.
* Then the multi-step bookkeeping: what the next RG step needs from this one (the effective action's locality
  and analyticity radius), starting from #61's free-field step.

## Handoff note for Codex Astra 2

* Proved here: Theorem A0 (twist free energy from holonomy-uniform activity bounds, no twist derivatives) and
  the reserved-rate route: the wrapping part of the twist free energy decays at 0.03 per block at
  beta >= 10^41.08 (twisted constants). #124's rate was 0.004 at 10^51.82, as a sketch.
* Sketch: Lemma I, the image term from the twisted covariance on non-wrapping polymers. Checked input: true decay
  1.76 per block.
* Next step: express #150's unit and cluster activities as Gaussian expectations with Lemma T covariance bounds,
  so that Lemma I becomes a proof.
* Run: `python3 check_fiber_twist_rate_20261216.py` (3 lines, ALL PASS, about 30 s; imports #148-#153's checkers).
