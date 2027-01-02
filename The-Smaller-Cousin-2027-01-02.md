# The smaller cousin: what carries 2D O(3) through the middle, and the first line that breaks for SU(2)
(Jan 2) **There is no gap proof here.** PROVED / CHECKED (numbers) / READ (an unrefereed paper, read) / GUESS. One hostile referee, fixes applied.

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
1. **Freezing stiffens.** Pinning more spins in the 1-2 plane cannot lower K, and if it hardly changes K then it hardly changes P(t) at any t. So the best stiffness M_n settles to a limit M* >= 0, and a big box costs about exp(-M* A^2/2) for total twist A.
2. **Twist can be undone cheaply.** A twist A can be unwound through the third direction in a boundary strip of width L/A, at cost <= C beta A. That is less than A^2. So M* <= 2C beta/A for every A, hence M* = 0.
3. **Floppy means decorrelated.** Small stiffness means that clusters rarely cross a box.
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
- All pinned fields at once, not only the constant one: largest ratio K/K_all pinned over every abelian surface field, uniform strength: 1.0005 (3D, L = 2, beta = 2), 1.0008 (3D, L = 3, beta = 3), 1.0020, 1.0020, 1.0025 (4D, L = 2, beta = 1, 2.3, 4). The largest value is expected to read slightly above 1 when the true maximum is exactly 1, because it is the top of a noisy list; U(1), where the inequality is a theorem, reads 1.0027 in the same test.
- **Box of side 4 cut into side-2 boxes with frozen walls, every abelian surface field at once, and the best abelian wall values for each field** (mat.c with a seed argument, cut.py; top field found with one run, measured with an independent one). Largest ratio K/K_cut: 3D (95 fields), beta = .5, 1, 2, 4: 1.000, 1.000, 1.000, 1.000 (errors about .0003). 4D (1025 fields), beta = 1 and 2.2: 1.000, 1.000 (errors about .0005). Smallest: .24 to .70 in 3D, .34 and .71 in 4D. So (PIN) was not violated at strong coupling or at the crossover. The value 1 itself is reached by fields that the inner walls do not see.
- One loop, large beta, every surface field at once (referee): 3D, side 4 cut into side-2 cubes: K falls by at least .10 for every field. 4D, side 4 cut into side 2: only 5 random fields and the constant one were tried, all fall.
Limits: small boxes only, one seed, lattice sizes far below physical size at large beta.

