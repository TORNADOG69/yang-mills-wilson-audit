# Large fields in the one-step fiber are local: a big fiber link forces a big plaquette nearby (2026-12-13)

Stacked on #92. Checker: `check_fiber_large_field_20261213.py` (about 2 s, seven PASS lines).

## Why

#91 handles small fields to all orders and #92 shows the real fiber action is analytic near flat with
explicit constants. What is left of the single-scale step is the large-field part: configurations where
some fiber link is far from the background, and the second pivot root found in #92 §6. For a polymer
expansion those regions need two things: they must be local, and each bad block must cost a factor
e^{-c beta eta^2}. This note proves both for the comb-gauge block spin of #78, with explicit constants.
No smallness of the fields is assumed anywhere.

Setting and notation as in #92: tree links fixed at the flat (possibly twisted) background U0, block
spins fixed at the background values V0, pivots solved from the constraint. Norms are the quaternion
norm, so |U - 1|^2 = 2(1 - q_0(U)) and the Wilson action of a plaquette is beta |U_p - 1|^2 / 2.

## 1. Plaquette-swap lemma

Let A and B be two lists of positive lattice steps from the same site x with the same multiset of
directions (two monotone paths with the same ends). Turning A into B by adjacent swaps (bubble sort),
each swap of two different directions replaces a corner by the opposite corner of one plaquette p and

    hol(A) hol(B)^-1 = prod_moves g_k hol(p_k) g_k^-1,   g_k = holonomy of the prefix,

so |hol(A) hol(B)^-1 - 1| <= sum_k |hol(p_k) - 1|. The number of plaquettes is the inversion count.
(Checker line 1 verifies the identity on random configurations to 4e-15.)

## 2. Every fiber link and pivot is controlled by nearby plaquettes

Block Y, sites x = Y + r with r in {0,1}^4; comb(r) is the list of set directions in increasing order.

- Internal fiber link (x, i) with r_i = 0: A = comb(r) + [i], B = comb(r + e_i). B and the steps of A
  before i are tree links, so |U_l - U0_l| = |hol(A) hol(B)^-1 - 1| <= sum over at most
  #{k > i : r_k = 1} <= 3 plaquettes.
- Pivot of edge (Y, m): the comb paths satisfy Pi_r = H_r Pi_0 with H_r = hol(A_r) hol(B_r)^-1,
  A_r = comb(r) + [m, m], B_r = [m, m] + comb(r). This uses 2 #{k != m : r_k = 1} plaquettes, 3 on
  average over r. Put hbar = (1/16) sum_r H_r and sbar = (1/16) sum_r (plaquette sums). The block-spin
  constraint gives Pi_0 = conj(hbar)/|hbar| V0, so

      P = U_t^-1 conj(hbar)/|hbar| V0,   |P - P0| <= sbar / (1 - sbar)   when sbar < 1.

  (If hbar = h_0 + h_vec with |hbar - 1| <= sbar < 1, then h_0 > 0 and the angle phi of hbar has
  tan phi <= sbar/(1 - sbar).) This is an exact formula for the pivot from plaquette holonomies only.
- Crossing fiber link (x, i) with r_i = 1, r != e_i: A = comb(r) + [i] from Y, B = [i, i] + comb(r - e_i),
  which runs through the tree link U_t, the pivot of (Y, i), and the tree of block Y + 2e_i. Then
  |U_l - U0_l| <= (sum over #{k > i} + 2 #{k < i} <= 6 plaquettes) + |P - P0|.

(Lines 2-4: areas are 3, 6 and 3 on average; the pivot formula agrees with #92's + root to 6e-16; the
link bounds hold, with equality for links whose loop is one plaquette, so they cannot be improved
link by link.)

Theorem 1. Let N(Y) be the 62 plaquettes used above for block Y and eps = max over N(Y) of |U_p - 1|.
If eps <= 1/6, every fiber link and every pivot of block Y satisfies

    |U_l - U0_l| <= 6 eps + 3 eps/(1 - 3 eps) <= 12 eps,

and each pivot is on the + root of #92. (Line 5; on random fibers the bound is loose by a factor of
about 10, which is fine.)

Corollary (the second root is large-field without any smallness assumption). If the pivot of (Y, m)
is on the other root, then sbar >= 1, so some plaquette of N(Y) has |U_p - 1| >= 1/3, that is
beta (1 - q_0) >= beta/18. (Line 6. At flat #92 gives the sharper 6 beta per flipped pivot.)

## 3. Large-field activity

Call block Y bad if some fiber link or pivot of Y has |U_l - U0_l| > eta, with eta <= 2. By Theorem 1,
some plaquette in N(Y) has |U_p - 1| > min(eta/12, 1/6), so its action is at least beta eta^2 / 288.
Each plaquette lies in at most K = 2 of the neighborhoods N(Y) (line 7, on 6^4 and 8^4). So for any set
B of bad blocks,

    e^{-beta S} <= e^{-|B| beta eta^2 / 576} e^{-beta S'},

with S' >= 0 the action of the remaining plaquettes. In #91/#92's rescaled fields b = sqrt(beta) a,
a link with |b_l|_2 > rho has |U_l - U0_l| = 2 sin(|a_l|/2) > (2/pi) rho / sqrt(beta), so taking
eta = (2/pi) rho / sqrt(beta) the suppression is e^{-|B| rho^2 / (576 pi^2/4)} = e^{-|B| rho^2 / 1422}.

## 4. What this does and does not give

Does: large fields in the one-step fiber are local (a bad block is witnessed by a big plaquette within
its 62-plaquette neighborhood, overlap 2), each costs an explicit Gaussian factor in rho, and the second
pivot root is a large-field event for every configuration, not just near flat. Together with #92 (small
fields analytic, explicit polydisc) and #91 (small-field cluster expansion), all the pieces of a
single-scale small-field/large-field split now have explicit constants.

Does not: (1) To turn the Boltzmann bound into a polymer activity one also needs a lower bound on the
small-field normalization, roughly (c/beta)^{3/2} per fiber link (45 fiber links per block), so the
activity is about (C beta)^{67.5} e^{-rho^2/1422} per bad block. That is small once rho^2 >> log beta.
This lower bound is standard but is not written out here. (2) The conditions rho^2 >> log beta (large
fields rare), rho^3 / sqrt(beta) << 1 (small-field interaction small, #92) and rho < R sqrt(beta) (#92's
polydisc) are compatible for large beta, for example rho = beta^{1/7}. With the crude constants here the
threshold beta is astronomically large; nothing has been optimized. (3) This is one RG step at a fixed
flat block spin. Uniformity over many steps with a running coupling, and general (non-flat) block spins,
are Balaban's full program and remain open. Nothing here touches the mass gap directly.

## 5. Labels

- Proved: the plaquette-swap lemma, the exact pivot formula from plaquette holonomies, Theorem 1, the
  corollary on the second root, and the large-field suppression e^{-|B| beta eta^2/576} (the overlap
  K = 2 and |N(Y)| = 62 are a finite count, done by the checker).
- Checked numerically: lines 1-7.
- Guess / not done: the small-field normalization lower bound and the explicit beta window; that this
  single-step split extends across scales.

## Running the checker

    python3 check_fiber_large_field_20261213.py

Needs NumPy and SciPy, plus #92's `check_fiber_pivot_analyticity_20261213.py` and #78's
`check_flat_harmonic_parity_20261213.py` in the same folder. Seven PASS lines, ends with "All checks passed.".
