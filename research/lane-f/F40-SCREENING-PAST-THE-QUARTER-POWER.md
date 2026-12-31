# F40. Screening of every exterior past beta^(1/4), for the smoothed field; and what is left of (M)
Lane F, Dec 31 2026. Labels: V proved here (one hostile referee pass, Dec 31: theorem upheld after small repairs, all applied), C conditional or believed, OPEN. **Not a gap proof. Weak coupling, scales far below the physical one.**

## 0. Why F37 stops at beta^(1/4), and what is used instead
F2, F5 and F37 compare total actions. F5 Lemma 1 bounds the partition function by dropping a fixed fraction of the action, and pays a constant factor per site: an error C n^4 against an energy of order beta. So n <= beta^(1/4).
Most of this n^4 is the same free energy in numerator and denominator. It cancels if both are compared with the same product of box integrals. In a box of side R <= beta^(c_1) the integral is Gaussian (F33 Lemma 1). What does not cancel is the surface of the boxes: C R^3 log beta per box, in total C n^4 log beta / R. That gains a factor R/log beta.
The price: only the SMOOTHED action is controlled, not the total one.
**Check against F34:** every scale is compared directly with the bare lattice, once. No step l -> 2l, no factor 16, no induction. Reflection positivity is not used, so arbitrary exteriors are allowed (F33 needed it, for the full measure).

## 1. Statement
SU(2), d = 4, Q_r = [-r, r]^4, X_r its frozen boundary (all links in the faces), H the action sum of (1 - Sc U_q), S(U; P) its part in P. R = beta^(c_1), N = floor(R/16) Euler flow steps of size 1/16 (F29), Phi U the result; the flow uses only plaquettes inside Q_(3n/4). So Phi smooths over distance l of order R^(1/2).
**Theorem 1 (V).** There are absolute c_1, c, C > 0 such that for beta >= C and beta^(1/4) <= n <= c (beta R/log beta)^(1/4), for EVERY exterior xi on X_n,
 **P( S(Phi U; Q_(n/2)) > C | xi ) <= C n e^(-c beta).**
So every exterior is screened to smoothed action O(1) up to scale beta^(1/4 + c_1/5), for beta large.
**True size of the gain.** On this range F2 and F5 already give S(Phi U; Q_(n/2)) <= C n^4/beta <= C beta^(c_1). New is the constant C in its place. (F33 has it for the full measure only, not for a given exterior.)
**U(1) fails:** constant flux c_0/n per plaquette is unchanged by the flow, and every minimiser with this wall has inner action >= c n^2 (F2 Prop. 3). That the Gibbs measure fails too is C. SU(2) enters only through F2's filling exponent 3/4.

## 2. A free-energy lemma without the volume term
For data a on X_r let m(a) = minimum of S(.; Q_r) with these data. n/4 <= r <= 5n/8.
**Lemma 1 (V).** For data a on X_r, conditional law P_a in Q_r:
 E_a exp( (beta/32) S(Phi U; Q_(r-2R)) ) <= exp( 2 beta m(a) + C n^4 log beta / R + C n^3 R log beta ).
