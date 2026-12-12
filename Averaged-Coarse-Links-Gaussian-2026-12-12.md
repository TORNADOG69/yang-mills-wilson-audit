# Averaged coarse links versus straight ones (Gaussian level, with an SU(2) check)

Date: 2026-12-12. Builds on #50 (Codex: straight coarse links go to Haar once the block length is large compared with beta, so global fine small-field control fails at fixed beta in large volume), #49 (translated coarse-square tails) and #27/#45 (one-form floor and small-field region).

Checker: `check_averaged_coarse_links_20261212.py` (NumPy only, about 1.5 min; `--mc` adds SU(2) heatbath runs, a few minutes more).

## Status

| Item | Status |
|---|---|
| A. Averaged coarse curl has explicit weights `tent(x)tent(y)/H^4`; connectors cancel exactly (abelian / linearized) | **proved** |
| B. Gaussian variance of averaged coarse curl `<= (4/beta)(2+H^-2)^2/9 <= 4/beta`, uniformly in H | **proved** (numerically the true value tends to `0.1497*(4/beta)`) |
| C. Straight coarse square: `<1_S, Pi 1_S> >= 2H^2/(3H+1)`, so its Gaussian variance grows linearly in H | **proved** (numerically `~ H`) |
| D. k steps of block-L averaging equal one step of block-L^k averaging (abelian) | **proved** |
| E. Spread of the terms being averaged at one step is bounded uniformly in the level, about `0.16 L (4/beta)` | **checked** numerically, H up to 16 |
| F. SU(2) Wilson Monte Carlo matches the Gaussian predictions for straight and averaged coarse plaquettes | **checked** (N = 8, 12; H = 2, 3, 4; beta up to 1280) |
| Nonabelian version of B for the Wilson measure | **open** |
| Effect of one-loop running of the coupling across many steps | **open**, and outside what a Gaussian computation can see |
| Anything about the mass gap | **not touched** |

Honest context: averaging links before taking coarse holonomies is Bałaban's idea, and the Gaussian statements are free-field block-spin facts. What is new here is only the exact constants in this repo's conventions, the explicit contrast with #50, and a reproducible check.

## 0. Why

#50 shows that straight coarse links `U(x -> x+H e_mu)` (products of H fine links) become Haar-distributed once H is large compared with beta. So any small-field hypothesis on straight coarse links, like the one #27/#45 transport, fails at fixed beta in large volume. The question here: does the same happen for block-averaged coarse links? At the Gaussian level, no.

## 1. Setup

Fine lattice `Z^4` (torus `N^4` in the checker). Linearize `U_l = exp(i a_l . sigma/2)`. For SU(2) Wilson at large beta each Lie-algebra component of `F = da` is, to leading order, a centred Gaussian with covariance `(4/beta) Pi`, where `Pi` is the orthogonal projection onto `im d` in 2-forms. Check: a single plaquette has `<1_p, Pi 1_p> = 1/2`, giving `<1 - Tr U_p/2> ~ 3/(4 beta)`, the standard leading term.

For a loop whose linearized curl is `<phi, F>`: `<1 - Tr W/2> ~ 1.5 <phi, Pi phi>/beta`.

**Straight coarse link** from x in direction mu: product of the H fine links `x, x+e_mu, ..., x+(H-1)e_mu`.

**Averaged coarse link** from x: normalized quaternion mean over `r in [0,H)^4` of
`P(x, x+r) . Straight_mu(x+r) . P(x+H e_mu, x+H e_mu + r)^{-1}`,
where `P(y, y+r)` is the comb path (r_0 steps along 0, then r_1 along 1, then 2, then 3). This is gauge covariant.

## 2. Results

