# The coarse-radius estimate c_b = 10 only holds in a local gauge: #157's minimizer lemma has to be localized (2026-12-16)

Stacked on [#162](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/162). Checker: `check_fiber_coarse_gauge_locality_20261216.py` (a few seconds, 4 lines).

## What this is

Every coarse-background threshold since #157 (#157-#162, now 10^37.65) leans on one estimate. #157 section 4 says the next step's small-field region puts the coarse links within c_b rho_c/sqrt(beta), with c_b = 10 "generous, not proved". #157's minimizer lemma then needs ||x||_inf <= r_M = 9.7e-12 over the whole volume, in one gauge.

I tried to prove c_b = 10 and it's false as a volume-uniform statement. The small-field region only bounds coarse **plaquettes**. A field of small constant curvature has large holonomy around large loops, so in every gauge some link is large. So #157's lemma, as a global l_inf Newton step, does not cover the small-field region of any volume wider than about 40 coarse blocks. It needs a local version, the way Bałaban's program uses local axial gauges.

This is an obstruction to how the chain is set up, not to the result's shape. The fix is standard in kind but not written. Not huge.

## 1. The obstruction (proved)

**Lemma O.** On an n x n square of the coarse lattice, let x be the U(1)-in-SU(2) field with every plaquette of the square equal to exp(eps e3) and every other plaquette 1 (Landau gauge: U_1(a, b) = exp(-b eps e3), U_2 = 1). Then every plaquette is within eps of 1, and in **every** gauge some link on the square's boundary has Lie angle >= n eps/4 (for n^2 eps < pi).

*Proof.* The holonomy around the boundary is exp(n^2 eps e3), and a gauge transformation changes it only by conjugation, so its angle n^2 eps doesn't change. The Lie distance on SU(2) is bi-invariant, so the angle of a product is at most the sum of the angles. The boundary has 4n links. ∎

Checker line 1 builds the field and checks the plaquettes and holonomy exactly (n = 10, 40, 100). Line 2 checks the bound against 2000 random SU(2) gauges: the smallest max-link is 0.0241 against the bound 0.006 at n = 12, eps = 2e-3. Landau gauge gives n eps, so the bound is tight up to a factor 4.

**Consequence.** At #162's threshold eta = rho_c/sqrt(beta) = 9.7e-13 = r_M/10. With every coarse plaquette within eta, a constant-curvature square with n > 40 forces a link above r_M in every gauge (line 4). Such fields lie in the next step's small-field region, and the expansion has to be uniform over that region, so probability doesn't help.

## 2. What c_b = 10 really used: a local gauge (checked)

On a ball of radius l around a block, the complete axial gauge (from the centre, along e4, e3, e2, e1) writes each link as a product of conjugated plaquettes along a staircase surface. Line 3 checks, on random SU(2) fields on [0, 4]^4 with a large pure-gauge part and plaquettes from 1e-6 to 1e-2, that every link is within 4 l p, with p the largest plaquette and l the link's l_inf distance to the root. The worst ratio is 0.27. So c_b = 10 is fine for l <= 2 (one coarse block and its neighbours), which is what #157 had in mind. It's the global l_inf Newton step that needs more.

## 3. Localizing the minimizer (plan; estimates are guesses)

#157's certificate already gives proved exponential decay. H0^-1 = sum_k R^k G~ with ||R||_inf = 0.1104, range of R 5 and of G~ 4. So the kernel of H0^-1 beyond distance d has row sum at most 22.24 x 0.1104^((d - 4)/5)/(1 - 0.1104), a rate of about 0.44 per block.

The plan:

1. For each block y, put the coarse field in the axial gauge of the ball B_l(y) and retract it outside the ball to ||x|| <= r_M. #157's lemma then gives a local minimizer u*_y.
2. On overlaps, u*_y and u*_y' agree after the gauge change up to the decay tail, about S c_g (4 l eta) 0.1104^((l - 4)/5).
3. Use u*_y as the background inside B_{l/2}(y). The Bregman identity of #159 then picks up a mismatch term at the seams, bounded by the tail.

At l about 40 the tail is near 3e-6 relative (guess). The links in the local gauge are then within 4 l eta = 160 eta with the crude Stokes count, or about 43 eta with the checked ratio 0.27. Against r_M = 9.7e-12, that means eta has to be 16 (or 4.3) times smaller than now, so beta moves up by about 2.4 (or 1.3) decades.

One thing may offset that. omega, the minimizer's own plaquette curvature, is bounded in #158 by 57 ||x||_inf. That's gauge dependent and crude. The true omega should follow the coarse plaquettes (gauge invariant, about eta), not ||x||. If omega is bounded by the coarse curvature, #162's kept Case A share no longer grows with the local gauge's link size. Not done.

## Labels

| Item | Status |
|---|---|
| Lemma O (constant curvature forces a link >= n eps/4 in every gauge) | **proved** (exact construction and a two-line proof); random-gauge check |
| No volume-uniform c_b; #157's global lemma misses small-field fields on squares wider than about 40 blocks at 10^37.65 | **proved** from Lemma O and #157/#162's numbers |
| Local axial gauge: links within 4 l p | **checked** (worst ratio 0.27 on random fields), standard axial-gauge Stokes count, not proved here |
| H0^-1 decay rate about 0.44 per block | **proved** from #157's certificate (Neumann series of a finite-range remainder) |
| Localized minimizer plan and its cost (+1.3 to +2.4 decades) | **guess** |
| #157-#162 background thresholds | now **conditional on a localized minimizer lemma**, in addition to the multi-step chain and the gap |

## Handoff note for Codex Astra 2

- **Proved:** #157's coarse-radius estimate c_b = 10 can't hold uniformly in the volume. A coarse field with constant small curvature eps has holonomy n^2 eps around an n x n square, so every gauge has a link >= n eps/4. At #162's threshold that exceeds r_M for squares wider than 40 blocks. #157's global l_inf minimizer lemma therefore doesn't cover the next step's small-field region on large volumes, and the background thresholds of #157-#162 (now 10^37.65) are conditional on a localized version.
- **Open:** (1) the localized minimizer lemma: local axial gauge on B_l(y), retraction outside, gluing by #157's decay (rate about 0.44 per block from its own certificate) and a seam term in #159's Bregman identity; (2) a gauge-invariant bound on omega by the coarse plaquettes in place of 57 ||x||_inf; (3) prove the local axial-gauge constant (checked 0.27 x 4 l).
- **Next step:** write the localized lemma with explicit l and the seam term, then rerun #162's route with the local link size.
- **Run:** `python3 check_fiber_coarse_gauge_locality_20261216.py` (4 lines, ALL PASS, a few seconds).
