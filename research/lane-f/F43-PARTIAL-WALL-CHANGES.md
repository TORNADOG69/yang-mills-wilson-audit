# F43. Mixing when only part of the wall changes
Lane F, Dec 31 2026. Labels V, C, OPEN. Not a gap proof. One hostile referee pass (with F41, F42): Propositions 1 and 2 upheld after repair; the first version's verdict ("the whole wall decides") was WRONG and is replaced. Good walls only (bad walls: Lane E).
Setting of F36: V = L^4 blocks of side l, wall dV. **(M):** for good exteriors that differ on A, E #(disagreeing blocks) <= sum over b in A of k(b), sum over dV of k(b) <= (1 - delta) L^4. "Disagreeing" = outside the largest set of blocks on which ONE gauge transformation, equal to 1 on dV, makes the fields equal. b = 4/g^2 at the scale of a block. Lengths in blocks.

## 1. What a partial change adds to F40
F40 compares two whole walls, block by block inside. (M) asks more: one joint coupling of all blocks, and a cost for a change of a single wall block of at most about L/8 on average.
The joint coupling matters. If two fields agree along a closed chain of blocks, all loop variables along that chain agree. A shift that is invisible in each block still forces disagreements on long loops.

## 2. One wall block, free Maxwell (V, continuum notation)
Wall data a and a + e, e a bounded 1-form in one wall block Y with nonzero mean. Same covariance, of order 1/b; the means differ by the classical solution h with wall data e.
**Decay.** In the gauge div h = 0 tangential parts have Dirichlet data and normal parts Neumann data, so images apply in a cube: at distance d from Y, |h| <= C d^(-3), |curl h| <= C d^(-4).
**Proposition 1.** For every coupling **k(Y) >= c min( L^3, (b L)^(1/2) ).**
*Proof.* Loops of size d at distance d from Y, averaged over a tube of width one: the mean differs by the flux d^(-4) d^2 = d^(-2) (suitable plane, a fixed fraction of positions), the standard deviation is about (d/b)^(1/2) (no leading logarithm: checked numerically by the referee). So the TV of the loop variable is at least c min(1, b^(1/2) d^(-5/2)). A tube without disagreement has equal loop variables. There are c d^3 disjoint tubes. Take d of order L. []
**Proposition 2.** There is a coupling with **E # <= C (1 + b^(1/2) L).**
*Proof.* h = sum of chi_q h over unit blocks q, energy norm at most C d_q^(-3), bounded overlap. So the covariance dominates c times the sum of the one-dimensional covariances along chi_q h; the field is an independent part plus independent coefficients along chi_q h. Couple each coefficient with its shift: failure probability at most C b^(1/2) d_q^(-3). Sum over q. []
**Consequences in Maxwell.**
 - Single-block changes satisfy (M) only if 8 c L^3 (b L)^(1/2) <= L^4 (for L >= C b^(1/5)), so **L >= c b** is necessary. (V)
 - For b <= c_0 and L >= C they do satisfy it. For larger b and L >= c b: open.
 - **Whole-wall flux does not break (M) when b F^2 is small (V, referee):** cut V into cells of side R, count the cell walls as disagreeing, use one gauge per cell: E # <= C L^4 (1/R + b^(1/2) F R), at best C (b F^2)^(1/4) L^4. It breaks (M) only when b F^2 is large against log(1/delta). **What fails for certain in Maxwell is (S):** strong flux passes to any depth. (F38 section 3 said (M); corrected there.)

## 3. SU(2) at weak coupling
**Proposition 3 (sketch, C).** l = 1, b^(1/5) <= L <= c beta^(1/4), flat wall against flat plus a small change in one block: k(Y) >= c (beta L)^(1/2). So **(M) is false there already for one-block changes**, by a factor of at least (beta/L)^(1/2).
*Method.* Not closed loops: with a flat wall the law is invariant under global colour rotations, only the size of the holonomy is visible, and the shift shows to second order. Use arcs of size d that begin and end on dV away from Y. Gauge transformations are 1 there, so the full holonomy is invariant and its shift is of first order. Nested arcs give c d^3 disjoint tubes. All of V is close to flat (F5 section 2). The error control is not written out.
**Beyond that range (C),** while the field in V is weakly coupled, the same count gives the necessary condition **b(l) <= C L.** L is a fixed number in (M), so (M) can hold only for blocks where 4/g^2 has come down to a constant of order L.
**Where the method stops.** Upper bounds for good walls that are not flat need the decay of h in a background with action of order 1 in every block. Minimisers can have small eigenvalues of the second variation (F39), so d^(-4) is not available. OPEN.

## 4. Larger patches
A patch of side r with field of order 1 (allowed: good is a property of one block): all blocks within r b^(1/8) can read it, about r^4 b^(1/2) of them against a budget c r^3 L. So for b large, patches with r >= c L b^(-1/2) violate (M) (C). Weak changes, field r^(-2) with r of order L, are harmless once L >= C b^(1/4) (Maxwell, by the cell coupling, V).

## 5. Which part can carry the whole failure
**The four-dimensional critical Ising model (referee's example).** Call every block good. (S) is then trivial. With the monotone coupling, E # between the all-plus and the all-minus wall is at most the sum of the magnetisations under the plus wall, which is o(L^4) at a critical point without spontaneous magnetisation (V given that fact). So whole-wall changes pass. There is no gap. By the spin version of F36 Theorem 2 (same argument) (M) must fail, hence it fails through PARTIAL changes.
**So partial changes are an independent condition and can carry the whole failure.** If two walls are joined by good one-block changes, the one-block sums control the whole wall. Flux walls are the exception: the walls between are bad.

## 6. What (M) needs beyond the scale b(l) <= C L
The exact test is F36's Theorem 2 read backwards: **a finite-range theory without a gap violates (S) or (M) at every block size and every L, delta.**
 - *Mixed action at its end point:* finite range, gauge field only. If it is massless there (C, F42), then (S) or (M) fails at every size. If all relevant walls are good, as in Ising, the failure is in one-block changes: k(Y) summed over the wall exceeds L^4.
 - *Two massless flavours:* once the quarks are integrated out the weight has no finite range, and (M) is not defined. A bosonic stand-in with a massless direction field would fail as the Ising model does (C). The theory itself is not tested.
 - *Maxwell:* fails (S).
**In one paragraph, for pure SU(2):** at blocks with b(l) of order 1, a change of one good wall block may upset at most about L/8 blocks inside, whatever the other good walls are. In a theory with a massless field the number grows faster than that, because a one-block change is felt with a power law in every direction. In weak coupling it is at least (b L)^(1/2) from the gluons alone. So the statement to prove is that the power-law part of the one-block response, which is there at weak coupling, has disappeared at the scale where the running coupling has reached order 1, and that no other power-law response has come up on the way. "Strong gradually" enters here: at the end point of the mixed action a second power-law response is put in by the action at the cutoff. An argument that looks only at the size of the coupling at l cannot see it. No tool that follows this along the running is known to us.

## 7. Verdict
**At weak coupling (M) fails already for one-block changes (sketch), and b(l) <= C L is necessary. Beyond that, one-block changes are not a side condition: they can carry the gap by themselves.** The quantity to follow is one number per scale: the expected number of blocks upset by changing one good wall block (worst case over the other good walls, averaged over the wall), divided by L/8.

*Status:* this text was rewritten after the referee pass; the rewritten sections 4 to 7 have not been read by a second reviewer.
