# E38. The step from box n to n + 1 reduced to one correlation in the seed box; how many functions must be tuned
(Dec 31) Labels V, N, C. **Not a gap proof.** Continues E36, E37. One hostile referee pass, all corrections applied. Corrected again on Dec 31 after a second reading (F59): the end value of beta in (CORR) must not be a constant times log(1 + 1/n). SU(2) Wilson type action, n >= 2.

## Verdict
1. **Lemma 2 of E36 extends to the path, with the sum of all layers inside (V, section 2).** The bound is
 |dz/dtheta| <= 2 s [nu (1 + nu) G]^(1/2), nu = nu(s) of the SAME box, s its time length,
 G = one correlation of the summed insertion with itself at time distance s/2.
2. **No gap or seed at any other size is needed: the prefactor contains only nu(s) of the same box,** and a seed gives nu <= .0223. E36 had nu(n - 2t), at a shorter time. That shorter time has moved into G: its vacuum-to-excited elements have weight e^(-s omega/2) and are not controlled by the seed. So a bound on G is a real input at time distance s/2.
3. **Needed size: G <= C n^(-4 - eps), eps > 0** (integrated over theta: sum over n of 2 s [nu(1+nu)G]^(1/2) finite). **The raw insertion just misses:** in a free scalar stand-in for Maxwell its G is of order n^(-4) (N), which would give an error c/n per step, a logarithm too much. The missing power sits only in terms that do not move levels, and they may be removed by a commutator (V, section 3). The part that moves levels is of order n^(-8) there (N).
4. **One function beta(theta) is not enough on this path; three are expected to be (C, section 4):** beta(theta), the time length s(theta), and a layer coupling c(theta). Without c the bound of Lemma 1 is of order 1/(n beta) per step, and the sum still diverges, like log log n.
5. **What is left (OPEN):** a bound G_X <= C n^(-4-eps) in a box where the coupling at the box scale is of order 1. Free of the gap in form (C). Hidden states would show as a large G_X.

## 1. The path used here
Space: the product grid of E37, sides 2n unit steps and two layers of thickness theta. Time: unit steps, no layer. T_theta = transfer matrix of one unit step, positive, with real powers of trace class. s(theta) smooth, s(0) = n, s(1) = n + 1; beta(theta) smooth on (0,1], beta(0) = beta, beta(1) = beta + a log(1 + 1/n).
 M_theta = T_theta^(s(theta)), z_theta = 2 log Tr M_theta - log Tr M_theta^2.
Endpoints: z(n, beta) and z(n + 1, beta) at the shifted coupling (V: E37 Lemma 1 (iii) gives convergence of Tr T_theta^k, normalised, for every integer k >= 1; so the measures sum mu_i^2 delta(mu_i) converge weakly, hence the traces of all real powers >= 2).
Let T-hat = T_theta/(largest eigenvalue), eigenvalues e^(-omega_i), omega_0 = 0 < omega_1 <= ..., nu(t) = sum_(i>=1) e^(-t omega_i), nu = nu(s). A dot is d/dtheta.
 **dz/dtheta = -2 sum_(i>=1) [w_i/(1 + nu(s)) - w_i^2/(1 + nu(2s))] (s omega_i)', w_i = e^(-s omega_i)** (V, E37 Theorem 2).
So z is stationary if all s omega_i are: every energy times the time length stays fixed.

## 2. The bound
Put s-dot/s = kappa. For tau >= 1 let
 C_tau = T-hat^((tau-1)/2) (T-hat)' T-hat^((tau-1)/2) - kappa omega-hat e^(-tau omega-hat), omega-hat = -log T-hat.
