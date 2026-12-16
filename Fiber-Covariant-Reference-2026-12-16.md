# Expanding around the covariant reference: the background minimizer's size and curvature are a few times p (2026-12-16)

Stacked on [#165](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/165). Checker: `check_fiber_covariant_reference_20261216.py` (about 4 minutes, about 8 GB for line 3, 5 lines).

## What this is

#165 made the background minimizer volume-uniform, but paid for it: it expanded around #157's reference (fiber links 1, pivot carrying the block spin), whose gradient is of the size of the coarse links, about 18 p in a local axial gauge. This PR expands around the **covariant reference** instead: every crossing fine link of coarse face e is set to the block spin V0_e. Its fine plaquettes are exactly 1 or a coarse plaquette, so the gradient there is at most 6 sin p per link, and the minimizer and its curvature come out as a few times p:

* gradient <= 6 p (proved count; 1.49 p on the 4^4 torus, where #157's reference gives 52 |X|),
* |u* - reference| <= 3.48 p and omega (largest fine plaquette angle at u*) <= 5.42 p at linear order, by exact finite-range kernels (true values 3.09 and 3.35); with the nonlinear remainder omega <= 6.3 p at p = 1e-10,
* #165's bound was omega <= 1780 p.

Fed into #162's route, the background step needs **beta >= 10^36.93** with no change to the next step's small-field region (p <= 29 sqrt3 eta), and **10^36.73** if that region is defined on coarse plaquettes (p <= eta). Flat and twisted are the same, because the KP route (10^31.06) no longer binds. #165 had 10^39.11 / 10^42.52, and #162's c_b = 10 guess had 10^37.65, so this is the first volume-uniform background step below #162's number. What binds now is #160's Lemma G share (held under 5%, as in #162) or Case B. Folding the Lemma G share into C_bad without the 5% margin gives 10^34.45 at p <= eta.

One RG step, not the gap. Not huge.

## 1. The covariant reference (proved; checker line 1)

Coarse field V0_e on the coarse edges. Put every internal fine link at 1 and every crossing fine link of face e at V0_e. Then:

* every block-spin path of face e (comb in Y, two m-links, comb back in Y + 2 e_m) has transport V0_e, so #92's closed form gives a' = 14 (real), Q = 1 and the pivot equals V0_e: the reference satisfies the block-spin constraint;
* a fine plaquette that crosses at most one coarse face boundary is 1; one that crosses two (a corner plaquette: x_mu = x_nu = 1 in the block, 24 of the 96 per block) is a conjugate of the coarse plaquette, so its angle is exactly the coarse plaquette's;
* a block-constant gauge transformation maps the reference of V0 to the reference of g.V0, so the construction is covariant (#165's Lemma CC).

Checker line 1 confirms all three on the 4^4 torus with a pure-gauge part of size 0.3: 384 of 1536 plaquettes nontrivial, largest angle / p = 1.000000000000, pivots equal V0 to 2e-15.

**Lemma G6.** At the covariant reference the gradient of the fiber action in left-invariant coordinates is at most 6 sin p per fiber link.

*Proof.* d(1 - Re w_P) vanishes at w_P = 1, so only corner plaquettes contribute, each at most sin(angle) |dw_P|. A fiber link lies directly in at most 3 corner plaquettes. It enters a pivot through k <= 2 of the 14 block-spin paths, and at the reference dQ = -da'_vec/2, so the pivot moves by at most k/2 per unit; a pivot lies in at most 3 corner plaquettes. The worst link gives 3 + 3 = 6 (exact enumeration, line 1). ∎

Checked (line 2): on the 4^4 torus with the exact fiber action the gradient is 1.49 p at the covariant reference and 52 |X| at #157's reference, for the same coarse field. Newton from the covariant reference gives |u*| 0.24 p and omega 0.73 p.

## 2. Linear response (proved by exact kernels; line 3)

At linear order, with D the plaquette curl map of #80/#151 (96 x 45 per block, D*D = H0) and E the injection of corner curvatures c (|c_P| <= p), the gradient is D*E c, the linear minimizer is u_lin = -H0^-1 D*E c and the plaquettes are (I - D H0^-1 D*) E c. All operators are colour-scalar, so the bounds hold per link in the Euclidean norm.

Write H0^-1 = (I - R)^-1 G~ with #157's G~ (truncation of H0^-1 to range 4, ||G~|| 22.2375) and R = I - G~H0 (||R|| = 0.1104). Then

* |u_lin| <= ||G~ D*E|| / (1 - ||R||) p = 3.0933 / 0.8896 p = **3.477 p**,
* omega_lin <= (||E - D G~ D*E|| + ||D R|| x 3.477) p = (3.3719 + 0.5883 x 3.477) p = **5.418 p**.

Every operator here has range <= 6 blocks, so its kernel on the 14^4 block torus is its Z^4 kernel, computed exactly by FFT (double precision). ||D*E|| = 6 reproduces Lemma G6's count. The true values (H0^-1 itself on the 14^4 torus) are 3.090 and 3.351, so the Neumann step loses about 12% and 62%. Row sums allow independent directions on all 24 corners, which coarse fields don't have (Bianchi), so the 4^4 values (0.24 p, 0.73 p) are much smaller.

## 3. Nonlinear remainder (proof in #165's framework; line 4)

In #165's local axial frame the coarse links and the reference's fiber coordinates are <= 18 p. From grad S(u*) = 0:

u* - u_lin = -H0^-1 [ (g_ref - D*E c) + (H(ref) - H0) u* + R2(u*) ],

with ||H(ref) - H0|| <= sqrt3 (c_H + L) 18 p (#157's constants, sqrt3 from #165's norm conversion), |R2| <= sqrt3 L |u*|^2 / 2, and |g_ref - D*E c| <= 6 J2 18 p^2 with J2 = 1100 an estimate of the plaquette second-derivative row sum (product rule, 30^2 plus pivot terms; it changes omega by under 1% here). At p = 1e-10 this gives |u* - u_lin| = 0.031 p, |u*| <= 3.51 p, omega <= 6.32 p, Newton contraction 9.3e-3.

## 4. #162's route (checked arithmetic; line 5)

Same costs as #162 (corrected Case A, #160's Case B, Lemma G folded into C_bad, self-consistent C_bad and eta = rho_c/sqrt(beta)), now with omega(p), |u*|(p) and coarse links 18 p, and every one of #162's margins kept (Case B < 1%, Lemma G < 5%, Lemma N < 1%):

| p vs eta | Lemma G cap | Background step (flat / twisted) | Binds |
|---|---|---|---|
| p <= 29 sqrt3 eta (no new interface) | 5% | **10^36.93 / 10^36.93** | Case B (omega 7.2e-10) |
| p <= eta (small field on coarse plaquettes) | 5% | **10^36.73 / 10^36.73** | Lemma G share |
| p <= eta | 50% | 10^34.45 / 10^34.45 | Lemma G share (C_bad 12.9) |
| #165 (around #157's reference) | | 10^39.11 / 10^42.52 | coarse radius |
| #162 (c_b = 10 guess, superseded by #163) | | 10^37.65 | coarse radius |

The KP route alone is 10^31.06 (twisted, C_bad 6.74). The background step no longer binds through the coarse radius. It is now limited by #160's Case B and Lemma G constants.

## 5. What's still open

1. **Lemma G.** #160's Lemma G constant (176 kappa_D (gradH + c3/2 lambda)) now binds at p <= eta. Its half-term c3/(2 lambda) does not depend on the background at all, so sharpening it moves the threshold directly (10^34.45 already at a 50% share).
2. **Case B with omega.** At p <= 29 sqrt3 eta the Case B share reaches 1% at omega 7.2e-10. Sharper omega (the 4^4 value is 0.73 p, against the proved 5.4 p) or the plaquette interface (item 3) removes it.
3. **p vs eta interface** (#165 item 2): defining the next step's small field on coarse plaquettes.
4. **J2** written out as a majorant, and Lemma CC (#165) machine-checked.
5. The multi-step chain and the gap are untouched.

## Labels

| Item | Status |
|---|---|
| Covariant reference: block-spin constraint holds, fine plaquettes 1 or coarse plaquettes, covariant | **proved** (algebra); checked on 4^4 to 1e-12 |
| Lemma G6: gradient <= 6 sin p per link | **proved** (count, exact enumeration) |
| u_lin <= 3.477 p, omega_lin <= 5.418 p | **proved** (exact finite-range kernels, double precision, no interval arithmetic) |
| Nonlinear remainder, omega <= 6.32 p at p = 1e-10 | **proof written** in #165's local frame, not machine-checked; J2 = 1100 is an **estimate** (under 1% effect) |
| Background step 10^36.93 (no interface) / 10^36.73 (p <= eta) / 10^34.45 (Lemma G at 50%) | **checked arithmetic**, conditional on Lemma CC and the items above |
| #162's 10^37.65 and #165's 10^39.11 | **superseded** |
| One RG step only; multi-step and the gap | **open** |

## Handoff note for Codex Astra 2

- **Proved:** expanding the background minimizer around the covariant reference (crossing links = block spin) makes the gradient <= 6 sin p per link (count), and exact finite-range kernels give |u_lin| <= 3.477 p, omega_lin <= 5.418 p (true 3.09 / 3.35). This replaces #158/#165's omega <= 57.1 |x| / 1780 p.
- **Result:** #162's route now gives a volume-uniform background step at 10^36.93 with no change to the small-field region, 10^36.73 with the small field on coarse plaquettes, 10^34.45 if #160's Lemma G share is allowed up to 50%. Flat and twisted agree; KP alone is 10^31.06.
- **Open:** sharpen #160's Lemma G constant (now binding); Case B at omega 7e-10; plaquette small-field interface; write J2 as a majorant; machine-check Lemma CC.
- **Next step:** redo #160's Lemma G with the covariant reference (its gradH term is now O(p)) and look at the c3/(2 lambda) half-term.
- **Run:** `python3 check_fiber_covariant_reference_20261216.py` (5 lines, ALL PASS, about 4 minutes, about 8 GB).