*Proof.* Constants: a' first, then a large against a', then c_1 with c_1 (a + 4) < 1 and c_1 <= 1/14. Partition the inside of Q_r into boxes B of side R (any of 16 shifts by R/2 in some directions), leaving a layer of width at most 2R at the wall. H_B = terms inside B. M boxes. G_B as in F33 section 1; it does not depend on the tree.
**(a) Denominator: Z(a) >= G_B^M exp(-2 beta m(a) - C n^4 log beta/R - C n^3 R log beta).** Let U* be a minimiser.
 *Boxes with S(U*; B) <= R^(-a).* In a gauge U* = e^A in B, |A| <= C R^2 R^(-a/2) <= R^(-a/4) (tree gauge, a > 8). Write the links of B as g.(e^X U*), g a gauge transformation at the sites, X = 0 on a tree that first spans the boundary sites within the boundary layer. Restrict to K-type fields |X| <= R^(a') eps, and |X| <= beta^(-1/2) in the boundary layer. Then
  beta H_B(e^X U*) <= beta H_B(U*) + beta (linear in X) + beta |curl X|^2/2 + 1,
 the error being at most beta(|A| |X|^2 R^(a') + R^(a') |X|^3), if a is large and c_1 small. The restricted set and the Gaussian weight are even in X, so by Jensen the linear term only helps. As in F33 Lemma 2 (Sidak) the box gives at least G_B e^(-beta H_B(U*) - C R^3 log beta).
 *Other boxes.* At most R^a m(a) of them. Keep every link within beta^(-1/2) of U*: factor at least exp(-(3/2) beta S(U*; B) - C R^4 log beta), and G_B <= 2. Since R^4 log beta <= beta R^(-a)/C, the loss is at most beta S(U*; B)/4.
 *Links between boxes and in the wall layer:* within beta^(-1/2) of U* in the frames g. Haar cost C log beta each. A plaquette with such a link has all its links in boundary layers, so it costs at most (3/2) beta s_q(U*) + C. There are C(n^4/R + n^3 R) of them.
**(b) Numerator.** Let B' be the sites of B at distance at least R/4 - 2 from the outside of B (these sets, over the 16 shifts, cover every plaquette), Phi_B the flow with plaquettes of B only. On B' Phi U = Phi_B U, since the flow has range N + 1 <= R/16 + 1. Drop all terms of H not inside a box. For one shift the integral of e^(-beta H) exp((beta/2) sum over B of S(Phi U; B')) is at most the product over B of
  I_B = int e^(-beta H_B + (beta/2) H_B(Phi_B U)).
 *On K* (all plaquettes of B within eps, eps^2 = C_2 R^4 log beta/beta): H_B(Phi_B U) <= |P curl X|^2/2 + O(R^a eps^3), P = (1 - curl curl*/16)^N the free flow. (curl curl* <= 16 on the box, so each linear step contracts l^2, and the quadratic errors of N steps add up to O(R^a eps^2).) By F33 Lemma 1 the K part is at most 3 int exp((beta/4)|P curl X|^2) dG = 3 G_B det(1 - P^2/2)^(-1/2) <= 3 G_B exp(C Tr P^2), the determinant on the image of curl. The eigenvalues of curl curl* there are eigenvalues of the Hodge Laplacian on 1-forms of the box with free boundary, which are sums of path eigenvalues. So Tr P^2 <= C (1 + R/N^(1/2))^4 <= C R^2.
 *On K^c:* the flow lowers H_B (F33 section 3), so the integrand is at most e^(-beta H_B/2) <= e^(-beta eps^2/8) e^(-beta H_B/4), and the integral at most e^(-beta eps^2/8) <= G_B for C_2 large.
 So I_B <= G_B e^(C R^2). Every plaquette of Q_(r-2R) is in B' for a box B of one of the 16 shifts. Hoelder over the 16 shifts gives the exponent beta/32, and (a) holds for each shift. []

## 3. Passing from a rough wall to a smooth one
**Lemma 2 (V).** For n/4 <= r <= 5n/8, with r' = r - N - 2:
 m(U on X_r) <= T(r) + S_min(Q_r' ; Phi U on X_r'), and the average of T over these r is at most C (N/n) S(U; Q_(3n/4)).
*Proof.* Let W_l = U_l^(k), k = min(N, distance from l to X_r), U^(k) the field after k flow steps. W = U on X_r and W = Phi U from depth N on. The links of a plaquette at depth d have flow times that differ by at most 1, and one step moves a link by at most (1/16) times the sum of the |U_q - 1| around it. So s_q(W) <= C times the sum of s_q'(U^(d)) over q' within 4 sites of q. Hence the action of W between X_r and X_r' is at most T(r) = C sum over d <= N of S(U^(d); depths between d - 4 and d + 4). Sum over r: each plaquette is counted at most 9 times for each d, and S(U^(d); Q_(3n/4)) <= S(U; Q_(3n/4)) as the flow in Q_(3n/4) lowers the action. Fill Q_r' with the minimiser for Phi U. []

## 4. Proof of Theorem 1
All events below hold together except with probability C n e^(-c beta).
 (i) S(U; Q_(3n/4)) <= C(1 + n^4/beta) <= C n^4/beta. (F2 Theorem 2 with F5 Lemma 1; Q_(3n/4) instead of Q_(n/2) by the same proof.)
 (ii) For every integer r in [n/2, 5n/8]: e(r - 2R) <= C m(U on X_r) + C, where e(r) := S(Phi U; Q_r). (Lemma 1 for the conditional law in Q_r, Markov's inequality; the two error terms are at most c' beta by the choice of n and c_1.)
By Lemma 2 and (i) the average of T is at most C R n^3/beta <= beta^(-1/8). So T(r) <= 1 except for a fraction beta^(-1/8) of the r. For the others, by F2 Prop. E on X_r' and (ii),
 (iii) e(r - 2R) <= C_0 (1 + (n s(r'))^(3/4)), s(r') = S(Phi U; X_r').
Put r_j = n/2 + (n/16)(1 - 2^(-j)), m_j = e(r_j). Take the r in [r_j + 2R, r_(j+1)]. As long as n 2^(-j) >= 200 R and 2^(-j) >= 100 beta^(-1/8), at least half of them satisfy (iii). If m_j >= 2C_0, then n s(r') >= c m_j^(4/3) for these, and the X_r' are disjoint sets of plaquettes in Q_(r_(j+1)), so
 m_(j+1) >= c 2^(-j) m_j^(4/3).
If m_0 >= K, K an absolute constant, then log m_j >= (5/4)^j for all such j. After j = C log log beta steps this contradicts m_j <= S(U; Q_(3n/4)) <= C n^4/beta <= beta^(c_1). So e(n/2) < K. []

## 5. Consequence: strong walls can be removed from (M) for the whole wall
**Corollary (V).** In the setting of Theorem 1, except with probability C n e^(-c beta), at least 99/100 of the r in [2n/5, n/2] satisfy m(U on X_r) <= C_*.
(Theorem 1, then (iii)'s inputs: T(r) <= 1 and s(r') <= C/n for most r, and Prop. E.)
Call data a on X_r **weak** if m(a) <= C_*. This is gauge invariant and needs no smoothing.
**Reduction (V).** For all exteriors xi, xi' of Q_n, with blocks Y in Q_(n/4) and TV_Y the distance for gauge invariant functions in Y,
 average over Y of TV_Y(xi, xi') <= C n e^(-c beta) + sup over r in [2n/5, n/2] and weak a, a' on the SAME X_r of the average over Y of TV_Y(P_a, P_a').
*Proof.* Take independent U ~ P_xi, U' ~ P_xi'. Explore both from outside and stop at the first such r where both data on X_r are weak. It exists by the Corollary; the stopping is decided by links outside the interior of Q_r. Given it, the laws inside are P_a and P_a'. TV is jointly convex. []
**What is removed:** all walls whose cheapest filling costs more than C_*; for constant flux F, those with F n^2 larger than a constant.
**What is left, for a change of the whole wall:**
 **(M_weak), blocks of side n/L with L FIXED:** for all r in [2n/5, n/2] and all weak a, a' on the same X_r, the average over the blocks Y in Q_(n/4) of TV_Y(P_a, P_a') is at most 1 - delta.
The block size matters: for blocks of a fixed number of lattice links it already holds for n >= beta^(1/4) (V, F5 (a)).
**Relation to (M) of F36.** (M) with A = the whole wall and level of "good" at least C_* gives the same average over ALL blocks of Q_r, not over Q_(n/4). So (M_weak) is what the reduction leaves; it is NOT shown to be necessary for (M). For (M) one also needs one joint coupling of all blocks, and changes on a part A of the wall, where the common wall data near A can still be strong. OPEN, not treated.
**Where (M_weak) stands.**
 - For n <= c(delta, L) beta^(1/4) it is false (V: a flux theta/r^2 with small theta is weak, and F5 (b) tells it from flat).
 - Signal and noise (V, Chebyshev): 1 - TV <= 4 (Var_a f + Var_a' f)/|E_a f - E_a' f|^2 for every f. So it forces |E_a f - E_a' f|^2 <= C_delta (Var_a f + Var_a' f) on at least a fraction delta/2 of the blocks. For weak flux walls and smoothed f the left side is of order 1 in classical units and the right side of order 1/b(n), b(n) the coupling 4/g^2 at scale n. So one expects it to need b(n) <= C(L, delta) (C).
 - In the range of Theorem 1 b(n) = beta - O(log beta) (F31, given I): expected false (C).
 - **Beyond about beta^(1/3) the definition itself has to change:** m(a) >= S(X_r), which is about r^3/beta for a thermal wall, so then almost no wall is weak. "Weak" must be redefined with the effective action. The statement that this remainder can become true only where b(n) is of order 1 concerns that analogue, not yet formulated (C). It is the open question of a uniform local-update gap, the same one as in Lane E's note on forgetting and the gap.

## 6. How far this method can go
- Limits of this method, up to logs (C): boxes of side R cost n^4 log beta/R at their surfaces and n^3 R log beta in the wall layer. Best case R of order n^(1/2): n up to about beta^(2/7). With a finer treatment of the wall layer perhaps beta^(1/3).
- c_1 is small only because F33's box lemma is crude. But for no choice does one pass a power of beta: the physical scale is e^(c beta).
- To go on, the small scales have to be integrated out and the argument repeated with the effective action, for arbitrary walls. That needs a two-sided bound on Z(a) with error o(b(n)) at every scale (F34's items 2 to 5, now with a boundary). **This is the unproved uniform input.** I stop there.

## 7. Prior work
F2's method and three-dimensional versions were posted by B. Yates in December 2026 (F2 section 9). Balaban's stability bounds treat the partition function on tori; not looked up for walls. No novelty claim.

## Referee note
One hostile pass, Dec 31: Theorem 1, Lemmas 1 and 2, Corollary and Reduction upheld. Corrected: ranges of r, a sign, covering by the shifted sets, the flow at free boundaries, a common stopping radius, the true size of the gain, and section 5, whose first version called (M_weak) the exact and necessary remainder of (M). Numerically checked by the referee: spectrum with free boundary, trace bound, descent of the action.
