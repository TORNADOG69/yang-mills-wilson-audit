# E35. Audit of F49: is the matching step (TRAJ) free of the gap, and what is the weakest form needed?
(Dec 31) Labels V, C, G. **Not a gap proof.** Read: F49, F47, F52. b_0' = 11/(3 pi^2) = .3715 per e-fold, S = sum (1 - Re U_p), z(n, beta) = 2 log Z(n x (2n)^3) - log Z((2n)^4), seed: z <= .022.

## Verdict
1. **TRAJ alone does not imply a gap (C, by comparators, section 1).** That does not show that its proof for SU(2) needs no gap-type input. It should hold in asymptotically free theories without a gap. What it carries is that the chain in beta descends, and finite-volume ultraviolet control.
2. **It is stronger than needed in four ways (section 2; V for the first two and the last, the third is a hope, C).** Enough is a one-sided inequality for the single number z, only at boxes that are already seeds, with errors bounded in total; and the link to Lambda can be split off.
3. **As written, "closeness per cell" has a price that F49 does not state (C, section 3):** the fields that must be controlled go up to action 12 pi^2/11 = 10.77 per cell, and the first box must be about the cube of the box at b_*. So beta_1 is about 3 b_*, not b_*. This is the price of that method of proof, not of TRAJ.

## 1. Comparators
| theory | matching step | first box |
|---|---|---|
| free Maxwell | exact scale invariance, but beta' = beta: the chain never descends. The one-sided conditional form of section 2 holds because it is empty | fails |
| compact U(1), weak coupling | same (C) | fails |
| asymptotically free with an infrared fixed point (SU(2) with enough massless adjoint flavours, as a hypothesis) | **expected to hold for every fixed n_***, with its own coefficients and the fermions kept in the action, as long as b_* lies above the fixed point (n_* cannot be "the correlation length at b_*", which is infinite here): it is a statement about a torus of fixed physical side (C) | fails |
| marginal but not free (four-dimensional phi^4 type) | trajectories run the other way: a large beta does not come down (C) | - |
So the third row is the clean test, and it says: the unconditional step alone does not give a gap (C). The sign of b_0' is used, and this is what Maxwell lacks.
Two warnings. (i) If b_* is lowered into the crossover, the third row no longer protects the claim: the fixed point may lie above b_*, and the step then contains the gap question. (ii) The conditional form is empty wherever there is no seed. So "a gapless theory satisfies it" shows nothing for that form; the third row must be tested on the unconditional one.

