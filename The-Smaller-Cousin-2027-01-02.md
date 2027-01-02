# The smaller cousin: what carries 2D O(3) through the middle, and the first line that breaks for SU(2)
(Jan 2) **There is no gap proof here.** PROVED / CHECKED (numbers) / READ (an unrefereed paper, read) / GUESS. Two rounds with hostile referees, fixes applied.

**Result in short.**
1. The cousin we picked, the rotation-neutral gap of the 2D O(3) model at every coupling, is **already claimed** (READ, unrefereed). So it is a worked example for us, not a target.
2. The shortest of those proofs (R. Li, arXiv 2612.44513) has a mechanism that fits in three lines. We tried to carry each line to SU(2) links in 4D.
3. **Line 1 fails in the form the proof uses it (PROVED, exact example, section 3).** "Freezing more of the field can only make a box stiffer", for every pattern of bond strengths, is true for U(1) links (known inequality), claimed for spins (READ, and a short argument agrees), and false for SU(2) links. Equal strengths alone do not save it either. What survives every test so far is the version where whole closed cube walls are frozen, at equal strengths (CHECKED, section 4). No proof is known to us.
4. So the new target is one inequality, (PIN), section 5. It is not the gap: two more lines are missing after it.

## 1. What is already known about the cousins
- Block-by-block SU(2) in 4D: solved in 1985 (Ito, PRL 55, 558; Mueller-Schiemann, CMP 97). The theorem also covers U(1), which has a massless phase on the real 4D lattice. So that proof can't be carried over as it stands. The step that fails is bond moving: it gives Z_lattice <= Z_moved and nothing for a mass. What does tell the groups apart there is the speed: the coupling beta drops by about 1 per doubling for SU(2) (true 4D value .2575), and by 0 up to exponentially small terms for U(1) (CHECKED).
- 2D O(3): decay of the spin correlation at every coupling is claimed in several 2026 papers; one theorem (OpenAI, n >= 3) has a Lean proof in its repository, which we did not build. Neutral quantities: |Cov(P,Q)| <= C G^2 for even P, Q, with G the largest spin correlation between the supports (OpenAI, particle pole paper, Prop. 4.1, READ). With the decay theorem this gives the neutral gap. It uses that an O(3) spin is an XY spin plus an Ising spin, both ferromagnetic. We know of no such splitting for links.
- None of these papers does anything special at medium coupling. Each has one statement that holds at every coupling and makes a cost go to zero with size.

## 2. The mechanism in the cousin (READ, in our words; credit to Li)
Pin the boundary spins of a box of side L to directions in the 1-2 plane with slowly varying angle t f, |grad f| <= 1/L. Let P(t) = Z(t)/Z(0), and stiffness K = -P''(0). M_n = the largest K over all such f and all bond strengths in [0, beta], in a box of side n.
1. **Freezing stiffens.** For B inside T: 0 <= K_B <= K_T, and 0 <= P_B(t) - P_T(t) <= |t| e^{t^2 D} sqrt(K_T - K_B), D = sum b_e (grad f)^2 (his Prop. 3.3, any finite graph, any strengths >= 0). The proof: given the third components, the spins are an XY model; P(t) = E exp(i t J(f)) with J an integer current; the sum and the difference of two independent currents, one for B and one for T, are conditionally independent copies (after Tokushige); and the third components can be ordered (Griffiths-Ginibre and FKG). So line 1 stands on a positive current representation. SU(2) links have none that we know.
   Order of limits: fix A and n. Take the worst field for the box of side mn, let m -> infinity, then take the infimum over n, then let A -> infinity.
2. **Twist can be undone cheaply.** -log P(A) <= C beta A for 1 <= A <= L (Lemma 3.5). The spins are turned by half-turns that carry e3 to the boundary value, all equal beyond a strip of width L/A, and then Jensen. So M* A^2/2 <= C beta A for every A, hence M* = 0.
3. **Floppy means decorrelated.** In an annulus with boundary spins +e1, P(crossing by a Wolff cluster) = 1 - P(pi) = 2 P(J odd) <= 2K, at most 16 M_n. Boundary +e1 is the worst boundary, disjoint annuli multiply, and a path count gives decay (Lemmas 2.1, 3.1, 3.2, 3.4).
His theorem: for every beta there are constants c, C depending on beta with 0 <= <s_x.s_y> <= C e^{-c|x-y|}, for every finite subgraph with free boundary, every N >= 3 and all strengths in [0, beta]. It is a lattice statement at each fixed beta, not uniform in the spacing, and says nothing about neutral states.
In two plain sentences: a twist of the field can always leak away into the third direction, so a large box can't stay stiff. Once it isn't stiff, distant spins no longer know about each other.
For O(2) line 2 fails (no third direction), as it must.

