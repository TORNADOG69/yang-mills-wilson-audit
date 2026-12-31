# E49. The last inequality as a statement about two slices of one torus
(Dec 31) **Not a gap proof.** V proved here, C source or expectation, N numerical. Code: two_slices.py. Continues E46, E48.

## Verdict
**It is the inequality of E46 in new variables. No new method comes with it.** What the new form adds: it is about one torus, constants drop out (but the joint density is itself a partition function with fixed walls), it averages over walls, unlike the block criteria tried earlier, and every single observable gives a lower bound for z, the direction we do not need. We found no way to bound it.

## The form
A = L x (2L)^3, L even, T(u,x) >= 0 the symmetric transfer kernel between spatial slices of side 2L, P the law of the two slices u (time 0) and x (time L/2) on A, q the law of one slice, P_u the law of x given u.
**Proposition (V).** With BC(p, p') = integral of sqrt(p p'),
 **e^(-z(L)) = average over independent u, v with law q of BC(P_u, P_v)^2.**
Also **z <= J, J = E_(q x q)[W] - E_P[W],** where W(u,x) = -log of the joint density of the two slices. In J all constants and all terms that depend on one slice only drop out.
*Proof.* P(u,x) = T^(L/2)(u,x)^2/tr T^L and q(u) = T^L(u,u)/tr T^L. So BC(P_u, P_v) = T^L(u,v)/sqrt(T^L(u,u) T^L(v,v)), and the average of its square is tr T^(2L)/(tr T^L)^2 = e^(-z). By Jensen z <= E[-2 log BC(P_u, P_v)], and -2 log BC(p, p') <= KL(p|p'). The average of KL(P_u|P_v) over independent u, v is E_P[log P] - E_(q x q)[log P] = J. [] The identity is elementary; we do not claim it is new.
So z < .022 says: **in the torus A the slice at half the period has almost forgotten the slice u, for typical u.** To leading order z = 2 X and J = 4 X with X = sum of e^(-L E_i) (small X, finite moments). Hence J <= .022 costs only a slightly larger box: about 2.0 fm instead of 1.9 (N, from the table of E46).

## On the density Q_m of E47, E48
With M = B, K_A = 2 and p = Q_m/(integral of Q_m on B): **z/2 = log of the integral over fields V on A of sqrt(p(V-hat))**, up to an error 3 a_m, if (H) of E47 holds and a_m <= 1/2; V-hat = V repeated twice in time. This is the weakest explicit condition on Q_m, since it is the statement itself, and its value depends on m only within this error. The level can be as coarse as a_m allows. From the Maxwell numbers of E45 the short side needs about 10 to 12 coarse sites (guess), so B has about (20 to 24)^4 sites at a spacing of .08 to .095 fm. At that level Q_m is comparable to a lattice theory near beta = 2.5 (guess); we see no reason why it should be simpler. **So a coarser level does not turn the inequality into a small problem.**

## Compact U(1): where it fails, visibly
Data processing: replacing x by any statistic h(x) raises BC. So any observable h gives **z >= -log average of BC(law of h given u, law of h given v)^2 (V).**
In the Coulomb phase take the amplitude of one lowest photon mode, frequency omega = 2 pi/(2L). It is a harmonic oscillator with omega L = pi at every L, so its value at half the period still remembers u: this mode alone gives z = log((1 + e^(-pi))/(1 - e^(-pi))) = .0865, four times too much (free photons, V; compact U(1), C). The 12 such modes give 1.04, all photon modes 1.94; electric and magnetic flux raise z to at least 5.53 (N, E46). The memory does not fade with L because no length enters. For SU(2) one has to show that all gauge invariant observables of a slice of side 1.9 fm, taken together, keep almost no memory over half the period, .47 fm. That is again the bound on the sum over all levels.

## Checks (N)
2D Ising, L x 2L: BC computed from P_u reproduces z (L = 4), and J >= z:
| beta | L | z | J |
|---|---|---|---|
| .2 | 4 | .0367 | .0737 |
| .3 | 4 | .247 | .516 |
| .4407 | 4 | .814 | 3.15 |
| .6 | 4 | .707 | 7.18 |
*Status:* one hostile referee pass within the group, all corrections applied.
