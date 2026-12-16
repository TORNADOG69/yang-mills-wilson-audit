# Real-domain jets and the Case A chord factor: background step 10^33.41 -> 10^32.30

Stacked on #174 (chain #157 ... #169, #171 ... #174). Single background step only. Not the gap.

## What binds in #169

At #169's threshold the Case A kept share is 0.999, split into a Taylor part C_A omega 1/2 c_q2(d0) 90 and a Young
part C_A omega c_q1 sqrt(45 x 511)/d0. The row-sum constant c_q2(d0) comes from complex majorant series (#92's pivot
closed form). That majorant is loose even at the centre (1041 against a true 366) and diverges near d0 = 0.02, so d0
sat at 0.015 and the Young part could not shrink.

## The fix (proved)

The Taylor remainder in #169 is taken along real segments, so only real points matter. I run the same jet algebra
with sup bounds of real derivatives instead of complex coefficient majorants.

**Jets.** For a function f of the fiber coordinates and a distinguished coordinate i, let n_ab(f) bound
sup over the real domain of sum_{|beta| = b} |d_i^a d^beta f| / (a! beta!) (beta over the other coordinates, quaternion
norm). Taylor coefficients at a point multiply as polynomials, and the quaternion norm is submultiplicative, so
n(fg) <= n(f) n(g) (truncated product). For a composition with a map Q, n(Q o v) <= sum_k ||D^k Q||/k! (n(v) - n_00(v))^k,
with ||D^k Q|| taken over the range of v. Then row_i = 2 n_20 + n_11 bounds sup of sum_j |d_i d_j f|, exactly the
quantity c_q2 stands for.

**Links.** U = exp(a), |a| <= rho = sqrt(3) r (contains the box |coordinate| <= r):
- ||D exp(a)|| <= 1 (dexp_a = exp(a) (1 - e^{-ad a})/ad a, ad a skew);
- |d_c d_c' exp(a)| <= delta_cc' + rho e^rho (value at 0 is -delta_cc', plus |a| sup ||D^3 exp|| <= rho e^rho).

**Pivots.** In #92's closed form Q = (x - a')/2 with x = Re a' + sqrt(4 - |Im a'|^2), the real part of a' cancels:
Q(v) = (sqrt(1 - |v|^2), -v) with v = Im(V0^-1 A)/2 and A the sum of the 14 pivot-free paths. On the domain
|v| <= V = (14 sin(sqrt3 xi) + (total fiber path length) rho)/2, and with g = sqrt(1 - V^2):
||DQ|| <= 1/g, ||D^2 Q|| <= 1/g^3. The majorant instead fed Re a' - 14 into the square root and lost the cancellation.

## Results

| d0 | #169 majorant | real jets |
|---|---|---|
| 0 (centre, flat) | 1041 | 552 (exact 366) |
| 0.005 | 1428 | 560 |
| 0.01 | 2052 | 587 |
| 0.015 | 3350 | 637 |
| 0.02 | 10669 | 725 |
| 0.0275 | diverged | 1023 |
| 0.03 | diverged | 1234 |

The optimal d0 moves from 0.015 to 0.0275. With #169's route unchanged otherwise:

- **Proved:** background step at beta >= 10^32.84 for p <= eta (was 10^33.41), 10^36.25 for p <= 50.2 eta (was about
  10^36.85). At the new threshold: Case A kept 0.999 at d0 0.0275, Case B 0.028, theta 1e-2, eps1 48 eta, C_bad 6.78.
- With the 1% Case B cap the best is 10^33.55 (Case A kept only 0.365); there Case B binds, not Case A.
- **Checked (not used in the proof):** the true row sum stays near 366 to 379 at random real points up to r = 0.03,
  so the jets still lose about 1.5x at the centre and more at large r.

## Section 2. The Case A chord factor (proved)

#160 section 6 charges a Case A block max(eps1^2, delta_ch^2/144.0024)/10, with delta_ch = 2 sin(delta/2) the chord of
the block's worst Lie deviation delta in [0, pi]. #169 turned this into delta^2/C_A with C_A = 1440 x 1.0002 x pi^2/4,
using delta_ch >= (2/pi) delta, which is sharp only at delta = pi.

Every charge in #169's repaired share (section 3 of #169) is bounded through min(delta, d0):
- Taylor block part: sum of Delta_l^2 over the block's coordinates in Taylor plaquettes, each at most d0 and in total at
  most 90 delta^2, so at most 90 min(delta, d0)^2;
- Young own-block part: the same, with coordinates below d0;
- Young large-block part, the omega^2 part and the eta parts: charged to a block with a coordinate above d0, against d0^2.

The chord 2 sin(x/2) is increasing on [0, pi], and 2 sin(x/2) >= x (1 - x^2/24) (alternating series). So the cost is at
least min(delta, d0)^2 (1 - d0^2/24)^2 / 1440.024 and C_A can be 1440 x 1.0002 / (1 - d0^2/24)^2 = 1440.4 for
d0 <= 0.035, instead of 3553.8. This is a factor 2.47 on every Case A charge.

**Proved:** with both changes the background step holds at beta >= **10^32.30** for p <= eta (10^35.70 for
p <= 50.2 eta). At the new threshold: Case A kept 0.999 at d0 0.0275, Case B 0.069, theta 1e-2, eps1 34 eta, C_bad 7.08.

## What binds now

At 10^32.30 Case A is still the binding share (0.999), now at d0 0.0275, where c_q2 starts climbing because the pivot
bound V reaches 0.73 at r = 0.03 and 1 at r = 0.04. Two levers left:
1. a sharper bound on |v| (it uses total path length x rho; first-order cancellations between paths are ignored);
   (checked: v is linear to first order with coefficients +-1 and no cancellation between paths, so total path
   length is the honest first-order constant; only randomness, not structure, keeps the true row sums small);
2. #169's other lead: charge Case A blocks to several plaquettes, which cuts the remaining 1440 = 144 x 10.

**Lever 2 is worth at most about half a decade (checked, not proved).** #93's swap identity bounds a block link by a
weighted sum of about 12 plaquette chords, so a Case A block could charge the sum of squares (Cauchy-Schwarz) instead
of the largest plaquette. But the plaquettes below eps1 belong to Case B, so a fraction f of their action has to be
moved to Case A, and Case B's constant grows by 1/(1 - f). Route scan (C_A = 48/f with the chord factor, an optimistic
sum of squared weights 12, Case B constant / (1 - f)): best 10^31.84 at f = 0.1 with Case B cap 0.5, against 10^32.30
now; f = 0.2 gives 10^31.99. Even a free cut of C_A (no Case B penalty) gives only 10^32.08 / 10^31.96 / 10^31.70 /
10^31.57 at C_A = 720 / 720 / 360 / 240 (caps 0.1 / 0.5 / 0.5 / 0.5), because Case B's kept share then binds and
C_bad climbs to the grid's top (10). Not written up as a proof. The constants of this single step now sit within
about one decade of what this route can give; further work on them does not touch the multi-step problem or the gap.

## Checker

`python3 check_fiber_real_jets_20261216.py` (about 95 s): ALL PASS.
1. exact row sums at the flat centre (complex step + central differences): max 366, min 246; real jets 552; majorant 1041
2. jet inputs sampled: ||D exp|| <= 1, second-derivative drift <= rho e^rho, ||D^2 Q|| g^3 <= 1
3. real jets dominate sampled true row sums at box corners and interior points up to r = 0.03
4. #169's route with the real-jet table: 10^32.84 at p <= eta
5. the chord inequality and C_A 1440.4; the route with both changes: 10^32.30 at p <= eta
