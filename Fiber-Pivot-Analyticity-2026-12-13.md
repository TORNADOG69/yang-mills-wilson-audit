# The one-step fiber is algebraic: closed-form pivot, explicit polydisc, cubic remainder (2026-12-13)

Stacked on #91. Checker: `check_fiber_pivot_analyticity_20261213.py` (about 6 s, seven PASS lines).

## What this is for

#91 proved the decay-rate statement for all orders of the small-field cluster expansion together, under
hypothesis (H3): the interaction factor is analytic with a uniform bound. Its last section said the open
fiber-specific step is to show the real one-step fiber action has that analyticity near the flat
configuration, with explicit constants. This note does that for the action part of the fiber, and finds
one thing #78 and #91 did not account for (the second root, §6).

## 1. Setting

Fine torus Z_L^4, L even, SU(2) links written as unit quaternions. Blocks of side 2 with corners Y in
(2Z)^4. Comb gauge: the tree links of #78 are fixed at the background U0 (flat; on the twisted
background the direction-0 links with odd x_0 equal e^{i theta}). For each coarse edge (Y, m) the block
spin is the normalized average of 16 comb paths from Y to Y2 = Y + 2e_m, one for each r in {0,1}^4:

    mm = (1/16) sum_r Pi_r,   V = mm / |mm|,

and the fiber is {V(U) = V0 for every coarse edge}. The pivot of (Y, m) is the link P at Y + e_m in
direction m. Fiber links are the links that are neither tree nor pivot. This is exactly #78's build().

## 2. Lemma 1 (where the pivot sits)

The pivot of (Y, m) lies on exactly two of its 16 paths, r = 0 and r = e_m, once each, and on no path
of any other coarse edge. Both of those paths equal U_t P exactly, where U_t is the tree link at Y in
direction m. So

    16 mm = a + 2 U_t P,   a = sum of the other 14 path products.

Proof. The middle links of path r are the m-links at Y + r and Y + r + e_m. The second is the pivot iff
r = 0; the first iff r = e_m. Comb links step from Y (or Y2) in increasing directions, so the link they
use in direction i starts at Y + (r restricted to directions < i), never at Y + e_i; the same holds for
any other edge's pivot, which sits at Y' + e_m' with Y' even. For r = 0 the path is U_t P. For r = e_m it
is U_t P U(Y2, m) U(Y2, m)^-1 = U_t P. (Checker line 1, all 64 edges of the 4^4 torus.)

## 3. Lemma 2 (closed form)

Put a' = V0^-1 a = a'_0 + a'_vec and D = 4 - a'_vec . a'_vec. Then V(U) = V0 with |P| = 1 holds iff

    P = U_t^-1 V0 (x - a')/2,   x = a'_0 +- sqrt(D),   with mm = (x/16) V0.

Proof. mm must equal lambda V0 with lambda > 0, so 2 U_t P = 16 lambda V0 - a. Taking the quaternion
norm, |x - a'|^2 = 4 with x = 16 lambda, which is (x - a'_0)^2 + a'_vec . a'_vec = 4.

At the flat configuration a = 14 V0, D = 4, and the roots are x = 16 (P = P0) and x = 12 (P = -P0).
The + root is the small-field branch. Real solutions exist iff |a'_vec| <= 2. (Line 2: the formula meets
the constraint to 1e-15 on random configurations and reproduces the flat pivots. Line 3: the second
derivative of the action built from this formula equals #78's fiber Hessian to 5e-10, at theta = 0 and
0.7. So the closed form is the same fiber #78 linearized.)

## 4. Lemma 3 (Jacobian of the constraint)

In left-tangent coordinates on P, det dV/dP = 4 sqrt(D) / x^3 on the constraint surface. Flat value 1/512.

