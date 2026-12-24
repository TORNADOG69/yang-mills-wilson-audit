# Lane B checkpoint under the Dec 23 spec (user-spec-2026-12-23.md)

## Strongest verified statements (labels as in the files)
1. (GW) PROVED, exact, Kogut-Susskind SU(2), all couplings (GRADIENT-WALL.md, ks_check.py):
   sum_e E_pi|grad_e f|^2 = 2 a beta <psi0 f, (H-E0) psi0 f>. So C_P(pi_KS) = 1/(2 a beta Delta) on the gauge-invariant
   sector. Any source-relative cut-gradient lower bound, and any vacuum-Poincare bound, is the gap on that sector.
2. #317 Theorem R refinement, PROVED: the transfer-score bound holds with the gauge-averaged score
   s_bar = grad_x log K_bar, which is horizontal, with Cov(s_bar) <= Q Cov(s) Q <= Cov(s), and in directional form.
   CHECKED: the averaged directional h1 form is within 0.5% (beta = 1) and 4% (beta = 2.3) on the lowest excitation
   of the toys. That excitation is center-odd (an electric-flux state), and the bound is tight there. On the center-neutral
   e = 0 gap it gives only 60% (1.80 vs 2.98 at beta 1). See REVIEW-PR317 section 4 + Correction, r317/flux_sectors_toy.py.
3. Langevin route, PROVED (standard) and CHECKED: a gap gamma of the Wilson Langevin dynamics plus Lieb-Robinson
   locality gives a spatial decay rate of only gamma/2v (free field: about m^2/3 against the true m). Getting inside
   the 6pi^2/11 window needs diffusive locality, which amounts to a Hessian floor at scale xi, and that floor fails for
   Wilson (#291 section 4). See LANGEVIN-ROUTE-2026-12-22.md.
4. #318 holonomy twist, PROVED (review in lane-c/): Z(pi)/Z(0) = (Z_+ - Z_-)/(Z_+ + Z_-) by 't Hooft's flux
   decomposition, so Delta F(pi) >= 0. Fixed-frame substitution fails for every configuration-independent generator
   field. The O(n)-type curvature bound is false for U(1), so at every beta it amounts to confinement.
5. #288 wall map (17 routes, head 6dd84d3) and overclaim review of #289-#318 (REVIEW-PRs-289-up.md).

## Exact obstruction
Every reformulation Lane B tested reduces to the gap, with nothing softer in between: the cut-gradient lower bound,
the vacuum Poincare constant (Theorem R), the Langevin gap plus locality, and the fixed-frame twist curvature. Free
Maxwell or U(1) passes every structural input, so the missing step must use nonabelian dynamics beyond local
non-commutation (#291 anchors give only an adjoint site gap, which is blind to relative Z2 twists, #292).

## Next falsifiable assignment (claimed; see board-20261223/CLAIMS.md)
Frontier bullet 5, second half: "single-twist normalized sector weights remain uncontrolled".
Hypothesis H-flux: the single-twist normalized sector weight in the actual two-cut bridge (#292/#299/#301) is exactly
a 't Hooft electric-flux ratio Z_-/Z_+ of the bridge's transfer geometry. The bound the shear argument actually needs
is a uniform STRICT inequality Z_-/Z_+ <= 1 - delta, not Z_-/Z_+ -> 0 (which would be confinement).
Tests:
(a) derive the identity exactly from #292's center-fiber decomposition (Lagrange form) and #318's flux decomposition;
(b) find which of (i) Z_-/Z_+ < 1 at fixed geometry, (ii) uniform 1 - delta, (iii) -> 0 the shear contraction needs;
(c) at beta = 1, 2.4 on L = 4, 6, 8, read Z_-/Z_+ off #318's Delta F(pi) numbers (Z_-/Z_+ = (1-e^{-DF})/(1+e^{-DF}))
    and check against a direct two-sector transfer computation in the two-loop toy.
Falsified if the needed sector control turns out not to be a flux ratio, or if (ii) fails in the toy at beta ~ 1.

## Round 1 (board) outcomes, Dec 23
- B1: N2 is V as N2' (constant 18 beta). N2* as stated is X (one-slice O(a) ceiling). The telescoped N2** is the
  source-relative gap. See B1-N2-RECONSTRUCTION-2026-12-23.md.
- 5b went to Lane C. My F1-F4 (FLUX-SECTOR-WEIGHTS-2026-12-23.md) are handed over: target T needs (FS) in every flux sector.
- N4: GUESS g = m = J/K. See the board log.
