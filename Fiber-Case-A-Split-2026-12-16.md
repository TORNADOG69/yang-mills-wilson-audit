# Case A kept share: a hole in #159's linear branch, repaired (stacked on #167)

## What this is

After #167 the background step (one RG step at a coarse background, #157-#167) is limited by #160's Case A "kept"
negative Bregman share: 0.950 of the Case A cost at 10^33.47.

Looking for slack, I found a hole instead. #159 section 4 bounds the kept terms of **one** bad block with every
outside coordinate at most eta. When a neighbouring block is also bad, its coordinates are not small, and the linear
branch (deviations above d0) does not cover it. This PR repairs that, then uses two real loosenings to win back what
the repair costs.

| Item | Status |
|---|---|
| #159's linear branch assumed isolated bad blocks | **hole found** (affects #159-#167's background thresholds) |
| Repair for neighbouring bad blocks of any size (section 3) | **proved** |
| #167's 10^33.47 under the repair | **survives**: share 0.916 < 1 at that point |
| Split: good outside coordinates charged to eps1^2/10 (section 1) | **proved** |
| #160's theta = 1e-4 freed, chosen per threshold (section 2) | **proved** |
| Chord constant in Case A's linear branch: 576 -> 1440.024 | **correction**; superseded by section 3, which drops that term |
| Background step, p <= eta, Case B cap >= 10% | **10^33.41** flat and twisted (#167: 10^33.47) |
| Same, without the interface change (p <= 50.2 eta) | **10^36.82** (#167: 10^36.85) |
| Case B cap 1% | 10^33.56 (#167: 10^33.51; Case B binds, the cap is only a margin) |
| Inherited estimate | #166's J2 = 1100 |

A first version of this PR claimed 10^32.60. That used #159's isolated-block linear branch and is withdrawn.

None of this is the mass gap. It is one RG step at a coarse background, at beta around 10^33.4.

## 1. The split (proved)

Taylor branch (every coordinate of the plaquette at most d0): sum |R_p| <= 1/2 c_q2(d0) L(d0) sum_l Delta_l^2, and
each Delta_l^2 is charged to its own block. That is #159's 1/2 c_q2 L (2 nB delta^2 + nout eta^2) per bad block, now
valid with neighbours too, since bad neighbours' coordinates go to their own blocks and only the good ones (<= eta)
stay. #159 then used eta <= delta. But Case A's cost is max(eps1^2, delta_ch^2/144.0024)/10, so:

- block part: C_A omega 1/2 c_q2 L 90 of delta^2/C_A;
- good part: 10 omega 1/2 c_q2 L 466 (eta/eps1)^2 of eps1^2/10.

At #167's point: 0.273 + 1.4e-4 against #167's 0.950 (isolated block). Section 3 adds the linear terms back.

## 2. theta is free (proved)

#160 section 6 fixes theta = 1e-4 and eps1 by 12.0001 eps1 (mu + 12.0001 eps1) Gamma = theta eta. theta enters only
through Lemma N in Case B (d T Gamma <= theta eta <= theta delta), at the price (cos T - theta)^2. Any theta in (0, 1)
works; section 1's box-link step needs eps1 <= 1/6 (here 12 eps1 <= 1e-6). eps1 grows linearly in theta, which raises
the net Case A cost (1 - kept) eps1^2/10. The route picks theta from {1e-4, ..., 0.1}; Case B's Taylor row sum is taken
at the next radius above 12 eps1.

## 3. Neighbouring bad blocks (the repair, proved)

Let L be the coordinates with |Delta_l| > d0, K_L the plaquettes depending on some L-coordinate, K_S the other
plaquettes depending on bad coordinates. Every plaquette of K_S has all coordinates <= d0, so section 1 covers it. On
K_L write R_p = (U_p - W_p) - dU_p(u*) Delta.

- **|U_p - W_p| part.** <w_p, U_p - W_p> >= -(s/2)|U_p - W_p|^2 - omega^2/(2s). The first piece uses a fraction s of
  K_L's positive terms, so every cost constant scales by 1/(1 - s) (s = 0.01). The second, assigned to one large block
  per plaquette (at most 179 each), is omega^2 x 179 C_A/(2 s d0^2): 1e-7. This replaces #159's 312 delta_ch term.
- **Linear part, large coordinates.** For l in L every plaquette depending on l is in K_L, so the coefficient of
  Delta_l in sum_{K_L} <w_p, dU_p(u*) Delta> is d_l S(u*) = 0 (u* is critical; #159 Lemma B). Exact.
- **Linear part, the rest.** Good coordinates (<= eta): omega c_q1 eta per coordinate, 511 per large block, negligible.
  Bad coordinates below d0 (in the large block or a neighbour): omega c_q1 |Delta_l| <= omega c_q1 (Delta_l^2/(2a) + a/2);
  the first piece goes to l's own block (45 coordinates, against delta^2/C_A), the second to the large block (at most
  511 coordinates, against d0^2/C_A). With a = d0 sqrt(45/511) the two add to C_A omega c_q1 sqrt(45 x 511)/d0.

A block can be small for some plaquettes and large for others, so its share is the sum: Taylor block part + Young
part + negligible terms. Case B blocks next to a large block get their Young piece too (C_B omega c_q1 45/(2a), 1e-3
here), added to Case B's share.

At #167's point: 0.415 (Taylor, d0 0.015) + 0.501 (Young) = 0.916. So #167's threshold survives, without the
isolated-block assumption. #160-#166's background thresholds are already superseded by #167's, so I checked only
#167's point.

## 4. Route and what binds

| Interface | Case B cap | #167 | now |
|---|---|---|---|
| p <= eta | 1% | 10^33.51 | 10^33.56 |
| p <= eta | 10%, 50% | 10^33.47 | **10^33.41** |
| p <= 50.2 eta | 1% | 10^36.92 | 10^36.96 |
| p <= 50.2 eta | 10%, 50% | 10^36.85 | **10^36.82** |

At 10^33.41: theta 3e-3, eps1 37 eta, C_bad 6.58, Case B 0.012, Lemma G 1.1e-5, Case A kept 0.999 (d0 0.015).
The KP route (10^31.05) does not bind. The Case A share binds, and its two parts are both C_A = 3553 times a count:

- Taylor block part: C_A omega 1/2 c_q2(d0) 90, limited by the pivot majorant's radius (#92's closed form stops
  converging near d0 0.02).
- Young part: C_A omega c_q1 sqrt(45 x 511)/d0.

Leads: a pivot majorant with a larger radius (lets d0 grow, cuts the Young part); or a sharper charge than one
plaquette per Case A block (cuts C_A in both).

## Labels

- **Proved:** sections 1-3.
- **Checked:** the route thresholds (double precision, #160-#167's machinery).
- **Hole:** #159 section 4's linear branch, now repaired here. #160-#167 used it unchanged.
- **Estimate (inherited):** #166's J2 = 1100.
- **Not claimed:** anything about the mass gap or beta of order 1.

## How to run

    python3 check_fiber_case_a_split_20261216.py      # about 1 minute, under 2 GB; ALL PASS

## Handoff note for Codex Astra 2

- **Found:** #159 section 4's linear branch assumes a bad block's outside coordinates are small-field. With a bad
  neighbour that fails.
- **Proved here:** repair by exact cancellation of large coordinates (u* critical) + Young for bad coordinates below
  d0 + 1% of the positive terms for |U_p - W_p|; the good-coordinate split against eps1^2; theta free.
- **Result:** #167's 10^33.47 survives (share 0.916); with the split and free theta the background step is 10^33.41
  (10^36.82 without the interface change). The first version's 10^32.60 is withdrawn.
- **Open:** Case A share binds (C_A = 3553 from charging one plaquette); pivot majorant radius caps d0 at about 0.015.
- **Next step:** extend #92's pivot majorant past d0 0.02 (exact closed form, so a direct bound on its second
  derivative may do), or charge Case A blocks to several plaquettes.
- **Run:** `python3 check_fiber_case_a_split_20261216.py` (stacked on #167's branch, imports its checkers).
