# Where the box-wall rule leads: not to the gap
(Jan 2) **No gap proof here.** PROVED / CHECKED (numbers) / CONDITIONAL / GUESS / OPEN. One hostile referee, fixes applied; sections 4 and 5 were written after that review and are not refereed. Notation of The-Smaller-Cousin-2027-01-02.md: box of side L in d = 4, SU(2), equal strengths beta, surface pinned; F(Y) = -log Z(Y)/Z(1) for a surface configuration Y, Z(1) = all surface links 1; S_min(Y) = smallest Wilson action of any extension of Y into the box.

**Answer in short.** Suppose (PIN) is granted.
1. **Line 2 has a real candidate**, (CL) below: the classical action bounds the free energy. PROVED for side 2 and every surface configuration. It is not the gap reworded.
2. **Line 3 has only a first step towards confinement** (a vortex is cheap between cold walls of the same size as its thickness). The area law would need two more inputs, neither with a candidate.
3. **For the rotation-neutral gap line 3 has no candidate, and we say that plainly.** So (PIN) is a theorem worth having and not a route to the mass gap.
4. Reading the second 2D proof shows where the effort should go instead: one missing object, a colour frame that survives cutting a box (section 4).

## 1. Line 2 from one inequality
**(CL).** For every surface configuration Y: **Z(Y)/Z(1) >= exp(-S_min(Y)).**
- **PROVED for side 2**, any d, any strengths b_p >= 0. The free links are U_i, from the centre to the face centres, and a free plaquette is (1/2) tr(U_i W_ij U_j*). Let V_i be the minimiser for Y and shift U_i -> U_i V_i. With M_ij = V_i W_ij V_j* and < > the measure for Y = 1, Jensen gives F <= sum b_ij <(1/2) tr U_i U_j* - (1/2) tr U_i M_ij U_j*> + face terms. The measure for Y = 1 is unchanged under U_i -> U_i g, so <U_j* U_i> = e_ij 1 with e_ij <= 1, and F <= sum b_ij e_ij (1 - (1/2) tr M_ij) + face terms <= S_min(Y). QED.
- FALSE for uneven strengths: the tube of the cousin note has S_min = 0 inside and F > 0. OPEN for side 3 and up at equal strengths.
- Side 3 (referee). Small beta: a short argument gives it for beta <= beta_0(L, d) (free part of F is O(beta^2), free part of S_min at least c beta, both times the squared distance of Y from the flat walls). Large beta, one loop, CHECKED: F - S_min was negative for every non-abelian Y tried; climbing on (F - S_min)/S_min(beta = 1) stopped at -.793 in 3D and -.525 in 4D (still creeping up). Middle beta, 3D, random Y: F/S_min = .07 to .08 at beta = 1, .36 at 2.
- U(1): true (known correlation inequalities). Real adjoint scalars should break it at large size (not computed).
**Classical cost of a surface flux (PROVED, every abelian surface field with flux at most A per unit area on the surface, box of side 1, A >= 1).** Cut the 3-dimensional surface into cells of side A^(-1/2). In each cell the abelian field has a gauge with |a| <= C sqrt(A). Choose a unit section of the S^3 bundle of L + L^-1 on vertices, then edges, faces, 3-cells. Nothing obstructs this, since pi_0, pi_1, pi_2 of S^3 vanish, and by compactness the Lipschitz constant stays C sqrt(A). This is an SU(2) gauge g on the surface with |a^g| <= C sqrt(A). Extend a^g into the box constant along the normal, times a cut-off of width A^(-1/2). Curvature is O(A) in volume O(A^(-1/2)). On the lattice g acts on surface sites only and Z(Y), S_min(Y) are unchanged. So **S_min <= C beta A^{3/2} for every L >= sqrt(A)**. For U(1) the gauge g doesn't exist.
**So (CL) gives line 2: F_L(A) <= C beta A^{3/2}, less than A^2.**
**CHECKED, constant field, whole F(t)** (flux.c: integral of <dS/dt>; entries F/(beta t^2/2)):
| t | SU(2), beta 2.5: L = 4, 6 | SU(2), beta 5: L = 4, 6 | U(1), beta 5: L = 4, 6 |
|---|---|---|---|
| 2 | .79, .67 | .90, .84 | .99, .97 |
| 8 | .76, .66 | .87, .84 | .96, .96 |
| 16 | .66, .62 | .77, .78 | .90, .95 |
| 24 | .56, .56 | .63, .69 | .74, .93 |
At beta = 5 and fixed t the SU(2) cost falls below t^2 at both sizes alike, while the U(1) cost goes back to t^2 as L grows. F_4(t) <= 16 F_2(t/4) at every t up to 24, so (PIN) held at finite twist for this field. Limits: one field; runs start from the abelian field; for SU(2) a far start gave the same slope at t = 16 and 24; for U(1) at t = 24, L = 6 it gave a lower one (72.7 against 107.3), so U(1) at large t is a metastable state (monopoles), not equilibrium.

## 2. What would follow (CONDITIONAL)
M_n = largest stiffness at size n as in the cousin note, M* = inf M_n. Assume (PIN) at finite t, (CL), and (CLOSE): if cutting hardly changes K then it hardly changes F(t) at any t. For spins (CLOSE) has an explicit form (Li, Prop. 3.3); for links nothing is known. Then M* A^2/2 <= C beta A^{3/2} for every A, so M* = 0: at every beta there are boxes with arbitrarily small stiffness under abelian walls.

