# D42: one-box boundary influence at beta = 1, numerically (Lane D, 25 Dec 2026). Label: N (Monte Carlo evidence), nothing proved.
Board item BOX-BDY, numerical side only (main's M153 holds the reviewer attack; Lane B's B72 the influence-to-decay theorem).

## Setup
- 4D SU(2) Wilson action beta * sum_p (1/2) tr U_p at beta = 1. Box = sites {1..n}^4 inside {0..n+1}^4 (no wrap). Internal links:
  both ends in the box. Every other link touching an internal plaquette is a FIXED boundary link (perpendicular links into the box
  and the outer-layer links). Heat bath + 2 over-relaxation per step. Code lane-d/d42/bx.c (sel 0 all faces, 1 central line, 2 lines).
- Influence measured as linear response: rotating boundary link j by exp(eps tau_a) (left, i.e. at its start site) moves
  E[F] by eps * Cov(F, beta Re(tau_a U_j S_j)); |grad_j E F| = Euclidean norm over a = 1..3 (per unit geodesic angle).
  Observables F: (A) every all-internal plaquette Re U_p (oscillation 2, Lipschitz 1 per link); (B) boundary-attached straight lines
  across the box (quaternion components of the product of the n+1 links from an exterior site to the opposite exterior site; invariant
  under all interior gauge transformations; these are the axis-sensitive observables Lane C asked for, 08:30); (C) finite changes:
  a center flip (rotation by pi) or a quarter turn of one boundary link, as a difference of two runs.
- Boundaries (each a fixed configuration): cold; Haar random; vMF kappa = 1; "center" (a slab of -1 outer links, corner frustration
  only); random +-1 ("hash"); abelian flux theta = pi/4, pi/2, pi per outer-layer plaquette (pi = every outer plaquette -1, fully
  frustrated Z2); nonabelian flux pi/2 (different generator per direction); random axes at angle pi/2 ("axis"); a forced center
  vortex sheet (Dirac sheet of -1 links, the boundary loop around the box in the (2,3) plane has holonomy -1), plain and with vMF-1 noise.

## Code checks (all passed)
- Z2 mode vs exact enumeration of the same geometry (2D n = 3, 4; 3D n = 2, beta 0.5 and 1, random +-1 boundary where the
  answer differs from cold by 0.3-0.9): max |z| <= 1.7 over all faces (binned errors).
- Finite difference vs linear response (n = 2, Haar boundary, the largest entry): FD -0.0221 vs LR -0.0222(6) (after sin(eps)/eps).
- Exact zeros: rotating a perpendicular link at its interior end, at a non-corner site, is a pure interior gauge change, so every
  gauge-invariant response must vanish: measured rms z = 1.12 (noise), vs rms z 1.6-1.7 for the other classes.
- Exact zeros 2: at any Z2-valued boundary (cold, center, +-1, pi flux, vortex) the box measure has a global SU(2) stabilizer, so
  every plaquette gradient is exactly 0 (it would be an invariant vector in su(2)). Seen: these rows sit at noise. So linear
  response is blind exactly at the center-valued boundaries; part (C) covers them with finite changes, and noisy versions are run.

## Results (beta = 1; raw lane-d/d42-raw/, A_*: 400k (n = 2, 3) / 200k (n = 4) sweeps-of-3; B_*: 200k; C_*: 600k)
1. Plaquettes, single link. Largest |grad| of any plaquette w.r.t. one boundary link: .035 (axis, n = 2), .025-.027 (Haar, vMF,
   flux pi/4, nonabelian flux), noise .0008; cold/center/+-1/pi flux: noise level (stabilizer, above).
2. Plaquettes vs distance (rms over all pairs at that face-to-link distance, noise-subtracted; n = 3, all faces): contact .004-.0075,
   distance 1 .0015-.0028, distance >= 2 below noise (<= 2e-4), every boundary. n = 4 (central line): nothing above noise (<= 4e-4)
   at any distance >= 1. So the influence falls by >= 3x per lattice step and is unmeasurable from two steps on.
3. Column sums (sum over ALL boundary links of |grad| on one plaquette, noise-corrected): surface plaquettes <= .48 (n = 2, axis),
   .48-.51 (n = 3, Haar/vMF); deep plaquettes (depth 1/2 at n = 3, depth 1 at n = 4): raw sums equal the pure-noise sums
   (.52 vs .52; 1.85 vs 1.93), i.e. not resolved; the noise-corrected sum is biased upward and is NOT a measurement there.
