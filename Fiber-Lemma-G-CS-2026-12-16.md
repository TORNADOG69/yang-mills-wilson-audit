# Lemma G by Cauchy-Schwarz row sums (stacked on #166)

## What this is

#166 left #160's Lemma G as the term that limits the background step at p <= eta (10^36.73 with Lemma G held under 5%).
Its constant is 176 kappa_D (|grad H| + c_q3/(2 lambda)), and kappa_D, the row sum of the rest-region Dirichlet inverse,
was bounded by summing RW1's entry bound e^{-gamma d}/lambda over the whole lattice: 3.4e11.

#148's Lemma CS does the same row sum with Cauchy-Schwarz against the weighted l2 bound, which costs only the square
root of the volume factor. With #151's linear-weight floor (moved to every Dirichlet set by #148's Lemma LW) this gives
**kappa_D <= 1.21e6** (gamma = 0.05), a factor 2.8e5 smaller. Lemma G's share drops from 5% to under 1e-5 and stops
binding.

| | #166 | this PR |
|---|---|---|
| kappa_D | 3.37e11 (crude sum, gamma 0.07) | **1.21e6** (Lemma CS, gamma 0.05) |
| Lemma G constant | about 1.9e19 | 6.8e13 |
| background step, p <= eta | 10^36.73 (Lemma G binds) | **10^33.51** (#162's 1% Case B cap) / **10^33.47** (Case B folded in) |
| background step, no new interface (p <= 29 sqrt3 eta) | 10^36.93 | 10^36.92 / 10^36.85 |

Flat and twisted are the same. The KP route alone is 10^31.04. What binds now is #160's Case A kept share, which is
proportional to the background curvature omega itself (not to eta). Single RG step only. Not the gap.

## 1. kappa_D by Lemma CS

Lemma G (#159 section 5) needs ||(Hess_rr)^{-1}||_{inf -> inf} = max_x sum_y |G(x,y)| for the rest-region Dirichlet
Hessian at the background. Take the linear weights psi = e^{+-gamma x_mu}. #151 section 4 proves

  Herm(psi H0 psi^{-1}) >= lambda_gamma = (sqrt(lambda0) - (cosh gamma - 1) n_mu)^2 - sinh^2(gamma) n_mu^2,

lambda0 = 0.1047, n_mu = 4.3195, on the full lattice, and #148's Lemma LW moves this floor to every Dirichlet set by
compression. At the background the Hessian differs from H0 by a range-1 (block) perturbation of l2 norm at most
dH = sqrt3 (c_H + L) 18 p + sqrt3 L |u*| (#166's local frame), which costs e^gamma dH in the weighted floor: 1.1e-3 at
p = 3e-10. #148's Lemma CS (w = 8 cones for linear weights, 135 coordinates per block) then gives

  sum_y |G(x,y)| <= sqrt(8 * 135 * sum_blocks e^{-2 gamma d}) / (lambda_gamma - e^gamma dH).

| gamma | 0.02 | 0.03 | 0.04 | 0.05 | 0.06 | 0.07 |
|---|---|---|---|---|---|---|
| kappa_D | 4.21e6 | 2.09e6 | 1.41e6 | **1.21e6** | 1.43e6 | 6.33e6 |

The crude bound was 135 sum_blocks e^{-gamma d} / lambda_0.07 = 3.37e11. Twisted: #152 shows the flat floor and Schur
sums hold at any twist, so the same constant applies.

## 2. Route

Same route as #166 (#162's costs, self-consistent C_bad and eta = rho_c/sqrt(beta), Lemma N < 1%), with the new Lemma G
constant. #162 held Case B under 1%. Case B is itself a proved bound folded into C_bad as 1/(1 - delta_B), so the cap is
only a margin. Rows with larger caps:

| p vs eta | Case B cap | background step (flat / twisted) | binds |
|---|---|---|---|
| p <= eta | 1% | **10^33.51 / 10^33.51** | Case B cap |
| p <= eta | 10% or 50% | **10^33.47 / 10^33.47** | #160 Case A kept share |
| p <= 29 sqrt3 eta | 1% | 10^36.92 / 10^36.92 | Case B cap |
| p <= 29 sqrt3 eta | 10% or 50% | 10^36.85 / 10^36.85 | Case A kept share |

At 10^33.47 the Case A kept share reaches 1 (0.98 at eta 1.2e-10, 1.04 at 1.28e-10). It is C_A x omega x c_q2 x (kept
coordinates), with C_A = 1440 pi^2/4 from #160's Lie bound on the Case A cost. It grows with omega (about 6.3 p) and
not with eta, so it caps the background curvature at about 7.6e-10 whatever beta is.

## 3. Bookkeeping correction (#151, #152)

#151 and #152 passed cone factor w = 1 to #148's Lemma CS together with the linear-weight floor lambda_gamma. Lemma CS
needs w = 8 for linear weights (w = 1 is for distance weights). The #120 constant K' they also used is RW1's
general-Lipschitz form, where w = 1 is right. Rerun with w = 8 for the RW1 row sums: 10^44.64 flat and 10^44.94
twisted, unchanged to two decimals. The row-sum terms don't bind on that route.

## 4. Open items

1. **#160's Case A kept share.** Now binding at omega about 7.6e-10. Its constant C_A = 1440 pi^2/4 comes from the Lie
   bound max(eps1^2, delta_ch^2/144)/10. A sharper Case A cost, or the covariant-reference structure (only 24 of 96
   fine plaquettes per block carry the background), should move it.
2. Case B at the 1% cap (margin only).
3. #166's items: the plaquette small-field interface, J2 as a majorant, a machine check of Lemma CC.
4. The multi-step chain and the gap itself. This is still one RG step at enormous beta.

## Labels

| item | status |
|---|---|
| kappa_D <= 1.21e6 (Lemma CS, #151 floor, #148 Lemma LW, background perturbation) | **proved** (constants from #151's double-precision grid step) |
| Lemma G share under 1e-5 | **proved** given #160's Lemma G structure and c_q3 |
| background step 10^33.51 / 10^33.47 (p <= eta), 10^36.92 / 10^36.85 (no interface) | **checked arithmetic**, conditional on #165's Lemma CC, #166's J2 estimate and interface |
| #151/#152 with w = 8: thresholds unchanged | **checked** |
| what binds next (Case A kept share) | **checked** |
| mass gap | **open** |

## How to run

    python3 check_fiber_lemma_g_cs_20261216.py

Three lines, about 2 minutes, under 2 GB. Line 2 uses #166's linear-response constants (rounded up) instead of
recomputing them; `python3 check_fiber_covariant_reference_20261216.py` recomputes them (about 8 GB).

## Handoff note for Codex Astra 2

- **Proved:** #160's Lemma G row sum kappa_D <= 1.21e6 by #148's Lemma CS with #151's linear-weight floor (w = 8), down
  from 3.37e11. Lemma G no longer binds.
- **Checked:** #166's route now gives 10^33.51 (Case B 1% cap) / 10^33.47 (Case B folded in) at p <= eta, flat and
  twisted; 10^36.85 with no interface change. #151/#152's w = 1 slip changes nothing.
- **Open:** #160's Case A kept share (binds at omega about 7.6e-10), Case B margin, #166's interface and J2, multi-step,
  the gap.
- **Next step:** sharpen #160's Case A cost. Look at C_A = 1440 pi^2/4 and the kept-coordinate count at the covariant
  reference, where only corner plaquettes carry the background.
- **Run:** `python3 check_fiber_lemma_g_cs_20261216.py` (ALL PASS, 3 lines).
