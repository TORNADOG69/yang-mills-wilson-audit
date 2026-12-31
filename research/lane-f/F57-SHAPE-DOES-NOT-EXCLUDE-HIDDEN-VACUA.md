# F57: the shape of the plaquette action does not exclude hidden vacua; what R hides

Lane F, 31 Dec 2026, 04:17 UTC. Reasoning only, no runs.
Labels: V proved here; C from a source or physics knowledge; OPEN. Nothing here is a gap proof. Reviewed once: HOLDS WITH FIXES, all applied. The reviewer did not open the cited paper.
Inputs: (NH) of E36 (Lane E, 17ed017), the grid path of E37 (3234f05), F54 to F56. Weight exp(-beta sum s), s = 1 - (tr U)/2 = 1 - cos(theta).
(NH), no hidden states: at every coupling in a step from box n to n + 1, no state or group of states of weight at least about rho_n has a slope -n dE/dbeta much larger than n E/a.

**Verdict.**
1. **No, not by convexity plaquette by plaquette.** In a box of physical size (NH) has to exclude crossings of a second vacuum with a jump of the action per site down to about n^(-4), which is e^(-10.77 beta) up to powers (C for the size of the box). The shape of the plaquette action speaks about the lattice scale.
2. **In such a box the convex region is left very many times (V, section 2).** So the shape cannot even be used as if the action were convex there.
3. What weak coupling theorems do give: no jump of size c/beta at large beta (V given a published theorem for U(N); expected for SU(2)). This holds for compact U(1) and in d = 5 too, and needs no shape. It is far from n^(-4).
4. **R of F56 hides no gap input (C).** If Lane E's step, including (NH), is proved without F56, R is needed only on the first interval of couplings, where it is one finite number per coupling. But no useful bound on that number is known to us (section 4).

## 1. How small a jump must be excluded (V in the two-vacuum model of E36)

Let delta be the jump of the action per site at a first order point beta_c. The second vacuum has energy E = 8 n^3 delta x at distance x from beta_c, on the slice (2n)^3. Near the point E tends to 0 with slope 8 n^3 delta. (NH) at weight of order 1 (E at most about 1/n) needs 8 n^4 delta <= C/a. So

    (NH) in box n has to exclude every crossing with a jump delta >= C/(8 a n^4).

A smaller jump keeps n E of order 1 for all |x| <= a, so box n is not a seed there: it is visible at the start, not hidden.

Here a = 11/(3 pi^2) as in E36. In a box of fixed physical size n = c/Lambda_L, with Lambda_L = e^(-(3 pi^2/11) beta) in lattice units, up to powers of beta, this is delta of order e^(-(12 pi^2/11) beta) = e^(-10.77 beta), up to powers. This is the natural size of an energy density of physical origin, Lambda_L^4. What has to be excluded is a crossing at one beta_c with a jump of that size. (A second vacuum with E = 8 n^3 c Lambda_L^4 at all beta has slope 4E/a. It passes (NH) and never crosses. On the pure gauge path a crossing at one beta_c would itself violate scaling.) Bounds of size 1/beta^k, or e^(-c beta) with c < 10.77, are not enough.

## 2. The shape does not reach that scale

F55 (A): one well, Hessian cos(theta), convex for theta < pi/2.

**Proposition 1 (V).** For every plaquette p, whatever the configuration of all links except one link of p: Prob(theta_p >= pi/2 | the rest) >= c beta^(-3) e^(-6 beta), beta >= 1, on any torus in d = 4 with sides at least 2.
*Proof.* Take a link of p. As a unit vector u in R^4 it has conditional density proportional to exp(beta u.S), S = sum of the 6 unit vectors of its staples, so |S| <= 6. Let v be the staple vector of p; theta_p >= pi/2 means u.v <= 0. Choose a unit vector u* orthogonal to v with u*.S >= 0. The points u with u.v <= 0 within distance 1/beta of u* have measure at least c beta^(-3) and beta u.S >= -6. The normalisation is at most e^(6 beta). []

So the expected number of plaquettes outside the convex region is at least c n^4 beta^(-3) e^(-6 beta) in a box of n^4 sites. For n = e^((3 pi^2/11) beta) up to powers this is about e^(4.77 beta): it goes to infinity (V given the box size, which is C). The same holds along the grid path for plaquettes with a link all of whose six plaquettes have coupling at most beta: all but a fraction of order 1/n.
Two further reasons, both from F55: the action is not convex in the links even with all plaquettes near 1, and compact U(1) in d = 4 and SU(2) in d = 5 have the same shape and a transition. Near those transitions (NH) fails (C/N). So the shape without a restriction on beta or a nonabelian d = 4 input proves too much.

