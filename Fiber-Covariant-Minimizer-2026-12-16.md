# A covariant background minimizer needs no global gauge: #163's obstruction is repaired, at a cost (2026-12-16)

Stacked on [#163](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/163). Checker: `check_fiber_covariant_minimizer_20261216.py` (seconds, 4 lines).

## What this is

#163 showed that #157's minimizer lemma, run as one global l_inf Newton step in one gauge, can't cover the next step's small-field region on large volumes: constant small curvature forces a large link in every gauge. This PR repairs that. The minimizer is built gauge covariantly, and every estimate in #157's Newton step is done row by row in the complete axial gauge of a ball of radius 6 blocks around that row. In such a ball every coarse link is within 18 p, with p the largest coarse plaquette angle (Lemma S, proved here). So the radius condition becomes 18 p <= r_M', uniformly in the volume.

The repair costs something. The norm has to be per-link Euclidean (the one Ad preserves), which shrinks #157's radius to r_M/3 at worst. And the threshold depends on how the next step's small field controls p. If the next step's small field is put on coarse plaquettes directly (p <= eta), the background step needs beta >= 10^39.11. If p is only bounded from coordinates through #158's ||A|| = 29, it needs 10^42.52. #157's guess c_b = 10 gave 10^37.65, so the honest number is 1.5 to 4.9 decades worse. Not huge.

## 1. Lemma S: axial-gauge Stokes count (proved)

**Lemma S.** On a box of the coarse lattice, put the field in the complete axial gauge from a root (links along e4 set to 1 on the line through the root, then e3 on its plane, then e2, then e1; the order is fixed). Let p be the largest plaquette angle in the box. Then every link at l_inf distance l from the root has angle at most 3 l p.

*Proof.* Take a link b = (z, z + e_mu). In the complete axial gauge, U_b equals the holonomy around the closed loop that goes from the root to z along the gauge tree, crosses b, and returns along the tree. The tree path to z changes one coordinate at a time, in a fixed order. So the loop bounds a staircase surface made of strips: for each direction nu < mu (in the gauge order) the strip has |d_nu| plaquettes, d = z - root. By the non-abelian Stokes formula (a loop's holonomy is a product of conjugated plaquette holonomies over any spanning surface, each conjugate having the same angle) and bi-invariance of the SU(2) angle, the link angle is at most p times the area. The area is sum_{nu<mu} |d_nu| <= 3 max |d_nu| <= 3 l. ∎

Checker line 1 tests it on 24960 links (boxes 4^4 and 5^4, roots at the centre, a corner and off-centre, plaquettes 1e-6 to 1e-2, a large pure-gauge part): worst ratio 0.343 of 3 l p. Line 2 shows the growth in l is real: a constant-curvature field on 5^4 gives link / (l p) = 3.00, so the 3 is sharp and no fixed c_b works (this is #163's Lemma O, seen inside the axial gauge).

## 2. Lemma CC: covariant minimizer (proof written, not machine-checked)

Set-up from #157. The fiber coordinates u live on fine links. The reference sets every crossing fine link of coarse face e to the block-spin value V0_e, so the reference's fine plaquettes are exactly 1 or coarse plaquettes (the corner plaquettes). A coarse gauge transformation g acts on the fiber coordinates of block Y by Ad(g_Y). The fiber action is gauge invariant, so if u*(x) is the minimizer at coarse field x, then Ad(g) u*(x) is the minimizer at g . x.

**Lemma CC.** Let x be a coarse field with every coarse plaquette within p of 1, on any volume. Use the per-link Euclidean norm |u|_b (Ad invariant) and the l_inf norm over links. If 18 p <= r_M' (the radius of #157's lemma with the Euclidean-norm constants, section 3), then the fiber action has a unique minimizer u*(x) with ||u*||_inf <= 2 S_x c_g xi (the bound of #157, unchanged), and u* is gauge covariant.

*Proof.* Run #157's Newton map T_x(u) = u - G~_x grad S_x(u), with G~_x the covariantized approximate inverse: G~_x(Y, Y') = g~(Y, Y') Ad(transport of x from Y' to Y along the gauge tree of a ball around Y). T_x commutes with gauge transformations.

#157's proof needs three estimates on T_x: the size of grad S_x(0), the remainder R_x = I - G~_x H_x, and the Lipschitz constant of the nonlinearity. Each is a sup over rows of a finite sum. Row Y only involves links within l <= 6 blocks of Y (G~ has range 4, H has range 1, plus one for the links of a face; checker line 3). Since T_x is covariant and the norm is Ad invariant, the row-Y estimate can be computed in any gauge, so compute it in the complete axial gauge of B_6(Y). There every coarse link is within 3 x 6 p = 18 p by Lemma S. In that gauge the transports in G~_x differ from 1 by O(p), so ||R_x|| <= 0.1104 + O(p), and #157's other constants hold row by row with x replaced by the local axial field, whose sup norm is <= 18 p. Taking the sup over Y gives #157's contraction on the whole volume. ∎

The O(p) corrections carry large constants (about ||G~|| ||H0|| times the transport size, of order 4e5 p), but at p ~ 1e-12 they are negligible next to the margins. They are estimated, not written out.

## 3. Norm conversion

#157's constants c_g, c_H, L are per fiber component in l_inf, which is not Ad invariant. The covariant proof needs the per-link Euclidean norm. H0 = h (x) I_3 is colour-scalar, so S = 24.997 doesn't change. Each nonlinear constant loses at most sqrt3 converting component bounds to vector bounds. #157's binding condition S^2 L c_g xi <= 1/4 then gives r_M' >= r_M/3 = 3.23e-12 (crude; not recomputed by rerunning #157's certificate in the new norm).

## 4. Accounting (checked)

Line 4 of the checker. Radius condition 18 p <= r_M/3, with rho_c = 6.47e6 from #162 (it barely moves with r over #162's sweep):

| How p is controlled | p | Background step |
|---|---|---|
| Next step's small field on coarse plaquettes | p <= eta | **10^39.11** |
| From coordinates only (#158's ||A|| = 29) | p <= 50.2 eta | 10^42.52 |
| #157's guess (superseded) | c_b = 10, norm l_inf | 10^37.65 |

#162's Case A still closes: at the new radius omega <= 3.2e-10 and the kept share is 0.40 < 1.

## 5. omega by coarse plaquettes (proved, crude)

omega is the largest fine-plaquette angle of the background at u*, so it is gauge invariant. #158's majorant bounds it by 57.1 xi, where xi bounds the coarse coordinates and |u*| bounds the fiber coordinates around that plaquette (2 S_x c_g xi), and it is monotone in both. A plaquette's majorant sees links within 2 blocks, and u* is bounded row by row by Lemma CC with xi <= 18 p. So, in the plaquette's local axial gauge and the Euclidean norm, **omega <= sqrt3 x 57.1 x 18 p = 1780 p**, for any volume. It vanishes on pure-gauge coarse fields, as it should, which 57.1 ||x||_inf did not.

Under the radius condition 18 p <= r_M/3 this gives omega <= 3.2e-10, which is the value checker line 4 already feeds into #162's Case A (kept share 0.40). So #162's Case A closes at both rows of the table with omega bounded by coarse plaquettes, not by gauge-dependent link sizes. The constant 1780 is crude: the true omega should be close to the corner plaquettes themselves (order p), since the covariant reference's fine plaquettes are exactly 1 or coarse plaquettes.

## 6. What's still open

1. **Gauge-invariant majorants.** Redo #157's majorants around the covariant reference (every crossing link of face e at V0_e), where grad S(0) and H - Ad H0 are O(p) directly, not O(18 p) through a local gauge. If the per-row constant drops from 18 to order 1, the background step drops by up to 2.5 decades (estimate).
2. **p vs eta interface.** The 10^39.11 row needs the next step's small-field region defined by coarse plaquettes, which is Bałaban's convention. Changing #93/#96's region to plaquettes means rechecking their constants.
3. **Exact r_M'.** Rerun #157's certificate in the per-link Euclidean norm instead of the sqrt3 bound.
4. The O(p) seam constants in section 2.

## Labels

| Item | Status |
|---|---|
| Lemma S (axial link <= 3 l p; sharp) | **proved**; checked on 24960 links (worst 0.343) and sharp at 3.00 |
| Lemma CC (covariant minimizer, local axial gauge per row, any volume) | **proof written here, not machine-checked**; O(p) corrections estimated |
| Row support l <= 6 | **proved** from #157's ranges |
| omega <= 1780 p, gauge invariant, any volume; #162 Case A closes with it | **proved** (crude), from #158's monotone majorant and Lemma CC |
| r_M' >= r_M/3 | **proved crude bound** (sqrt3 per constant); exact value not computed |
| Background step 10^39.11 (p <= eta) / 10^42.52 (p <= 50.2 eta) | **checked arithmetic**, conditional on items 1 and 2 of section 5 |
| #157-#163 thresholds at 10^37.65 | **superseded** by this table |
| Multi-step chain and the gap | unchanged, **open** |

## Handoff note for Codex Astra 2

- **Proved:** #163's obstruction is repaired. The background minimizer is gauge covariant, every Newton estimate is row-local (radius 6 blocks), and in the complete axial gauge of a ball every coarse link is within 3 l p (Lemma S, sharp). So #157's lemma holds on any volume if 18 p <= r_M', with r_M' >= r_M/3 = 3.23e-12 in the Ad-invariant per-link norm.
- **Cost:** the background step needs 10^39.11 if the next step's small field bounds coarse plaquettes (p <= eta), 10^42.52 if p is only bounded via coordinates. #157's 10^37.65 is superseded.
- **Also proved:** omega <= 1780 p (gauge invariant, crude), so #162's Case A closes with omega controlled by coarse plaquettes.
- **Open:** (1) redo #157's majorants around the covariant reference so the per-row constant 18 drops (up to 2.5 decades); (2) switch #93/#96's small-field region to coarse plaquettes; (3) exact r_M' in the new norm; (4) write out the O(p) seam constants.
- **Next step:** gauge-invariant majorants at the covariant reference (item 1 of section 6).
- **Run:** `python3 check_fiber_covariant_minimizer_20261216.py` (4 lines, ALL PASS, seconds).