**Seen in numbers (CHECKED).** z(L) = 2 log Z(L/2 x L) - log Z(L x L) for 2D O(3), and for its twin at theta = pi (the same runs, weighted with (-1)^Q, geometric charge). Twin's expected end value: 1.416 (SU(2) level one, computed from its torus partition function).
| beta | z(4), twin | z(8), twin | z(16), twin |
|---|---|---|---|
| 2.0 | 3.23, 3.23 | 2.84, 2.84 | 2.64, 2.64 |
| 1.5 | 2.84, 2.84 | 2.32, 2.36 | 1.91, 2.08 |
| 1.2 | 2.45, 2.49 | 1.63, 1.97 | .70, 1.8(3) |
| 1.0 | 2.05, 2.20 | .93, 1.73 | .14, no signal |

At L = 32 (errors .06): beta = 1.5: 1.40, twin 1.9(2); 1.6: 1.87, 2.10; 1.8: 2.30, 2.33.

The two fall together until z is about 2.3 and only then part: one goes to 0, the other slows down above 1.4. So nothing measured at small size, and no drop per doubling at weak coupling, can tell them apart. This is the picture already found by Boegli, Niedermayer, Pepe and Wiese (2012, step scaling with theta); our numbers only repeat it with a neutral quantity.

**A correction to our own test list.** For SU(2) in 4D at theta = pi we wrote that only the positive weight is missing. In 2D the twin also exists with a positive weight: spin-1/2 Heisenberg ladders with an odd number of legs are gapless, and with an even number gapped (known; quantum Monte Carlo has no sign problem there; the positive weight is that of the world-line form). So "positive weight, local, reflection positive" is not by itself what makes a gap. What those ladders lack is a classical integral over the group in which a local rotation is a change of variables. We know no such positive version of the 4D twin.

## 3. Line 1 for links: an exact counterexample (PROVED)
Setting. Pin some links to exp(i s3 t a_l); stiffness K = -(d/dt)^2 log Z at t = 0. Claim to test: for any plaquette strengths b_p >= 0, pinning further links to abelian values cannot lower K.
**Example.** Two free links U, V, and two plaquettes of strength b > 0:
 Z(x) = int dU dV exp( (b/2) tr(U X V* X*) + (b/2) tr(U V*) ), X = exp(i s3 x).
This is the smallest case (a ring of two long links) of a tube with flux x through both ends. Two plaquettes of a cubic box cannot share two links, so the lattice version is a 1x1 column with A side plaquettes of strength b, strength 0 elsewhere, and free links inside:
 **Z(x) = sum_n l_n^A (sin nx/sin x)^2, l_n = 2 I_n(b)/b, K = (2/3) sum l_n^A n^2 (n^2-1) / sum l_n^A n^2 > 0.**
It sits in a box of side 3 with the whole surface pinned: the central column, A = 12. Pinning one vertical chain of the column, or all inner walls, makes K = 0. The formula below is the case A = 2. Pin U = V = 1 there: Z becomes e^{2b} for every x, so K = 0. With U, V free:
 **Z(x) = int_0^1 du h(2b sqrt(1 - u sin^2 x)), h(z) = 2 I_1(z)/z, and K = b I_2(2b)/I_1(2b) > 0.**
