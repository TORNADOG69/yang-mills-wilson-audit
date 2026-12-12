# One-form coercivity near a small SU(2) background (piece P4c)

Piece P4c of the Bałaban roadmap (`Balaban-RG-Roadmap-2026-12-10.md` on branch
`balaban-rg-20261210`). Labels: **proved** (complete argument here), **checked** (by
`check_one_form_coercivity_20261212.py`, about 1 second, numpy only).

This is ultraviolet bookkeeping. It says nothing about the infrared or the mass gap.

## Setting

Periodic box Z^d_N, block size L dividing N, SU(2) background links U. Fluctuations are
adjoint 1-forms a(x, mu) in R^3, transforming as a(x, mu) -> Ad(g(x)) a(x, mu).

- Covariant curl (as in P4b): (d_U a)_p = a_1 + Ad(U_1) a_2 - Ad(U_4) a_3 - a_4 for
  p = (x; mu, nu), links 1 = (x, mu), 2 = (x+mu, nu), 3 = (x+nu, mu), 4 = (x, nu).
- Covariant gradient on 0-forms: (d_U lambda)(x, mu) = Ad(U_{x,mu}) lambda(x+mu) - lambda(x).
  Divergence: delta_U = (d_U)^T.
- Averaging Q_U: the straight-line path average of P1, (Q a)(y, mu) = L^{-d/2} L^{-1}
  sum_{x in B(y)} sum_{j<L} a(x + j mu, mu), with every term parallel-transported to the block
  corner Ly, first along the line back to x, then along the axial tree of the block.
- Operator: F_U(a) = |d_U a|^2 + |delta_U a|^2 + alpha |Q_U a|^2.
- Smallness: delta = max over links of |Ad(U_l) - I| (operator norm on R^3).

At U = 1, |da|^2 + |delta a|^2 = <a, -Laplacian a> (lattice Hodge identity, checked), and P1's
corollary 2 gives inf spec F_1 >= lambda_0 := min(c_L, alpha/L), c_L = 4 sin^2(pi/2L).

## Theorem (proved)

Let R = (d+1)(L-1) and K = sqrt(2(d-1) + d + alpha R^2). If, in some gauge, every link has
|Ad(U_l) - I| <= delta, then

    inf spec F_U >= ( sqrt(lambda_0) - K delta )_+^2 .

The bound is uniform in the volume N.

## Proof

1. *Gauge covariance.* Under a gauge transformation, d_U a moves by Ad(g) at each plaquette's
   base point, delta_U a by Ad(g) at each site, and Q_U a by Ad(g(corner)) at each block. These
   are orthogonal maps, so F_{gU} is unitarily equivalent to F_U. So it suffices to work in the
   gauge where the links are delta-small. (checked: spectra agree to 1e-13 under large random
   gauge transformations)

2. *Norm bounds.* Use the Schur test on 3x3 blocks: a block matrix has norm at most
   sqrt(max row sum * max column sum) of its block norms.
   - d_U - d has at most 2 non-zero blocks per plaquette row and d-1 per link column, each of
     norm <= delta. So |d_U - d| <= sqrt(2(d-1)) delta.
   - d_U - d on 0-forms has 1 block per link row and d per site column. So
     |delta_U - delta| <= sqrt(d) delta.
   - Each block of Q_U is a non-negative entry of Q times a product of at most R adjoint link
     matrices, so it differs from that entry times I by at most R delta times the entry
     (telescoping, Ad is an isometry). Since Q is entrywise non-negative with |Q| <= 1 (P1),
     |Q_U - Q| <= R delta.
   (all three checked on random backgrounds in d = 2, 3)

3. *Conclusion.* F_U = |G_U a|^2 with G_U = (d_U, delta_U, sqrt(alpha) Q_U) stacked. Then
   |G_U - G_1| <= K delta, so |G_U a| >= |G_1 a| - K delta |a| >= (sqrt(lambda_0) - K delta)|a|.
   QED.

## Corollary (proved). The gauge-fixed Wilson fluctuation operator

P4b gives the Wilson Hessian as (1/8)|d_U a|^2 + R(a) with |R(a)| <= (d-1) eps |a|^2, where
eps = max_p |U_p - 1|. A link-small background has eps <= 4 delta when delta <= sqrt(3). So
adding the background-gauge term (1/8)|delta_U a|^2 and the averaging term (alpha/8)|Q_U a|^2,

    Hessian + (1/8)|delta_U a|^2 + (alpha/8)|Q_U a|^2  >=  [ (sqrt(lambda_0) - K delta)^2 / 8 - 4(d-1) delta ] |a|^2.

For d = 4, L = 2, alpha = 1 (lambda_0 = 1/2, K = sqrt(35)) this is positive for delta < 0.0047.

## What the check shows

- Free case, d = 2 and 3: the Hodge identity holds exactly and inf spec F_1 = 1.000, above
  the proved lambda_0 (0.5 for L = 2, 0.33 for L = 3).
- Twelve random link-small backgrounds with delta from 0.01 to 0.12: the bound always holds.
  The true inf spec stays between 0.93 and 1.00, and the proved floor is at most 0.45 of it.
  The bound is safe but conservative, as in P4.

## The weak point (proved and checked)

The hypothesis "link-small in some gauge" is strictly stronger than "plaquette-small". Put
one flux quantum on an N x N torus. Every plaquette is within about 4 pi / N^2 of 1. But the
gauge-invariant holonomy of an N/2 x N/2 square has |Ad(W) - I| = 2, and that loop has 2N
links, so in every gauge some link has |Ad(U_l) - I| >= 1/N, which is about N/(4 pi) times
the plaquette size. (checked for N = 6, 10, 14.) The operator itself stays coercive there
(inf spec 0.83 at N = 6), but the theorem cannot see it.

This is exactly why Bałaban works with block-local axial gauges and overlapping regions
(Commun. Math. Phys. 99 and 102, 1985). Turning plaquette-smallness into this theorem's
hypothesis block by block, and patching the blocks, is the next piece and is not done here.

## What this is not

- Not new in kind. Bałaban proved coercivity of this type with unspecified constants. What
  is here is a short, explicit-constant version under a stronger global hypothesis.
- Not about large fields, many RG steps, or the infrared. The mass gap is untouched.

## Reproduce

    python3 check_one_form_coercivity_20261212.py

Needs numpy. About 1 second. Prints ALL CHECKS PASSED.
