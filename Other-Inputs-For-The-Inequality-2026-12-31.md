# E54. Three more kinds of input for the box inequality
(Dec 31) **Not a gap proof, and no method found.** V proved, C source or expectation, N numerical. Continues E46; its eight ideas are not repeated.
Target: sum over excited states of e^(-t E_i) <= .011 in the SU(2) box of side 2t, t about 2.1/(root of the string tension). A new input must fail for compact U(1) in its Coulomb phase (there z >= 5.5) and for SU(2) in d = 5 at large beta.

## 1. Start from a deformed theory with a provable gap
**Covered by E46?** Mostly: idea 2 (Higgs start) and idea 3 (one short side, center symmetry kept by an extra term or adjoint fermions). Not covered: twisted boundary conditions.
- **Twisted box.** With center flux in one plane the zero modes are gone and small boxes are under control. But the test already fails at that start: the lowest gluon momenta are pi/(2t), so one mode has e^(-t E) = e^(-pi/2) = .21, against .011 for the whole sum (free gluons, V; true small box, C). There are eight such modes (sum 1.7), 4.8 for all single gluons; a second, nearly degenerate flat connection adds about 1. One must also return to the periodic box. The energies times t must still grow by a definite amount between .2 fm and 1.9 fm. In *U(1)* a flux through the box changes nothing for the photons, and that growth is zero.
- **Center-stabilized action.** Statement needed: as the extra term is switched off and the short side widened, the sum stays below .011. The start says nothing about levels that fall on the way. In *U(1)* the term |tr P|^2 is constant and does nothing; with a mass term for the holonomy instead, the theory would pass every step of such an argument that does not look at the levels on the way. **Dead for the reason of idea 2.**

## 2. A monotonicity special to d = 4 SU(2)
**Covered by E46?** Idea 8 says that monotone is not enough. Here is what a sufficient statement looks like.
For a level with energy E(l) in a box of side l in the continuum theory, energies are 1/l times a function of l Lambda. So **d(l E)/d(log l) = l (E + l dE/dl) = l times the expectation of the integrated trace of the stress tensor in that state (minus the vacuum)** (C: trace anomaly, theta = (beta function/2g) F^2). Hence
 **(TR)** for every excited level: trace part >= delta(l E) E, delta > 0 large enough to carry the whole sum from a proved bound in a starting box down to .011,
would give the target. (One level at l E = 9 already uses up .011, so all levels have to be carried.)
- *Test:* in U(1) the trace vanishes and l E is constant; in SU(2) with a fixed point it vanishes there; in d = 5 the trace is classical and negative for the constant modes: l E ~ (g^2/l)^(1/3) falls. So (TR) fails where it must, for a visible reason. **It is the first form of the input that passes the tests by its shape.**
- *Why it is still no method:* (TR) says that a definite fraction of the energy of every low state comes from the anomaly. At small l the fraction is of order g^2 for constant modes, g for flux splittings, and g^(8/3) for gluons with momentum, of both signs (C; E55: some two-gluon levels fall, so "every level" is too much to ask). So (TR) is not known even there. At l about 1 fm it is of order one and non-perturbative. The beta function is negative, so the trace is a positive multiple of E^2 - B^2 (fields). We know no lower bound on E^2 - B^2 in a state by its energy. Positivity concerns E^2 + B^2. The form is the statement "the coupling keeps running" for states instead of for a coupling constant.
- On the lattice at fixed n it reads: z(n, beta) grows with beta at a definite rate, dz/dbeta = <S>_B - 2 <S>_A, S the action. A difference of mean actions on two tori. Its sign alone is not proved, as far as we know. Growth in beta is no test: compact U(1) has it at small g^2 (flux energies are proportional to g^2). Only in SU(2) does beta stand for the size, and the rate must carry z down to .022.
**Verdict:** alive as a formulation, dead as a method until someone has a lower bound for the anomaly part.

## 3. A certified number for a smaller equivalent problem
**Covered by E46?** No.
- *Exact statement needed:* z <= .022 for one lattice density on L x (2L)^3 and (2L)^4 close enough to the continuum one.
- *Size.* With the numbers of E49 about (20 to 24)^4 sites at spacing about .08 to .095 fm, about 2 to 4 million real variables before gauge fixing. With the best conceivable threshold log 2 and spacing about .2 fm, about 6^4 sites and 15 000 variables. No deterministic certified integration is known at such sizes. The largest certified 4D box we found is 2 x 4^3, up to beta .91 (E43).
- *Random sampling.* The formula of E48 (cutting faces one at a time) writes z as a sum of logarithms of local expectations. A sampler with a proof of exactness (coupling from the past) would turn a computer run into a statement with a stated error probability, for one beta. That is not a proof but would be the strongest evidence short of one. Obstruction: a certificate of coalescence needs the update to forget every starting field; it happens on a finite torus, but F16 (N) suggests far too slowly at beta 2.2 and above.
- *From one lattice to the continuum.* One also needs explicit constants in (H'). Ours are not explicit and are certainly far too large.
- *Test:* the method computes, so in U(1) it returns 5.5 and refuses. It passes the test trivially.
**Verdict:** dead as a proof with known means. Not excluded in principle: its missing pieces are size, explicit constants and the open estimate (H').

## What the list says
Only two inputs survive the tests by their shape: a lower bound on the anomaly part of the energy of low states (section 2), and brute computation (section 3). Everything that starts elsewhere and moves to SU(2) needs the levels on the way, which is the inequality again.
*Status:* one hostile referee pass within the group, all corrections applied.
