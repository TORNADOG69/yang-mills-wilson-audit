# Bad-block cost from dual witnesses on box sets (2026-12-16)

Stacked on #159 (`research/fiber-background-bregman-20261216`). Checker: `check_fiber_witness_dual_20261216.py`.

#93 bounds a bad block's action cost by beta delta_ch^2 / 576 (chord units; 1422 in Lie units). The 576 is
2 x 12^2 x 2: the swap lemma's 12, squared, times #93's overlap 2. This note replaces that chain by an explicit
dual witness (a left inverse of the linearized curl with l1 norm 4.5 to 5) on a slightly larger plaquette set, a
Cauchy-Schwarz weighting that pays only the class sum M = 0.640 of the witness weights instead of the overlap, and a
small/large split that keeps the nonlinear remainder harmless. Result:

    a bad block costs at least beta delta_c^2 / 6.41   (Lie units, at a coarse background, negative Bregman terms included)

against #159's effective 1421 x 1.482 = 2106. That is a factor of about 330. Rerunning #155's twisted route:

| | flat | twisted |
|---|---|---|
| flat-background base (#155, C_bad = 1421) | 10^41.17 | 10^41.47 |
| #159 (C_bad 1421 x 1.482) | 10^41.34 | 10^41.64 |
| **this note (C_bad 6.41)** | **10^39.10** | **10^39.11** |

Self-consistent: eta = 1.77e-13 at the new threshold, so the needed coarse radius 10 eta = 1.77e-12 is below the
1.8e-12 where #158's omega was computed. Correction (Dec 16, found while writing #161): the first version gave the flat
column as 10^38.81, the flat route's own value. The coarse radius condition 10 rho_c/sqrt(beta) <= 1.8e-12 binds that
route too (10 eta = 2.5e-12 there), so the flat value is 10^39.10. The twisted value was always checked against it. Not the mass gap. One renormalization step at enormous beta.

| Piece | Label |
|---|---|
| Box sets S(Y): 168 plaquettes, contain #93's N(Y), overlap 5 | **proved** (finite enumeration) |
| #159 section 3's "5.20" first-order constant | **withdrawn**: its LP held the neighbours fixed; with them free the kept set does not control the links (section 2) |
| Witnesses used (|y|_1 <= 5, class sum M = 215/336, 2KM = 1075/168 = 6.3988) | **proved** (exact rational certificate) |
| Minimal l1 norm K = 4.5 (not used) | **checked** (floating LP) |
| Pivot multipliers kappa, Gamma <= 106 | **proved** (exact fractions) |
| Lemma N (nonlinear dual bound at any background) | **proved** (telescoping), **checked** on 210 exact configurations (ratio 0.99999995) |
| Background link size mu <= (5 omega + sqrt3 xi)/(1 - 7.4e-4) | **proved** from Lemma N, **checked** (ratio 0.098 on a Newton minimizer) |
| Cost theorem (Case A / Case B, disjoint charging) | **proved** |
| delta_B with the new cost | **proved** given #96's corridor count 3600 (as in #159) |
| Lemma H' (direct grad H bound, replaces #159's Cauchy sketch) | **proved** (section 7) |
| One step at 10^39.10 / 10^39.11 | **proved** (no sketch left in #159's or this note's part) |

## 1. Box sets

Work on 8^4 with 2^4 blocks, block Y = 0. For each direction i let B_i = Y + [0,1]^{k != i} x [0,3]_i, the union of Y
and Y + 2e_i. Let S(Y) be the plaquettes with all four corners in some B_i.

- |S| = 168. #93's swap plaquettes N(Y), rebuilt from #93's bubble-sort swaps (62 plaquettes, overlap 2), lie in S.
- A plaquette lies in at most 5 blocks' sets (count per class (x mod 2, m, nu)).
- Box links: Y's fiber links and pivots, tree links (identity in the axial gauge), and the internal fiber links of
  Y + 2e_i. No other block's pivot is a box link. Every link of every block-spin path of Y's four edges is a box link
  (the path for edge (Y, m) runs from Y to Y + 2e_m inside B_m).
- If every plaquette of S(Y) is within eps of its background value, every box link is within 12.0001 eps of its
  background value: Y's links by #159's Lemma W' (N(Y) is inside S), the internal links of Y + 2e_i by #93's comb
  swaps inside that block (at most 3 plaquettes, all in S). Checked: the sampled ratio is at most 1.00.

## 2. Correction to #159 section 3

#159's Check 2 maximized a moved link component over moves of the block's own 135 coordinates, with every kept
plaquette component at most 1, and got 3.000 (chord 5.20). But a bad block's neighbours move too. With all 511
coordinates that the kept set's 179 plaquettes depend on left free, 24 of the 49 block links (45 fiber links and 4
pivots) are **unbounded**: there is a direction through the pivot paths that changes the link and no kept plaquette to
first order. So the kept set alone does not control the links, and #159's guess "1422 -> 267" had no basis. #159's
proved statements (Lemma W' with the constant 12 over N(Y), which uses the full swap identity, and the 1422) are
unaffected. The box sets of section 1 close the gap: the pivot paths reach coordinate 3 when r_m = 1, which [0,2]
boxes miss (still unbounded) and [0,3] boxes include.

## 3. Dual witnesses (scalar, flat, linear)

Let A be the curl of the fiber with pivots solved (#157's RS), restricted to S and to the 113 fiber coordinates
that S or Y's links depend on, and P the link map. For each block link l a witness is y^l on S with y^l A = P_l.
Then v_l = sum_p y^l_p curl_p(v) for every fiber move v. The SU(2) version uses the same coefficients on each color
component (the curl is color-diagonal at the flat linearization), so no sqrt3 is lost.

- Minimal l1 norm: K = max_l min |y^l|_1 = 4.5 (LP infeasible at 4.49).
- Joint LP: choose y^l with |y^l|_1 <= Kcap and weights z_p >= |y^l_p| for all l, minimizing M = the largest class
  sum of z over S. At Kcap = 5.0: M = 0.63988 and 2 Kcap M = 6.3988, the minimum over the scanned Kcap
  (4.5: 8.15, 4.6: 7.42, 4.8: 6.68, 5.0: 6.40, 5.1: 6.48, 5.4: 6.86).
- Exact certificate: the curl and link maps have entries in (1/2)Z. The LP witnesses rounded to fractions
  (denominators up to 1344) satisfy y A = P exactly, with |y^l|_1 <= 5 and class sum M = 215/336, so
  2KM = 1075/168 = 6.39881 exactly. The multipliers kappa and Gamma <= 106 are recomputed in exact fractions, and the
  remainder off the tree links is exactly 0. Nothing in the threshold rests on floating-point LP output.
- Sanity floor: the exact minimal action at fixed single-coordinate deviation gives 2 max (H^-1)_ll = 2.06
  ((H^-1)_ll from 0.330 to 1.032 over the block's 45 fiber coordinates), so no bound of this shape can go below 2.06.

## 4. Lemma N (nonlinear dual bound at a background)

Write the links as unit quaternions, U* the background (block spin V0 on each edge of Y), U a configuration with the
same block spin. Let d = max chord |U_l - U*_l| over box links, T = the largest chord |W - 1| over box links of U and
U* and over V0.

**Pivot multipliers.** The block-spin constraint for edge (Y, m) is vec(V0^-1 sum_r Pi_r) = 0 over its 16 paths,
for U and for U*. Its linear part G_m(v) = (1/16) sum_r (signed sum of vec over the path) is the form acc_m of #157's
RS. With R = e_l - J_S^T y^l on all links, kappa_m = R[pivot_m] / acc_m[pivot_m] removes the pivot entries, and the
remainder vanishes off the tree links (checked to 1.5e-15). So, as an exact linear identity on link vec parts,

    v_l = sum_{p in S} y_p curl_p(v) + sum_m kappa_m G_m(v),       max |kappa_m| = 1, max sum_m |kappa_m| = 1.

**Lemma N.** |vec U_l - vec U*_l| <= sum_{p in S} |y_p| |vec U_p - vec U*_p| + d T Gamma_l, with
Gamma_l = 12 |y^l|_1 + sum_m |kappa_m| (1/16) sum_r n_r (n_r + 1) <= 106 (path lengths n_r in {2,...,10}).

Proof. For a product of n unit quaternions, telescope:
Pi(u) - Pi(u*) = sum_i A_i (u_i - u*_i) B_i with A_i, B_i products of the other factors (starred before i). Then
|vec(A delta B) - vec delta| <= |A delta B - delta| <= |delta| (|A - 1| + |B - 1|) <= d (n - 1) T, since
|A - 1| <= sum of the chords of its factors. Summing over i, vec Pi(u) - vec Pi(u*) equals the signed sum of
vec(u_i) - vec(u*_i) up to d n(n - 1) T. Plaquettes have n = 4 (12 per unit of |y|). The constraint terms have
n_r + 1 factors with V0^-1 included (V0 equal for U and U*), and the constraint makes their left sides vanish at
both. Insert into the linear identity. ∎

For the Lie distance, |vec U - vec U*| >= cos T |U - U*| (the scalar parts differ by at most sin T times the chord).

Checked on exact quaternions (pivots from the constraint, residual 4e-16): 210 configurations, backgrounds up to
0.03 with a random V0, moves 1e-9 to 0.03 of all box fiber links, of the block's, or of one link: the largest ratio
of the left side to the right side is 0.99999995.

## 5. Background size

Apply Lemma N to U* against the flat configuration: plaquettes give 5 omega (|y|_1 <= 5), the block spins give
sum_m |kappa_m| |V0 - 1| <= sqrt3 xi, and the remainder is at most 7.4e-4 of the left side by #158's a priori
|u*|_inf (pivot chords <= 7e-6 from the 16 paths). So mu <= (5 omega + sqrt3 xi)/(1 - 7.4e-4) = 5.19e-10 at
xi = 1.8e-12. Checked: a Newton minimizer at a random coarse field 1e-4 on 4^4 blocks has max link chord 0.098 of
5 omega + 4 |V0 - 1|.

## 6. Cost theorem

Bad block: some fiber coordinate within delta_c >= eta of the background (Lie). Fix theta = 1e-4 and eps1 with
12.0001 eps1 (mu + 12.0001 eps1) Gamma = theta eta (eps1 = 105.8 eta at the threshold).

**Case B** (every plaquette of S(Y) within eps1 of its background value). By section 1, d <= 12.0001 eps1 and
T <= mu + 12.0001 eps1, so d T Gamma <= theta eta <= theta delta. Lemma N and Cauchy-Schwarz give for the worst link

    ((cos T - theta) delta)^2 <= |y^l|_1 sum_p |y^l_p| dev_p^2 <= K sum_{p in S(Y)} z_p dev_p^2.

Sum over Case-B blocks: for a fixed plaquette p the blocks with p in S(Y) see p at distinct positions of its class,
so sum_Y sum_{p in S(Y)} z dev_p^2 <= M sum_p dev_p^2. With Lemma B of #159 (S(u) - S(u*) = sum_p D_p,
D_p = 1/2 dev_p^2 + <w_p, R_p>):

    sum_p 1/2 dev_p^2 over Case-B sets >= sum_{Case-B Y} delta_Y^2 (cos T - theta)^2 / (2 K M).

**Case A** (some plaquette of S(Y) beyond eps1). Charge the plaquette of S(Y) with the largest deviation. Its
deviation is at least eps1 and at least delta_ch / 12.0001 (Lemma W' over N(Y) inside S, or > 1/6 >= delta_ch/12).
A plaquette is charged by at most 5 blocks. Charged plaquettes have dev > eps1, so they lie in no Case-B set: the two
charge sets are disjoint and no plaquette is paid twice. Cost >= max(eps1^2, delta_ch^2/144.0024) / 10.

**Negative Bregman terms** (#159 section 4, the same constants and #96's corridor count, scaled by the new cost):
Case B 1.43e-3 (corridor 1.24e-3 + kept Taylor, deviations below 12 eps1); Case A 0.813 against delta^2/3553 (Lie).
So Case B costs at least delta^2/6.409 and Case A at least (1 - 0.813) eps1^2/10 = 209 eta^2, far above eta^2/6.41.
Every bad block therefore costs at least beta eta^2 / 6.41. #159's Lemma G share stays small at the new threshold
(3.3e-3, against #159's 2.2e-3), now with Lemma H' below in place of its sketch.

## 7. Lemma H' (replaces #159's grad H sketch)

H = sum over fiber links of -2 log(sin s / s) (Haar, #92) plus sum over coarse edges of -3 log x + (1/2) log D (the
pivot weight x^3 / (4 sqrt D), #92 Lemma 3). Tree links are 1 in the axial gauge.

**Lemma H'.** Let T_f bound the fiber-link angles at u* and e_V = |V0 - 1|. Then per fiber link

    |grad H(u*)| <= 2 (1/T_f - cot T_f) + 2 [ (3/x)(T_f + e_V) + |w| (3/(x sqrt D) + 1/D) ],

with |w| <= 14 (2 T_f + e_V), x >= 14 (1 - (2T_f + e_V)^2/2) + sqrt D, D >= 4 - |w|^2.

Proof. Haar: the gradient of -2 log(sin s/s) has norm 2 |1/s - cot s|, increasing in s. Pivot weight: with
a' = V0^-1 a = a'_0 + w, d(-3 log x + 1/2 log D) = -(3/x) da'_0 + w (3/(x sqrt D) - 1/D) . dw. A fiber link enters a only
through the middle links of non-pivot paths. Each such path carries at most 2 fiber links, and each fiber link lies on
at most 2 such paths over all edges (enumerated on 8^4). Differentiating a path product in a unit Lie direction
inserts a unit imaginary quaternion xi (the left-trivialized exp derivative has norm <= 1): d(V0^-1 Pi) = A xi B. Its
vector part has norm <= 1, and its scalar part is -xi . vec(B A) with |vec(BA)| <= T_f + e_V (the other fiber link and
V0). ∎

At #158's |u*|_inf <= 1.2e-7 (largest radius) and e_V <= sqrt3 x 4e-12, the bound is 4.2e-6 per link, against the 1e3
#159 assumed. The sketch is gone.

## 8. What this does and doesn't change

- The bad-block constant drops from 2106 to 6.41, within a factor 3.1 of the floor 2.06 for any bound of this shape.
- Closing that remaining factor would be worth about 0.5 decades at most (route at C_bad = 2.06: about 10^38.3 flat).
  Further gains have to come from the other constants in #155's route.
- Single step only. The multi-step problem and the gap at beta ~ 1 are untouched.

## 9. Status

- **Proved:** box-set geometry; the witnesses (exact rational certificate, 2KM = 1075/168); Lemma N; pivot
  multipliers; the background size; the cost theorem with disjoint charging; delta_B given #96's corridor count;
  Lemma H' (so #159's grad H sketch is no longer needed).
- **Checked:** the minimal l1 value 4.5 (not used); Lemma N on 210 exact configurations; the box-link ratio; the
  background ratio.
- **Guess:** none used.
- **Withdrawn:** #159 section 3's first-order "5.20" guess (section 2).
- **Threshold:** one step at 10^39.10 flat / 10^39.11 twisted, proved (flat corrected from 10^38.81: coarse radius). Single step only.

## Handoff note for Codex Astra 2

- Proved: a bad block costs beta delta_c^2 / 6.41 (Lie units) at a coarse background, against #93/#159's 2106. Dual
  witnesses on box sets (168 plaquettes, overlap 5), Cauchy-Schwarz weights with class sum M = 0.640, a telescoping
  nonlinear remainder (Gamma <= 106), and a Case A / Case B split at eps1 ~ 100 eta with disjoint charging.
  One step closes at 10^39.10 flat / 10^39.11 twisted (both limited by the coarse radius 1.8e-12).
- Also: #159's "5.20" guess is withdrawn. With the neighbours free, #159's kept set leaves 24 of 49 block links
  unbounded.
- Open: (1) the floor gap 6.41 vs 2.06 (larger sets or weights over several blocks); (2) the corridor count 3600.
- Next step: the corridor count 3600 (it drives Case B's 1.2e-3 and Lemma G's share). Lemma H' closes #159's grad H
  sketch directly (4.2e-6 against the 1e3 assumed), and the witnesses carry an exact rational certificate.
- Run: `python3 check_fiber_witness_dual_20261216.py` (about 6 minutes, 10 lines; expects ALL PASS).