## 3. What large beta gives without shape

**Proposition 2 (V given Chatterjee, arXiv 1602.01222, Theorem 2.1, read: U(N), all d >= 2; free energy per site = -c log beta + K + o(1) as beta -> infinity).** The jump of the mean action per site at any coupling beta is o(1/beta).
*Proof.* F(beta) = -c log beta + K + e(beta), e -> 0, is convex. For lambda > 1 the one-sided slopes at beta lie between the difference quotients over [beta/lambda, beta] and [beta, lambda beta]. Times beta these tend to -c log(lambda)/(1 - 1/lambda) and -c log(lambda)/(lambda - 1). Let lambda -> 1. []
For SU(2) the same asymptotic form is expected (C); the bounds of F53 give only <= C/beta. This improves the remark in E36 that jumps of the natural size 1/beta are not excluded: at large beta they are, for U(N). No rate is given in the theorem, so nothing better follows.

**Vacuum crossings of physical size do occur when a relevant parameter moves (C).** SU(2) with one massless adjoint Majorana flavour (supersymmetric Yang-Mills) is expected to have two vacua. As the mass passes through 0 there is a first order line at physical scale, with a jump of the fermion condensate. Same gauge action, same shape, d = 4, asymptotically free, a gap in each vacuum. So these properties alone do not exclude crossings. For the pure gauge path in beta this is no counterexample: there is no such parameter, and (NH) there might follow from control of scaling. OPEN.

F56 helps only at a price: its energy condition at *every* coupling in the step would exclude a light second vacuum there, but it brings R back at every beta.

## 4. Does R hide something?

R(n) = 64 log Z((n/2)^4) - (1/2) log Z(n x (2n)^3).

- **Where it is needed.** F56 turns the lightest energy into a seed. In Lane E's chain (E36, E37) the later steps work with z alone. So, provided (LM)/(CS'), including (NH), is proved without F56, R is needed only for the first boxes, beta in I_1 = [beta_1, beta_1 + A], n = n_1. There R is a continuous function on a compact interval: finite, with no uniformity in the lattice spacing to prove. Finiteness is empty without a number: R <= .005 would already be a seed, R of order 1 is not. (F56 asked for more than necessary: "bounded along the trajectory" is needed only if the energy condition is used at every beta.)
- **With TRAJ only (F49).** R follows along the trajectory with total error 65 sum rho_k. Here the sum has only to be finite, not small. So this is weaker than what the seed itself needs. But it is about whole partition functions, not about seeds: the forms of the step that work only at seeds (E35, E36, E37) do not bound R, because (n/2)^4 is not a trace at a seed.
- **No gap in it (C).** R is expected to be bounded for the infrared fixed point theory, for compact U(1) up to log beta, and at a first order point (two vacua add at most a fixed multiple of log 2).
- **What is missing is a number.** The trivial bounds of F53 give R <= C n_1^4, and then m n_1 >= 4R + 9.1 is out of reach, since m n_1 grows only like n_1. One needs R <= (m n_1 - 9.1)/4, for example R about 1 to 2 at m n_1 about 16. This is a bound on a finite-size free energy with the bulk cancelled exactly. OPEN; no certified method known to us at beta about 2.3 or above.

- **Cutting and gluing does not give the number (C, added after the review, not reviewed).** An upper bound on R needs a lower bound on Z of the large box in terms of small tori. Gluing two tori replaces the plaquettes at the seams by plaquettes between two independent fields. By Jensen this costs of order beta per seam plaquette, so it gives R <= C beta n^3. Even with an optimal seam the cost is an energy per seam area, not zero, so any bound of this kind grows like n^3 while m n grows like n. The seam terms have to cancel exactly, as the bulk does. That is what the matching step does for all shapes at once; we know no cheaper way.

**Consequence.** Convexity plaquette by plaquette is closed as a way to exclude hidden vacua. Shape together with control of the rare large-angle regions is not tested here. The list for the plan is now: the lowest flux energy and the lowest neutral energy in the first box, a number for R there, and Lane E's level motion including (NH). All OPEN.
