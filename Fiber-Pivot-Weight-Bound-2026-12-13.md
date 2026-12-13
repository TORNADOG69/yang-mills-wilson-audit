# The pivot-weight bound (H_J) of #96, proved (2026-12-13)

Stacked on #96 (large-field decoupling). Checker: `check_fiber_pivot_weight_bound_20261213.py` (9 checks,
about 25 s).

## What this is

#96 showed that bad blocks cost e^{-a(beta)} each, uniformly in volume, assuming one hypothesis:

**(H_J)** For a set B of bad blocks and any values of the fiber links outside B,
∫ prod_{B fiber links} dHaar prod_{e touches B} w_e <= c_J^{#e}.

Here w_e = sum over roots with x > 0 of x^3/(4 sqrt D) is #92's pivot weight. It is unbounded
(w ~ D^{-1/2} as D -> 0), so (H_J) needed a real argument. This note proves it with

    ∫ prod w_e  <=  K^{3|B|},     K = 4.7e15   (log K = 36.1),

i.e. c_J = K^{3/7} = 5.2e6 per edge. The constant is crude, but the bad-block exponent in #96 is
rho^2/1422 with rho ~ 10^4.45, so it changes nothing: #96 still closes at beta = 10^55 (proved
constants) and 10^44.75 (checked corridor norm). With this, #96's decoupling theorem is unconditional
except for #95's numeric symbol floor.

## 1. Structure (checked exactly on 6^4)

For edge e = (Y, m), with k running over the 7 non-pivot transverse offsets,

    Sigma_e = 2 P + sum_k ( I_k C_k + C_k J_k ),

where P is the pivot, C_k the crossing m-link (in this edge only), I_k the internal m-link of Y and J_k
the internal m-link of Y2 = Y + 2e_m (check 1). Every non-tree link of e is an m-link, so the
directions m do not interact. I_k and J_k are both tree links or both not; the number of non-tree
offsets is 7, 6, 4, 0 for m = 0, 1, 2, 3. A non-tree internal link of block Y lies in exactly two edges:
(Y, m) and (Y - 2e_m, m).

w_e is the density of the direction Sigma_e/|Sigma_e| at the block spin V_e when P is Haar (#92 check 4:
the Jacobian of P -> V is 4 sqrt(D)/x^3), with respect to normalized Haar on S^3.

## 2. The invariance identity (proved)

**Lemma 1.** Fix I_k. If C_k and J_k are Haar and independent, then q_k = I_k C_k + C_k J_k has the law of
U + U' with U, U' independent Haar ("universal law"). The same holds if C_k and I_k are random and J_k is
fixed.

Proof. T = C_k J_k is Haar for each fixed C_k, so T is independent of C_k. Then q = I_k C_k + T is a sum of
two independent Haar elements. The other case is symmetric with S = I_k C_k. ∎

**Corollary.** For an edge whose pivot, crossing links and one side's internal links are random (the
other side fixed at anything), E[w_e] = 1 exactly.

Proof. 2P (P Haar), 2C_k (tree offsets) and the universal law are each invariant under left
multiplication by a unit quaternion. So is their independent sum Sigma_e, and the direction of Sigma_e
is uniform on S^3. Its density at V_e is 1, and that density is E[w_e]. ∎

Check 2 confirms the mean is 1 to Monte Carlo accuracy for both sides, with the fixed side far from flat.

## 3. Ordering the variables along chains (proved)

Fix a direction m <= 2 (m = 3 edges depend on their own crossing links only, so each gives exactly 1).
The bad blocks on a line in direction m form chains Y_1, ..., Y_n of consecutive blocks. Each chain has
edges e_1, ..., e_n (owned by Y_j) and, unless the chain wraps the torus, one corridor edge
e_0 = (Y_1 - 2e_m, m) that sees B only through the internal links I_1 of Y_1. Edge e_j depends on the
B variables C_j, I_j, I_{j+1}.

Assign disjoint variable sets:

- e_0 gets I_1.
- e_j gets C_j and I_{j+1} for 1 <= j < n.
- e_n gets C_n.

Then integrate in the order e_n, e_{n-1}, ..., e_1, e_0:

