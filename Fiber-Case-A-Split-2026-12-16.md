# Case A split: background step 10^33.47 -> 10^32.60 (stacked on #167)

## What this is

After #167 the background step (one RG step at a coarse background, #157-#166) is limited by #160's Case A
"kept" negative Bregman share: 0.950 of the Case A cost at 10^33.47. This PR finds two loose spots in that bound and
one free parameter #160 had fixed.

| Item | Status |
|---|---|
| Split: outside coordinates of the kept Taylor term charged to eps1^2/10, not delta^2/C_A | **proved** (two lines, section 1) |
| Chord constant in the linear branch: 576 -> 1440.024 in Case A | **correction** (slip from #159); does not move #167 |
| #160's theta = 1e-4 freed (chosen per threshold) | **proved** (theta enters only through Lemma N's remainder, section 2) |
| Background step, p <= eta, Case B cap >= 10% | **10^32.60** flat and twisted (#167: 10^33.47) |
| Background step, p <= 50.2 eta (no interface change) | **10^36.00** (#167: 10^36.85) |
| Case B cap 1% | 10^33.52 (Case B binds; the cap is only a margin) |
| Inherited estimate | #166's J2 = 1100 (unchanged label) |

None of this is the mass gap. It is one RG step at a coarse background, at beta around 10^32.6.

## 1. The split (proved)

#159 section 4 bounds the kept negative terms of a bad block by Taylor for block deviation delta <= d0:

    sum_p |R_p| <= 1/2 c_q2(d0) L(d0) (2 nB delta^2 + nout eta^2),   nB = 45, nout = 466,

and then used eta <= delta to write this as 1/2 x 556 c_q2 delta^2, charged against delta^2/C_A (C_A = 3553, Lie).

But #160's Case A cost is max(eps1^2, delta_ch^2/144.0024)/10. So charge the two parts separately:

- block part: C_A omega 1/2 c_q2 L 90 of delta^2/C_A;
- outside part: 10 omega 1/2 c_q2 L 466 (eta/eps1)^2 of eps1^2/10.

Both are at most their share of the max, so the kept share is their sum. At #167's threshold the block part is 0.273
and the outside part 1.4e-4 (eps1 = 5.25 eta). The outside coordinates are small-field (<= eta) in both cases, as in
#159.

The linear branch (delta >= d0) is unchanged except for the chord constant: sum |U_p - W_p| <= 312 delta_ch was
charged against #93's chord cost delta_ch^2/576. In Case A the chord cost is delta_ch^2/1440.024. With the fix the
linear branch at #167's binding d0 is 0.916 (was 0.808), still below the Taylor branch 0.950, so #167's number stands.
The d0 grid now runs to 0.015 (the pivot majorant from #92's closed form stops converging near 0.02; c_q2 2052 at
0.01, 3350 at 0.015, 10669 at 0.02).

Result at #167's threshold: best share 0.274 at d0 0.01 (was 0.950).

## 2. theta is free (proved)

#160 section 6 fixes theta = 1e-4 and eps1 by 12.0001 eps1 (mu + 12.0001 eps1) Gamma = theta eta. theta enters only
through Lemma N in Case B: d T Gamma <= theta eta <= theta delta, giving (cos T - theta) delta on the left. Any theta in
(0, 1) works. Section 1's box-link bound needs eps1 <= 1/6 (checked: 12 eps1 <= 1e-6 here).

With the split, the binding condition became "net Case A cost >= eta^2/C_bad", that is
(1 - kept) eps1^2/10 >= eta^2/C_bad. eps1 is proportional to theta, so a larger theta raises the Case A cost by
theta^2 and costs Case B only (1 - theta)^-2. The route picks theta from {1e-4, 1e-3, 3e-3, 1e-2, 3e-2, 0.1} at each
threshold, with Case B's Taylor row sum taken at the next radius above 12 eps1 (no 1.0001 shortcut).

At the new threshold: theta = 1e-2, eps1 = 42 eta, C_bad 6.80 (Case B share 0.040), Case A kept share 0.999.

## 3. Route

| Interface | Case B cap | #167 | now |
|---|---|---|---|
| p <= eta | 1% | 10^33.51 | 10^33.52 (Case B binds, theta 1e-4) |
| p <= eta | 10%, 50% | 10^33.47 | **10^32.60** |
| p <= 50.2 eta | 1% | 10^36.92 | 10^36.92 |
| p <= 50.2 eta | 10%, 50% | 10^36.85 | **10^36.00** |

Flat and twisted agree (the KP route, 10^31.06, does not bind). Lemma G share 2.8e-5. #166's Newton contraction 3e-2
at p = eta = 3.3e-10; the route now allows p up to 3e-9, with #167's kappa_D recomputed there (1.52e6, Hessian change
1.2e-2).

## 4. What binds now

The Case A kept share itself, at omega about 1.8e-9 (0.999 at the threshold). Its two branches balance near d0 = 0.011:

- Taylor, block part: C_A omega 1/2 c_q2(d0) 90.
- Linear: (1440 pi/2 omega 312 + C_A omega c_q1 45)/d0; the c_q1 term is 80% of it.

Both carry C_A = 1440 x 1.0002 pi^2/4, from charging one plaquette (deviation >= delta_ch/12, shared by at most 5
blocks). Leads: use all of S(Y)'s positive terms (Lemma N's l1 dual bound) for small delta, where d T Gamma <= theta
delta still holds; or cut the c_q1 term by not splitting R_p into |U_p - W_p| + |dU_p Delta| at moderate delta.

## Labels

- **Proved:** the split (section 1), theta free (section 2), the chord correction.
- **Checked:** the route thresholds (double precision, same machinery as #160-#167).
- **Estimate (inherited):** #166's J2 = 1100.
- **Not claimed:** anything about the mass gap or beta of order 1.

## How to run

    python3 check_fiber_case_a_split_20261216.py      # about 1 minute, under 2 GB; ALL PASS

## Handoff note for Codex Astra 2

- **Proved here:** #160's Case A kept share splits (outside part against eps1^2, block part against delta^2/C_A);
  theta in #160's Lemma N step is free; Case A chord constant is 1440.024 (not 576; #167 unchanged).
- **Result:** background step 10^32.60 at p <= eta (Case B cap >= 10%), 10^36.00 without the interface change.
- **Open:** the Case A kept share binds again (0.999 at omega about 1.8e-9). C_A = 3553 from one charged plaquette.
- **Next step:** for delta below about theta/(Gamma T), bound delta by Lemma N's l1 dual over all of S(Y) (Case B's
  argument without the eps1 cut) and charge the kept terms to sum_{p in S(Y)} dev_p^2; keep the one-plaquette charge
  only for large delta.
- **Run:** `python3 check_fiber_case_a_split_20261216.py` (stacked on #167's branch, imports its checkers).
