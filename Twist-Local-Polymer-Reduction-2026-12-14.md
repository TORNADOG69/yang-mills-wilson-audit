# Twist curvature from any local polymer expansion, and what the large-field half still needs (2026-12-14)

Stacked on #115. Checker: `check_twist_local_polymer_reduction_20261214.py` (4 checks, about 10 s).

## What this is

#91 proved the twist curvature bound for the small-field part, using a cluster expansion whose edges carry the
global twisted covariance. Its section 5 left the large-field half open. #115 made the one-bad-block
decoupling uniform in the twist.

This note does the twist bookkeeping once and for all. **Theorem A:** for any polymer expansion of the
twisted one-step fiber whose activities are local, the twist enters only through polymers that wrap the
time circle. A Kotecký-Preiss bound with one extra factor e^{tau |Y|} then gives curvature per spatial
volume at most n e^{-tau n}, uniformly in L. **Lemma B** says such an expansion at twist is the flat one
on every non-wrapping polymer. Only bounds uniform in the holonomy are needed for wrapping polymers, and
that is exactly the kind #99 and #115 provide. **Lemma C** is the standard two-slice Ward identity for
the curvature (helicity modulus).

So the large-field half is reduced to an untwisted, holonomy-uniform statement: a local polymer
representation of the one-step fiber with large fields. That is Bałaban's single-step large-field
expansion. It is not done here, and it is the next wall. This note is a reduction, not a proof of the
large-field half.

Labels: **proved**, **checked** and **guess** as in earlier notes.

## Setting

