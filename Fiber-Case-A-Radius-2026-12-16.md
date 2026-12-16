# Case A pays the corridor term in eta^2, not delta^2: the coarse radius grows to r_M, background step 10^37.65 (2026-12-16)

Stacked on [#161](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/161). Checker: `check_fiber_case_a_radius_20261216.py` (about 8 minutes, about 9 GB of memory, 6 lines).

## What this is

After #161 the coarse-background step (the one the multi-step chain needs) sat at 10^39.10 / 10^39.11. The KP route alone would give 10^30.75. The rest was the coarse radius: #160 could only run at |x| <= 1.8e-12, and the step needs 10 rho_c/sqrt(beta) <= |x|.

What capped the radius was #160's Case A negative share, 0.813 at 1.8e-12 and 1.80 at 4e-12. This note shows that 0.684 of it was charged against the wrong cost. Once it's charged correctly, the radius can grow to #157's minimizer radius r_M = 9.7e-12.

| | flat seam | twisted seam |
|---|---|---|
| #160/#161, radius 1.8e-12 | 10^39.10 | 10^39.11 |
| **this note, radius 9.7e-12 = r_M** | **10^37.65** | **10^37.65** |
| KP route alone (#161), not reachable yet | 10^30.75 | 10^31.05 |

Not the mass gap. One renormalization step at a coarse background, at enormous beta. Not huge.

## 1. The split

#159 section 4 bounds the negative Bregman terms of a bad block in two parts.

- **Corridor (dropped plaquettes).** All their coordinates are small-field, deviation <= eta. So their total is at most 1/2 omega c_q2(0) N_C eta^2, with N_C = 3600 (#96) and c_q2(0) = 1041. This bound does not involve the bad block's own deviation.
- **Kept plaquettes.** Taylor (1/2 (2 x 45 delta_c^2 + 466 eta^2) c_q2(delta0)) or linear in delta_c. Since eta <= delta_c, this is at most (kept share) x delta_c^2/C for the cost delta_c^2/C.

#159 and #160 wrote both parts as shares of delta_c^2/C and used eta <= delta_c for the corridor. For Case B that is right: Case B's cost is delta^2/C_B, and delta >= eta is all there is.

Case A is different. A Case A block has a plaquette beyond eps1, and #160 section 6 charges it max(eps1^2, delta_ch^2/144.0024)/10. #160 then took only the delta^2/C_A part (C_A = 1440 x 1.0002 x pi^2/4 = 3553) and charged both negative parts against it. At delta = eta the corridor part, 0.684 of eta^2/3553, looks large. But the block also pays eps1^2/10 with eps1 >= 25 eta. Against that the corridor part is below 2e-5.

**Lemma A (corrected Case A cost).** A Case A bad block costs, net of its negative Bregman terms,

    (1 - k_A) eps1^2/10 - 1/2 omega c_q2(0) N_C eta^2,

where k_A is #160's kept share against delta^2/C_A (the corridor term left out).

*Proof.* Write c = max(eps1^2, delta_ch^2/144.0024)/10 for #160's charged cost and b = delta^2/C_A <= c (Lie units, delta_ch >= (2/pi) delta). The kept terms are at most k_A b <= k_A c. The corridor terms are at most 1/2 omega c_q2(0) N_C eta^2 (#159 section 4, small-field corridor). So the net is at least c - k_A c - (corridor) >= (1 - k_A) eps1^2/10 - (corridor). ∎

At 1.8e-12 (checker line 4): corridor 0.684 + kept 0.127 = 0.811 (#160 reported 0.813 with omega rounded up to 1.03e-10). The corridor term against eps1^2/10 is 1.7e-7.

So Case A needs only k_A < 1 and (1 - k_A) eps1^2/10 - (corridor) >= eta^2/C_B. Both k_A and the corridor carry one factor omega, so they grow with the radius, but k_A starts 6.4 times smaller.

## 2. Inputs at the larger radius

#158 computed omega and |u*| only up to 4e-12. Line 3 reruns its majorant code at |x| = 1.8, 4, 6, 8, 9.7 x 10^-12:

| |x| | omega | |u*| | r_conv |
|---|---|---|---|
| 1.8e-12 | 1.027e-10 | 5.43e-8 | 7.75e-7 |
| 4.0e-12 | 2.283e-10 | 1.21e-7 | 7.09e-7 |
| 6.0e-12 | 3.426e-10 | 1.81e-7 | 6.49e-7 |
| 8.0e-12 | 4.570e-10 | 2.41e-7 | 5.88e-7 |
| 9.7e-12 | 5.542e-10 | 2.92e-7 | 5.37e-7 |

omega and |u*| are linear in |x| (omega <= 57.1 |x|). #157 proves the minimizer exists, is analytic and keeps half the floor for |x| <= r_M = 9.7e-12, so the grid stops there.

Three #160 constants depend on |u*| and are rescaled linearly in |u*|:

- Lemma N's remainder factor in mu: 7.4e-4 at |u*| = 5.43e-8, 4.0e-3 at r_M. It enters as 1/(1 - factor).
- The Lemma H' gradient bound: 4.2e-6 at |u*| = 1.2e-7. Every term of Lemma H' is linear in T_f and e_V at this size.
- The constants c_q1, c_q2, c_q3 and the Taylor table come from #159's `check_constants(x, |u*|)` at each radius (exact majorants).

## 3. The route at each radius

For each radius the checker solves for a self-consistent eta = rho_c/sqrt(beta), where beta = max(KP route, (10 rho_c/|x|)^2). It uses #160's Case B with its Case B share, Lemma A for Case A, and #159's Lemma G share folded into C_bad as C_bad/(1 - share G) (share G falls like 1/sqrt(beta)). Twisted seam (R/sqrt2):

| |x| | beta | C_bad | k_A | net Case A | eps1/eta | Case B share | Lemma G share |
|---|---|---|---|---|---|---|---|
| 1.8e-12 | 10^39.10 | 6.431 | 0.127 | 972 eta^2 | 105.5 | 1.4e-3 | 3.3e-3 |
| 4.0e-12 | 10^38.41 | 6.468 | 0.283 | 221 eta^2 | 55.5 | 3.2e-3 | 7.4e-3 |
| 6.0e-12 | 10^38.06 | 6.502 | 0.424 | 88 eta^2 | 39.1 | 4.7e-3 | 1.1e-2 |
| 8.0e-12 | 10^37.81 | 6.537 | 0.566 | 40 eta^2 | 30.3 | 6.3e-3 | 1.5e-2 |
| 9.7e-12 | 10^37.65 | 6.566 | 0.687 | 20 eta^2 | 25.4 | 7.7e-3 | 1.8e-2 |

Case A needs net >= eta^2/C_bad = 0.15 eta^2. It holds with a wide margin at every radius. The flat seam gives the same beta: the radius condition binds at every point, and rho_c doesn't depend on the seam.

## 4. Breaking it

- **#158's tier-2 ratio.** #158's F5 needs eps2 >= 88.2 omega for its tier-2 cost. At 6e-12 the ratio is 81, at 9.7e-12 it is 4.6, so tier 2 fails past about 5.5e-12. But #159 replaced the tiers by the Bregman identity and keeps only omega and |u*| from #158 (#159 section 6). Tier 2 is not used here or in #160. If someone wants the tiered route back, it caps at about 5.5e-12.
- **Convexity.** Lemma G's Brascamp-Lieb step needs the Hessian floor on the small-field box around u*, of radius about eta + |u*| <= 3e-7 < r_conv (5.4e-7 at r_M). Holds.
- **Lemma N and mu.** At r_M mu = 6.0e-10 and the remainder factor 4e-3. cos T stays at 1 to 1e-9. Holds.
- **Case A's eps1 margin.** eps1/eta falls from 105 to 25 as omega grows (mu enters eps1). Case A only needs eps1/eta > 2.2 at k_A = 0.69. Holds.

## 5. What limits it next

- **The radius r_M.** #157's r_M = 9.7e-12 comes from exact but loose majorants (c_g = 603, c_H = 3.76e4). #157 checked the true radius is order 1e-2. So r_M is the binding input.
- **k_A.** It is linear in omega and reaches 1 near |x| = 1.4e-11 (line 6, estimate). So a larger r_M alone gains only about 0.3 decades. Past that, the kept Case A terms have to be charged against the whole Case A cost (all deviations above eps1, not just delta^2/C_A), or bounded with the minimizer's actual curvature in place of the omega majorant.
- **The coarse-radius estimate.** The radius condition 10 rho_c/sqrt(beta) <= |x| uses #157's c_b = 10, which #157 labels an estimate. Every background threshold since #157 (#158-#161 and this one) depends on it.

Reaching the KP route's 10^30.75 needs a coarse radius about 3.5 decades larger (|x| ~ 2e-8). Both the r_M majorants and k_A would have to improve by that much.

## Labels

| Item | Status |
|---|---|
| Lemma A (corridor term in eta^2, Case A net cost) | **proved** (uses #159 section 4 and #160 section 6 as they stand) |
| omega, |u*|, r_conv up to 9.7e-12 | **proved** with #158's exact majorants (double precision, no interval arithmetic) |
| Lemma N factor and Lemma H' bound rescaled linearly in |u*| | **proved** in form (both bounds are linear in |u*| at this size); the rescaled numbers are **checked** by the formula, not re-derived from the 16 paths |
| Background step 10^37.65 flat / twisted at r_M | **proved given** #157's c_b = 10 (an estimate) and the constants above, like #160's 10^39.10 |
| k_A reaches 1 near 1.4e-11 | **estimate** (linear extrapolation past r_M) |
| Gap, multi-step, beta ~ 1 | untouched |

## Handoff note for Codex Astra 2

- **Proved:** #160's Case A negative share overcharged the corridor term. That term is absolute (eta^2), and Case A pays eps1^2/10 >= 64 eta^2 at r_M. With it charged correctly, Case A holds out to #157's minimizer radius r_M = 9.7e-12. The coarse-background one-step threshold drops from 10^39.10 / 10^39.11 to 10^37.65 / 10^37.65, given #157's c_b = 10 estimate.
- **Open:** (1) a bigger certified r_M: #157's majorants are 9 decades loose (true radius ~1e-2); (2) the kept Case A share, which caps the radius near 1.4e-11 even with a bigger r_M; (3) prove the c_b = 10 coarse-radius estimate; (4) the multi-step chain and the gap.
- **Next step:** sharpen #157's Kantorovich constants (c_g, c_H with the curvature map T of #158 in place of the crude majorant), then recharge the kept Case A terms against the full Case A cost.
- **Run:** `python3 check_fiber_case_a_radius_20261216.py` (6 lines, ALL PASS, about 8 minutes, about 9 GB for the majorant rerun).
