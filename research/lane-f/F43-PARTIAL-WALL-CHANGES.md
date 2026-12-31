# F43. Mixing when only part of the wall changes
Lane F, Dec 31 2026. Labels V, C, OPEN. Not a gap proof. Two hostile referee passes (see the end). First pass: Propositions 1 and 2 upheld after repair; the first version's verdict ("the whole wall decides") was WRONG and is replaced. Good walls only (bad walls: Lane E).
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
 - **Whole-wall flux does not break (M) when b F^2 is small (V, referee):** cut V into cells of side R, count the cell walls as disagreeing, use one gauge per cell: E # <= C L^4 (1/R + b^(1/2) F R), at best C (b F^2)^(1/4) L^4. It breaks (M) only when b F^2 is large against log(1/delta). **(S) fails for certain:** strong flux passes to any depth. (M) fails too, but through patches, not through the whole wall: section 4.

## 3. SU(2) at weak coupling
**Proposition 3 (sketch, C).** l = 1, b^(1/5) <= L <= c beta^(1/4), flat wall against flat plus a small change in one block: k(Y) >= c (beta L)^(1/2). So **(M) is false there already for one-block changes**, by a factor of at least (beta/L)^(1/2).
*Method.* Not closed loops: with a flat wall the law is invariant under global colour rotations, only the size of the holonomy is visible, and the shift shows to second order. Use arcs of size d that begin and end on dV away from Y. Gauge transformations are 1 there, so the full holonomy is invariant and its shift is of first order. Nested arcs give c d^3 disjoint tubes. All of V is close to flat (F5 section 2). The error control is not written out.
**Beyond that range (C),** while the field in V is weakly coupled, the same count gives the necessary condition **b(l) <= C L.** L is a fixed number in (M), so (M) can hold only for blocks where 4/g^2 has come down to a constant of order L.
**Where the method stops.** Upper bounds for good walls that are not flat need the decay of h in a background with action of order 1 in every block. Minimisers can have small eigenvalues of the second variation (F39), so d^(-4) is not available. OPEN.

## 4. Larger patches
**Proposition 4 (V, referee's argument, checked by hand by the author). Free Maxwell fails (M) at every b, for all large L.** Good = field at most F inside each block, F fixed.
*Proof.* Take a patch of side r <= L in the wall and the smooth change a = F r phi(x/r). It is good, and its moment is of order F r^4. So the solution h is of order F r^4 d^(-3) at distance d >= r, its field F r^4 d^(-4), and its flux through suitable loops of size L at distance L is of order F r^4 L^(-2). The noise is (L/b)^(1/2). With r = c L^(2/3) signal exceeds noise once L >= C (b F^2)^(-3). Then a fixed fraction of the order L^3 disjoint tubes disagree, while (M), averaged over the positions of the patch, allows r^3 L/8 = c^3 L^3/8. For c small this is a contradiction. []
So Maxwell fails both (S) and (M). The whole wall is not the place where (M) fails there (section 2), patches of side L^(2/3) are.
 - Weak changes, field r^(-2) with r of order L, are harmless once L >= C b^(1/4) (Maxwell, by the cell coupling, V).

## 5. One-block changes carry everything
**Gluing (V).** Suppose "good" is read inside each block separately, as F36 allows. Then two good walls that differ on A are joined by a chain of good walls, one block changed at a time. Couplings along the chain can be glued and disagreements add. So **(M) for all A is equivalent to its one-block part:** sum over dV of k(b) <= (1 - delta) L^4, k(b) the worst case over good pairs that differ in b. Jumps between neighbouring blocks along the chain can be large; section 2 assumed a bounded change and does not cover them. If good also reads plaquettes between blocks, the chain can leave the good walls and this fails.
**Example: the four-dimensional critical Ising model (V given that it has no spontaneous magnetisation).** Call every block good; (S) is trivial. Spin blocks of fixed side l, L >= L_0(l, delta). In the monotone coupling every pair of walls is squeezed between all plus and all minus, so E # is at most L^4 l^4 o(1): every single comparison of two walls, the whole wall included, costs o(L^4). There is no gap. By the spin version of F36 Theorem 2 (same argument) (M) fails, hence in the one-block sum.

## 6. What (M) needs beyond the scale b(l) <= C L
F36's Theorem 2 read backwards: **in a finite-range theory without a gap, for every l, r, delta and every L >= C r^5, (S) with eps_0(L, r, delta) or (M) fails.** Nothing is said for smaller L.
 - *Mixed action at its end point:* finite range, gauge field only. If it is massless there (C, F42), (S) or (M) fails at every block size.
 - *Two massless flavours:* once the quarks are integrated out the weight has no finite range and (M) is not defined. A bosonic stand-in with a massless direction field would fail as the Ising model does (C). The theory itself is not tested.
 - *Maxwell:* fails both.
**In one paragraph, for pure SU(2):** what must be shown is (S), and that at ONE L and at blocks with b(l) of order 1 the average number of blocks upset by changing one good wall block is below L/8, whatever the other good walls are. In a gapless finite-range theory with (S) that average is at least L/8 for every large L. A decay of the one-block response with a power larger than 3, uniform over good walls, is enough (F44 section 1); in weak coupling the gluons alone give the power 2 as long as the field is weakly coupled. So the power-law part that is there at weak coupling has to disappear by the time the running coupling has reached order 1, and no other slow response may have come up on the way. "Strong gradually" enters here: at the end point of the mixed action a second slow response is put in by the action at the cutoff. An argument that looks only at the size of the coupling at l cannot see it. No tool that follows this along the running is known to us.

## 7. Verdict
**At weak coupling (M) fails already for one-block changes (sketch, C), and b(l) <= C L is necessary (C). When good is read block by block, one-block changes are all of (M) (V). Together with (S) they carry the gap.** The quantity to follow is one number per scale: the expected number of blocks upset by changing one good wall block (worst case over the other good walls, averaged over the wall), divided by L/8.

*Status:* two referee passes. The second found one wrong clause and one wrong mechanism in sections 5 and 6 (both replaced) and supplied Proposition 4 and the gluing remark; the author checked those two by hand, no third reader.
