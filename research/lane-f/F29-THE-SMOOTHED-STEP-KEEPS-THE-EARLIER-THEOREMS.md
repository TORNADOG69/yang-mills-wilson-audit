# F29. A blocking step that smooths first keeps the theorems of F22 to F25 and F27
Lane F, Dec 30 2026. Follows F28, which showed that steps built on a tree of paths have a defect in SU(2) growing with L. Labels: V proved, N numerical, C conditional or sketch, OPEN. **Not a gap proof.** Same in U(1).
Setting: SU(2), d = 4, L odd, cells of L^4 sites, centres x, original Wilson measure, beta >= 1, 0 < kappa <= 1.

## 1. The step
Smoothing step with h = 1/16: U'_l = exp(-h Z_l(U)) U_l, Z_l in R^3 the sum of the vector parts of the 6 plaquette products that start with l (one Euler step of the lattice gradient flow). Do N = L^2 of them: U -> U^(N).
For e = (x, x + L m): Q_e(U) = product of the L links of U^(N) on the straight line from x to x + L m. V_e has density constant times exp(-kappa beta (1 - Sc(V_e^* Q_e))).
P_e(U) = the same product for U itself. This is the tree path of F21 through the face of e.
Four properties:
- **(A1)** Q_e is covariant under gauge transformations at centres and invariant under all others. It commutes with all symmetries of the lattice that fix the set of centres.
- **(A2)** Q_e depends only on links within N + 1 sites of its line, so within J = L + 2 cells. The full width of the range is at most 2(L^2 + 1) + L sites, less than 2J cells.
- **(A3)** |Q_e - P_e| <= C L^3 max |U_q - 1| over plaquettes in that range, for EVERY field.
- **(A4)** Where all links in the range are, in some gauge, within c L^(-a) of 1, Q_e is a smooth function of them with derivatives up to order 3 bounded by C L^a.
(A1), (A2) are immediate: one smoothing step is covariant and has range one.
**Lemma 1 (V; proves A3).** Let s = max |U_q - 1| over a set of plaquettes and s' the maximum of |U'_q - 1| over the plaquettes all of whose neighbours (those within 2 sites) are in the set. Then s' <= s + C s^2.
*Proof.* Write U_q = exp(F_q). For a plaquette q, transporting everything to its base point, F'_q = F_q - h (D Z)_q + O(s^2), Z = D* F + O(s^2), D the covariant curl. The six faces of a 3-cube multiply to 1 after transport, so their F add up to O(s^2). Hence D D* F = -Delta F + O(s^2), Delta the covariant Laplacian acting on each orientation separately, and
F'_q = (1 - 8h) F_q + h (sum of the 8 transported neighbours of the same orientation) + O(s^2). As 1 - 8h >= 0 this is an average up to O(s^2). []
*A3.* Let s_0 be the maximum over the range. If s_0 >= c/N the claim is trivial, because |Q_e - P_e| <= 2. If not, all later maxima (over shrinking sets) are at most 2 s_0, each of the L links on the line moves by at most h . 12 s_0 per step, so |Q_e - P_e| <= C L N s_0. []
*A4.* The range is a cube. One smoothing step is X -> (1 - h H_0) X + (smooth, order 2), H_0 = curl* curl <= 16, so its derivative has l2 norm at most 1 + C|X|. In the gauge of A4 the links stay within C L^a . c L^(-a) (they move by at most C N s_0; sup and l2 norms differ by at most C L^4 on such a range). The product of N derivatives is at most 2, and the chain rule bounds orders 2 and 3 by C L^a. []
(N, f29/flow.py, SU(2), 8^4, random fields in random gauges, L = 3: the maximum never rose by more than .005 s^2, and |Q - P|/(L^3 s_0) <= .037.)

