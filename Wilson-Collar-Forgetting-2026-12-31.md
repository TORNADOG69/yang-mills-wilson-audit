# E28: does the collar around a code lose track of it? (Dec 31)
Labels: V proved here; C conditional or expectation; N numeric. **Not a gap proof.** Refereed once, fixes applied.
Question (input (D) of E27): z a centred unit function of cut links inside a box, D the collar all around it, d = least number of plaquette steps from the links of z to D. Is the loss |P_D z|^2 small for large d?

**Answer.**
- **Yes, for every z and every shape of D, if local updates have a spectral gap (V):** |P_D z| <= 2 exp(-2 sqrt(gamma) d). So (D) is no separate obstacle: E27's Theorem 3 needs only this gap and an isolated lightest particle.
- **That gap is open for SU(2) at the couplings that matter,** and in physical units (blocks of fixed physical size, constants uniform in the mesh) it already implies the mass gap.
- **A transfer-matrix gap alone does not control the loss (V, exact example):** in 2D Z2 gauge theory all half-space forecasts are zero, yet a code of side a with margin d all around has loss up to (a/(a+2d))^2, close to 1 for a >> d. The collar carries closed loops, which half-spaces at a distance do not test.
- **Free Maxwell (C, scale invariance; N at one size):** the loss of a fixed code falls as a power of the box size, but the worst code filling a fixed fraction of the box keeps a fixed loss.

## 1. Theorem A (V; principle not new)
Finite torus, Wilson measure mu. Colour the links with q colours so that links of one colour share no plaquette; E_c = conditional expectation that resamples all links of colour c given the rest; A = (1/q) sum_c E_c. 0 <= A <= 1, A1 = 1. Let gamma = gap of 1 - A on centred gauge-invariant functions.
**Theorem A.** For every centred gauge-invariant z in L2(mu) of links at distance >= d >= 1 from D: |P_D z| <= 2 exp(-2 sqrt(gamma) d) |z|.
Proof. Let g be a function of D. E_c is a product of commuting single-link expectations E_l. Let A' be A with the factors l in D removed. A' is self-adjoint and A' g = g (g depends on no link that A' resamples). So <A'^k z, g> = <z, g>. E_l F = F if F does not depend on l, and E_l F depends only on the links of F and those sharing a plaquette with l. So after k-1 steps the support is within distance k-1 of that of z, no link of D has entered for k <= d, and A'^k z = A^k z. Hence <z,g> = <p(A)z, g> for every polynomial of degree <= d with p(1) = 1. On centred functions A has spectrum in [0, 1-gamma]; the rescaled Chebyshev polynomial gives |p| <= 2((1-sqrt gamma)/(1+sqrt gamma))^d <= 2 e^{-2 sqrt(gamma) d}. Take the sup over g. []
**Sources.** Gosset-Huang (arXiv 1509.06360) for frustration-free systems; the version for Gibbs measures, arbitrary supports, blocks and Langevin dynamics is the square-root locality note of Dec 28 with its references. Theorem A is F1(a) with g on a surrounding set and a shorter proof.
**Block form (F1(a)).** If Var f <= K sum_B E Var_B f for blocks of side l, then |P_D z| <= 2 exp(-c d/(l sqrt K)). With l physical and K independent of mesh, volume and period this is (D) in physical units, and with reflection positivity it is also a transfer gap >= c/(l sqrt K) on all centred gauge-invariant functions (F1). The bare-link inequality at the physical scale is not the right target (F1: false in 2D U(1)).

## 2. What this does to E27
**Theorem 3' (V as an implication, fixed mesh).** (P) and gamma > 0 uniformly in the torus give M* -> 1 in the quarter box. Theorem A supplies (D) with d of order c sqrt i. Moreover gamma > 0 already gives exponential decay, so of (P) only the isolated lowest group with its regular minimum, and the coupling of f, remain extra.
Limits: |E[z g]| <= eps |z||g| for bounded continuous local z, g passes to every weak limit of the tori, then to L2 by density; so the bound holds with infinite volume and period, for the single cut.
(P) contains the gap. (D) follows from gamma > 0; whether (D) alone is weaker than a gap is open.

## 3. Half-spaces do not suffice (V)
2D Z2 gauge theory on the infinite plane: plaquettes U_p are independent signs with mean t = tanh beta. z = (U_p - t)/sqrt(1-t^2). Every function of the gauge-invariant data of a half-space at distance >= 1 from p is independent of z: all half-space losses are 0, for lines in both directions, and the transfer matrix on gauge-invariant functions contains only the vacuum. Take D a closed loop of links around n plaquettes. It carries exactly their product W, and |P_D z|^2 = t^{2(n-1)}(1-t^2)/(1-t^{2n}), at most 1/n for every t. More generally let z be the normalised centred loop around k of the n plaquettes, all at distance >= d inside D. Half-space losses are still 0, and
  |P_D z|^2 = t^{2(n-k)}(1-t^{2k})/(1-t^{2n}) -> k/n as t -> 1 (n much smaller than the inverse string tension 1/(1-t)).
For a square of side a with margin d this is (a/(a+2d))^2, close to 1 for a >> d. So no bound of the loss by d and the transfer gap alone holds with constants independent of the theory and of the code. At fixed t the loss decays exponentially in the AREA between the loops, so here it does vanish as d -> oo; I have no example with a gap where it does not.
For 4D SU(2) the reading is (C): besides the lightest particle, the collar's Wilson loops must forget the inside, which is a string-tension question.

## 4. Numbers (N)
Smeared shear on the cut, box s = 3, 8^3 x 12 for SU(2), 64^4 for Maxwell; two chains with the collar frozen (decoy_gain.c, collar_*.py):
| loss |P_D z|^2 | w = 1 | w = 2 | ratio |
|---|---|---|---|
| SU(2) beta 2.2 | .0125(14) | .0010(2) | 13(3) |
| SU(2) beta 2.4 | .027(4) | .0034(5) | 8(2) |
| Maxwell | .019 | .0051 | 3.7 |
The loss falls in all three rows, massless Maxwell included. Not evidence of a gap, and not a test of Theorem A: the smeared source shares links with the spatial faces, so only the time distance w varies.
Maxwell, worst of ALL codes on cut links |x| <= 1 against the box w = s = 3: loss .018; the unsmeared local shear: 1.7e-5.
Check script: Theorem A holds on an exact Ising ring (12 spins, three couplings); the 2D formula is confirmed by enumeration.

## 5. Open
1. A block gap for SU(2) at one physical size, uniform in the mesh: this is the gap itself. 2. The converse: does (D) for all codes at one scale give the block gap? Known routes need control for (almost) every collar, not on average. 3. The isolated particle in (P).
