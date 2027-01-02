# Referee report: Astra's 4 -> 2 whole-wall comparison (STATUS-ASTRA at c830647)
Jan 2 2027, independent check with our own code (smaller-cousin/check-astra/). Astra's code was not run.

**Verdict: HOLDS as stated.** SU(2), 4^4 box, equal strengths, 0 <= beta <= 1/600000, second-order stiffness at t = 0, every real abelian surface and wall field: K_free <= K_cut. No line fails; three wording points below. It is a strong-coupling statement. The argument does **not** carry over as written to cells of side 3 or more, or to medium coupling (section d).

## a. Leading form: correct
| Claim | My check |
|---|---|
| Free-set sizes 216 / 432 / 216, 648 active, 480 wall faces, 16 stars of 24 | same (lead.py, integers) |
| Uncut 96 triples, 32 on walls, 64 all-outward; cut 16 x 32 | same. Parity search over all face sizes: no other triple exists |
| Each triple gives beta^3 cos(Phi)/16 in log Z | by hand: two integrations give 1/4 each, 3! cancels |
| Triangle fluxes depend on pinned links only | exact integer check, both boxes |
| T_c^2 >= 4 g^2 on divergence-free g | exact rational LDL on one star (star.py) |
| T_c^2 - T_old^2 >= g^2 | exact rational LDL. Null space is the 7 pure shifts only. Still true with 3/2, false with 2 |
| T_c^2 - T_f^2 >= g^2 - 6 w^2 | smallest eigenvalue on the full 672-dimensional field space (E = 1): .527 (floating point). 3 w^2 is already enough |

**Kernel.** E = 0 is the whole kernel of the K_cut form: rank of (w, T_c) = 672 = dimension of fields with E nonzero. On w = 0 (224 fields) T_c has no kernel. So nothing is left over where the remainder would have to vanish separately.
Limit beta -> 0 on w = 0: largest (free part K_f)/(free part K_c) = .7059 (= 12/17 to all digits shown).

## b. Remainder: correct, and relative
- The diagonal identity is right: the insertion is moved to a free edge in a frame that does not depend on that edge; D c_p = J_p, D J_p = -c_p; outer faces are constants. The 4-free-link faces do appear in the sum over q and are included.
- Counts over all pairs sharing a link, and 1/7 of the disjoint pairs (row.py): at most 6 links, at most 32 faces in H_0, E_0 H_0^2 <= 38 (claimed 40), 5 diagonal neighbours. A third face that matches the parity never has a free link outside the union, so the beta^3 coefficient really is independent of the exterior.
- 20 (1 + 32 beta) e^{32 beta} = 21.3 at beta = 1/1024, below 22. Row sums 647 + 5 and 23 + 5.
- |theta|^2 <= 2.5 E: by machine the sharp value is 2.1145. So R_f is bounded by the same E = g^2 + w^2 that the leading form controls. The error is relative; this is the point that could have failed, and it does not.
- Sum: 22 (652 x 2.5 + 28) = 36476, 16 x 36476 = 583616 < 600000. The w^2 coefficient is positive with a large margin.

## c. Differences of face terms: correct
Outer faces have the same weight in both boxes and cancel. Wall faces carry total weight one and are fully pinned, so they give exactly beta w^2. K_cut is bounded below for every wall value, so no optimisation over walls is hidden.

**Wording.** (1) "Each such face is used at most twice": once, in fact; harmless. (2) ||T_new||^2 in "||T_new||^2 >= ||T_c||^2/4" must mean all cut triangles that are not old ones, not only the three mixed ones of each cone. (3) Say in the headline that it is the stiffness at t = 0, not the finite-twist statement.

## d. Is there anything in it beyond the expansion in beta? No for the argument as it stands.
**What the cone uses.** Only triangles of faces with exactly two free links. Three precise obstructions:
1. **Side 2 is special (exact ranks).** In a side-3 cell 129 field directions are not fixed by face plaquettes; the beta^3 form sees 48 of them and vanishes on 81. There a remainder bounded by beta^4 E is useless at any beta > 0. Larger cells need a comparison order by order, with the relative error proved separately on each kernel. So this is not yet a template for M_mn <= M_n with n >= 3.
2. **432 + 216 uncut faces have 3 or 4 free links.** They enter K_f only in the remainder. The exact version of the cone step would be K_f <= beta w^2 + K(corner triangles only). It is false at medium coupling (CHECKED, direction from one run, value from another): smallest eigenvalue of the difference, over beta: -.016, -.151, -.662 at beta = .5, 1, 2.2. On fields with no corner flux the right side is 0 and K_f is not, so it can't be exact at small beta either.
3. The room shrinks: largest K_f/K_cut (free parts, independent run) = .52, .65, .96 at beta = .5, 1, 2.2. The last two agree with The-Smaller-Cousin note. So (PIN) still holds there, but not by this margin.

**What is exact at every beta.**
- PROVED (few lines): a side-2 cell is an O(4) spin model on the 8 spokes (graph K_{2,2,2,2}). The abelian twist is multiplication by exp(i s3 t), a rotation in two planes at once. Reflecting one coordinate kills the cross term, so K_cell = 2 x (ordinary one-plane O(4) stiffness). The cut side is therefore a spin problem, where Li-type methods can apply.
- GUESS, CHECKED at beta = .5, 1, 2.2, 4, 8: this stiffness grows with the set of bonds. K_24 bonds minus K_subset is positive (corner K4 and three random halves; smallest eigenvalue/beta from .020 to .256). This is the non-expanding form of "adding the fourth axis stiffens". It concerns the cut side only.
- PROVED: hold the links between interior sites (the core V) fixed. Then the other free links are O(4) spins with a right SU(2) connection V, while the twist acts on the left, so the two commute. Hence **K_f = E_V[K(theta; V)] - Var_V(E[J | V]) <= E_V[K(theta; V)]** at every beta.
- **Candidate (GUESS):** E_V[K(theta; V)], or at least K_f, is <= K(theta; V = 1): freezing the core to 1 stiffens. First test of the K_f version, 4D side 4, beta = .5, 1, 2.2: no violation; the four most suspicious directions, remeasured independently, lie between -.006 and +.018 (over beta), which is noise size. The E_V version was not tested. It is **not (PIN)**: it freezes a core, not the walls, and gives no M_mn <= M_n by itself. Its use: it compares a gauge box with a pure spin model. The step that is missing is the nonabelian core connection V.

**Limits.** For the candidate, a ratio test (layer.txt, first lines) was too noisy to use: independent values 1.01, .80, .48, with a cut at small eigenvalues; only the difference test counts. One geometry (4 -> 2), one seed pair per point, 60000 sweeps. The range could be enlarged a lot with sharper counting, but a convergent expansion for this box says nothing uniform in box size at the crossover.