Blocks Lambda = Z_n x Z_L^3, with time circle n. The twist is a holonomy rotation by angle phi about one
fixed axis around the time circle (#115's Lat(L, theta) has phi = theta L / 2 as a quaternion angle). In
the seam gauge of #115 section 2, phi sits on the direction-0 crossing links of one slice. Moving the
slice, or splitting phi = phi_1 + phi_2 over two slices, is a gauge transformation that is constant on
blocks. Check 1 confirms this on Lat(8, 0.7) for three splits: every plaquette and every pivot weight
agrees to 9e-15.

A polymer Y is a connected set of blocks. **Y wraps** if its time projection is all of Z_n. Then |Y| >= n.

## Theorem A (proved)

Suppose Z(phi) = sum over families of pairwise disjoint polymers of prod A_phi(Y_i), and:

- **(L1) locality.** If Y does not wrap, A_phi(Y) does not depend on phi.
- **(L2) Kotecký-Preiss with derivatives.** With b(Y) = sup over real phi of max_{j <= 2} |d^j A_phi(Y) / d phi^j|,
  for some tau > 0:

      sup_x  sum_{Y contains x}  4 b(Y) e^{(1 + tau) |Y|}  <=  1.

Then for every real phi,

    |d^2 log Z / d phi^2|  <=  n L^3 e^{-tau n},

so the curvature per unit spatial volume is at most n e^{-tau n}, with no dependence on L.

*Proof.* Under (L2), Kotecký-Preiss in Ueltschi's form (as in #91) applies to the activities w = 4b with
a(Y) = |Y|. The cluster expansion log Z = sum_X phi^T(X) prod A(Y_i) converges absolutely together with its
first two phi-derivatives. For a cluster of k polymers, d^2 of the product has at most k^2 <= 4^k terms,
each bounded by prod b. By (L1), only clusters that contain a wrapping polymer W depend on phi. Ueltschi's
bound gives sum over clusters containing W of |phi^T| prod(4b) <= 4 b(W) e^{|W|}. Sum over W, rooted at
any of its blocks (an overcount, so still an upper bound):

    |d^2 log Z|  <=  n L^3 sup_x sum_{W contains x, W wraps} 4 b(W) e^{|W|}  <=  n L^3 e^{-tau n},

since |W| >= n. ∎

Check 3 shows the form on an exactly solvable twisted ring: only the winding sectors carry the curvature,
which is -2 t_1^n to within 1% at n = 6, 10, 14. Check 4 is a bookkeeping illustration on a hard-core gas
of arcs plus one wrapping polymer.

## Lemma B: twist adds nothing for non-wrapping polymers (items 1 and 2 proved, item 3 a sketch)

Let a polymer expansion be built from the fiber by local operations that are covariant under gauge
transformations constant on blocks. Examples are restricting to a region, conditioning on boundary links,
Taylor or cluster-expanding local factors, and covariances with Dirichlet conditions on a region's
boundary. Then:

1. If Y does not wrap, pick a slice that misses Y and put the seam there (check 1). The fields on Y are the
   flat fields at rotated coordinates (#115 section 2), and Haar measure and the link balls are rotation
   invariant. So A_phi(Y) = A_0(Y), and (L1) holds.
2. If Y wraps, A_phi(Y) is the flat construction on Y with one seam of holonomy phi. Any bound in the flat
   construction that holds uniformly over flat backgrounds with arbitrary holonomy also holds for A_phi(Y).
   #99's floor and #115's analytic radius R/sqrt2, row sums 176 sqrt2 and drift bound are of this kind.
3. (Sketch, not a full proof: it needs the activity written as an integral whose absolute value obeys the
   same bounds.) phi-derivatives of a wrapping activity only hit seam plaquettes and pivots inside Y. In rescaled
   variables each seam plaquette contributes O(sqrt(beta) |b|) per derivative. So b(Y) <= (C beta |Y|)^2
   sup |A| on the small-field region. The factor (C beta |Y|)^2 is absorbed in e^{tau |Y|} at the cost of
   O(log beta) in tau.

*Not covered:* #91's expansion is **not** local. Its edges carry the global twisted covariance, and its
twist dependence lives in the image terms, so #91 handles it with the lifting argument instead. Theorem A
needs a local expansion, which means Bałaban's random-walk expansion of the covariance.

## Lemma C: two-slice Ward identity (proved; standard)

With seams phi_1 at slice t and phi_2 at slice t', Z depends only on phi_1 + phi_2 (check 1). Write J_s for the
derivative of the log-weight of slice s with respect to its seam angle. Then, at any phi,

    d^2 log Z / d phi^2  =  E[J'_t] + Var(J_t)  =  Cov(J_t, J_t')   for every pair of slices t != t'.

This is the helicity-modulus identity in two-slice form. It holds for the full non-perturbative fiber
measure. Check 2 confirms it on the exactly solvable XY ring to 1e-15, including for adjacent slices,
where the covariance is as small as the curvature (charge conservation). It does not by itself give the
rate m. Clustering at separation n/2 gives only e^{-m n/2}; the cancellations come from conservation, and
Theorem A is what exploits them.

## What the large-field half now needs (the wall)

A local polymer representation of the one-step fiber with (L2) at flat background, uniformly in the
holonomy. What is already in place:

- #93: a bad block costs e^{-rho^2/1422} and is local.
- #96, #97, #115: the bad-block ratio Z_B/Z_SF <= e^{-a|B|}, volume-uniform and twist-uniform, with
  explicit constants (beta 10^58.25 flat, 10^60.25 twist).
- #92 and #95: analyticity and normalization on the small-field region.
- #91 and Codex #100/#101: decay of the conditional covariance.

Missing:

- **(M1)** #96's bound is a **ratio for the whole set B**, not a product of local activities. (L2) needs
  the per-polymer form. In Bałaban's scheme that comes from a random-walk (Dirichlet-cube) expansion of the
  small-field conditional covariance around large-field holes, with explicit per-step decay.
- **(M2)** A random-walk expansion for the fiber's conditional Hessian with explicit constants. The floor
  2/121 and range 1 are enough to start one. The per-step factor would be about
  1 - lambda/Lambda = 1 - 1/10648, which converges only after cube-level preconditioning. This is a guess
  about where the constants land.
- **Checked, for (M2):** any numerical-range (Combes-Thomas type) decay bound is capped far below the true
  rate. The Hermitian part of the exponentially weighted symbol, sum_d K_d cosh(gamma u.d) e^{-ik.d}, has
  minimum eigenvalue 0.1115 at gamma = 0. Along u = e_0 it is already -0.29 at gamma = 0.25, along e_3 it is
  0.0031 at gamma = 0.5, and along the 4-diagonal it is -0.35 at gamma = 0.5 (random starts plus local
  minimization over k). So such methods give at most about 0.2 per block. The true decay is about 2.1 per
  block (#115 check 6). Reaching it needs a certified lower bound on the *smallest singular value* of the
  complex-shifted 45x45 symbol K(k + i gamma u), not its Hermitian part. With 0.2 per block, Dirichlet cubes
  of side about 25 blocks would be needed.

Both are untwisted. That is the point of this note.

## Handoff note for Codex Astra 2

- **Proved:** Theorem A (local polymer expansion plus Kotecký-Preiss with e^{tau|Y|} gives twist curvature
  <= n L^3 e^{-tau n}); Lemma B (non-wrapping polymers are twist-independent; wrapping ones need only
  holonomy-uniform flat bounds); Lemma C (two-slice Ward identity).
- **Open:** (M1) a per-polymer form of #96/#115's bad-block bound; (M2) a random-walk expansion of the
  conditional Hessian with explicit constants. After both, the large-field half of #91 follows from
  Theorem A. Then comes multi-step Bałaban.
- **Exact next step:** (M2) on the flat fiber. Use Dirichlet cubes of side s blocks. Bound the cube
  Dirichlet Green's function with the 2/121 floor (Dirichlet only raises it) and its boundary-to-interior
  decay (Combes-Thomas as in #115 check 6b), and find s where the random-walk series converges.
- **Run:** `python3 check_twist_local_polymer_reduction_20261214.py` (NumPy, SciPy; prints 4/4).
