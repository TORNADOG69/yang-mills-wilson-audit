# Review of X62 (adversarial, 25 Dec 2026)
VERDICT: ACCEPT WITH FIXES. Mechanism survives; headline overclaims; some side claims wrong.

1. §1(a). The quaternion fact is V: A = |A|W, |A|^2 = det A. Asymptotic: correct up to a constant, factor = sqrt(pi/2)(k|A|)^{3/2} e^{k|A|(cos th-1)}. The kernel has no exponential pin on |A|, but it carries a |A|^{3/2} weight and its direction stiffness is k|A|. FIX: "the fiber is never a small-field model at any k" is false. At large beta the Wilson factor forces |A| to about 1 away from forced defects. Say "the kernel alone does not pin |A|".

2. §1(b). Exact (V). No hidden non-invariance (N depends only on |A|; paths join coarse sites). Generalize: the symmetry group is the stabilizer {h : h_x^dag V_l h_y = V_l}. It is all of SU(2) for every V in the coarse-gauge orbit of a center field.

3. Core.
(i) The axis is physical. Corner-based plaquettes (corners = coarse sites at even x3, x4) are invariant under every non-coarse gauge (midpoints, block centre, odd slices), and covariant only under the global stabilizer. The frozen V removes the continuum's singular-gauge freedom. C, agree.
(ii) J is not 0. Zero orthogonal cost forces slice x3+2 = sitewise conjugate of slice x3 by the 2-link transports. Those are pinned to 1 at the 4 corners, so n' = n. Escape route: co-rotate a neighbourhood. In the pure-gauge exterior, T must be constant or it pays beta|grad T|^2. A global R costs k on infinitely many coarse links. A local R is a massive 2D Dirichlet problem (mass^2 ~ k/beta). Result: J ~ (1/(c beta) + log(beta/k)/(2 pi beta))^{-1}. That is proportional to beta if k_j ~ beta_j, and >~ beta/log(beta/k) at fixed k. It diverges either way. Coefficient uncomputed.
(iii) Abelian spread is the minimum. Angle sum >= pi with equality iff the axes are equal, and 1-cos is convex on [0, pi/2] (C, 2x2 core, staples ignored). The orthogonal-plaquette argument and the intra-slice axis independence (central boundary links) hold.
(iv) Yes. T_12-type insertions contain F_13 F_23 + F_14 F_24 ~ phi^2 |dn|^2 (energy density). Gaussian covariance ~ J^{-2} r^{-4}, then e^{-2r/xi}. Exponent GUESS.
FIX (torus): a single flat sheet is impossible on a periodic box (product of dV over a closed 2-torus = 1). Use infinite volume, a pair at separation D, or twisted boundary conditions.
FIX (branch): on a finite box the -1 can be carried by kernel mismatch, at ~ k log D to 2kD per coarse cell, against ~ 4.7 beta for the fine core. The vortex is forced only if beta <~ k log D. The mismatch branch also has an axis (holonomy -1), but its stiffness is set by k. Treat both branches.
FIX (rigour): the failure needs only slow decay up to large r (spin-wave or infrared-bound type). The 2D O(3) mass gap is unproved (Polyakov's conjecture) and not needed. Don't cite it as "standard".

4. §3. Exact center V has measure zero, so B_j must be a neighbourhood of the orbit of center sheets. Near-center V breaks O(3) with a field h ~ k dist(V, orbit), giving xi_eff ~ min(xi, (J/h)^{1/2}).
FIX (window): "vortex density O(1)/fm^2" refers to projected P-vortices, not to soft coarse V near center. Generic window V has a trivial stabilizer, so "mechanism present at beta 2.5" is GUESS. Cite D37b's null result as consistent.
U(1) control: fine (C).
NEW CHECK: abelian V with V_p = -1 has a U(1) stabilizer. If its anisotropy is easy-plane, the sector is 2D XY at large J: power-law decay and no gap, a worse failure. If easy-axis, it is gapped. Settle which.

5. Labels. "R3 FALSE at weak coupling (C)" is acceptable only as "C, heuristic counterexample, conditional on an isolated sheet (infinite volume, or D >> e^{beta/k}) or on k_j >~ beta_j". Otherwise it is GUESS. It is not a proof.
Minimal V: (a) the quaternion fact; (b) for V in the gauge orbit of a center field the fiber has an exact global SU(2) (stabilizer) symmetry, which generic V lacks; (c) with a V_p = -1 sheet, the intra-slice fiber energy (the (1,2) plaquettes and in-slice kernel terms) is invariant under independent per-slice core conjugations, so only inter-slice terms couple the axes. Everything after that (J > 0 and growing, effective O(3), slow insertion covariance) is C.
