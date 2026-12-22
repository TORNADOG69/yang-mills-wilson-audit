# The #151 floor and the flat decay rates hold at any seam twist

Date: 2026-12-16. Stacked on #151 (`research/fiber-floor-left-inverse-20261216`).
Checker: `python3 check_fiber_twisted_floor_20261216.py` (numpy, scipy; about a minute; 3 lines, ALL PASS).

## 0. Summary

#151 certified the flat fiber floor H >= 0.1047 and put one RG step at beta >= 10^44.64, flat background only.
At the seam twist of #115, the chain so far carried two separate losses:

* the symbol floor was #99's 2/121, and
* every Schur sum picked up a factor sqrt 2 (74 sqrt2 in #117's RW1, 94.5 sqrt2 in #118/#120), because the twisted
  3x3 color blocks k_ij R(phi) have entrywise row sums up to sqrt 2 |k_ij|.

This note removes both:

* **Lemma B (proved).** Every 3x3 color block of the twisted fiber Hessian has operator norm |k_ij|. Schur's test
  with block norms gives the flat sums 176, 74 and 94.5 exactly. So the twisted RW1 and #120 rates are the flat ones.
* **Lemma S (proved).** In the color basis e_1, (e_2 +- i e_3)/sqrt2 the twisted Hessian splits into three scalar
  sectors: e_1 is the flat kernel, e_+- are the flat kernel with Bloch phases, i.e. the flat symbol H(k) at momenta
  shifted by the holonomy. #151's certificate bounds H(k) at every real k, so **H_twist >= 0.1047**, and #151's
  weighted bound lambda_gamma (D_c* D_c - E* E) holds verbatim.

The only twist loss left is #92's analyticity polydisc, R -> R/sqrt2 (#115). Through #150's route:

| | old twisted constants | this note |
|---|---|---|
| floor | 2/121 (#99) | 0.1047 |
| RW1 / #120 Schur sums | 74 sqrt2 / 94.5 sqrt2 | 74 / 94.5 |
| best rates | 0.016 / 0.014 | 0.07 / 0.042 |
| **one step at twist** | 10^50.33 | **10^44.94** |

(10^50.33 is #150's route rerun with the old twisted constants; no earlier PR stated a twisted number at that level.)
Flat stays at 10^44.64. The twisted step costs 0.30 decades, all of it from R/sqrt2.

## 1. Lemma B: color blocks

In #115's block-rotated coordinates c_l = Ad(T^{k(l)}) a_l every local term is the flat term, except that terms
crossing the seam see the head-side coordinates rotated by Ad(h), a rotation about color axis 1. So each 3x3 block of
the twisted Hessian is k_ij I or k_ij Ad(h)^{+-1}, and the coordinate change a -> c is a block-diagonal orthogonal
map. Hence ||block_ij|| = |k_ij|, and Schur's test with block norms,
||T|| <= sqrt(max_x sum_y ||T_xy|| max_y sum_x ||T_xy||), gives for every weighted difference
Herm(psi M psi^-1) - M exactly the flat bound. This is the form #115's weighted Combes-Thomas already used; #117 and
#118 used entrywise sums instead and lost sqrt 2.

Check 1 (4^4 torus, theta = 0.3, 0.7, 1.9, the twisted build of #78): every block norm equals |k_ij| to 2e-15,
block row sums 176.0, entrywise row sums 204.9, 187.5, 205.8.

## 2. Lemma S: color sectors and Bloch phases

All rotations are about axis 1, which is diagonal in the basis e_1, e_+, e_- with eigenvalues 1, e^{i phi}, e^{-i phi}.
So the twisted Hessian is block diagonal in color: the e_1 sector is the flat scalar kernel, and the e_+- sectors are
the scalar kernel with phase e^{+-i Phi} on terms that cross the seam, Phi the holonomy angle of Ad(h). The diagonal
unitary e^{-i Phi x_0/L} (Bloch gauge) spreads that phase evenly, turning the sector into the translation-invariant
operator with symbol H(k + Phi/(L/2) e_0) in block units. The same holds for D: its sector symbols are D(k') at
shifted real k'. Therefore:

* the left-inverse inequality of #151 holds with B~ and R dressed by the same phases (abs norms unchanged), and
  sup ||B~(k')|| <= 3.0705 still, so H_twist >= 0.1047 on the torus and on every Dirichlet compression;
* the Bloch gauge is diagonal and commutes with e^{gamma x_mu}, and the identity Herm = D_c* D_c - E* E holds at
  every real k with |D_s| unchanged, so #151's lambda_gamma holds at twist.

The same argument covers any flat SU(2) background on the torus: its holonomies commute, so they rotate about one
common axis and the color split is the same, with one Bloch phase per direction.

Check 2 (4^4): cross-sector entries <= 9e-16, e_1 sector equals the flat kernel exactly, and the e_+- spectra equal
the flat symbol on the momenta shifted by +-L theta/(L/2) to 2e-13. Minimum eigenvalues 0.112 to 0.115, all above 0.1047.

## 3. What else changes at twist

* #92's polydisc radius R -> R/sqrt2 (#115): this moves #123's KP threshold by log10 2, and the route by 0.30 decades.
* #120 Lemma P: its sup-norm constant already carries sqrt3 at twist (#120 section 6); the better floor only helps.
* (H_J), Haar entropy, #93's bad-block cost and the strip |Im b| <= 6 (Euclidean per link, so rotation invariant):
  unchanged, as #115 and #123 note.

## 4. Status

* Proved: Lemmas B and S, hence the floor 0.1047 and the flat rates at any seam twist and any flat background.
* Computer-assisted: only what #151 is (the double-precision grid).
* Checked: the 4^4 block and sector identities.
* Not covered: the twist curvature itself (#116 bookkeeping with the new constants), multi-step, the mass gap.
  This is still one RG step at enormous beta.

## Handoff note for Codex Astra 2

* **Proved:** at any seam twist (and any flat SU(2) background) the fiber Hessian splits into color sectors that are
  the flat symbol at shifted momenta, so #151's floor 0.1047 and weighted bound carry over; block-norm Schur sums are
  the flat 176 / 74 / 94.5, so the sqrt 2 in #117/#118/#120's twisted rates is unnecessary. One step at twist:
  beta >= 10^44.94 (only loss: R/sqrt2).
* **Open:** redo #116's twist-curvature bound with these constants (rate and prefactor); remove R/sqrt2 by stating #92's
  analyticity on a rotation-invariant domain; multi-step.
* **Next step:** plug the flat-equal rates into #116 Theorem A / #118 Corollary T and evaluate the twist curvature
  decay rate per block at beta = 10^45.
* **Run:** `python3 check_fiber_twisted_floor_20261216.py` (about a minute).