Proof. Put C = V X V* X*. Integrating U gives h(b |1 + C|), and (1/2) tr C = 1 - 2 u sin^2 x with u = |V_12|^2, which is uniform on [0,1] under Haar measure. Hence |1 + C| = 2 sqrt(1 - u sin^2 x). h is increasing, so Z decreases in x; expand to second order with mean u = 1/2 and h'(z)/h(z) = I_2(z)/I_1(z). QED. (toy.py: formula, integral and direct sampling agree.)
For U(1) the same Z does not depend on x, so K = 0 both ways.
**What it teaches.** Flux has a direction in colour space, and the free links have to carry it along. A frozen link fixes that direction for free, a fluctuating link pays for it. Spins have one common frame, so they never pay. An argument made of correlation inequalities for arbitrary positive couplings can't prove line 1 for links.
**Equal strengths alone are not enough either (found by the referee).**
- PROVED: one 3D cube, all six plaquettes of strength b, top and bottom rings pinned with flux x. With the four vertical links free, K = 2b + (the tube value with A = 4). Pin one vertical link and K = 2b. At b = 2: 4.260 against 4.
- One-loop calculation, not confirmed by simulation: whole surface pinned, side 3, equal strengths, large beta. Pinning one extra straight path of 3 links lowers K for some surface field, by .0052 in 3D and .0016 in 4D.
So a proof has to use equal strengths and that whole closed cube walls are pinned. It cannot go link by link.

## 4. Equal strengths: freezing did stiffen in every box we computed (CHECKED)
4D box of side L, all links on its surface pinned to a constant abelian field of total flux t (1/L^2 per plaquette), face plaquettes shared between neighbouring boxes. K/beta = 1 exactly for L = 1, and also when every link is pinned. If L = 4 is cut into boxes of side 2 with their surfaces pinned, K is the L = 2 value. So (PIN) for this field says that each column falls.
Values of K/beta:

| beta | SU(2) L = 2 | L = 3 | L = 4 | U(1) L = 2 | L = 3 | L = 4 |
|---|---|---|---|---|---|---|
| 0.5 | 0.782(1) | 0.564(1) | 0.441(1) | 0.890(1) | 0.642(2) | 0.472(5) |
| 1 | 0.869(1) | 0.625(1) | 0.474(2) | 0.958(1) | 0.899(3) | 0.858(10) |
| 1.5 | 0.915(1) | 0.755(2) | 0.589(4) | 0.974(1) | 0.942(4) | 0.942(14) |
| 2 | 0.937(1) | 0.826(3) | 0.725(5) | 0.980(1) | 0.967(3) | 0.921(13) |
| 2.5 | 0.949(1) | 0.863(3) | 0.786(5) | 0.986(1) | 0.961(3) | 0.953(15) |
| 3 | 0.958(1) | 0.885(3) | 0.831(6) | 0.989(1) | 0.975(3) | 0.962(14) |
| 4 | 0.969(1) | 0.917(3) | 0.867(6) | 0.991(1) | 0.990(4) | 0.995(14) |
| 6 | 0.980(1) | 0.946(4) | 0.915(6) | 0.993(1) | 0.982(3) | 0.956(15) |
| 10 | 0.987(1) | 0.964(4) | 0.944(6) | 0.996(1) | 0.993(4) | 1.009(14) |