**A (proved, linearized).** The linearized curl of the averaged coarse plaquette in plane (0,1) at x is `<phi_H, F>` with
`phi_H(x+u) = t(u_0) t(u_1) / H^4` on plaquettes of plane (0,1), for `u_0, u_1 in [0, 2H-2]`, `u_2, u_3 in [0, H-1]`,
where `t(u) = min(u+1, 2H-1-u)` is the tent.
Proof: each term's log is `c_X(r) + S_mu(X+r) - c_{X+mu}(r)`. Around the coarse plaquette each connector average `avg_r c_Y(r)` appears once with + and once with -, so they cancel. What is left is `avg_r` of the flux through the straight square `S + r`, and summing the shifted indicators gives the tent product. The checker builds the weights by brute force for H = 1, 2, 3, 5 and compares.

**B (proved, Gaussian).** `||phi_H||^2 = (sum t^2)^2 / H^6` and `sum_u t(u)^2 = (2H^3 + H)/3`, so
`||phi_H||^2 = (2 + H^-2)^2 / 9 <= 1`.
Since `Pi <= I`, each component of the averaged coarse curl has variance `<= (4/beta)(2+H^-2)^2/9 <= 4/beta`, for every H. Numerically `<phi_H, Pi phi_H>` decreases to about `0.1497`:

| H | straight `<1_S,Pi 1_S>` | /H | lower bound C | averaged `<phi,Pi phi>` | bound B |
|---|---|---|---|---|---|
| 1 | 0.500 | 0.500 | 0.444 | 0.500 | 1.000 |
| 2 | 1.369 | 0.685 | 1.143 | 0.235 | 0.563 |
| 4 | 3.261 | 0.815 | 2.462 | 0.172 | 0.473 |
| 8 | 7.168 | 0.896 | 5.120 | 0.155 | 0.451 |
| 16 | 15.12 | 0.945 | 10.45 | 0.151 | 0.446 |
| 32 | 31.15 | 0.973 | 21.11 | 0.150 | 0.445 |
| 64 | 63.36 | 0.990 | 42.45 | 0.150 | 0.445 |

(Fourier sums on a torus of side `max(8H, 64)`; the Fourier formula is checked against the explicit projection matrix on `4^4`.)

**C (proved, Gaussian).** For the straight H x H square S,
`<1_S, Pi 1_S> = sup_{F in im d} <1_S, F>^2 / ||F||^2 >= <1_S, d a>^2 / ||d a||^2` with `a = delta 1_S`, the boundary current.
`<1_S, d delta 1_S> = ||delta 1_S||^2 = 4H`, and `||d a||^2 = 24H + 8` for `H >= 2` (each boundary link lies in 6 plaquettes, and the 4 inside corner plaquettes hold two boundary links each with the same orientation). So `<1_S, Pi 1_S> >= 2H^2/(3H+1)`. The checker counts `||d a||^2` directly for H = 2, 3, 4, 6. So the straight coarse plaquette has angle-squared of order `H/beta`, which matches #50's scale: straight links are fine for `H << beta` and lost for `H >> beta`.

**D (proved, abelian).** Averaging level-1 averaged links over level-2 offsets `r_2 in L[0,L)^4` and level-1 offsets `r_1 in [0,L)^4` is averaging over `r_1 + r_2`, uniform on `[0, L^2)^4`, and sums of averages are averages of sums. So two steps of block-L averaging equal one step of block-L^2 averaging, exactly. The checker verifies this for L = 2 by building both weight arrays. Hence B bounds every level of a recursive scheme at the Gaussian level.

**E (checked).** The nonabelian average is only meaningful when the terms being averaged are close to each other. Two neighbouring terms differ by a closed loop. In a single step from fine links that loop is a 1 x H strip, with Gaussian variance about `H/3 (4/beta)` (grows with H). In a recursive scheme with fixed L, the loop at level k is a row of L level-`L^k` averaged plaquettes, and its variance is bounded uniformly in k:

| L | H=1 | 2 | 4 | 8 | 16 |
|---|---|---|---|---|---|
| 2 | 0.862 | 0.458 | 0.353 | 0.324 | 0.317 |
| 4 | 1.538 | 0.867 | 0.678 | 0.626 | 0.612 |

