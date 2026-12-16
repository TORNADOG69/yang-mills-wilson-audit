# Certified shifted symbol floor for #148 (2026-12-16)

Stacked on #152. This certifies the one constant that kept #148's and #150's sharp route at "checked":
the floor of the exponentially shifted fiber symbol at gamma_s = 0.1.

Result: for every direction mu and every k,

    lambda_min Herm( H^(k - i gamma e_mu) ) >= 0.069   at gamma = 0.1,

rigorous up to IEEE double rounding and the same FFT twiddle assumption as #151. The true minimum is about
0.091 (#148 checked 0.0909); the certificate gives away about a quarter of it because it decouples two sup norms.
The route barely notices: with 0.069 in place of 0.09, #150's sharp route moves from 10^40.54 to 10^40.69.

**One RG step now converges at beta >= 10^40.69 (flat) and 10^40.99 (any seam twist), proved.**
Previous proved values were 10^44.64 (#151) and 10^44.94 (#152).

## 1. What is needed

#148 Lemma LW turns a full-lattice floor of the Hermitian part of the linearly weighted fiber Hessian into
decay of the Dirichlet inverses on every set. The input is

    lambda_s <= inf_k lambda_min Herm( Sum_d H_d e^{i k d} e^{gamma d_mu} )   for each mu,

with gamma = gamma_s = 0.1. #148 found 0.0909 by grid search plus local minimisation and used 0.09.

## 2. Lemma WF (weighted floor from a left inverse)

Write H = D* D with D the 96-plaquette scalar curl symbol, D(k) = Sum_s D_s e^{-i k s} over the 11 offsets
s in {0,1}^4 (#151). Put D_c = Sum_s D_s cosh(gamma s_mu) e^{-iks} and E = Sum_s D_s sinh(gamma s_mu) e^{-iks}. Then
(#151, exact)

    Herm( H^(k - i gamma e_mu) ) = D_c(k)* D_c(k) - E(k)* E(k).

Let B(k) = Sum_t B_t e^{ikt} be any trigonometric polynomial with real 45 x 96 coefficients, and

    R = B D_c - I,   rho = || Sum_u |R_u| ||,   q = || Sum_s |E_s| || rho,
    b = sup_k ||B(k)||,   p = sup_k ||E(k) B(k)||.

**Lemma WF.** If rho < 1 and p < 1, then for every k

    lambda_min Herm( H^(k - i gamma e_mu) ) >= s^2 (1 - p^2) - 2 p q s - q^2,   s = (1 - rho)/b.

*Proof.* Fix k and a unit vector v; write x = ||D_c v||. From v = B D_c v - R v, ||v|| <= b x + rho, so
x >= s. Also E v = (E B) D_c v - E R v, so ||E v|| <= p x + q. Hence
<v, Herm v> = x^2 - ||E v||^2 >= x^2 - (p x + q)^2 = x^2 (1 - p^2) - 2 p q x - q^2. For p < 1 this is
increasing in x once x >= p q/(1 - p^2), which holds at x >= s since s is about 0.32 and p q < 0.002.
So the minimum over x >= s is at x = s. QED.

The bound only uses B through the computed remainder R, so B need not be exact: we take the range-4 truncation
of the Fourier coefficients of the pseudo-inverse of D_c (12^4 grid), as #151 did for D.

## 3. The certificate

Per direction mu (all numbers rigorous upper bounds unless stated):

| mu | rho | q | grid sup ||B|| | grid sup ||EB|| | b | p | floor |
|---|---|---|---|---|---|---|---|
| 0 | 0.006371 | 0.002756 | 2.99520 | 0.55840 | 3.07156 | 0.57184 | 0.06940 |
| 1 | 0.006368 | 0.002717 | 2.99520 | 0.55840 | 3.07155 | 0.56943 | 0.06971 |
| 2 | 0.006365 | 0.002609 | 2.99520 | 0.55840 | 3.07154 | 0.56677 | 0.07007 |
| 3 | 0.006362 | 0.002422 | 2.99520 | 0.55840 | 3.07152 | 0.56434 | 0.07043 |

(The grid columns show the thresholds: every grid value came in below them at the cheap J. Second moments
a_B = 15.84 for every mu, a_G = 2.79, 2.29, 1.74, 1.23.)

* rho, q and the second moments a_B = Sum_i ||Sum_t t_i^2 |B_t|||, a_G (same for the coefficients of
  G = E B) are finite sums; their rounding is bounded entrywise (Higham) and the norms by repeated squaring.
* b and p: a 32^4 grid (half of it, since real coefficients give ||X(-k)|| = ||X(k)||) plus the interpolation
  term (2 pi/32)^2/8 a. The term is valid because ||X(k)|| = sup_{v,w} Re <X(k) v, w> and each such function is a
  trig polynomial whose multilinear interpolant on a grid cell is at most the largest corner value.
* At each grid point ||B||^2 = lambda_max(B B*) and ||E B||^2 = spectral radius of (E*E)(B B*) (a product of two
  PSD 45 x 45 matrices, similar to a PSD matrix). Both are bounded by ||P^(2^J)||_F^(1/2^J) with tracked error,
  no eigensolver or SVD, exactly as in #151's rigorous checker. A cheap J (5 and 6) is used first; points above
  the thresholds 2.9952 and 0.5584 would be redone with J = 12 and 14. None needed it.
* Error allowances: 1e-10 ||Sum|B_t|||_F for the FFT (the twiddle assumption of #151), 1e-13 ||Sum|E_s|||_F
  for the phases of E(k), 16e-15 times the first moments for the float grid points.

The thresholds are the same for all four directions, so one floor covers all: **lambda_s = 0.069**.

The cell-wise (not decoupled) bound in float gives 0.0824 / 0.0906 / 0.0991 / 0.1005 for mu = 0..3; using it
would add about 0.1 decade. Not worth a second rigorous pass now.

## 4. Twisted backgrounds

**Corollary T.** The same floor holds at every seam twist.

*Proof.* #152 Lemma S: in the color basis e_1, (e_2 +- i e_3)/sqrt2 the twisted Hessian splits into the flat
kernel (e_1) and two copies of the flat kernel conjugated by the Bloch phase e^{+- i phi x_0}. The weight
e^{gamma x_mu} acts on block positions only, so it commutes with the color change and with the phase. The
Hermitian part of the weighted twisted operator is therefore the direct sum of weighted flat Hermitian parts at
shifted momenta, and the infimum over k is the same. QED.

Lemma LW and Lemma CS (#148) are statements about Dirichlet compressions and row sums, color-blind, so they apply
unchanged. The only twist loss left is #115's polydisc radius R/sqrt2, as in #152.

## 5. Thresholds

#150's sharp route ("C": rate gamma_s = 0.1, K_s = 1/lambda_s, cone weight 8, KP rate gamma_s/2) with the
certified floor, everything else as in #150 (rigorous forest bookkeeping, A_NG from Lemma T):

* flat: **10^40.69** (rho 0.03, A_NG 41.4, d* 2282), proved;
* twisted: **10^40.99** (polydisc R/sqrt2), proved;
* for reference, #150's checked 10^40.54 at floor 0.09 is reproduced.

## 6. Status

* Proved: Lemma WF; the certified floor 0.069 at gamma 0.1 (rigorous rounding; assumes the FFT library's twiddle
  factors are accurate to 10 u, as in #151); Corollary T; one RG step at beta >= 10^40.69 flat and 10^40.99 at any
  twist, given the earlier chain (#145-#152) whose status labels are unchanged.
* Checked: the float cell bound 0.0824 and the sampled true minimum about 0.091.
* Still a guess / open: everything past one step. Multi-step (Balaban's full program) and the gap at beta of
  order 1 are untouched. This is a constant in one RG step, not the mass gap.

## 7. Next

* Twist curvature with the new constants (#116 Theorem A with #118 Corollary T): the decay rate is now set by
  gamma_s/2 = 0.05 and d*, which should give a much better rate than #124's e^{-0.004 n}.
* Cheap gains if wanted: cell-wise rigorous bound (+0.1 decade), scan gamma_s.
* Remove the R/sqrt2 polydisc loss (0.3 decades) or start the multi-step bookkeeping.

## Handoff note for Codex Astra 2

* Proved here: Lemma WF (left-inverse floor for the shifted symbol), the rigorous floor 0.069 at gamma = 0.1 for
  all four directions, and its twisted version via #152 Lemma S. #148's and #150's "checked" route is now proved:
  one step at 10^40.69 flat, 10^40.99 twisted.
* Open: twist curvature with these constants; multi-step; the gap.
* Next step: plug gamma_s = 0.1, K_s = 1/0.069, d* = 2282 into #116 Theorem A / #118 Corollary T and recompute
  the twist-curvature rate.
* Run: `python3 check_fiber_weighted_floor_20261216.py` (3 lines, about 10.5 minutes on 4 cores, ALL PASS; needs numpy
  and scipy; imports the #148-#152 checkers from the repo root).