- The loss beta - K tends to a constant as beta grows, which is what one loop gives: .1233, .3200, .4833 at L = 2, 3, 4 for SU(2) (referee's exact one-loop values; the table agrees within its errors). A quarter to a third of it is the neutral part, which U(1) has as well and which is not running. These boxes are too small to compare with the .2575 per doubling of the true running.
- At finite twist t = 1.5 as well (4D, L = 2, referee's own code): -2 log P/(t^2 beta) = .858 and .925 at beta = 1, 2, against .988 with everything pinned.
- All pinned fields at once, not only the constant one: largest ratio K/K_all pinned over every abelian surface field, uniform strength: 1.0005 (3D, L = 2, beta = 2), 1.0008 (3D, L = 3, beta = 3), 1.0020, 1.0020, 1.0025 (4D, L = 2, beta = 1, 2.3, 4). The value 1 is automatic here too (fields seen only by face plaquettes). In the remaining fields, face term removed, the largest ratio is .33 and .65 (3D, L = 2, beta = 1, 2), .72 (3D, L = 3, beta = 3), .51, .79, .88 (4D, L = 2, beta = 1, 2.3, 4).
- **Box of side 4 cut into side-2 boxes with frozen walls, every abelian surface field at once, and the best abelian wall values for each field** (mat.c with a seed argument, cut.py; top field found with one run, measured with an independent one). Largest ratio K/K_cut is 1.000 in every case, but that is automatic: 40 of the 95 fields in 3D and 592 of the 1025 in 4D have flux only on face plaquettes at corners and edges, and for those K = K_cut = K_classical exactly. The test is in the other 55 and 433 fields, after taking away the face term that both sides share. There the largest ratio (free part of K)/(free part of K_cut) is .65, .62, .834, .958 in 3D (beta = .5, 1, 2, 4) and .653, .953 in 4D (beta = 1, 2.2). So (PIN) held with room to spare, also at the crossover.
- One loop, large beta, every surface field at once (referee): 3D, side 4 cut into side-2 cubes: K falls by at least .10 for every field. 4D, side 4 cut into side 2: only 5 random fields and the constant one were tried, all fall.
Limits: small boxes only, one seed, lattice sizes far below physical size at large beta.

## 4a. Two dimensions: proved against the fully frozen box, and why the proof stops there
In d = 2 a box of area A with pinned surface of holonomy x has Z_A(x) = (f * ... * f)(x), A convolutions of f = exp(b (1/2) tr U).
**Statement (PROVED, a few lines; the lemma is the sup version of the Stam inequality for Fisher information; no novelty claimed).** K_A <= b/A. This is (PIN) for the cut into single plaquettes.
Proof. Let S(f) = sup over y of -(1/3) Lap log f(y) for a positive class function f (twice differentiable; v runs over s1, s2, s3, normalised so that (1/2) tr e^{isv} = cos s). In (f*g)(x) = int f(y) g(y^-1 x) dy move x to e^{isv} x and y to e^{isav} y, with Haar measure unchanged. The log of the integrand has second derivative a^2 d_v^2 log f(y) + (1-a)^2 d_w^2 log g(y^-1 x), with w = y^-1 v y, a unit vector. Dropping the variance, which has the good sign, and summing over an orthonormal set of v: S(f*g) <= a^2 S(f) + (1-a)^2 S(g), and the best a gives S(f)S(g)/(S(f)+S(g)). For one plaquette S = b, so S <= b/A, and K_A = -(1/3) Lap log Z_A(1) <= S. QED.
For other cuts: 1/K_{A+B} >= 1/K_A + 1/K_B held for all A, B <= 20 and eleven values of b from .1 to 40 (CHECKED, twod.py, smallest ratio 1.018). It would follow if -Lap log Z_A were largest at the identity, which the numbers also show for b <= 15, not proved.
**The first step in every dimension (PROVED).** A box of side 2, any d >= 2, any plaquette strengths b_p >= 0, any compact matrix group G with real part of the normalised trace in the action, surface pinned to values exp(i t X a_l) with one fixed X (hermitian, scaled so that (1/N) tr X^2 = 1, exp(isX) in G, G unitary): K <= K_cl, the smallest classical value sum_p b_p (da)_p^2 over all extensions a. With equal strengths and M_n as in section 5 this gives M_2 <= 2^(d-4) M_1, so M_2 <= M_1 for d <= 4. Also: cut any box into side-2 boxes with walls pinned to abelian values (wall plaquettes shared with weight 1/2^k). Then its stiffness is at most what it becomes when the remaining links are frozen too, to any abelian values. This says nothing about pinning only some of the links.
Proof. The only free links are the 2d links U_i from the centre to the middle of a face. A free plaquette contains exactly two of them and reads Re tr(U_i W_ij U_j*), with W_ij = exp(i t X theta_ij) on the surface. Put U_i -> U_i exp(i t X a_i). This keeps Haar measure, and since everything that the new factor meets commutes with X it only changes theta_ij to theta_ij + a_i - a_j. So K = E[S''] - Var(S') for the shifted action, and E[S''] = sum_p b_p (da)_p^2 E[(1/N) Re tr(U_i X^2 U_j*)], where each expectation is at most (1/N) tr X^2, its value at U = 1. Choose the best a. QED. The same line gives Z(t)/Z(0) >= exp(-K_cl t^2/2) at every t for SU(2).
What the proof uses is that in every free plaquette the pinned links form one connected piece, so one frame serves the whole plaquette. In the single cube of section 3 (two pinned rings, four free links) each side plaquette has two separate pinned pieces, and the statement fails there.
**Side 3 and beyond.** Shifting only the links that end on the surface gives, for any side L and d >= 2 (PROVED for SU(2), equal strengths), K <= (face term) + min sum_p b <(1/2) tr U_p> (da)_p^2, over abelian extensions that are flat on the inner box. This is below the classical value when I_2(z)/I_1(z) <= rho, z = 2(d-1)b: at side 3 for b <= 1.22 in 3D (rho = 5/7) and b <= .55 in 4D (rho = 3/5; rho computed in floating point).
Links between inner sites can be shifted as well, in frames carried from the surface through one free link. Two shifts a_i, a_j seen in frames that differ by a rotation phi then cost -(8/3) a_i a_j sin^2(phi/2) more than in the abelian case (leading order). At side 3 this cost is paid by <(1/2) tr U_p> < 1, without using the variance: the worst field has (free part of E[S''])/(classical) = .63, .76, .82, .914 in 3D at b = 2, 3, 4, 8 and .79, .89 in 4D at b = 2.2, 4 (CHECKED). So K <= K_cl at side 3 is one inequality between averages away from a proof at all b. For large boxes the frames travel far and we expect the variance to be needed.

## 5. The one inequality, and what is still missing after it
**(PIN), GUESS.** SU(2), Wilson action with equal strengths, d = 4. Cut a box into equal cubes. For every abelian surface field, pinning the inner surfaces as well, to any abelian values that extend it, does not lower the stiffness. If M_n is defined with fields given on the whole box (flux at most 1/n^2 on every plaquette, inside too) and then read off on the surface, (PIN) gives M_{mn} <= M_n in d = 4, because m^4 boxes each cost at most m^{-4} M_n.
Tests:
- U(1): true, and it should be. At weak coupling it settles at a positive value. So (PIN) alone is not a gap.
- 5D SU(2): expected true as well. Four dimensions enter in line 1's second half: the error there contains exp(c A^2 L^(d-4)), with c of order beta, which stays bounded as the box grows only for d = 4 (d = 2 for spins).
- SU(2) with enough massless adjoint matter (23 real scalars are enough): the coupling then gets weaker with distance, so the stiffness rises with size at weak coupling, and (PIN) should fail if the matter is set to zero on pinned walls. Real scalars keep the weight positive. So positivity can't prove (PIN). A proof has to contain the count 12 - 1 (gluon spin term against its charge term, 11/3 = 4 - 1/3).
- SU(2) times a massless singlet: lines 1 and 2 would both pass. So line 3 has to use that there is nothing but links.
**Line 2 for links, GUESS and one dead method.** By counting powers a smooth SU(2) field can unwind a surface flux A in a layer of width L/sqrt(A), at cost about beta A^{3/2}, less than A^2; compact U(1) can't at fixed A as L grows, because magnetic charge is in the way. But the spin proof (shift the variables, then Jensen) fails: the shift a ~ 1/L is rotated by the rough field, so at weak coupling the average cost is about a^2 per plaquette, L^4 a^2 ~ L^2 in total, and grows with the box. In the exact answer the variance cancels this, and Jensen drops the variance. (Power counting, not a proof.) Shifting only the outermost layer gives K <= C beta L (section 4a), still growing. A bound K <= C beta for all L is not known to us without (PIN).
**Line 3 for links: no candidate.** Clusters of sites have no counterpart.
**Weakest link now: (PIN).** It is the nonperturbative form of "antiscreening at every scale", and it can be tested in finite boxes.

## 6. Credit and limits
Section 3's lattice placement, the equal-strength failures, the one-loop numbers and the side-3 results are the referees'. Li (arXiv 2612.44513v1, 8 pages, unrefereed; the author says an AI model contributed substantially) was read in full on Jan 2. We went through Lemmas 2.1, 3.1, 3.2, 3.4, 3.5, 4.1, 4.2 and Prop. 3.3 step by step and found no error; the cited inputs (Campbell-Chayes, Ginibre, FKG, Graham-Grimmett, the Peierls count) were not re-derived. Pinned surfaces as a definition of the coupling: Luescher, Narayanan, Weisz, Wolff (1992), and for SU(2) with an abelian surface field Luescher, Sommer, Wolff, Weisz (1993). We claim no novelty for (PIN); we did not find it stated, after a short look only.