- e_n: its crossing links appear nowhere else. The result is F_n(I_n), not uniformly bounded.
- e_{n-1}: Hölder over (C_{n-1}, I_n) gives ‖w_{e_{n-1}}‖_s ‖F_n‖_{s'}, uniform in I_{n-1} (section 4).
- e_{n-2}, ..., e_1: exactly 1 each, by the Corollary.
- e_0: E[w_{e_0}] <= a constant (section 4).

For n = 1, Hölder joins e_0 and e_1 directly. For a chain that wraps the torus (no e_0), leave I_1
unassigned and integrate it last.

So each chain costs at most K_m = max(E[w_{e_0}] ‖w‖_s ‖F‖_{s'}, ‖w‖_s ‖F‖_{s'}). There are at most 3|B|
chains with m <= 2.

## 4. The constants (proved, using Nicholson's theorem)

Notation: h(a) = w as a function of a = Sigma - 2P, |a| <= 14, |Sigma| <= 16.

**(i) Integrability of h.** h <= 2048/sqrt(D) with D = 4 - |v|^2. So

    ∫_{|a|<=14} h^s  <=  I_s = 2048^s · 28 · 4 pi · 8 · 2^{-s} · B(3/2, 1 - s/2)/2,

which is finite for s < 2. Check 6 shows the true integral is far smaller.

**(ii) Bounded densities.** The universal law has radial density sqrt(1 - r^2/4)/(pi^3 r) and
‖f_U‖_2^2 = 2/pi^4 (check 4). Any independent sum that contains two universal laws, or four uniform unit
quaternions, therefore has sup density <= 2/pi^4 (Cauchy-Schwarz). This covers:

- e_{n-1} after averaging over (C, I_n): 7, 6 or 4 universal terms.
- e_0 after averaging over I_1: a = c + sum of 7, 6 or 4 uniform unit quaternions.

So ‖w‖_s <= (2/pi^4 · I_s)^{1/s} and E[w_{e_0}] <= 2/pi^4 · I_1.

**(iii) The chain end.** In F_n, the term q_k = L_k C_k with L_k = (X -> I_k X + X J_k). Its singular
values are 2|cos((alpha_k -+ gamma)/2)|, where alpha_k and gamma are the rotation angles of I_k and J_k
(check 3). Let c_k be the smaller one over 2, and eps_* the second largest c_k over the 7 offsets (tree
offsets have c = 1). The Fourier transform of uniform S^3 is 2 J_1(t)/t. Nicholson's theorem (t (J_1^2 +
Y_1^2) is decreasing) gives |2 J_1(t)/t| <= min(1, K_B t^{-3/2}) with K_B = 1.7933 (check 5). Hence

    sup density of 2P + q_a + q_b  <=  Phi(eps_*)/(8 pi^2),   Phi(eps) <= 0.075 + 0.72 eps^{-5/2} (closed form),

and the direction density is <= (pi^2/2) 16^4 times the sup density. Under Haar on I_n,
P(c_k < delta) <= (16/pi) arcsin(delta) for every gamma (check 3). So:

- P(eps_* < delta) <= 8 p^6 for m = 0.
- P(eps_* < delta) <= p^6 for m = 1, since one tree offset is always good.
- eps_* = 1 for m = 2.

With s' = 2.25 (so 2.5 s' < 6), a dyadic sum plus a geometric tail gives ‖F_n‖_{s'} <= 4.4e6 (m = 0),
1.8e6 (m = 1) and 2.7e3 (m = 2). This is uniform in the fixed side J, so it does not need J to be small.

**(iv) The chain constant.** With s = 1.8 the bounds are ‖w‖_s <= 2.3e4 and E[w_{e_0}] <= 4.6e4, so
K_m <= 4.7e15, 1.9e15 and 2.9e12 for m = 0, 1, 2 (check 7).

## 5. Labels

**Proved:**
- The bound ∫ prod w <= K^{3|B|} with K = 4.7e15, uniformly in everything outside B.
- Lemma 1, the exact identity E[w_e] = 1 for interior chain edges, and the chain ordering.
- All constants. The only outside facts used are Nicholson's monotonicity theorem for Bessel functions
  (Watson 13.74) and standard values of J_1(1) and Y_1(1).

**Checked (numeric):**
- The structure identities on 6^4 at flat background.
- The identity mean = 1 (Monte Carlo).
- The singular values, the degeneracy probability, the universal density, the Bessel envelope and the
  closed forms (all against direct computation).

**Not claimed / open:**
- The structural check is at flat background. The proof only uses that each edge's pivot enters as 2U_tP
  (#92) and that the other paths are fixed unitaries times I C or C J. Lemma 1 and the singular-value
  bound survive fixed transports, so the argument should carry over to twisted and general small-field
  block spins. #96's vanishing gradient (Theorem 2) is still flat-only.
- #95's symbol floor is still numeric.
- Large-field polymers inside #91's twist expansion, and multi-step RG (Bałaban), are untouched.
- Nothing here bears on the mass gap directly.

## Running the checker

    python3 check_fiber_pivot_weight_bound_20261213.py

Needs NumPy and SciPy, with the #92 and #96 checkers in the same folder (they are on the base branches).
About 25 s. It prints one PASS/FAIL line per check.