Then <i|C_tau|i> = -e^(-tau omega_i) (omega_i' + kappa omega_i) for every i, and it vanishes for i = 0.
**Lemma 1 (V).** For s >= 2, at any value of z_theta,
 |dz/dtheta| <= 2 s nu(s)^(1/2) ||C_(s/2)||_HS, and ||C_(s/2)||_HS^2 = (1 + nu(s)) G,
 (1 + nu) G = Tr[ (T-hat)' T-hat^(s/2 - 1) (T-hat)' T-hat^(s/2 - 1) ] + 2 kappa sum_i omega_i omega_i' e^(-s omega_i) + kappa^2 sum_i omega_i^2 e^(-s omega_i).
*Proof.* The bracket is at most w_i in absolute value. So |dz/dtheta| <= 2 s sum e^(-s omega_i) |omega_i' + kappa omega_i| = 2 s sum e^(-(s - tau) omega_i) |<i|C_tau|i>| <= 2 s nu(2s - 2 tau)^(1/2) ||C_tau||_HS. Take tau = s/2: 2s - 2 tau = s. The second line is Tr C^2 written out. []
**Reading.** (T-hat)' is the insertion, in one time step, of the theta-derivative of the action: the plaquettes of all three space layers, plus the change of beta everywhere, minus the vacuum value. The first term is its correlation at time distance s/2 in the box of time length s. The other two terms are derivatives of Tr T-hat^s at the same s: sum omega^2 e^(-s omega) is the second s-derivative, and sum omega omega' e^(-s omega) = (1/s) (d_s d_theta - (1/s) d_theta) Tr T-hat^s, d_theta at fixed s. They put in the time direction, so all four directions and beta are in one square. The energy term contains log T, which is not known to be local. For non-integer s the first term is a trace with real powers, log-convex in the power, so bounded by its values at neighbouring integers (V). For s >= 4 the two insertions are at least one step apart. No power of the volume appears beyond what G itself contains; counting gives G of order n^(-4) for the raw insertion, with no volume factor (C).

## 3. The insertion may be changed by a commutator
**Lemma 2 (V).** Lemma 1 holds with C_tau replaced by C_tau + T-hat^((tau-1)/2) [X, T-hat] T-hat^((tau-1)/2) for any X defined on the eigenvectors of T-hat with finite <i|X|i>, commuting with the gauge projection, for which this is Hilbert-Schmidt (||.||^2 = Tr C* C). Gauge invariant first order operators with smooth coefficients qualify. The infimum over X of the squared norm is the sum of the diagonal part, sum_i e^(-s omega_i)(omega_i' + kappa omega_i)^2, for degenerate levels in the basis that diagonalises (T-hat)' in the block.
*Proof.* A commutator with T-hat has no diagonal elements in its eigenbasis. X_il = C_il/[(mu_i - mu_l)(mu_i mu_l)^((tau-1)/2)] on finitely many levels, mu the eigenvalues of T-hat, removes the rest in the limit. []
**Which X (C).** The layer in direction i is the pressure T_ii on a plane. Let xi_i(x_i) be the periodic sawtooth with xi_i' = delta(planes) - 1/(n + theta). Conservation of the stress gives: plane of T_ii = (1/(n + theta)) times the space integral of T_ii + time derivative of the integral of xi_i T_0i. The last term is a commutator with X = sum_i integral xi_i T_0i. What remains is (1/(n + theta)) times the integral of T_11 + T_22 + T_33 and, with kappa = 1/(n + theta), T_00 (Euclidean sign), minus a times the action: zero up to operators of dimension 6, second order in the layers, and the plane terms of section 4.
**Sizes in a free scalar stand-in for Maxwell (N, seed_box_correlation_check.py).**
| n (theta = .5) | n^4 x diagonal part, one particle | n^4 x off-diagonal part, hopping terms only, up to a field rescaling |
|---|---|---|
| 4 | .72 | 1.6 |
| 8 | .015 | 2.1 |
| 12 | .0024 | 2.2 |
So the diagonal part falls like n^(-8), the off-diagonal part without X like n^(-4). Pair terms, left out here, have the same power and are about 13 times larger (referee, N). **With a local sawtooth X both fall about like n^(-7) (referee, N, n = 8 to 16).** (One layer direction and one polarisation in the last column, continuous-time frequencies: for the scaling only.) The total change obeys n^3 dz/dtheta = -62 to -13 on this path for n = 4 to 16, and Lemma 1 with the diagonal part is above it by a factor 5 to 10 (free modes are not seeds: nu = 1.7 to 4).
**(CORR)** Define (1 + nu) G_X = || C_(s/2) + T-hat^((s/2-1)/2) [X, T-hat] T-hat^((s/2-1)/2) ||_HS^2. There are X_theta, a sum over sites of local first order operators, and beta(theta), s(theta), c(theta) (section 4) with beta(0) = beta, beta(1) = phi_n(beta) as below, s(0) = n, s(1) = n + 1, c(0) = c(1) = 0, such that G_X <= C n^(-4 - eps), or at least its square root is integrable in theta with that size, at seeds n >= n_1, beta >= beta_1. (Near theta = 0 the insertion has terms in 1/theta and 1/theta^2; their integrability is part of the assumption. For arbitrary X this is a weaker statement about levels alone, and suffices for the Corollary.)
**End value (corrected).** With beta(1) = beta + a log(1 + 1/n) and a constant a, (CORR) is expected to be false (C): the true shift has a two-loop term of relative size 1/beta, so every energy is off by 1/(n beta) per step, G_X stays of order n^(-4) beta^(-2) whatever X, s, c are, and the errors add up like log log n. Let l(beta) = -log Lambda(beta), Lambda = beta^(51/121) e^(-3 pi^2 beta/11). Require phi_n continuous and increasing, and |l(phi_n(beta)) - l(beta) - log(1 + 1/n)| <= d_n with sum d_n <= D. The two-loop value has d_n = 0 and leaves relative errors of order 1/beta^2, summable; a tuned value can remove them.
**Corollary 3 (V).** (CORR), with 2 (n+1) (.0223 x 1.0223)^(1/2) sum of the integrals of G_X^(1/2) at most r, and a first box for all beta in an interval starting at beta_1 of length log(1 + 1/n_1) + 2D in the variable l, give a gap m >= c Lambda(beta) at every beta >= beta_1. (Covering: E40.)
Expected (C), once c(theta) is tuned: G_X of order n^(-6) beta^(-2).

## 4. How many functions
Gauge invariant operators of dimension 4 or less that respect the symmetry (cubic group, reflections, time reversal, charge conjugation): the constant, E^2 and B^2. In covariant words: the constant, the action density and the energy density T_00. **So there are two marginal operators in the bulk.** (V as a count of quadratic invariants; that nothing else matters at the scale of the box is C.)
- The constant moves all levels alike and is gone.
- The action density is absorbed in beta(theta).
- The energy density changes the ratio of space and time units, omega_i -> (1 + e) omega_i for all i. It is absorbed in s(theta). On E37's grid, with a layer in time as well, the symmetry of the four directions forbids it. Here time has no layer, and quantum corrections make the effective thickness of a space layer theta (1 + O(1/beta)), so s(theta) = n + theta has to be corrected by O(1/beta) between the ends.
- **On the planes of the layers** the same count gives two operators for each plane, the pressure through it and the action density. To first order the pressure acts like its average over the box, up to a commutator. **The action density on a plane does not:** it splits the doublets p, -p at first order. This is invisible in the trace, so in z, but it contributes n^(-4) beta^(-2) to G_X, since Lemma 1 takes absolute values level by level. (Referee, N, free stand-in: n^4 times the sum is .28, .39, .43, .45 at n = 4, 8, 12, 16, and goes to 0 after averaging over doublets.) So a third function is needed: **c(theta), c(0) = c(1) = 0, a relative change 1 + c(theta)/beta of the couplings of the plaquettes in and next to the layers,** the same for all planes. The transfer matrix stays positive and the end points do not change. Or Lemma 1 is replaced by a version that averages over nearly degenerate doublets first.
- Where two layers cross: two-dimensional surfaces with operators of dimension 4 of their own, relative size n^(-2), G of order n^(-6) beta^(-2).
**So: beta, s and the layer coupling c serve all low levels up to n^(-2) (C).** Levels above a few times 1/n enter with weight e^(-s omega_i), and their errors grow like a power of n omega_i.
**A test that can fail.** Fix beta-dot and s-dot from two zero-momentum levels in different symmetry channels, with s d omega/d beta not small. Then (s omega_i)' must vanish up to n^(-2) for a third zero-momentum level, or for the mean over a p, -p doublet. The splitting of the doublets fixes c-dot. A theory with a second coupling (mixed action near its end point, a scalar) fails this. It needs no gap.

## 5. Does it need the gap?
- In form no (C): with beta_1 above every transition, a theory at an infrared fixed point should obey the same bound on G_X. It has no seed.
- Used at seeds only, in one box. But the seed box has its coupling at scale n of order 1. An expansion in 1/beta controls G_X only in boxes much smaller than that (OPEN even there with constants; it is Balaban type work with two insertions at a macroscopic distance, which is easier than a free energy).
- Hidden states: a level that falls fast has a large (s omega_i)' and appears in G_X with weight e^(-s omega_i). (CORR) contains their exclusion at the points of the path. Left to the separate work on them.
Code: seed_box_correlation_check.py.