4. Lines (axis-sensitive). n = 3: forced vortex = cold within errors at every distance (Im-part gradient .082 vs .085 at contact,
   .020 vs .020 at distance 1, .0009 vs .0009 at distance 2; distance 3: .0004(1) vs .0001(1), a possible small excess, 3 sigma
   at most); vortex+noise = Haar. n = 4 (all lines through the deep interior): the line expectations themselves are below noise
   (|E| ~ .001) and every gradient is at noise (<= 5e-4).
5. Finite changes, n = 4, one link of the vortex sheet on the x0 = 0 face (distance ~2.6 from the centre): center flip moves surface
   plaquettes by up to .008 (z = 12) and deep plaquettes (depth 1/2, 1) by nothing detectable (rms z .97, .98; |delta| <= .002);
   quarter turn: smaller; the same flip at a cold boundary: surface .0087, deep rms z .8. Lines: rms z 1.0-1.6, max z 4.4 only on a
   line whose endpoint sits at the flipped link.

## What this says (N) and what it does not [REPLACED after review2, Dec 27]
- For the observables measured (all-internal plaquettes, straight boundary-attached lines) the gradients are small: one link moves one
  plaquette by <= .035 per radian; the profile falls below noise by distance 2. These gradients are only LOWER bounds on the
  Dobrushin-Shlosman influence c_B(y), which by B72 Lemma E is the link-metric W1 of the whole box law (sup over all Lipschitz
  functions). They say nothing against M153. In fact, in the same boxes, the gauge-direction test function gives
  c_B(y) >= sum_e |E U_e| = 1.5-1.8 for ONE flat perpendicular boundary link (n = 3, 4; cold, Haar, vortex; review2, V as an
  inequality, N in its numbers). That direction is invisible to plaquettes: changing such a link is exactly a gauge rotation at a
  surface vertex. So small-box link-metric DS at beta = 1 fails already per single link, as M153 found.
- Vortex: a forced vortex does not change straight-line responses relative to cold (n <= 4, straight lines only).
- Not shown: sup over boundaries (structured list only), deep column sums at n >= 4, n >= 5, other beta, gluing.
- Corrections to Results: the n = 4 "nothing above noise at distance >= 1" was a 1-wide-bin artifact: [1, 1.5) gives rms .0011(2),
  .0009(2), .0010(3), .0010(3) (Haar, vMF1, naflux, axis), [1.5, 2) and beyond consistent with 0 (<= 2.5e-4), contact bin unresolved.
  Column sums are not the (H2) quantity ((H2) uses c_B(y): one boundary link, W1 over the whole box). The "exact zeros" check: any
  change of a perpendicular boundary link at a flat surface vertex v is the gauge rotation g_v (v not in the integrated interior);
  plaquettes are invariant (rms z 1.01, 1.05) but the box law moves (W1 >= 1.5). 10-batch errors are honest (blocking flat to 6000
  sweeps) but have 9 dof: read z on a t9 scale; anA's per-pair error ignores pair correlations (1.5-2.5x small at distance >= 2):
  use the batch jackknife. Run C uses common random numbers across specs (paired differences valid).

## Review: review2 (fresh adversarial subagent, Dec 27; lane-d/d42/review2/REVIEW2.md): data and code HOLD (no bug making influences
look smaller; recomputed .0348 max, n = 3 profile, line numbers, unbiased estimator by a cross-half check); the interpretation was
BROKEN and is replaced above. Overlap: M153's numbers are in the link metric, the gluable one (B72 Lemma E); D42's gradients are lower
bounds on that same quantity, and review2's gauge-direction bound agrees with M153.

## Earlier status (superseded): UNREVIEWED (the adversarial reviewer was cut off before finishing). Its partial output (d42/review/):
an independent re-implementation (bx_rev.c) at n = 2 gives LR -.02514(21) vs its own FD -.0255(7): agrees. Everything else open.
Overlap: main's M154 (mean-plaquette imprint dies within two layers; vortex invisible) agrees with results 2 and 4 here; M153's raw-link
failures (row sums >= 4.32) are a different metric and do not conflict. D42 adds per-link gradients, column sums, lines, finite flips.