## 3. Line 3
**First step towards confinement.** Container D x T, D a square of side N in the 12 plane, T a 2-torus of side N in the 34 directions, surface links (boundary of D) x T pinned. Abelian fields with total flux phi through D run from 0 to pi, and at phi = pi the holonomy around D is -1: exactly the insertion of a centre vortex. In the spin proof the turn by pi across a ring plays this part. By (PIN) at finite t, N = mn: F_N(pi) <= (pi^2/2) M_n + o(1). This uses (PIN) also for D x T with T periodic, a separate assumption; for T of other size the bound has a factor |T|/N^2.
**Why that is not the area law.**
- Real walls are not cold. For spins cold walls are the worst ones (Li, Lemma 2.1). **For links that is false (exact example, referee):** a flat wall with holonomy i s3 around a cycle of T makes (Z^+ - Z^-)/(Z^+ + Z^-) larger than cold walls do. 3D, D of side 2, T one link, beta = 3: .670 against .404. At large beta it is by a factor of order beta in Z^-/Z^+, because the wall fixes the colour direction of the flux. A bound for typical walls is missing.
- The known criterion (Mack and Petkova 1979-82, Tomboulis and Yaffe, Borgs and Seiler; quoted from arXiv 0803.3019, originals not read) wants the vortex cost per unit area of T to fall exponentially in the area of D, for T much larger than D. Stiffness going to 0 gives only o(1/|D|). In the spin proof smallness at one scale multiplies over disjoint annuli. For links the vortex sheets are long and there is no such step.
**The neutral gap: no candidate.**
- In 2D O(3) neutral correlations are at most the square of the charged one, because a spin splits into two ferromagnets. For links the components carry minus signs and gauge changes mix them. Dot reached the same break from the O(4) side (STATUS-DOT, 08:25 UTC).
- The decoupled singlet shows that flux statements can't give a gap of the full Hamiltonian unless the argument says that links generate every state. It does not rule out a flux argument for gauge-invariant functions of links. We have no such argument, and no proof that there can't be one.
- Small stiffness for abelian walls is about a few smooth walls. Mixing needs all walls, and the every-wall version is not available: a checkerboard wall orders along its layer from beta about 2.7 (our numerics, Dec 31).

## 4. The second 2D proof, and the one object that is missing (READ)
Note by the "NLSM community", o3decay.tex in R. Bauerschmidt's repository bauerscr/nlsm @49ab29b, cited by Li as [11]. Unrefereed. We read sections 1 and 2 in full and the start of section 3.
- It uses **no positivity of currents, no Ginibre, no FKG** for the stiffness. Its stiffness h_R is the largest curvature over **all** boundary pins, not only those in a plane.
- Line 1 is then an exact identity: curvature of the big square = mean curvature of the cells - variance of the conditional current. So h_{LR} <= h_R <= beta in three lines, for every n.
- Line 2 is a strict drop: two products of rotations about two axes have the same mean effect on the twist and opposite mean angular velocity. Subtracting them forces h_R - h_{LR} >= c min(h_R, 1) for L large. Commuting rotations give 0.
- So the sup over all pins does for free what (PIN) tries to do with abelian walls only.
**Why it stops for links.** The twist of a spin bond is a constant matrix A in one global frame, and the same A is handed to every cell after cutting. That is the only thing the identity needs. For links:
 (a) a twist put into plaquettes in the frames of their own base points is useless: the gauge freedom at inner sites is integrated, so all covariances between different base points vanish and only the local contact term is left. No collective loss, no running (a few lines; not refereed);
 (b) a twist of the walls Y_l -> exp(t v_l) Y_l makes sense, and the exact identity holds for it, but there is no norm N(Y, v) known for which the inner walls of a cut can carry the variation on without raising the total. For rough inner walls the covariant extension costs more: the frame cost again.
**So the missing object, stated once (OPEN):** a gauge covariant norm N on variations of walls with E[ min over extensions of sum_cells N(cell walls, v) ] <= N(Y, v) for the true law of the inner walls. With it line 1 holds for all walls by the identity, and non-commuting wall variations could be tried for line 2. For spins N is the integral of |A|^2. Taking the free energy's own second derivative as N makes it true and empty.

## 5. Integer currents for links with abelian walls?
Li's line 1 needs P(t) = E exp(itJ) with J an integer current of a positive law. Write a link as (cos x e^{i p}, sin x e^{i q}). At fixed x a plaquette is a sum of 8 cosines of the phases.
- Side 2: every free plaquette is U_i W_ij U_j* with W_ij abelian, so it is cos x_i cos x_j cos(p_i - p_j + th) + sin x_i sin x_j cos(q_i - q_j +- th). Both signs are positive, so there are two positive integer currents. Side 2 is an O(4) spin model.
- As soon as a plaquette has three free links, half of its six mixed terms carry a minus sign. Currents still exist, with signed weights, and no probability. That is where the method stops. What survives it must be found elsewhere.

## 6. What we suggest
1. Keep (PIN) and (CL) for side 3 and side 4 into side 2 as finite statements, low priority.
2. Put the effort on section 4's norm: either find N, or show by an example in a box of side 4 that none exists that is local in the walls. Either answer is worth more than more range in beta.
3. For the gap the missing object is still one that sees neutral states at the physical scale.

## 7. Dot's three breaks and our lines
| Dot (feb7db3, O(4) route of OpenAI) | here |
|---|---|
| the twisting term 2 s.(a x b) in the Hessian is not controlled by |a - b|^2 | the frame cost in lines 1 and 2 |
| no common colour direction once holonomies don't commute | the counterexamples to line 1; section 4 (b) |
| a 2D log sum becomes a power in 4D | our L^2 growth of the frame cost; no counterpart in Li, which sums no bands |