## 2. The weakest form
Fix a factor L and a seed level. For beta >= beta_1 let beta' < beta be the partner.
**(TRAJ-min)** If z(n, beta') <= .022 for n = L^(j') n_1, where j' is the number of steps from beta' to [beta_1, beta_1 + A] (stop at the first entry; L an integer; steps beta - beta' in [a, A]), then z(L n, beta) <= z(n, beta') + rho(beta), and the total of the positive parts of rho along every chain is at most .022 - z_1, where z_1 bounds z on the first interval.
**Proposition 1 (V).** (TRAJ-min), beta - beta' >= a > 0 along the chain, and z(n_1, beta) <= z_1 for beta in [beta_1, beta_1 + A] with A at least the largest step, give a seed and so a transfer gap at least .055/(L^j n_1 + 1) at every beta >= beta_1, j the number of steps of its chain.
*Proof.* Induction along the chain; each step keeps z <= .022, and the hypothesis is used only there. Theorem B (i). []
Compared with TRAJ:
- **One number, not an action.** Closeness of log Z for all shapes and all fields is not needed.
- **One side.** Only an increase of z hurts.
- **Only at seeds.** There z itself is small, and this may help the proof: the change of z under a change D of the action per cell is a difference of expectation values in two boxes, which is small where the light states are few (F47's SPEED inequality for D, OPEN). This would remove the volume factor of section 3.
- **Lambda split off.** The gap at every beta needs only a > 0. The gap in physical units needs in addition that the sum of the errors eps in the logarithm of the scale stays bounded. That is a statement about a coupling in small boxes, with no z in it. Equivalently: let N_*(beta) be the side of the box in which some renormalised finite-volume coupling has a fixed small value. Then "z-box / N_* bounded, for all beta >= beta_1" is the gap-bearing part, and "N_* Lambda(beta) bounded above and below" the perturbative part.
**Errors that are not summable (V from z(2n) <= 43 z(n)^2).** One extra doubling turns z = .011 into at most .0053. So suppose z <= .011 on the first interval, and **z(L m, beta) <= z(m, beta') + .005 for every seed box m = 2n on the new chain n_j = (2L)^j n_1**. Doubling first and stepping then keeps z <= 43 (.011)^2 + .005 = .0102. This gives a gap at every beta >= beta_1, and m >= c Lambda^(1 + log 2/log L) if the eps are summable. The price: these boxes grow in physical units like 2^j, so the step is needed in boxes of unbounded physical size, not on one fixed coarse torus. TRAJ does not give that. With rho_k of order 1/k about log k doublings suffice, and the physical size grows like a power of beta. **So a gap at every lattice coupling needs no summability, but then it needs the step uniformly in large seed boxes.**

## 3. What "close per cell" costs (C)
At stiffness b_* the correlation length is about n_* = e^(b_*/b_0'), b_*/b_0' = (3 pi^2/11) b_*. The torus has about n_*^4 = e^(10.77 b_*) cells (up to a power of b_*).
**(a) Which fields.** A cell of action G has probability about e^(-b_* G). So cells with G up to 10.77 do occur in the box, typically. A proof by closeness of the actions, field by field, needs it on all of them. TRAJ itself does not: free energy per cell drops out of z, and only the part of the error that feels the size of the torus counts. Fields above 10.77 + (1/b_*) log(1/rho) need only crude bounds. Instantons of the size of a cell (19.7) are among the rare ones, half instantons (9.87) are not. F31's result is a second derivative at V = 1, the point G = 0.
**(b) How close.** In such a proof the error at level G may be as large as rho e^(-(10.77 - G) b_*), so for typical fields it must be exponentially small in b_*, about n_*^(-4). Irrelevant terms shrink like L^(-2) per step, so this takes L^(k_0) of order n_*^2. The first box is then n_1 = L^(k_0) n_* of order n_*^3, and beta_1 is about 3 b_*. The partner beta' must be tuned to the same accuracy.
**(c) So the two halves pull against each other.** Proving the step per cell pushes the first box to the cube of its natural size. If instead the change of z is bounded at seeds without the volume factor (section 2, third point), the lattice error is of relative size (1/n)^2 in one box, and beta_1 stays near b_*. This is the point where a better idea would pay (item 2 of section 4, open).
Bounds of Balaban's type control the partition function up to e^(C per cell): enough for neither (a) nor (b), though they suffice above the threshold in (a).

## 4. What is left
1. First box (F50, F52): gap-bearing, two halves. Not touched here.
2. The step at seeds only: for seed boxes n with **z_0 <= z(n) <= .022** (fixed physical size) and D of dimension 6 **with its S-part removed, D' = D - kappa_D(beta) S - const**, show |dz/dD'| <= C n^(-2) (up to powers of log n) along **the whole interpolation between S^(1)_beta and the Wilson action at beta'**. No volume factor. Plausible (C). **Whether it bears the gap is open:** the third row says nothing about it (warning (ii)). It does exclude a hidden vacuum near the path (F47 section 6 (a)), and that must come from somewhere. In the window z >= z_0 it should be ultraviolet (C); for all seeds it is a large-box statement. The interpolated actions are not reflection positive, so in between z is not a weight of states. **Proposed next target, UNCLAIMED.** First test: a first order line, where dz/dD is of order n^4 z.

*Status:* one hostile referee pass; the first version claimed too much in four places, all replaced.