## 2. Hole filling for any step with (A1) to (A3)
**Theorem 1 (V).** F22 (Theorem and Corollary) holds for every step with (A1) to (A3), J <= C L^a, with P_e the tree path; other C, a. The torus is longer than 2R + 4J cells.
*Proof.* X_D = sum of all true terms containing a link with an end in D ("inside" link). A kernel up to J cells away from D can be among them.
Let G be the sum with each kernel replaced by g_e = kappa beta (1 - Sc(V_e^* P_e)). By (A3), since beta(1 - Sc) = beta|.|^2/2, for every field
 (1) c_e <= 2 g_e + C L^a (plaquette terms in the range of e), g_e <= 2 c_e + C L^a (the same), c_e the true kernel term.
The terms g_e have range one cell. Let Y be the sum of the G terms built from held links only: held g_e within J + 1 cells of D and held plaquettes within 2J + 2 cells of D.
*Filling.* Fill the inside links as in F22 Lemma 1. The G terms containing an inside link then sum to at most K_1 Y + C beta L^2 E_V(D) (the kernels g_e among them are 0). By (1), X_D <= C L^a [K_1 Y + C beta L^2 E_V(D) + Y].
*Perturbing* the inside links by rho as in F22 Lemma 2 changes the G terms by little, and (1) holds for the perturbed field. So no regularity of Q is needed, and with K = C L^a K_1
 P(X_D >= T | V, held links) <= exp(-T/2 + K Y + M_D), M_D as in F22 with a power of L more.
