# E45. The weakest point of (VR): constants that occur once per torus and level
(Dec 31) **Not a gap proof.** V proved, C source or expectation, N numerical. Continues E44. Code: maxwell_block_steps.py, maxwell_block_checks.py, box_sizes_model.py.

## Answer
**None in the solvable stand-in; none found in the passages of the source that we could read.** In free Maxwell with block averaging 2 sigma^A - sigma^B converges as the number of levels grows; the part from one step dies out exponentially in the number of coarse sites per side. The reason is general: with the coarse field held fixed and gauges fixed block by block, nothing is left that belongs to the torus as a whole. This tests the Gaussian (one-loop) part at V = 1 only: no interaction, no large fields, no running coupling, fixed block factor. It answers only the point "constants per torus" of E44, and does not prove (VR) for SU(2).

## 1. The stand-in
Real link fields A on the torus S, action (1/2) sum F^2. One step: weight (a/2 pi)^(links/2) exp(-(a/2)|V - QA|^2), Q the block average of straight line integrals (gauge covariant), block factor b. Its integral over V is 1, so the partition function is kept exactly. At fixed V the remaining gauge transformations are those with mean zero on every block, b^d - 1 parameters per block. Setting the links of a spanning tree of each block to zero fixes them completely, with a Jacobian that is the same number for every block. So per coarse site there are d b^d - b^d + 1 free links and d kernel factors, with no correction per torus. (In the source the group is the one trivial at the block centres; the count is the same.) w_m(S) = log of the step from level m to m - 1 at V = 0, with the effective action of level m, constants proportional to the number of sites dropped. A = L x (2L)^(d-1), B = (2L)^d in level-0 units.
**Zero modes.** The constant modes of A have F = 0 but QA not 0, so with V fixed they are not zero modes. They return only in the last integral over V at level 0. (For real fields that integral diverges; for a compact group it is finite.)
**Proposition 1 (V).** Fix one step whose fine action has a symbol D(q), q in the d-dimensional torus of momenta, that is real analytic, gauge invariant, and nonnegative with D(q) A = 0 only for pure gauge A (at q = 0: only for constant A). Then w(S) = |S| w_bulk + O(|S| e^(-c n)), n the smallest number of coarse sites on a side of S. *Proof.* By translations by blocks, w(S) = sum over the coarse momenta p of S of h(p), h(p) = -(1/2) log det H(p) + constant, H(p) the quadratic form of the free links of one block with phase e^(ip). H is real analytic and periodic in p. It is positive definite at every p, also at p = 0: if the form vanishes, A is pure gauge up to a constant and QA = 0; for p = 0 the constant part is killed by QA = 0, the rest is A = d(lambda) with lambda constant on every block by the tree gauge, so A = 0 when p = 0; when p is not 0, QA is the difference of lambda between blocks, not 0 unless lambda = 0. So h is real analytic and periodic, and its sum over the grid is |S| times its mean up to an exponentially small error (Poisson summation). []
The new action has a symbol of the same kind: C(p) = a - a^2 Q H^(-1) Q* is real analytic and periodic, C(p) V is the minimum over A, so C(p) V = 0 only if V = QA with A pure gauge (p != 0), and C(0) = 0. So the proposition applies to every step.
There is no room for a constant per torus: h(0) is one regular value among the others.
For several levels one needs the strip of analyticity and the lower bound of H to be uniform in the level (C, standard for such propagators; seen in the numbers).

## 2. Numbers (exact evaluation, double precision)
Checks: brute force determinant on a 6 x 9 torus agrees to 14 digits with the momentum formula; two steps done at once agree with step by step to 13 digits.
Contribution 2 w(A) - w(B) of one step in d = 4 (b = 2), against the number L_c of coarse sites on the short side:
| L_c | 1 | 2 | 3 | 4 | 6 | 8 |
|---|---|---|---|---|---|---|
| a = 1, Wilson-type fine action | 9.21 | 5.15 | 2.37 | 1.04 | .186 | .032 |
| a = 4 | | 2.13 | | .075 | .0016 | |
w(B) itself is up to 2 x 10^6 in size.
Sum over all levels, a = 1, b = 2:
| | 1 level | 2 levels | 3 levels |
|---|---|---|---|
| L = 1 | 9.21 | 6.94 | 5.83 |
| L = 2 | 5.15 | 4.03 | 3.83 |
| L = 3 | 2.37 | 2.15 | |
| L = 4 | 1.04 | 1.07 | |
Single steps of the row L = 1, from the top: 9.21; 5.15 + 1.79; 1.04 + 3.00 + 1.80. The contribution at a fixed distance from level 0 settles at once, so four levels should give about 5.63 (N, extrapolated). The top step always sees the largest torus and adds almost nothing (.032 for L = 2 at 3 levels; then smaller by Prop. 1). A constant c per torus and level would show as a term c times the number of levels, and as a limit c in the first table. Neither is there. Same in d = 2 (down to 10^(-12)) and d = 3; b = 3 in d = 4 with one step.
**What would go wrong.** A covariant gauge on the whole torus with the zero mode left out of the determinants has compensating factors that depend on the volume once per torus (C). If they were dropped, the sum over levels would diverge. With all of them kept the value is the one above.

## 3. The nonabelian step (heuristic, C)
At V = 1 the constant gauge transformations are the only ones that keep V and are not used up by the trees. They act on the fluctuations by conjugation and fix the minimum U = 1 (unique once the trees are fixed; other minima, if any, are a matter of large fields), so there is no orbit and no volume factor. Flat fine fields with holonomy around the torus have block averages with the same holonomy, so V = 1 excludes them, up to the weight of the kernel. Rescaling the fluctuations by the coupling gives a power of g for each free link and each kernel factor, so again a number per block and none per torus. Such a power per torus appears only in the last integral, over V at level 0, where it belongs to z*.

## 4. The same place in the source (passages found by GitHub code search in Armstrong's outline)
- Note III-6: "Spanning forests rooted at block centres." "The change of forest ..., a gauge transformation trivial at the roots, preserves product Haar measure."
- summary.md: "Changing the forest multiplies the Hessian determinant by the square of a Jacobian and the Haar measure by the Jacobian itself. So the critical value and the one-loop term do not depend on the forest."
- summary.md on the polymer gas: "removing every polymer that meets a set Y changes log Xi by at most |Y| gamma/(1 - q), uniformly in the volume. So the vacuum logarithm is extensive, but a local change costs only its size."
- Unit III-4: the identity completion "omitting no zero modes".
- We found no factor per torus. The outline itself says that zero modes and determinants "require further treatment in III.4 and III.10" (unit III-3), which we have not read whole.
- **A second open point of E44, uniformity in the tuning parameter, is supported by a quoted statement for cubes,** for the couplings and activities: "Complex-parameter convergence, with all parameter derivatives, is uniform on compact subsets of the unit disc" (Proposition VIII.1.5).
So of the points to check in E44, none has broken (VR). It is still unproved, above all because the published text has one side length throughout.
*Status:* one hostile referee pass within the group, all corrections applied.
