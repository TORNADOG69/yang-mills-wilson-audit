# Block-local one-form coercivity from plaquette smallness alone (piece P4d)

Builds on P4c (`Balaban-One-Form-Coercivity-Small-Field-2026-12-12.md`). Labels: **proved**
(complete argument here), **checked** (by `check_block_local_coercivity_20261212.py`, about
45 seconds, numpy only).

P4c needed every link to be small in one global gauge. P4c also showed that this is strictly
stronger than every plaquette being small: one flux quantum on an N-torus has plaquettes of
size about 4 pi/N^2 but forces a link of size 1/N in every gauge. This note removes the global
hypothesis. Only plaquette smallness is assumed.

Ultraviolet bookkeeping only. Nothing about the infrared or the mass gap.

## Setting

As in P4c: F_U(a) = |d_U a|^2 + |delta_U a|^2 + alpha |Q_U a|^2 on adjoint 1-forms over the
periodic box Z^d_N with block size L, lambda_0 = min(c_L, alpha/L), R = (d+1)(L-1),
K = sqrt(2(d-1) + d + alpha R^2). New:

- eps = max over plaquettes of |Ad(U_p) - I|. This is gauge invariant.
- S = 8(d-1) + 4d + alpha.

## Theorem (proved)

For every integer l >= 4L+1 that divides N with N >= 3l,

    inf spec F_U  >=  ( sqrt(lambda_0) - K (d-1)(2l+4L) eps )_+^2  -  (d/2) (pi L / l)^2 S .

Choosing l of order eps^{-1/3} gives inf spec F_U >= lambda_0 - C eps^{2/3}, uniform in N.
For d = 4, L = 2, alpha = 1 the floor is positive for eps < 6.0e-5, and at eps = 1e-6 it is
0.462 (against lambda_0 = 0.5). (checked)

## Proof

1. **Partition of unity (proved, checked).** On the ring Z_N with N/l bumps, let
   phi_k(t) = cos(pi (t - k l)/(2l)) for circular distance |t - k l| <= l, else 0. Neighbouring
   bumps are a cosine and a sine of the same angle, so sum_k phi_k^2 = 1, and
   sum_k phi_k(t) phi_k(t') >= cos(pi |t - t'| / 2l) for |t - t'| <= l. Put
   chi_j(x) = prod_i phi_{j_i}(x_i). Then sum_j chi_j^2 = 1, and for sup-distance r <= l,

       sum_j (chi_j(x) - chi_j(x'))^2 = 2 - 2 prod_i sum_k phi_k(x_i) phi_k(x'_i)
                                      <= 2 - 2 cos(pi r/2l)^d <= d (pi r / 2l)^2 .

2. **Localization identity (proved, checked).** Let H be the matrix of F_U on links, and let
   chi_j act on a link through its base point. Since sum_j chi_j^2 = 1 at both ends,

       H = sum_j chi_j H chi_j + E/2,   E(l, l') = sum_j (chi_j(l) - chi_j(l'))^2 H(l, l').

   H couples only links whose base points are within sup-distance 2L (curl and divergence:
   distance 1; averaging: two links on lines of the same block). The block-norm matrix of H has
   row sums at most S: |D1| has row sums 4 and column sums 2(d-1), |D0| has 2 and 2d, and
   |Q| has L^{d/2} and L^{-d/2}. By the Schur test and step 1 with r = 2L,
   |E| <= d (pi L / l)^2 S. (checked: on random large backgrounds the identity holds exactly
   and the true |E| is 0.8 to 1.3, far below the bound)

3. **Each piece sees a small cube (proved, checked).** chi_j a is supported in a cube of side
   2l. F_U(chi_j a) only involves links within distance 2L of that support, so inside a cube C
   of side s = 2l + 4L, which fits in the torus without wrapping because l >= 4L+1 and N >= 3l.
   Fix the comb-tree axial gauge on C (straight lines in direction 0 from a corner, then
   direction 1, and so on). A non-tree link then equals the holonomy of a loop bounding a
   ribbon of at most (d-1)s plaquettes. Writing the holonomy as a product of conjugated
   plaquettes, |Ad(U_l) - I| <= (d-1) s eps for every link of C. (checked on backgrounds with a
   flux quantum, noise and a large random gauge transformation: e.g. d = 2, s = 8,
   eps = 0.064 gives links up to 0.40 against the bound 0.51)

   Extend the gauge transformation by 1 outside C and set every link outside C to 1. The new
   background is link-small with delta <= (d-1) s eps on the whole torus and agrees with the
   gauge-transformed U on every link that F(chi_j a) uses. By gauge covariance and P4c,

       F_U(chi_j a) >= ( sqrt(lambda_0) - K (d-1) s eps )_+^2 |chi_j a|^2 .

4. **Sum.** By step 2, F_U(a) >= sum_j F_U(chi_j a) - (|E|/2)|a|^2, and sum_j |chi_j a|^2 = |a|^2.
   Steps 2 and 3 give the theorem. QED.

## What the check shows

- Partition identities on rings with l = 4, 5, 9.
- Row sums of the block-norm matrix of F_U on random large backgrounds: 10.6 (d = 2) and 16.8
  (d = 3) against S = 17 and 29. Range at most 2L.
- The localization identity holds exactly. The true |E| is 100 to 160 times below the bound.
- The comb-gauge link bound on plaquette-small backgrounds that are not link-small in the
  original gauge, in d = 2 and d = 3.
- The d = 4 thresholds above, and that the deficit scales like eps^{2/3}.

## How good is this

- The constants are crude. The true operator on the one-flux-quantum background has floor 0.83
  (P4c), while this theorem needs eps < 6e-5 in d = 4. The losses are the Schur bounds and the
  ribbon count, both visible in the checks.
- The eps^{2/3} loss comes from the trade-off between cube size (links grow like l eps) and
  localization error (like 1/l^2). Bałaban avoids it with block-scale gauges and a more careful
  treatment of overlaps. With unspecified constants he gets O(eps).

## What this is not

- Not new in kind. Bałaban (Commun. Math. Phys. 99, 102, 1985) has results of this type.
  What is here is a short, explicit, checkable version.
- Not multi-scale. One block-spin step on the unit lattice. Many steps need the background to
  be small on every scale, which is the next piece.
- Not about large fields or the infrared. The mass gap is untouched.

## Reproduce

    python3 check_block_local_coercivity_20261212.py

Needs numpy and the P4c checker `check_one_form_coercivity_20261212.py` in the same directory
(it imports its operators). About 45 seconds. Prints ALL CHECKS PASSED.
