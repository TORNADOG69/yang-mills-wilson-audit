# Twist free energy of one RG step decays at rate 0.03 per block (2026-12-16)

Stacked on #153. This redoes #124's twist bound with the current chain (#145-#153) and without twist
derivatives.

Result: at beta >= 10^41.08, for every seam twist phi and time extent n (in blocks),

    |log Z(phi) - log Z(0)|  <=  C n L^3 e^{-0.03 n},

where L^3 is the spatial volume in blocks. #124 had e^{-0.004 n} at 10^51.82, and that was a sketch. Both halves
are proved here, given #145-#153 with their own labels: the wrapping part (Theorem A0) and the image part
(Lemma I, section 3). This is a bound for one RG step. It is not a string tension, not a multi-step statement and
not the gap.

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

## 3. Lemma I (image term). Proved, given #150's representation.

Fix a non-wrapping polymer Y (time extent ext < n) and the unit data outside it. Put u = n - ext >= 1.

**I1 (time cover).** Let G be the good region on the torus and G~ its lift to Z x T^3 (time unrolled). G~ is
invariant under the shift by n. Floquet decomposition in that shift gives, for any such region,

    C_phi(x, y) = sum_k U^k C~(x, y + k n),     m_phi(x) = sum_k U^k sum_s C~(x, s + k n) (J b)(s),

where C~ is the Dirichlet inverse on G~, U the holonomy acting on the adjoint index (orthogonal, ||U^k - 1|| <= 2),
J the coupling to the corridor values b, and s runs over one period. The same holds for every conditioned
covariance C_T of #150 (it is the Dirichlet inverse on G minus R_T, also periodic) and term by term for every
unit-sequence term of #150 Lemma SC. The twisted and untwisted quantities differ only in the k != 0 terms.
We work in the gauge whose seam sits at the edge of the period window centered on Y. Moving the seam changes the
unit variables on a slab by U, which preserves their measures, so an activity integrated over the unit data it
depends on is the same in every seam gauge.