Proof. dmm = (2/16) U_t xi P, and |mm| = x/16, so dV V^-1 = (1/(8 lambda)) Im(xi~ Q) with xi~ = Ad(U_t) xi
and Q = U_t P V0^-1 = V0 (x - a') V0^-1 / 2, a unit quaternion. The map v -> Im(v Q) has determinant
q_0 |Q|^2 = q_0, and q_0 = sqrt(D)/2. So det = (sqrt(D)/2)(2/x)^3. (Line 4, finite differences, 4e-10.)

Integrating the pivot against delta(V - V0) therefore gives the weight x^3 / (4 sqrt D) on each root.

## 5. Explicit polydisc and the cubic remainder

Complexify: links become 2x2 complex matrices of determinant 1, fiber links U_l = exp(A_l) U0_l with
A_l = sum_k a_l,k (-i sigma_k), a_l in C^3. Norms are operator norms. Then ||A_l|| <= |a_l|_1 and
||U_l - U0_l|| <= e^{|a_l|_1} - 1.

Lemma 4. Each non-pivot path has at most 2 fiber links (the rest are tree links). Let eta0 solve
14((1 + eta)^2 - 1) = 1, so eta0 = 0.03510, and R = log(1 + eta0) = 0.03450. If every fiber link has
|a_l|_1 <= R, then for every coarse edge, with d = ||a - 14 V0||:

    d <= 1,   |D - 4| <= d^2,   |x - 16| <= d + d^2/2,   ||P - P0|| <= d + d^2/4,

and the + root, the pivot, the fiber action, log of the Jacobian and the Haar weight are analytic there.

Proof. Telescoping a product of links of norm <= 1 + eta gives ||Pi - Pi0|| <= (1 + eta)^f - 1, with the
inverse of a 2x2 SL matrix its adjugate, which has the same norm. For a quaternion q its coefficient norm
|q|_2 is at most its operator norm, so |a'_vec . a'_vec| <= d^2. Then sqrt(D) stays in Re > 0 with
|sqrt D - 2| <= d^2/2, which gives the rest. Haar in these coordinates is (sin s / s)^2 with s^2 = a.a,
analytic for |s| < pi; log J = log 4 + (1/2) log D - 3 log x is analytic since |D - 4| <= 1, |x - 16| <= 3/2.
(Line 5: random and aligned complex configurations at |a_l|_1 = 0.999 R. The aligned one reaches d = 0.999,
so the radius is essentially sharp for this bound.)

Theorem (cubic remainder). For a plaquette p with k fiber links and j pivots let
M_p = (1 + eta0)^k (9/4)^j - 1 (max over plaquettes M = 4.42). On the polydisc, |1 - q_0(U_p)| <= M_p, and
with t = max_l |a_l|_1 / R < 1,

    | S_p(a) - S_p^(<=2)(a) | <= M_p t^3 / (1 - t),

where S_p = 1 - q_0(U_p) and S_p^(<=2) is its Taylor polynomial of degree 2 (degrees 0 and 1 vanish).
Proof: Cauchy's estimate for zeta -> S_p(zeta a / t) on the unit disc. In rescaled fields b = sqrt(beta) a
the interaction of one plaquette is

    beta | S_p - S_p^(<=2) | <= M_p |b|^3 / (R^3 sqrt(beta) (1 - t)),   |b| = max_l |b_l|_1 < R sqrt(beta),

and the Haar and Jacobian terms are O(|b|^2 / beta) and O(|b| / sqrt(beta)) with explicit analytic
expressions. (Line 6: on a complex line the true remainder is at most 5e-5 of this bound; the bound is
crude, not tight, but it is a bound.)

So on the small-field region |b| <= rho, with rho a small power of beta, the fiber action is analytic in
a neighborhood of width about R sqrt(beta) - rho and its non-Gaussian part is O(rho^3 beta^-1/2) per
plaquette. That is the derivative bound #91 uses, with eps_f ~ rho^3 beta^-1/2, at every point of the
small-field region.

## 6. The second root is a large-field contribution

The fiber integral over the pivot is a sum over both roots of Lemma 2, edge by edge. #78 and #91 used only
the + root. Flipping the pivots of a set F of coarse edges to the other root keeps the block spin
(x = 12 at flat, lambda = 3/4 > 0), and it costs action. Each pivot has exactly 3 plaquettes that contain
no other pivot (those on the + nu side of the pivot link: their other links start at odd offsets, so
none is a pivot; the - nu side plaquettes contain the pivot of block Y + 2e_m - 2e_nu). A flipped pivot
turns each of those into q_0 = -1 at flat, cost 2 each. So

    Delta S(F) >= 6 |F|   at flat, and >= (6 - O(eta0)) |F| on the polydisc.

The parity map from flips to plaquettes is injective over GF(2) (no free flip pattern), checked on 4^4 and
6^4. So the extra roots form a polymer gas with activity at most about e^{-6 beta} per flipped pivot.
This is harmless, but it belongs in the large-field bookkeeping and was missing. (Line 7.)

## 7. What this does and does not give

Does: the fiber action near flat is an explicit algebraic function of the fiber links, analytic on an
explicit polydisc of radius R = 0.0345 per link (R sqrt(beta) in rescaled fields), with an explicit cubic
remainder bound, and the constraint Jacobian in closed form. So #91's hypothesis (H3) holds locally, with
eps_f ~ rho^3 / sqrt(beta), at every point of the small-field region.

Does not: (H3) asks for a strip around every real field. #91's proof integrates the Gaussian over all real
fields, and a small-field indicator is not analytic. Turning the local statement into #91's global one is
exactly the small-field/large-field split of Balaban. Large-field regions (fields outside |b| <= rho, and
the flipped roots of §6) have to be shown to be rare polymers with good activities, as #36/#45 sketch.
That is the remaining wall. Nothing here touches the mass gap directly.

## 8. Labels

- Proved: Lemmas 1-4, the cubic remainder theorem, the counting in §6 (every flipped pivot has 3
  single-pivot plaquettes), for the block-spin fiber of #78.
- Checked numerically: everything in lines 1-7, including agreement with #78's fiber Hessian and GF(2)
  injectivity of the flip-parity map on 4^4 and 6^4.
- Guess: that the large-field complement can be organized so #91 applies to the full fiber integral.
  This is Balaban's program and is not done here.

## Running the checker

    python3 check_fiber_pivot_analyticity_20261213.py

Needs NumPy, SciPy and #78's `check_flat_harmonic_parity_20261213.py` in the same folder (it uses its
build() for line 3). Prints seven PASS lines and ends with "All checks passed.".
