# E33: the reach of bad walls: from beta about 2.7 on there is a wall that orders along itself (Dec 31)
Labels: V proved here or by the cited theorem; C conditional or expectation; N numeric. **Not a gap proof, and nothing against a gap:** this is about frozen walls, not about the vacuum. Refereed once, fixes applied; the referee's own program reproduces the order at beta 2.8.
**Question.** Does the reach of F16's soft wall mode stay below a fixed physical size, or is there a wall with a massless layer mode?

**Verdict: a wall with long-range order exists (N, beta 2.7 to 4, sides up to 20). It rules out conditions that reach up to arbitrary frozen walls. It does not touch the vacuum, (S)+(M), or centre-only conditions.**
- **(V) Thin layers:** for beta > 1.011 the normal links between two frozen flat layers (all frozen links +1) have long-range order. So the condition of E32's Theorem 3 fails at every n for block partitions in which such a layer is a union of blocks, for example single-link blocks. For larger blocks this argument proves nothing.
- **(N) Thick boxes:** wall A (all frozen links +1 except checkerboard signs on every tangential link of one direction) has long-range order along the wall for beta >= 2.7, with the threshold between 2.6 and 2.7. Depths 4, 8 and 12 agree at 2.7. These boxes are not deeper than the confinement length, so order in front of a truly confining bulk is expected (C), not tested.
- **Consequence (V for decay criteria, given long-range order in the limit of infinite depth; C for F15's sum):** at such beta a condition that asks for small influence uniformly over all exteriors AND right up to the frozen wall fails at every block size. That covers E32's Theorem 3 and strong mixing of cubes up to the boundary; F15's criterion fails at every size tried. If the order persists for beta -> oo, as expected, that class is closed near the continuum. Conditions on the centre of a box alone are not covered.
- **Not hit: (S)+(M).** The frozen plaquettes cost 4 per wall site, about 32 per cell of side 2, so the wall is bad whenever the level at the smallest scale is below that, as when G_s falls towards 10.8 at the cutoff (F38). A larger level there would admit it. Good exteriors plus return is the finite-size form I still have.

## 1. Why a wall can order (weak coupling)
Half-space Lambda, frozen tangential links t = +1 or -1 on the wall. n_x = normal link at wall site x, U = first interior layer. Everything frozen is central, so n_x -> h n_x for all x with one h in SU(2) is an exact global symmetry (SO(3)) of an infinite or periodic wall. In a finite cube the side faces break it at the rim; they act as boundary conditions that select h. The interior gauge group acts on the right and leaves H_{xy} = n_x U_{xy} n_y^{-1} invariant; H -> h H h^{-1}.
- All t = +1: H is near 1 and invariant. No order parameter, no wall mode. The wall is harmless (N: control below).
- **Frustrated signs:** the bulk pulls U towards a pure gauge, so the wall is an O(4) spin model with couplings beta t_{xy}. If its ground state is not collinear, H is not central and SO(3) is broken. **The symmetry is global, continuous and exact, and the wall is three-dimensional, so it can break at large beta, and then massless modes tied to the wall are expected, also with a confining bulk (C).**
- F16's single cut is the two-dimensional case. There the mode h lives on S^2 in two dimensions and cannot order. **Estimate (C, leading logarithm, corrected by the referee):** the relative rotation of the two halves is a step in the wall value of the gauge field. Its field falls like 1/r from the cut, so the bulk adds stiffness at every scale: dJ/dl = b(l)/pi - 1/(2 pi), b(l) = beta - .37 l, l = ln(scale). J grows up to the physical length, to about .43 beta^2, and only then falls. **A single cut does not order, but its reach is expected to grow faster than any physical length: ln(xi_cut/xi_phys) of order beta^2.** Stacking cuts turns this into true long-range order. (My first version had the opposite sign and conclusion.)

## 2. The thin layer (V)
Lambda = the links between layers w = 0 and w = 1, all other links frozen to +1. Each plaquette contains two free links: weight exp(beta sum_{<xy>} 1/2 tr n_x n_y^{-1}), the nearest-neighbour O(4) model on Z^3 at coupling beta. The infrared bound of Froehlich-Simon-Spencer gives long-range order when 4 W/(2 beta) < 1, W = integral of 1/sum(1 - cos k_i) = .5055: **beta > 1.011.** (True threshold .936, from memory.) Several states exist, so the influence at distance n does not tend to 0 (if it did, uniformly, the state would be unique). []
Here the walls are perfectly GOOD. This hits only criteria that allow layers one block thick as shapes. F36 uses cubes. For blocks of physical thickness l the same layer mode is the Wilson line from plate to plate, with coupling of order beta at scale l: order is expected only for l below about the deconfinement length (C). So physical blocks must be thicker than that if layers are allowed.

## 3. Simulation (N; wall_order.c, wall_order_ana.py)
L^3 wall sites (periodic), depth D, far end free; mk uses the momentum across the cuts; heat bath plus two overrelaxation sweeps. H is measured in 24 classes (8 sublattices, 3 directions). m2 = mean over classes of |average of Im(tH)|^2; mk = the same at the smallest momentum. Order: m2 constant in L, m2/mk growing; disorder: m2 ~ L^{-3}, ratio near 1. xi/L from the ratio.
**Wall A, stacked cuts:** t_x = (-1)^{y+z}, t_y = t_z = +1. Random starts, 1000 to 5000 samples, both halves of each run agree.
| beta | m2 at L = 8, 12, 16 | xi/L at L = 8, 12, 16 | |
|---|---|---|---|
| 2.3 | -, .0035, - | -, .03, - | disordered |
| 2.4 | .013, .0039, - | .06, .04, - | disordered |
| 2.5 | .018, .0054, .0023 | .12, .09, .07 | disordered |
| 2.6 | .031, .014, .0076 | .21, .22, .21 | not ordered at these sizes, near the threshold |
| 2.7 | .046, .033, .028 | .29, .38, .47 | ordered |
| 2.8 | .059, .046, .041 | .34, .47, .59 | ordered |
| 3 | .078, .066, - | .42, .59, - | ordered |
| 4 | .145, .135, - | .67, .92, - | ordered |
| 200 | .362 at L = 8 | | frozen, ordered |
**Depth:** at 2.7, L = 12: m2 = .033, .034, .035 at D = 4, 8, 12; L = 16, D = 8: .029; L = 20, D = 8 (referee's run of this code): .026 to .027, xi/L = .55. Extrapolation about .015 to .02, not zero. Cold start: .033. At 2.6, D = 8, L = 12: xi/L = .25 against .22, so deeper boxes order slightly earlier.
**Wall B, fully frustrated:** all wall plaquettes -1. Disordered at 3 and 3.5, undecided at 4, ordered at 6 (m2 = .269, .253, .240 at L = 6, 8, 12). At beta 200: m2 = .578 at L = 4, 6, 8, mean Re(tH) = .64.
**Controls:** wall +1 at beta 2.7: m2 L^3 = 3.7, ratio 1.04, no order. Wall +1 at 200: none.
Cuts at every second lattice unit order with alternating sign (at beta 200); not studied further.
**Reach below the threshold:** short at 2.3 and 2.4 for this wall (less than one or two lattice units), then growing fast towards the threshold. It does not follow the physical length, which has no singularity there.
Independent program (referee, beta 2.8, L = 8, D = 4): m2 = .0582(5) against .0586(2). Limits: sizes up to 20; other walls may order earlier. The order for beta -> oo in the thick case is not proved, only computed and expected from the symmetry argument.

## 4. What it settles
1. F16's "closed in practice from about 2.2 on" becomes: closed at every size, for conditions reaching up to the wall, from about 2.7 on (N; C for beta -> oo).
2. E32's last open point: the condition of Theorem 3 at one physical size is excluded near the continuum if the order found at beta 2.7 to 4 persists (N + C).
3. For (M): the definition of good must exclude such walls at some fixed scale. A cell of side 2 has about 32 in the frozen layer; F38's levels must exceed 10.8 and may be chosen below 32 at the smallest scale.
4. A wall that orders while its action stays below the threshold on every scale would kill (M). Section 1 says what to look for: frustration on a coarse scale s, with cost below the allowed level per cell of side s. By section 1 even ONE cut at scale s gains stiffness from s up to the physical length, about the integral of b/pi over ln(scale). **This is the sharp next test for (M). Not done.**