**I2 (image bounds).** On G~ the time coordinate is a genuine linear weight, so #148 Lemma LW with #153's
weighted floor (any twist by #153 Corollary T) gives ||1_A C~ 1_B|| <= K e^{-gamma_s d_t(A, B)}, K = 1/0.069,
gamma_s = 0.1. With the period window centered on Y, a k != 0 term travels at least |k| n - ext >= u for a covariance entry
(x, y in Y) and at least |k| n - (n + ext)/2 >= u/2 for the mean at x in Y (the corridor point s may sit anywhere
in the window). So

* base covariance: ||1_Y (C_phi - C_0) 1_Y|| <= 4 K e^{-gamma_s u} / (1 - e^{-gamma_s n});
* base mean: |m_phi(x) - m_0(x)| <= 2 ||J|| rc tail(u/2), with tail the Lemma CS row sum beyond a distance;
* sequence terms: a term of total lifted length A has weight e^{-gamma_s A}. Split gamma_s = a + b with a = 2 tau:
  e^{-gamma_s A} <= e^{-a u} e^{-b A} (covariance) or e^{-a u/2} e^{-b A} (mean). The e^{-b A} part is summed
  with #150's formulas at rate b, using A >= 0.75 d_P + 0.25 (sum of link lengths).

**I3 (one more auxiliary parameter).** Put Sigma(z, t) = Sigma_0(z) + t (Sigma_phi(z) - Sigma_0(z)) and the same
for m, where z are #150's unit parameters on their polydisc of radii r_P. Every activity is a mixed z-derivative
of E_{Sigma(z,t), m(z,t)}[H] at t = 0 (untwisted) or t = 1 (twisted); H does not depend on the twist in the
centered window gauge. For |t| <= R_I the extra perturbation uses at most

* 1/12 of operator norm (Lemma TV holds up to ||Delta||_op <= 1/3 with the same 1.75: there ||E|| <= 1/2,
  -log(1 - e) <= 2 ln2 |e| and log|1 + lambda| >= -3 ln(3/2) |lambda| give (2.08 + 1.22)/2 = 1.65),
* 10% of the imaginary mean-shift budget rho (the units keep 0.9 rho; the route moves by less than 0.005 decades),
* trace norm at most 1 (a factor e^{1.75}).

Good clusters with no unit nearby (#91/#123's gas) have the same form: their BKAR tree terms are Gaussian
expectations with covariance s o C (Hadamard, contractive in both norms) of Cauchy-bounded integrands, so the
same t-interpolation applies with only the base bounds of I2.

The function t -> (mixed z-derivative) is analytic on |t| <= R_I and bounded there by e^{1.75} times #150's bound.
Cauchy gives |f(1) - f(0)| <= sup |f| / (R_I - 1). The three budgets give

    1/R_I <= |Y| ( c_op e^{-a u} + c_mean e^{-a u/2} + c_tail tail(u/2) + c_base e^{-gamma_s u} ),

with the c's computed from #150's radii (sum_P r_P times the image bounds of I2). The point sum over units is the
one of #150 (d*-separated positions from the near distance on). Per link it is a geometric series with leftover
rate b/4 - (gamma_s - tau) 0.2/2 = 0.003, and r_I = 0.089 < 1/2. This needs b > (gamma_s - tau)/2, that is
tau < gamma_s/3 = 0.033, so tau = 0.03 works and tau = 0.04 does not.

**I4 (result).** With i(Y) <= min(2, 2 e^{1.75}/R_I) b0(Y) and all rates in u at least tau (a = 0.06, a/2 = 0.03, gamma_s/2 = 0.05),

    i(Y) <= C_I |Y| e^{-tau u} b0(Y),     log10 C_I = 14.0 (flat and twisted),

computed in checker line 4. The mean-shift images dominate C_I. The constant only multiplies e^{-tau n} in
Theorem A0, so its size does not matter. The Gaussian factors of unit activities (determinants of corridor
blocks, #145 Lemma J/W) change by |log det A_phi - log det A_0| <= 176 ||A_phi - A_0||_tr / (1 - 176 ||A_phi - A_0||),
with the base covariance bound of I2, so they obey the same form (constant 9.6e6 per corridor coordinate).

In Theorem A0 the root of an image cluster costs i(Y) e^{a(Y) + |Y|_KP} <= C_I |Y| e^{-tau n} b0(Y) e^{a'(Y)} with
a'(Y) = a(Y) + tau ext(Y), and |Y| is paid by eps = 0.001 per block (|Y| e^{-eps |Y|} <= 368). So the image sum
is at most 368 C_I r e^{-tau n} per root block, at the same rate as the wrapping part.

Checker line 3 is a sanity check of the size of the image term: on a ring of n blocks at fixed transverse
momentum, the true twist-dependent covariance on a two-block set decays at 1.76 to 1.80 per block, far above
the rate used here.

## 4. Thresholds

#153's route with the reserved rate (checker line 2; every charge of section 1 and eps = 0.001 included):

| tau | flat | d* | A_NG |
|---|---|---|---|
| 0 | 10^40.69 | 2285 | 41.7 |
| 0.01 | 10^40.71 | 2608 | 56.2 |
| 0.02 | 10^40.74 | 3061 | 79.4 |
| 0.03 | 10^40.78 | 4493 | 119.2 |
| 0.04 | 10^40.86 | 41214 | 186.5 |

(10% of the mean-shift budget is kept for Lemma I's parameter t; this moves nothing at two decimals.)
Twisted (polydisc R/sqrt2), which is what b0 = sup over phi needs: 10^41.08 at tau = 0.03.
Lemma I needs tau < gamma_s/3, so the tau = 0.04 row covers only the wrapping half.

## 5. Status

* Proved: Theorem A0; the reserved-rate thresholds (KP arithmetic, given #145-#153 with their labels);
  Lemma I (time-cover representation, rate split, one extra Cauchy parameter). Together: the one-step twist
  free energy is at most C n L^3 e^{-0.03 n} at beta >= 10^41.08.
* Checked: the size of the image term on a ring (true decay 1.76 per block, far above the rate used).
* Inherited labels: #148's Lemma LW and #153's certified floor are proved; #150's per-block bounds are proved
  there; #123/#126 inputs as labeled there.
* Open: multi-step (Balaban's full program), the gap at beta of order 1. Nothing here is the gap.

## 6. Next

* Multi-step bookkeeping: what the next RG step needs from this one (the effective action's locality and
  analyticity radius after integrating the fiber), starting from #61's free-field step.
* A sharper Lemma I rate (the mean-shift images cap tau at gamma_s/3; a window that follows the units would
  lift that cap). Not needed for anything downstream yet.

## Handoff note for Codex Astra 2

* Proved here: Theorem A0 (twist free energy from holonomy-uniform activity bounds, no twist derivatives),
  Lemma I (image term, via the time cover, a rate split gamma_s = 2 tau + rest, and one extra Cauchy parameter),
  and the reserved-rate route. Together: one-step twist free energy <= C n L^3 e^{-0.03 n} at beta >= 10^41.08
  (twisted constants), given #145-#153 with their labels. #124 had 0.004 at 10^51.82, as a sketch.
* Open: multi-step. Nothing here is the gap.
* Next step: the multi-step interface. Write down what step k+1 needs from step k's effective action (locality
  range, analyticity polydisc, large-field cost), and check #61's free-field step against it.
* Run: `python3 check_fiber_twist_rate_20261216.py` (4 lines, ALL PASS, about 35 s; imports #148-#153's checkers).
