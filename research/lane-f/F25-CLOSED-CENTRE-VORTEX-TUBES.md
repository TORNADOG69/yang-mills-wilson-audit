# F25. Closed centre-vortex tubes in the coarse output: removed exactly by a sign flip, and exponentially rare where the output around them is good
Lane F, Dec 30 2026. Continues F22 to F24. Labels: V proved, C conditional or sketch, OPEN. **Not a gap proof.**
Setting: original Wilson measure, SU(2), d = 4, beta >= 1, 0 < kappa <= 1, one blocking step, L odd; either F21's random-tag map or F24's face-averaged map. rho = output density.
F23 could not treat a closed tube of plaquettes with V_p near -1: good outside, holonomy -1 around it, so no filling is good.

## 1. The flip is exact and local (V)
Let T be any set of coarse links, V^T the output with V_e replaced by -V_e for e in T, and P = dT the set of coarse plaquettes with an odd number of links in T. (T is a 3-dimensional sheet in the dual picture, P its closed boundary surface.)
**Lemma 1.** rho(V^T) = int over fine fields of the same weight as for rho(V), except that Sc U_q is replaced by -Sc U_q for the L^2 fine plaquettes q at the corner of each coarse plaquette p in P.
*Proof.* Multiply by -1 every fine link that crosses the face of a coarse link e in T. Haar measure is unchanged. Each path of e contains exactly one such link, so its product (and the averaged Q_e) changes sign together with V_e: kernels are unchanged.
A fine plaquette inside a cell contains no crossing link. One across a single face contains two of that face: no sign. One at a corner contains one crossing link of each of the four faces of a coarse plaquette p: sign -1 exactly when p is in P. []
So although T is large, V and V^T differ in weight only through fine plaquettes AT the tube. The ratio rho(V)/rho(V^T) sees the sheet T only through P. In particular rho(V^T) = rho(V) if dT is empty, also for a T that winds around the torus.