## 4a. Two dimensions: proved against the fully frozen box, and why the proof stops there
In d = 2 a box of area A with pinned surface of holonomy x has Z_A(x) = (f * ... * f)(x), A convolutions of f = exp(b (1/2) tr U).
**Statement (PROVED, a few lines; the lemma is standard in spirit and we claim no novelty).** K_A <= b/A. This is (PIN) for the cut into single plaquettes.
Proof. Let S(f) = sup over y of -(1/3) Lap log f(y) for a positive class function f. In (f*g)(x) = int f(y) g(y^-1 x) dy move x to e^{s v} x and y to e^{s a v} y, with Haar measure unchanged. The log of the integrand has second derivative a^2 d_v^2 log f(y) + (1-a)^2 d_w^2 log g(y^-1 x), with w = y^-1 v y, a unit vector. Dropping the variance, which has the good sign, and summing over an orthonormal set of v: S(f*g) <= a^2 S(f) + (1-a)^2 S(g), and the best a gives S(f)S(g)/(S(f)+S(g)). For one plaquette S = b, so S <= b/A, and K_A = -(1/3) Lap log Z_A(1) <= S. QED.
For other cuts: 1/K_{A+B} >= 1/K_A + 1/K_B held for all A, B <= 20 and eleven values of b from .1 to 40 (CHECKED, twod.py, smallest ratio 1.018). It would follow if -Lap log Z_A were largest at the identity, which the numbers also show, not proved.
**The first step in every dimension (PROVED).** A box of side 2, any d >= 2, any plaquette strengths b_p >= 0, any compact matrix group G with real part of the normalised trace in the action, surface pinned to values exp(i t X a_l) with one fixed X: K <= K_cl, the smallest classical value sum_p b_p (da)_p^2 (X normalised) over all extensions a. So M_2 <= M_1, and cutting any box into side-2 boxes never beats freezing everything.
Proof. The only free links are the 2d links U_i from the centre to the middle of a face. A free plaquette contains exactly two of them and reads Re tr(U_i W_ij U_j*), with W_ij = exp(i t X theta_ij) on the surface. Put U_i -> U_i exp(i t X a_i). This keeps Haar measure, and since everything that the new factor meets commutes with X it only changes theta_ij to theta_ij + a_i - a_j. So K = E[S''] - Var(S') for the shifted action, and E[S''] = sum_p b_p (da)_p^2 E[(1/N) Re tr(U_i X^2 U_j*)], where each expectation is at most (1/N) tr X^2, its value at U = 1. Choose the best a. QED.
The point is that each free link ends on the surface, so its shift can be made in the surface's own fixed frame. From side 3 on there are links with no end on the surface. Carrying the frame to them along a path makes neighbouring plaquettes disagree by the holonomy of a loop, and that is the cost below.
**Where d >= 3 is different.** In 2D every plaquette can be given a link of its own, so the shift can be carried along a chain and its direction v only gets rotated. In d >= 3 a link sits in several plaquettes, each of which sees the shift rotated by a different amount. That mismatch costs (4/3) a_i a_j E sin^2(angle) per pair of links, and only the variance, which the proof drops, can pay for it.

## 5. The one inequality, and what is still missing after it
**(PIN), GUESS.** SU(2), Wilson action with equal strengths, d = 4. Cut a box into equal cubes. For every abelian surface field, pinning the inner surfaces as well, to any abelian values that extend it, does not lower the stiffness. If M_n is defined with fields given on the whole box (flux at most 1/n^2 on every plaquette, inside too) and then read off on the surface, (PIN) gives M_{mn} <= M_n in d = 4, because m^4 boxes each cost at most m^{-4} M_n.
Tests:
- U(1): true, and it should be. At weak coupling it settles at a positive value. So (PIN) alone is not a gap.
- 5D SU(2): expected true as well. Four dimensions enter in line 1's second half: the error there contains exp(c A^2 L^(d-4)), with c of order beta, which stays bounded as the box grows only for d = 4 (d = 2 for spins).
- SU(2) with enough massless adjoint matter (23 real scalars are enough): the coupling then gets weaker with distance, so the stiffness rises with size at weak coupling, and (PIN) should fail if the matter is set to zero on pinned walls. Real scalars keep the weight positive. So positivity can't prove (PIN). A proof has to contain the count 12 - 1 (gluon spin term against its charge term, 11/3 = 4 - 1/3).
- SU(2) times a massless singlet: lines 1 and 2 would both pass. So line 3 has to use that there is nothing but links.
**Line 2 for links, GUESS and one dead method.** By counting powers a smooth SU(2) field can unwind a surface flux A in a layer of width L/sqrt(A), at cost about beta A^{3/2}, less than A^2; compact U(1) can't at fixed A as L grows, because magnetic charge is in the way. But the spin proof (shift the variables, then Jensen) fails: the shift a ~ 1/L is rotated by the rough field, so at weak coupling the average cost is about a^2 per plaquette, L^4 a^2 ~ L^2 in total, and grows with the box. In the exact answer the variance cancels this, and Jensen drops the variance. (Power counting, not a proof.) Even a bound K <= C beta for all L is not known to us without (PIN).
**Line 3 for links: no candidate.** Clusters of sites have no counterpart.
**Weakest link now: (PIN).** It is the nonperturbative form of "antiscreening at every scale", and it can be tested in finite boxes.

## 6. Credit and limits
Section 3's lattice placement, the equal-strength failures and the one-loop numbers are the referee's. Li (arXiv 2612.44513) was read through a page-summarising tool, not in full text; section 2 may miss conditions. Pinned surfaces as a definition of the coupling: Luescher, Narayanan, Weisz, Wolff (1992), and for SU(2) with an abelian surface field Luescher, Sommer, Wolff, Weisz (1993). We claim no novelty for (PIN); we did not find it stated, after a short look only.
