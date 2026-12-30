# F28. The one-loop shift of the coarse stiffness: SU(2)'s log is there, F26's step hides it, and a smoothed step does not
Lane F, Dec 30 2026. Replaces the two earlier versions of this file. Labels: N numbers, V proved, D derivation at leading order without error bounds, C conjecture. Refereed once, corrections applied (three constants or claims fixed, nothing broken). Not a gap.
## 0. Result in short
At V = 1 (long waves), shift of beta for SU(2) = UNIVERSAL + PIN + O(k^2 L^p). The last term is NOT uniform in L (numbers suggest p about 1.3), so the long-wave limit comes first.
- UNIVERSAL is the one-loop vacuum polarisation at the scale of the wave. It falls like -(11/(3 pi^2)) log L (N: slopes .3816, .3790, .3771 at n = 10, 14, 18; fit with 1/n^2 terms: .3714; known value .37151). Only its log coefficient is universal; its constant depends on how the split is made.
- PIN comes from the blocking kernel alone. **For F26's step it grows linearly in L** (N, L = 3 to 13): about +.06 L at kappa = 20, +.16 L at kappa = 200, +.20 L at kappa = 5000. This explains the dependence on kappa that stopped the last version.
- The cause is the trunk, the first straight stretch of the tree paths next to a block centre, shared by a fraction of order 1 of all paths. Changing ONLY the order of the axes in the tree, so that the trunk points along an axis with no field strength, makes PIN constant for this wave: .3267, .3212, .3201, .3198 at L = 3, 5, 7, 9 (kappa = 20), .5138, .5116, .5112, .5110 (kappa = 200). This is a test of the cause, not a cure: any order has its trunk axis in 3 of the 6 planes.
- So at fixed kappa F26's effective action has tree-level vertices growing like L, and its coarse stiffness is not a usable running coupling for large L. At fixed L, or L much smaller than beta, nothing fails. U(1) does not see this.
- **A step that smooths first removes it** (N, for L = 3, 5, 7, one plane, two Bloch momenta; the total with flow was not computed densely): run the lattice gradient flow for time L^2/16, then take the straight line of L links between centres. PIN = .335, .311, .305 (kappa = 20) and .527, .481, .470 (kappa = 200) at L = 3, 5, 7.
## 1. What is computed
S_eff'' at V = 1 should be beta K_1 + C_1(L, kappa) + o(1) (C, part (a) below). C_1 is the second derivative of (1/2) log det of the second variation of the action at the classical minimiser, for a wave V = exp(eps cos(2 pi x_2/NC) T_3) on links in direction 1. The minimiser is abelian and odd in eps.
Tree gauge: no ghost term, flat measure at this order. Neutral fluctuations give the U(1) answer, the two charged ones the extra SU(2) part. "Shift of beta" = second derivative divided by the classical one.
Known value to compare with (C): the running of beta between scales 1 and L is -(11/(3 pi^2)) log L = -.3715 log L for SU(2). For U(1) no growth.
## 2. The split (exact linear algebra)
Let D be the second variation at the minimiser theta for the charged components, R the covariant derivative d_theta restricted to gauge functions vanishing at the block centres (exact null vectors of D at the exact minimiser; the code uses the linear minimiser, error of order eps^3, harmless). Then
log det(D in tree gauge) = log det(D + R R*) - 2 log det(R* R).
Proof: write a = (a_F, 0) + R w, with a_F the non-tree links. The Jacobian is |det R_T| = 1 (triangular with unitary entries), and integrating exp(-aDa/2 - |R* a|^2/2) both ways gives the identity. (V)
D + R R* = M + kappa W* W - B* B + Lambda, where M = plaquette part + d_theta d_theta^* (no pin), W = first variation of the pinned averages (one row per coarse link), B = the rows of d_theta^* at the centres, Lambda = the terms proportional to the force of the pin. R* R is the covariant Laplacian Lap with the centres removed. So
total = [log det M - 2 log det Lap] + PIN + LAMBDA, PIN = log det(J + U M^{-1} U*) + const - 2 log det((Lap^{-1}) at centres), U = (W, B), J = diag(1/kappa, -1).
LAMBDA is order k^2 smaller for long waves at fixed L, because the force is a derivative of the field strength (N: -.102 at NC = 4, -.025 at NC = 8, L = 3). It grows with L: its second-order part at NC = 4, kappa = 200 is -.089, -.167, -.275 at L = 3, 5, 7 (referee; the last +-.03).
Code: f28/pin.py (`d` as last argument compares with the full dense determinant; the sum matches oneloop.py), pin2.py (order of axes, ORD=3210), pin3.py (flow step; the null vectors are respected to 1e-16), free.py (universal part for a plain wave).
## 3. Why the trunk gives a term linear in L (D)
Charge 2 fluctuations are carried along path z with the phase exp(2 i alpha_z), alpha_z = holonomy of path z minus the average one, of size F L^2. At F = 0 the trunk contributes the same amount t_x to all links at x: a coarse gauge rotation, harmless. For F not 0 the piece of trunk at distance u L from x carries p(u) times the MEAN of 2 i alpha_z over the paths through it, and for a trunk along direction 0 and a link along 1 with F_01 not 0,
p(u) mean(alpha) = F L^2 (1/4 - u^2)/2, which is not zero and differs between the links at x, so it is no gauge rotation.
After the common phase is taken out, the trunk at x carries -i p mean(alpha) and the one at the far end +i p mean(alpha). Variance: sum over the trunk of (p mean alpha)^2 times .2527 (the 4D propagator summed along a line). Two trunks per link: .2527/60 = .0042 L (F L^2)^2. (An earlier draft had a factor 4 too much; the measured variance excludes it: .0027 per unit L against .0030 predicted.)
Slopes of PIN per unit L predicted from this alone: .054, .108, .128 at kappa = 20, 200, 5000; measured between L = 7 and 9: .059, .155, .190, falling slowly with L (.182 at L = 11 to 13, kappa = 5000).
The next axis of the tree is spread over one transverse direction, which gives log L with a coefficient depending on kappa (N: order 2013, kappa = 200, gives .606, .654, .686, .709, .728 at L = 3 to 11, that is +.094 log L). It accounts for part of the rest.
This does not contradict universality: the same mismatch makes the TREE-LEVEL quartic terms of S_eff grow with L, and only the sum of both is physical (D: at this order the coarse tree-level form is the inverse of 1/kappa + W G W*, so integrating over V cancels PIN's growth exactly). **So "the coarse stiffness falls like log L" is the right test only for a step whose tree-level vertices stay bounded in L.**
## 4. The smoothed step (proposal, F29)
Q_e(U) = product of the L links from x to x + L e of the flowed field, flow time tau L^2, then the noise kernel of F26 with fixed kappa.
Why it should work: flow is exactly gauge covariant, so gauge fluctuations still cancel exactly; the transverse ones are spread over a distance sqrt(8 tau) L, so a line's self-energy is order 1, not L. It also has the full symmetry of the cube, which F26's step lacks.
Price: Q_e depends on all links, with tails about exp(-r^2/(4 tau L^2)), and the flow can amplify differences where the field is rough. F22 to F27 used that Q_e depends on nearby links only: they must be redone (OPEN).
In the numbers the flow is Euler steps of size at most .1, first variation exact (it matches finite differences of a real SU(2) flow to 1e-8, referee). Its second variation is left out: the referee computed its leading part as -.016 (L = 3 and 5, NC = 4) and -.0045 (L = 3, NC = 8), so it is order k^2 and does not visibly grow with L.
## 5. Data
PIN, NC = 4, eps = .03, half-shifted Bloch momenta (f28/pin.txt):
| L | F26 kappa 20 | F26 kappa 200 | F26 kappa 5000 | order 3210, kappa 20 | order 3210, kappa 200 | flow, kappa 20 | flow, kappa 200 |
|---|---|---|---|---|---|---|---|
| 3 | .477 | .818 | .887 | .327 | .514 | .335 | .527 |
| 5 | .603 | 1.150 | 1.286 | .321 | .512 | .311 | .481 |
| 7 | .724 | 1.471 | 1.678 | .320 | .511 | .305 | .470 |
| 9 | .842 | 1.781 | - | .320 | .511 | - | - |
Dense check of the split, F26, kappa = 200, NC = 4, L = 2, 3, 4: total charged -.439, -.484, -.475 = universal -1.039, -1.196, -1.305 + PIN .675, .818, 1.004 + LAMBDA -.075, -.106, -.175.
Universal part for a plain wave of n links (free.py, momentum grid n, n, n, 2): -1.2253, -1.3801, -1.4891, -1.5732 at n = 8, 12, 16, 20.
All forms were first checked against brute-force second differences of the exact SU(2) action (check.py, 9 digits, L = 2).
## 6. What this changes
- F26 stays correct as stated (it is about first order and U(1)-type stiffness), but its "USE THIS" advice is withdrawn when L grows at fixed kappa. F22 to F27 hold for it with their stated powers of L; F27's error term is where this lives.
- Any later claim about SU(2) running through a blocking step has to check the trunk mismatch first. Dot's soft blocking uses paths from roots as well: worth checking there.
## 7. Next
1. F29: locality of the flow step for good fields, and what replaces F22's hole filling. 2. Then the o(1) error at V = 1 for that step.