*Iteration.* D_r = cube of radius r, X(r) = X_(D_r). Every G term in Y for D_r is made of links outside D_r. Bound it by (1): the true terms used lie within 2J + 3 cells of D_r, and since both cells of a held g_e are outside D_r, its true kernel and the range of that kernel reach at most J cells into D_r. So with J' = 2J + 4 all of them are in X(r + J') and none is in X(r - J'):
 Y <= C L^a (X(r + J') - X(r - J')).
Hence, off an event of conditional probability e^(-s), X(r - J') <= X(r) <= 2K C L^a (X(r + J') - X(r - J')) + 2M + 2s. This is F22's recursion with steps 2J', started at r = J'; it gives the Theorem with K replaced by C L^a/kappa. The Corollary follows, revealing balls at mutual distance more than 2R + 2J'. []
**Corollary (V).** F23 Theorem 1 and its consequences A to D hold for such a step.
*Proof.* Let r* be the first r = J', 3J', 5J', ... with X(r) + 1 >= 8 K Y(r). It exists by the same growth argument: if not, X(r - J') + 1 < 8KC L^a (X(r + J') - X(r - J')). Y(r) is made of held links and of V outside D_0, so it is the same for V and V'; so are the true terms not in X(r). The rest is as before.
For B, define b as the least value of X over D_0 enlarged by J' (the change of V stays in D_0). This is allowed because r* >= J'. Then b >= c kappa beta delta'^2 L^(-a), since |V_p - 1| is at most a sum of |V_e^* Q_e - 1|, C L^3 max|U_q - 1| (A3) and at most C L^2 terms |U_q - 1|. []
**Corollary (V).** F25 Theorem 1 and its Corollary hold, with D_0 the cells within J + 1 of P and the constant in R enlarged so that R exceeds J + 2 with room.
*Proof.* The flip multiplies by -1 the fine links crossing the faces of the links in T. Farther than J cells from P these signs have product 1 around every fine plaquette in the range of a kernel; so there Z_l is unchanged by the signs, smoothing commutes with them, and Q_e changes by the sign that P_e gets. So V and V^T differ only in terms contained in X(D_0). The rest is as in F25: with the flipped held links Y(r) is the same, because its terms are at distance from P. []

## 3. Locality and curvature of the effective action
**Theorem 2 (V).** F24's Theorem and Corollary hold for this step (other C, a).
*Changes in the proof.* The law of the fine field given V is Markov with range J cells. So the layers Lambda and the two held end layers of W are taken 2J cells thick, W keeps a further J cells from the outer edge of the ball, and each round of the coupling uses R_1 + 4J cells. The inside laws for V and V' agree for balls of radius at most d - J - 2, so the constant 16 becomes C.
*Step 2 (convexity).* On K, in the gauge of (A4), w_e = log(Q_e V_e^*) = O(L^a (eps_2 + delta)), and by (A4) its first derivative is A_e + O(L^a (eps_2 + delta)), A_e the derivative at X = 0. So the second variation of c_e is kappa beta |A_e Y|^2 + O(kappa beta L^a (eps_2 + delta)) |Y|^2.
To first order, and up to C L^a delta |Y|, smoothing changes links by sums of curls. So |A_e Y - P_e Y| <= C L^a sum |curl_V Y| + C L^a delta |Y|, P_e Y the first variation of P_e. Hence kappa |P_e Y|^2 <= 2 kappa |A_e Y|^2 + C L^a (curl terms) + small, and the lower bound m |Y|^2 follows from F24's argument with the single central crossing link in place of the average over the face. Steps 1, 3, 4 use only range, m and the norm of the Hessian. []
**Theorem 3 (V).** F27 holds for this step, with A_e as above.
*Changes.* First part: Q_e V_e^* at X = 0 is not exactly 1 but exp(w_0), |w_0| <= C L^a delta <= C L^a beta^(-1/2). This adds a constant to Im q_e, which drops out of the covariances, and O(L^a/beta) to Sc q_e. Both are within the errors allowed.
Second part, lower bound of K_1. At V = 1 smoothing acts on F = curl X as (1 + h Delta)^N, because F is closed. F26's use of Jensen fails here: the weights are not uniform over the offsets in a cell. (An earlier draft claimed it.) Instead, at coarse momentum k let p_n = (k + 2 pi n)/L be the fine momenta. Then curl A X in the plane (m, m') is the sum over n of w_n F_mm'(p_n), with |w_0| <= 1.
 If n has a component in the plane, w_n = O(L^a |k|) (form factor of the L x L square). If n is not 0 but has none, closedness gives p_r F_mm' = -(p_m F_m'r + p_m' F_rm) with p_r of order 1/L or larger and p_m, p_m' = O(|k|/L), so |F_mm'(p_n)| <= C|k| |F(p_n)|.
 Cauchy-Schwarz: |curl A X|^2 <= (1 + C L^a |k|^2) |curl X|^2. So K_1^(k) >= |k|^2 (1 - O((L/kappa)^a |k|^2)), which is all that is used. (N, referee: with a hard constraint the ratio stays <= 1 for L = 3, 5, 7 at five momenta; f29/k.py.)
Upper bound, gauge annihilation, evenness (A1): as before. []

## 4. Meaning and next
- The step now has all of: rare bad fine fields given a good output (F22), suppressed isolated bad outputs and centre tubes (F23, F25), a local effective action across good shells (F24), curvature beta K_V + O(beta^(1/2+)) (F27), full lattice symmetry, and in the numbers of F28 no spurious growth with L of its one-loop part (N, L = 3, 5, 7; one plane).
- All for one step from the original measure, L up to a power of beta. Everything is true for U(1) too. Nested steps (F23 Theorem 2) are not redone.
- NEXT: (a) error o(1) at V = 1; (b) proof that the one-loop number is -(11/(3 pi^2)) log L + O(1) for this step, uniformly in L (F28's split: vacuum polarisation plus a kernel part that must be shown bounded).
- OPEN as before: dense bad clusters, restarting from S_eff, and everything beyond scale beta^c, where the gap is.

## Referee note
One fresh pass, Dec 30: Lemma 1, (A3), (A4), Theorems 1 and 2 upheld with corrections to ranges and starting radii. The lower bound in Theorem 3 was wrong as argued and is replaced by the referee's argument above, which I rechecked. The least action b in F23 B needed a larger set.