## 2. The weight of a tube (V)
**Theorem 1.** There are C, c, a such that the following holds with R = (C L^a/kappa) log(2 L beta/kappa), for any size and shape of P, torus with at least 4 cells per side. Assume
  (H') beta L^2 R^4 delta^2 + R^4 L^4 log(2 L beta/kappa) <= c kappa beta L^(-a).
Let V^T satisfy |V^T_p - 1| <= delta for all coarse plaquettes within R + 1 cells of P (that is, V is good near P except that V_p is within delta of -1 on P). Nothing is assumed elsewhere. Then
  **rho(V) <= exp(-c kappa beta L^(-a) |P|) rho(V^T).**
*Proof.* As F23 Theorem 1, with D_0 the set of all cells touching P (any shape, not necessarily connected), |D_0| <= C|P|.
By Lemma 1 write both densities over the same V: rho(V) with the terms X, rho(V^T) with terms X' that differ from X only at the corners in P, which lie in X_(D_0). Held terms and shell terms Y(r) are the same.
*Least action.* For every fine field, |V_p - 1| >= 1 on P forces b := inf X(0) >= c kappa beta L^(-a)|P| (sum form of F20 Lemma 1; each term serves at most C plaquettes).
*Stopping radius.* Let r* be the least r < R with X(r) >= 8 K_1 Y(r). If there were none, X(R) > (1 + 1/(8K_1))^R b. But X(R) <= C beta L^4 |D_R| <= C beta L^4 R^4 |P|, so X(R)/b <= (C L^a R^4)/kappa, which contradicts the choice of R. **This ratio does not contain |P|, so R does not grow with the tube.**
*Upper bound.* On {r* = r}, X(r) >= X(r)/2 + b/4 + 2 K_1 Y(r), so the inside integral is at most e^(-b/4 - 2K_1 Y(r)).
*Lower bound for V^T.* Undo the flip and use F22 Lemmas 1 and 2 with the output V^T and the flipped held links (their shell term equals Y(r), because no plaquette of P has both ends in the shell): inside integral >= exp(-2 K_1 Y(r) - C beta L^2 E_(V^T)(D_r) - C L^4 |D_r| log(2 L beta/kappa)). Here E is at most C R^4 |P| delta^2 and |D_r| <= C R^4 |P|, so by (H') the last two terms are at most b/8.
Sum over r < R; the factor R is absorbed. []
No local repair and no good filling of the original V is needed: V^T is the comparison field.

**Corollary (given the field up to sign, vortices are dilute).** Fix the output up to signs of its links, [V], with |V_p - 1| <= delta or |V_p + 1| <= delta for every coarse plaquette. Let P(V) be the set of plaquettes near -1, cut into components, two plaquettes being joined when at most 2R + 2 cells apart. P(V) is a closed surface: by the Bianchi identity each coarse 3-cube contains an even number of its plaquettes if 6 delta < 2, and these lie in one component. Let gamma be a component that bounds (gamma = dT for some T; true if it lies in a cube).
Under the output law conditioned on [V], P(gamma is a component) <= exp(-c kappa beta L^(-a)|gamma|), and the probability that some bounding component of size >= n meets a given cell is at most exp(-c kappa beta L^(-a) n / 2).
*Proof.* V -> V^T with gamma = dT is injective for fixed gamma (choose one T for each gamma), keeps [V], and V^T is good within R + 1 of gamma. Apply Theorem 1. The number of such components of size m near a cell is at most (C R^4)^m, absorbed by (H'). []
So conditioned on such a [V], the signs form a Z2 gauge field whose weights depend only on the closed set P (nonlocally), and its bounding vortices are dilute. No perimeter law is claimed: if [V] forces a winding class, some component never bounds.
**Scope.** Goodness is needed near all of gamma. For very large gamma typical outputs violate it somewhere, so this is a statement given good surroundings, not about all large vortices.

## 3. Tubes with other holonomy (C, sketch)
If V is good around a tube but the holonomy around it is some g in SU(2) not near 1 or -1, no flip helps. One compares with a V' in which the flux is spread over a tube of n cells radius: curvature about |g - 1|/n^2 per plaquette, energy beta |g-1|^2/n^2 per unit area, against a gain of order kappa beta delta'^2 L^(-a) per bad plaquette.
The comparison also costs F22's L^2 factor and the entropy term L^4 (n + R)^4 log. With n a power of L/(kappa delta') and beta large enough the gain wins, so such tubes should be suppressed if the output is good out to distance n + R. The construction of V' for an arbitrary surface is not written out. General dense bad clusters (no good shell) stay OPEN.

## 4. Does anything beyond U(1) enter here?
**No (V for sections 1 and 2).** U(1) contains -1, and every line above holds for it, including its massless phase. Suppression of vortices at a fixed scale is a weak-coupling fact, not a source of mass.
**What would enter (C).** In a confining theory one expects the opposite at large scale: tubes of thickness l stop being suppressed. Measure this by a quantity that does not depend on a blocking map: the free energy F(l) = -log(Z_twist/Z) of a centre twist in a box of side l ('t Hooft).
- Classically F(l) is independent of l in d = 4 and of order beta. In U(1) at weak coupling it should stay of order beta. In SU(2) it should fall in proportion to the running coupling beta - (11/(3 pi^2)) log l and go to 0 beyond the physical scale.
- **So the missing input is an upper bound on F(l) that falls below the classical value and tends to 0.** An upper bound needs a lower bound on Z_twist/Z. The growth of the correction with log l is where SU(2) differs from U(1); a shift of order 1 occurs in compact U(1) too.
- Even with that, a gap follows only under extra hypotheses (M157, M158; Neon's Theorem 4): an area law can coexist with a massless sector.
**The blocked weight f = -log(rho(V)/rho(V^T))/|P| is not a good substitute (N, referee's exact quadratic calculation, one step).** All path products of these maps start with a common trunk at the centre, and that trunk is soft: the classical stiffness of the output at the highest coarse momentum falls with L for links in direction 1 (.470, .238, .157, .117 at L = 3, 5, 7, 9 for the face average; .354, .207, .146, .113 for one fixed path), while for direction 4 it stays at 2.45 to 2.93.
So f can fall with scale in U(1) as well, for a trivial reason. My first version claimed that it does not; that was wrong.
**Consequence for F21 to F24:** the theorems are unaffected, but these maps are poor renormalisation maps when L is large or steps are nested. A map that smears evenly around the centre is needed before the coarse stiffness means anything (Dot's text reports no such loss for the native map).

## Referee note
One fresh pass, Dec 30: Lemma 1 (checked numerically for SU(2), d = 3), Theorem 1 and the corollary upheld; the remark on winding, "any size" and the classical scaling claim were wrong and are corrected above.
