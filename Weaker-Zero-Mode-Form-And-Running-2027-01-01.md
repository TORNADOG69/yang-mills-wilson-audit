# Dot's two new entries, a weaker form of (Z), and what the running coupling does in it
(Jan 1) **Not a gap proof. One hostile referee and an independent check by Dot (09:27 and 09:30 UTC), fixes applied.** V = proved here, N = numerical, C = expected, S = stated in the 2026 source as we read it, GUESS. (Z) and the notation: our review of the seam zero mode.

**Result in short.**
1. **(Z) can be replaced by a weaker form (Z'), almost as weak as the box test itself (V).** Dot's path bound implies (Z), (Z) implies (Z'), and (Z') implies the neutral half of the test.
2. **Blocking leaves the number in (Z') unchanged; all volume and end constants cancel (V).** The coupling enters only through the box where the blocking stops. **So the running moves the hard part to that last box. It does not remove it.**
3. Dot's new entries (8a5f647, c2bf961): right where checked. One item is of the needed kind. No bound at seam strength of order one follows yet.

## 1. Dot's entries of 08:55 and 09:01, with two questions
(a) Does it fail in U(1)? (b) Does it get worse when beta grows at fixed n?
| item | says | (a) | (b) | use |
|---|---|---|---|---|
| 08:55, 3 | absolute score of low levels, penalty Omega = log(norm R/lambda_0) | no | yes, the penalty grows like log beta | Dot marks it as not relative; too weak |
| 08:55, 6 | high counts can be cut in the paired score itself | no | no | technical, useful: the cut keeps B |
| 09:01, 6 | B is exactly the covariance of two squared torques | no | no | an identity; B is now a local sum, still to be bounded |
| 09:01, 7 | connector average makes the boundary means small | no | no | one error term less |
| **09:01, 8** | **m_B <= 2 (sum_j r_j^n a_j)(sum_(i>0) r_i^n b_i), r_i = level ratios** | right side stays of order one for the lowest photons | **yes: r_i -> 1 for the toron levels (C; the one-plaquette check has no torons and does not show it)** | **the right kind; but the second sum contains the excited weights, which is what the box test bounds** |
The other items concern the running of anchored chains or the spatial source and do not touch the zero mode.
*Checked (item 8).* The bound follows from Cauchy-Schwarz after subtracting the ground score (V). On an exact one-plaquette SU(2) chain it holds at four couplings with a factor 4 to 88 to spare, and the noise kernel L_ab is positive in three test cases (N). *Checked (item 6):* the torque identity, by integration by parts (V).
*Link to (Z).* At seam strength 0 the numbers a_j are the overlaps of the free end with the levels, so the first sum is the free-end cylinder Zcyl(n) divided by its ground state part.

## 2. A weaker path-free form (V)
T = transfer matrix on S^3, S = 2n, neutral sector. Zcyl(m) = <w, T^(m-1) w> is the slab of m steps with free ends, Zper(m) = Tr T^m.
 **(Z') Zper(n) Zcyl(n) / Zcyl(2n) <= e^(.011) = 1.01106...**
**Lemma.** (Z') implies nu(n) <= e^(.011) - 1 = .011061 and neutral z(n) <= .022. (Z) at k = n/2 (n even) implies (Z'). Conversely the left side is at most (1 + nu(n))(1 + C(n)), C(n) = the excited part of Zcyl(n) divided by its ground state part.
*Proof.* Variational principle with the vector T^((n-1)/2) w: lambda_0^n >= Zcyl(2n)/Zcyl(n), and 1 + nu(n) = Zper(n)/lambda_0^n. For the second claim, log Zcyl is convex in the number of steps, so Zcyl(2n)/Zcyl(n) >= (Zcyl(n)/Zcyl(n/2))^2, and (Z) says that (Zcyl(n)/Zcyl(n/2))^2 >= e^(-.011) Zper(n). The converse: Zcyl(2n) is at least its ground state part. QED. (The idea is the usual variational bound for lambda_0; we claim no novelty.)
*Why it matters.* (Z) needs the free end to relax within n/2 steps, and its error enters with the weight e^(-nE/2); (Z') needs relaxation within n steps, like the test. If the overlaps are of order one, (Z) needs a box about twice as large. Free Maxwell, n = 32, S = 64: the test has log(1 + nu) = .991 and (Z') has 1.004; allowed is .011 (N). (Z) at the same size is 68 degrees against 6. All three fail, as they must.
**So for Dot: work on (Z') rather than (Z).** It is three positive partition functions, no square root. *Budget (Dot's remark, 09:27 UTC):* F <= .011 uses the whole .022 for the neutral part. If the flux part shares it, F <= .0055 is the equal split; full z <= 2F + 2 log(1 + r_flux).

## 3. One change of spacing
Put F(n, beta) = log Zper(n) + log Zcyl(n) - log Zcyl(2n), S = 2n. Needed: F <= .011 along beta = beta(n).
**What cancels (V).** Number of layers: n + n - 2n = 0. Ends: two minus two. So every term that is a sum over lattice sites or over end sites with the same weight in the three boxes drops out of F. This holds for normalization constants of any blocking step, for energies per volume and per end, and for polymers that wrap around space but not around time. If log Z of each box is a convergent sum over connected polymers with weights that depend only on the local geometry, what is left in F is a sum over polymers that reach through at least n layers.
**What does not change (V).** Let b divide n, and take a blocking step in whole blocks (the free end slices are faces of blocks) with a normalized, gauge covariant kernel that respects the center twists, by the same local rule in the three boxes and at the ends. It keeps each partition function, and each of the 8 twisted ones whose average is Zper. Hence F(n, beta) = F of the blocked theory on boxes n/b, with its exact effective action. No error at all, and no gain: the number is carried along.
**What an estimate needs.** One replaces the exact effective action by a controlled one: Wilson with coupling beta_j plus a remainder. With n_j = n/b^j layers left:
| item | size per step | sum over the steps | status |
|---|---|---|---|
| constants per volume and per end | 0 in F | 0 | V |
| fluctuation polymers that reach through the box | e^(-c n_j) times powers | dominated by the last step | C (needs Dot's one-step bounds, or the source) |
| coupling: beta_(j+1) = beta_j - K_0 log b - c/beta_j + e_j | e_j | needs sum e_j = O(1) | S in the source; open in Dot's hierarchy |
| irrelevant bulk terms, *paired* over the three boxes | about n_j^(-2) up to logarithms | dominated by the last step | C; the trivial bound grows like n_j^4, because the volume cancels only in the pairing |
| irrelevant terms at the free ends | about n_j^(-1) | dominated by the last step | C; new compared with the periodic test |
Two remarks. (i) The pairing estimate in the last two rows is itself a statement about local expectations in a box of fixed physical size. It only has to be bounded, not small, but it is not a short-distance statement. (ii) The errors pile up at the last step. They are made small by stopping early, that is, with a large last box.
**Where the upper bound on beta(n) enters.** Only here: after J = log_b(n/n_0) steps the last coupling is beta(n) - K_0 log(n/n_0) - (two-loop term) + O(1), and it must be at most a constant B_0. With beta(n) larger by 1 the last box is 15 times smaller in physical size, and there F is expected to be large (C). So in this scheme the additive constant in beta(n) is used exactly once; if that expectation is right, no proof can avoid it.
**What is left (the statement is V given the two hypotheses; the hypotheses are open).**
 (R1) for all n = n_0 b^J on the trajectory the blocking reaches boxes with n_0 layers, and the triple of effective actions (periodic box with its 8 twists, short and long box with free ends; constants and end terms included, matched between the three) lies in a set A(n_0) of triples around Wilson at coupling at most B_0, with B_0 independent of n;
 (R2) F <= .011 for every triple in A(n_0), boxes n_0, n_0 and 2 n_0 layers over (2 n_0)^3.
 Then (Z') holds for all these n. (The lemma is used only for the original Wilson boxes; the blocked ones need no transfer matrix.)

## 4. Does this only move the crossover? Yes.
The physical size is fixed, n a about 2.1/sqrt(sigma) or a little more (C, from a spectral model; z has not been measured there). n_0 is free:
| stop at | last coupling (about) | (R1) | (R2) |
|---|---|---|---|
| large n_0 (20 and more) | 2.6 to 2.7 or more | weak coupling down to there: the source's range, or Dot's if closed | one box with millions of variables, not perturbative; no method |
| n_0 = 6 to 8 | 2.3 to 2.4 | blocking through order-one couplings, no expansion | boxes of 10^4 to 7 x 10^4 sites; no certified method |
| n_0 = 2 | below about 1.25 (leading order: 192 u^8 <= .011, u = I_2/I_1) | blocking right through the crossover; no method | strong coupling expansion, in reach if beta is small enough |
Every line has at least one entry without a method. Moving n_0 trades one for the other. This is the same split as for the box test before (one number in one box, given the construction). **(Z') changes the number that has to be small, not the place where the work is.**

## 5. Against the screening table
(Z') implies the neutral test, so it is false wherever that fails: U, B, H, M, d = 5. Of the steps above, section 3 holds word for word in U(1) and in free Maxwell (there beta_j does not move and F stays near 1, zero modes left out, or zero flux for all of U(1)). The running enters only through the last coupling. Slope test: passed in form, through B_0. All the distinguishing content is in (R2), with (R1) as the way to get there. **Verdict: a reduction (like routes 1, 2 and 8), not a route by itself.**
