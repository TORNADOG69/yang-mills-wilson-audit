# Fiber step inputs F4 and F5 at a coarse background (2026-12-16)

Stacked on #157 (minimizer at a coarse background). #155 lists the one-step inputs F1-F6 and asks for them at a
non-flat coarse field x (its item O1). #157 gave the minimizer u*(x) for ||x||_inf <= 9.73e-12. This note does F4
(polydisc and cubic remainder) and most of F5 (large-field cost) at such x, and labels what is left.

Checker: `python3 check_fiber_background_large_field_20261216.py` (numpy/scipy, about 5 minutes, about 9 GB RAM, 7 lines).

## 0. Summary

- **F4 at x (proved):** around u*(x), the order >= 3 tail of the fiber action on ||v||_inf <= R is within a factor
  1.00004 of the flat tail, for R <= 0.02 and ||x|| <= 4e-12 (majorants of #157 line 4). #92's polydisc and cubic
  remainder carry over with that factor.
- **Curvature map (proved, double precision):** linearizing the fiber minimizer in x, the fine plaquette curvature
  is T x with T = (I - A H^-1 A^T) JQ. On Z^4: ||T||_inf <= 32.94 and ||H^-1 A^T JQ||_inf <= 8.38 (true values on
  the 4^4-block torus 5.66 and 6.26). T kills coarse gauge fields (1e-13).
- **F5 tier 2 (proved per block):** if a fiber coordinate leaves the convexity ball (radius r_conv = 7.75e-7 at
  ||x|| = 1.8e-12), #93's Theorem 1 gives a plaquette with |U_p - 1| >= eps2 = 5.6e-8, while every minimizer
  plaquette has |W_p - 1| <= omega = 1.03e-10. The ratio 547 beats the 88.2 that the corridor subtraction needs.
- **F5 tier 1 (energy bound proved; its use in #96 is open):** when every coordinate is in the ball, local
  convexity gives S - S* >= (lam1/4) |u - u*|_2^2, so a bad block costs beta eta^2 / 8596 of action (flat #93:
  beta eta^2 / 576). If this cost enters #96's decoupling the way #93's did, the one-step route moves from 10^41.47
  to 10^42.65 (twisted, delta 0.04, tau 0), and #157's minimizer radius still covers the needed coarse radius
  (1.8e-12) there. It does not enter that way yet: see 4.4.
- **Open:** the mixed case (some blocks in tier 2, others tier-1 bad elsewhere) needs a conditional convexity
  argument (section 4.3, sketch). F6 at x is #97's argument unchanged (section 5, not rechecked line by line).

## 1. F4 at x (proved)

#157 line 4 builds coefficient-l1 majorants of every plaquette as a power series in the fiber coordinates and the
coarse field. Expanding around u*(x) with |u*| <= 2 S c_g ||x|| (#157), the order >= 3 tail on ||v||_inf <= R is
H(R) - H(0) - H'(0) R - H''(0) R^2/2 along the diagonal. Summed over the 45 pivot plaquettes of a block it is
within a factor 1 + 4e-5 of the same tail at x = 0, u* = 0 (checker line 5; R = 0.01, 0.02; ||x|| up to 4e-12).
So #92's polydisc (R = 0.0345 per link) and cubic remainder M t^3/(1 - t), M = 4.42, hold at x with M scaled by
that factor. The majorant breaks down near R = 0.025 (a square root argument), which is above every radius the
route uses.

## 2. The curvature map (proved, double precision)

Set A = J Pm (fine curl of the fiber with the linearized pivot) and JQ = J Qm (fine curl of the pivot insertion of
the coarse tangent). The pivot occurs in 2 of the 16 averaged paths, so its weight is 2/16 and Qm = 8 on it.
Checker line 1 confirms A^T A equals #78's scalar Hessian exactly on 4^4 and 8^4 and gives the row sums
||A|| = 29, ||JQ|| = 16, ||H|| = 176 and 14 for the pivot rows of Pm.

The linear minimizer is u1 = -H^-1 A^T JQ x and the minimizer curvature is T x. On Z^4 (line 2):

1. Re-derive #157's certificate from this symbol: G~ = H(k)^-1 kernel on a 12^4 grid truncated to range 4,
   left and right remainders 0.1104 and 0.1063, ||H^-1||_inf <= 24.9964.
2. T~ = JQ - A G~ A^T JQ has finite range (6 blocks), so its l_inf norm is exact on a 16^4 FFT grid: 6.127.
3. H^-1 = (I - R)^-1 G~ with R = I - G~ H, so T = T~ - A (I - R)^-1 R G~ A^T JQ and
   ||T||_inf <= 6.127 + 29 x 0.1104/(1 - 0.1104) x 7.453 = 32.94, ||H^-1 A^T JQ||_inf <= 7.453/(1 - 0.1104) = 8.38.

Line 3 gives the true torus values (5.66, 6.26) and checks T x = 0 for a coarse gauge field. Line 4 checks the
whole linearization against the exact quaternion action of #157 on 2^4 blocks: Newton's minimizer at a random coarse
field of size 1e-4 has fine plaquettes equal to T x up to 3.9e-8 (second order).

## 3. Local convexity radius (proved)

The Hessian of S(u, x) differs from H0 by at most the majorant row sum dH(r) on ||u||_inf <= r (including the
x-dependence). With the flat floor lam1 = 0.1047 (#151), dH <= lam1/2 holds up to r = r_conv + |u*|, giving
r_conv = 7.75e-7 at ||x|| = 1.8e-12 (7.09e-7 at 4e-12). On the box ||u - u*||_inf <= r_conv the action is
lam1/2-strongly convex, and grad S(u*) = 0, so S(u) - S(u*) >= (lam1/4) |u - u*|_2^2 there.

## 4. F5 at x: two tiers

At x != 0 the minimizer plaquettes W_p are not 1. "Bad" now means far from the minimizer, and the cost must beat
the action of the minimizer itself over the region where the bad configuration is compared. Two regimes.

### 4.1 Tier 2: some coordinate leaves the convexity ball (proved per block)

#93's Theorem 1 holds for any pivot background V0, since the pivot formula is exact. If a fiber coordinate of block
Y differs from u* by more than r_conv, some plaquette in the 62-plaquette neighbourhood N(Y) has
|U_p - 1| >= eps2 = 0.99 (r_conv - sqrt3 |u*|)/12. The comparison region is a corridor of 81 blocks x 96
plaquettes, where the minimizer contributes at most 7776 omega^2/2, with

omega >= sup_p |W_p - 1|, omega <= sqrt3 (||T|| ||x|| + ||A|| |u* - u1|) + (order >= 2 majorant of W_p),

|u* - u1| <= 2 S N(u1, x) (Kantorovich from u1, N the order >= 2 gradient majorant at |u1| <= 8.38 ||x||). Order >= 2
parts are read off the majorant series phi(lam) at a large scaling lam = 1e8 (nonnegative coefficients, so the
remainder at lam = 1 is at most rem(lam)/lam^2), which avoids cancellation at ||x|| ~ 1e-12. Line 6:

| ||x|| | r_conv | omega | eps2 | eps2/omega (need 88.2) |
|---|---|---|---|---|
| 1.8e-12 | 7.75e-7 | 1.03e-10 | 5.62e-8 | 547 |
| 3.0e-12 | 7.39e-7 | 1.71e-10 | 4.81e-8 | 281 |
| 4.0e-12 | 7.09e-7 | 2.28e-10 | 4.13e-8 | 181 |

The cost per tier-2 bad block, beta (eps2^2 - 7776 omega^2)/2, is about beta 1.6e-15, about 1e27 at 10^42.

### 4.2 Tier 1: everything inside the ball (proved when the whole configuration is tier 1)

Call block Y tier-1 bad if one of its fiber coordinates moves from u* by more than eta/15. On a good block the
fiber links are within eta of the background, and so are the pivots: the pivot rows of the fiber-to-pivot map have
l_inf row sum 14 (line 1) and the nonlinear change on the ball is far below 1 (line 7). Distinct blocks own
distinct fiber coordinates, so section 3 gives

beta (S - S*) >= beta (lam1/4) sum over bad Y of (eta/15)^2 = beta eta^2 |B| / 8596,

against #93's beta eta^2 |B| / 576 at flat background: a factor 14.9 weaker. Line 7 reruns #155's route
(check_fiber_multistep_interface, delta 0.04, tau 0) with C_bad scaled by 14.9:

| | flat | twisted |
|---|---|---|
| #155 (C_bad = 1421) | 10^41.17 | 10^41.47 |
| tier-1 cost (C_bad x 14.9) | 10^42.35 | 10^42.65 |

rho_c grows from 9.63e7 to 3.74e8, and the needed coarse radius c_b rho_c / sqrt(beta) stays at 1.8e-12, inside
#157's 9.73e-12.

### 4.3 Mixed configurations (open, sketch)

If some blocks are tier 2 (set B2) and others are tier-1 bad (set B1), the global convexity of 4.2 is lost. The
intended repair: freeze the fiber coordinates within distance 2 of B2. The Hessian of the remaining coordinates is
a principal submatrix whose entries only see links within r_conv of u*, so it is >= lam1/2 and the conditional
action is strongly convex with a conditional minimizer u'. Then B1 pays (lam1/4)|u - u'|^2, and one needs
|u' - u*| to decay away from B2 fast enough (Combes-Thomas on the frozen Hessian, as in #117) so that B1 blocks far
from B2 stay bad relative to u'. Blocks near B2 are paid for by the tier-2 cost, which is about 1e27 per block.
Not written out or checked.

### 4.4 Plugging tier 1 into #96 (open)

#96's numerator drops every plaquette except #93's witnesses, using S_p >= 0. At a background that drop costs the
minimizer's own action on the corridor, about beta 7776 omega^2/2 = beta 4e-17 per block (about 2e26 at 10^42.65).
Tier 2 beats it easily. The tier-1 cost (rho_c^2/8596, about 1.6e13) does not. So tier 1 needs a ratio bound that
keeps the whole action. The natural one: restricted to the tier-1 box the fiber measure is (lam1/2)-strongly
log-concave, so each coordinate is a 1-Lipschitz function and Herbst's concentration bound gives
P(some coordinate of each block of B moves by >= rho') <= e^{-lam1 |B| (rho' - c)^2/4}, with c the mean shift
(order 1 in b-units, #120 Lemma P at flat) plus the expected block maximum (about 15). That is the tier-1 cost with
no entropy loss, but as a probability under the box measure, Z_B / Z_box. Turning it into #96's Z_B / Z_SF
uniformly in the volume, and into the multi-unit locality of #145, is the open step.

## 5. F6 at x (argument carries over, not rechecked)

#97 bounds the pivot-weight product by K^{3|B|} using only Haar left-invariance of the block-spin direction density
and chain ordering, uniformly in everything outside B. Neither step uses x = 0. #97's own "Not claimed" section says
the argument should carry over to small-field block spins. Not rechecked line by line here.

## 6. Status

- **Proved:** F4 at x (section 1); the curvature map bounds ||T||_inf <= 32.94, ||u1 map||_inf <= 8.38 on Z^4
  (section 2, double precision, no interval arithmetic); r_conv (section 3); tier-2 cost per block with ratio 547
  (4.1); the tier-1 action bound when the whole configuration is in the ball (4.2).
- **Checked:** torus values of T and u1; linearization against the exact action on 2^4 blocks.
- **Guess / open:** the 10^42.65 rerun (assumes 4.4); using the tier-1 bound inside #96 (4.4); mixed
  configurations (4.3); F6 at x (section 5); #95's two-sided normalization at x (not looked
  at); twisted coarse backgrounds (only flat x here); large fields across steps (#155's O2).

## Handoff note for Codex Astra 2

- **Proved here:** F4 at a coarse background up to ||x|| 4e-12; Z^4 bounds ||T||_inf <= 32.94 for the coarse-field
  to minimizer-curvature map and ||H^-1 A^T JQ||_inf <= 8.38; convexity radius 7.75e-7; tier-2 large-field cost
  beats the minimizer's own curvature by 547 vs the needed 88.2; tier-1 action bound beta eta^2/8596 per bad block
  when every coordinate is in the convexity ball (one step would sit at 10^42.65 if 4.4 holds).
- **Open:** 4.4 (tier 1 as a ratio Z_B/Z_SF: #96's plaquette drop fails at a background; concentration under the
  strongly log-concave box measure is the lead); the mixed tier-1/tier-2 case (section 4.3 sketch: conditional convexity plus Combes-Thomas decay of the
  conditional minimizer shift); F6 and #95's normalization at x; twisted coarse backgrounds; O2.
- **Next step:** 4.4 first, then 4.3. The frozen Hessian is a Dirichlet compression, so #117's Combes-Thomas bound applies to
  it directly; what needs a number is the size of the shift u' - u* next to B2 (bounded by r_conv) and the decay
  rate needed so that the shift is below eta/30 at distance d.
- **Run:** `python3 check_fiber_background_large_field_20261216.py` (about 5 minutes, about 9 GB; don't run it next to
  another big job, 15 GB machines OOM). Seven PASS lines.