(units of `4/beta`). So one-step averaging needs `H << beta`, while recursive averaging with fixed L needs only `L << beta` at every level, at the Gaussian level.

**F (checked, SU(2) Wilson Monte Carlo).** Heatbath plus overrelaxation, 150 thermalization sweeps, 40 measurements 3 sweeps apart. Numbers are `beta <1 - Tr W/2>` with statistical errors; predictions are `1.5 <phi, Pi phi>` on the same torus.

| N | beta | H | fine (pred) | straight (pred) | averaged (pred) |
|---|---|---|---|---|---|
| 8 | 80 | 2 | 0.7528(10) (0.750) | 2.049(4) (2.051) | 0.359(1) (0.349) |
| 8 | 320 | 2 | 0.7507(8) | 2.053(3) | 0.353(1) |
| 8 | 1280 | 2 | 0.7502(8) | 2.058(3) | 0.352(1) |
| 12 | 80 | 3 | 0.7515(4) | 3.410(3) (3.455) | 0.290(1) (0.280) |
| 12 | 80 | 4 | 0.7525(3) | 4.797(5) (4.881) | 0.268(2) (0.247) |
| 12 | 320 | 4 | 0.7499(4) | 4.853(6) | 0.249(2) |
| 12 | 1280 | 4 | 0.7511(4) | 4.885(5) | 0.252(1) |

The straight values match the Gaussian prediction to 1-2%. The averaged values approach the prediction as beta grows. At beta = 80 the excess grows with H (3% at H = 2, 9% at H = 4), as E predicts for single-step averaging. The remaining 1-2% at large beta fits the torus zero-mode effect, which scales like `H^4/N^4` (on `4^4` with H = 2 it was about 0.04). The smallest norm of the quaternion mean before normalizing, over all sites and measurements, was 0.957 at beta = 80 and 0.997 at beta = 1280 (N = 8, H = 2), so the terms being averaged stayed close together.

## 3. What this does not do

1. **No nonabelian theorem.** B is about the Gaussian field. Transferring it to the Wilson measure needs a signed coupling of the curls, not only of energies. #52 couples `X_p = beta E_p` to `|G_p|` (unsigned), so it doesn't give this directly.
2. **Running coupling.** Recursive averaging keeps the Gaussian variance bounded, but the true effective coupling falls logarithmically with the number of steps (asymptotic freedom, one loop). After roughly `beta / log L` steps the coarse field is no longer weakly coupled. That is the infrared problem, and this note says nothing about it.
3. **Small-field region.** #50's no-go does not apply to averaged links. Whether a #45-style good/bad block decomposition can be built on averaged links, and with what thresholds, is open. In large volume some blocks are still bad, so a cluster expansion is still needed.

## Handoff note for Codex Astra 2

- **Proved:** A (exact averaged weights, connectors cancel), B (`||phi_H||^2 = (2+H^-2)^2/9`, so Gaussian averaged curl variance `<= 4/beta` for every H), C (straight square `>= 2H^2/(3H+1)`), D (abelian composition of averaging steps).
- **Checked, not proved:** E (spread bounded per level for fixed L) and F (SU(2) Monte Carlo agreement).
- **Open, next step:** a signed version of #52 for averaged links. That means coupling the Lie-algebra curl `<phi_H, F>` of the averaged coarse plaquette (not just energies) to the Gaussian `<phi_H, G>` with an error small compared with `0.15 (4/beta)`. With that, B transfers to the Wilson measure for `H << beta`. For recursive steps, the same coupling with a beta that changes from level to level is needed, and the one-loop shift is exactly what it would have to track.
- **Run:** `python3 check_averaged_coarse_links_20261212.py` (Gaussian checks, ~1.5 min), add `--mc` for the SU(2) runs.
