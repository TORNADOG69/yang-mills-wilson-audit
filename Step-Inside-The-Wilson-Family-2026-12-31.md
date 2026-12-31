# E36. The matching step at seed boxes only: a version inside the Wilson family, what it excludes, and what could replace the volume factor
(Dec 31) Labels V, N, C. **Not a gap proof.** Follows E35 section 4 item 2, F47, F49. One hostile referee pass, all corrections applied.
z(n, beta) = 2 log Z(n x (2n)^3) - log Z((2n)^4). Seed: z <= .022, gives a gap at least .055/(n + 1). T = transfer matrix on the spatial torus of side 2n, largest eigenvalue set to 1, the others e^(-E_i). nu(t) = sum over i >= 1 of e^(-t E_i). Then z = 2 log(1 + nu(n)) - log(1 + nu(2n)).

## Verdict
1. **The step can be stated without blocked actions (V as an implication, section 1).** Compare box n + 1 at beta + delta with box n at beta. Both are Wilson theories with a transfer matrix, and the first box is needed at one coupling only.
2. **Does it secretly need the gap?** It depends on where it starts. For beta_1 above every transition and fixed point, the unconditional form alone does not imply a gap (V for the free non-constant Maxwell modes, C for the infrared fixed point). For beta_1 in the region of proved seeds (small beta) it does imply one. So the form is free of the gap only if the first box sits at large beta, and then the first box carries the gap.
3. **At seeds it excludes something no seed can see (section 2).** At a first-order line in the family (CS) fails for every seed within a/n of the line, although these boxes are excellent seeds. The infinitesimal form fails only within order n^(-4) log n of the line (V in a two-level model).
4. **The volume factor (section 4).** For a derivative along a path of actions with positive transfer matrix it is replaced by one norm (V). (CS) has no such path: the link is missing, so points 1 and 4 do not yet combine. **This is where I am stuck.**

## 1. The step n -> n + 1
**(CS)** There are a > 0, n_1, beta_1 and rho_n >= 0 with sum over n >= n_1 of rho_n <= r such that, for n >= n_1, beta >= beta_1 with z(n, beta) <= .022, and all delta in [0, a log(1 + 1/n)]:
 z(n + 1, beta + delta) <= z(n, beta) + rho_n.
**Proposition 1 (V).** (CS), and z(n_1, beta_1) <= .022 - r at this ONE coupling, give for every beta >= beta_1 the seed box n = ceil(n_1 e^((beta - beta_1)/a)), so a gap m(beta) >= c n_1^(-1) e^(-(beta - beta_1)/a).
*Proof.* The delta_j add up to any value in [0, a log(n/n_1)]. By induction z(n, beta) <= .022 - r + sum of the rho_j used <= .022. []
**(CS')** Only delta = a log(1 + 1/n). Then the first box is needed for beta in an interval of length a log(1 + 1/n_1).
**Expected error (C).** Relative lattice corrections of order n^(-2) give rho_n = C n^(-3), r <= C/(2(n_1 - 1)^2). (With a/n in place of a log(1 + 1/n) the step overshoots and rho_n is only of order n^(-2).)
**The constant a (C).** a = 11/(3 pi^2) = .3715 is the one-loop value; the two-loop factor needs the next term. Known string tensions change faster than this near beta = 2.3 to 2.6 (from memory, to be checked), so with this a the start should be above about 3. For beta_1 near 2.3 one needs a of about .28, and then the bound is a worse power of Lambda.
**Relation to F47.** (CS) is a finite-difference analogue of SPEED. Formally, for z = 2 e^(-n m) and rho = 0, it is SPEED with kappa = 1/a. No implication either way is proved: changing n also changes the spatial side. It is the lattice form of "the trace of the stress tensor is the action density times the beta function, up to operators of dimension 6" (C).

## 2. First-order line
Two-level model: a second vacuum at energy E = 8 n^3 s x above the first, x = beta_c - beta, so z = 2 e^(-8 n^4 s x) for small z.
- **(V in the model)** d(-log z)/dbeta = -8 n^4 s: the rate is n^4, not n.
- (CS) allows every delta up to about a/n, so a seed with x <= a/n can step onto the line, where z = log 2. It fails for all of them. (N, s = .05: x up to .049 at n = 8, .0116 at n = 32.)
- (CS') fails only for couplings that land within order n^(-4) log n of the line. A chain can jump over it.
- The infinitesimal form fails once z is above about n^(-6)/(8 s a), so for x below about log(16 a s n^6)/(8 s n^4). (N, check.py: x between .0027 and .0069 at n = 8, 1.1e-5 and 4.7e-5 at n = 32.)
A scan of z on a grid coarser than n^(-4) log n can miss the line. The jump of the mean plaquette is still seen.
**(NH), no hidden states (C, heuristic form):** at every beta' in the step, not only at the seed, no state or group of states of weight at least about rho_n has -n dE/dbeta much larger than n E/a. A seed at beta does not supply this. E35's proposal |dz/dD'| <= C n^(-2) F(z) at seeds contains it too, for the direction D'.

## 3. Comparators, unconditional form
|z(n + 1, beta + a log(1 + 1/n)) - z(n, beta)| <= C n^(-3 + eta) for ALL n >= n_0, beta >= beta_1, with a(n, beta) >= a_0 > 0 **prescribed independently of z** (a constant or the two-loop expression). If a may be fitted to z the form is nearly empty.
| theory | unconditional form | seed |
|---|---|---|
| free Maxwell, non-constant modes | **true for every a, since z does not depend on beta** (V, by expanding the lattice dispersion; N: z = 1.943 + 13.3/n^2, so n^3 abs(z(n+1) - z(n)) -> 26.6) | none |
| SU(2) with massless adjoint fermions and an infrared fixed point (hypothesis; lattice chiral symmetry or tuned; fermions antiperiodic in time) | expected true (C): z depends on n and beta only through the renormalised coupling of the box; eta small | none |
| first-order line in the family | false near the line | up to the line |
| second-order point at finite beta | false near it: there n dbeta/dn is of order n^(-1/nu_c), below any a_0 (C) | up to the point (C) |
| SU(2), beta_1 large | expected (C) | expected (C) |
So for beta_1 above every fixed point and transition the unconditional form has no gap in it. What it excludes is transitions at finite beta >= beta_1.
**Does a proof need the gap? (C)** Not in form. The chain can be run at fixed physical size, and there (CS) is about finite boxes with two different cutoffs. But the seed box has b(n) of order 1, so (NH) is not perturbative there.

## 4. What could replace the volume factor
**Lemma 2 (V).** Let D be a bounded gauge invariant function of the spatial links of ONE time slice, D-bar its spatial average, d_0 its vacuum value, K_t(D) = || T^t (D-bar - d_0) T^t ||. Add eps sum_x D(x) to the action so that T stays positive. Then for 0 < 2t < n
 |dz/deps| = (2n)^4 |<D>_n - <D>_(2n)| <= (2n)^4 K_t(D) [nu(n - 2t) + nu(2n - 2t)].
*Proof.* log Z of the torus of time length s has derivative (2n)^3 s <D>_s, which gives the first equality. <D>_s - d_0 = sum_(i >= 1) e^(-s E_i) (D_ii - d_0)/(1 + nu(s)), and |D_ii - d_0| = e^(2 t E_i) |<i| T^t (D-bar - d_0) T^t |i>| <= e^(2tE_i) K_t. []
For D on r slices let A be the operator with <D>_s = Tr(T^(s-r) A)/Tr T^s and use || T^(t-r/2) (A - d_0 T^r) T^(t-r/2) ||, 2t >= r. This is needed for temporal plaquettes, the action and rotation-invariant D.
**Size.** If K_t <= C t^(-6) with t a fixed fraction of n, then |dz/deps| <= C n^(-2) nu(n - 2t), with no volume factor. This is the size expected for D of dimension 6 once its part along the action and its constant are removed (C).
- nu(n - 2t) is not controlled by z(n): hidden states show up as a large nu at shorter times.
- A second vacuum has K_t of order its difference for t < 1/E, so the bound on K_t contains (NH).
**Free Maxwell, non-constant modes (V).** For D quadratic with two extra derivatives, in the occupation number basis, D_ii - d_0 is at most C (2n)^(-3) E^3, and E^3 e^(-2tE) <= C t^(-3). So the diagonal part, all that Lemma 2 uses, is at most C n^(-3) t^(-3), with no gap.
**K_t as a correlation (V).** For every even m, K_t <= [(1 + nu(2tm)) E(prod_(j <= m) A at time 2tj)]^(1/m) on the torus of time length 2tm, A = D-bar - d_0. With m = 2: K_t^2 <= (1 + nu(4t)) E[A(0) A(2t)] on time length 4t. **One two-point function in a finite box.** It is ultraviolet only while b(n) is large (C).

**Proposition 3 (V, elementary).** Let s-bar be the average of 1 - Re U_p over the 3N spatial plaquettes of one time slice, N the number of spatial sites, side >= 3, beta >= 1. For every eigenstate i, on every spatial torus,
 **<i| s-bar |i> <= C/beta + 2E_i/(3 N beta),** and || T^t (s-bar - d_0) T^t || <= C/beta for t >= 1.
*Proof.* W = 3 N beta s-bar. T = lambda^(-1) e^(-W/2) Q e^(-W/2), Q = convolution with e^(-beta(1 - Re)) on each of the 3N links, times the gauge projection. ||Q|| <= (C beta^(-3/2))^(3N). lambda = lim Z(M)^(1/M) >= (c beta^(-3/2))^(3N): fix a spanning tree, leaving 3NM + 1 links, and keep each within beta^(-1/2) of 1; the action is then at most C N M/beta. Hence || T e^W T || = lambda^(-2) || e^(-W/2) Q^2 e^(-W/2) || <= e^(CN). So <i|e^W|i> = e^(2E_i) <i|T e^W T|i> <= e^(2E_i + CN), and Jensen gives the first claim. For the second use u <= u_0 + e^(u - u_0) with u_0 = CN: || T W T || <= CN + 1. []
**Use.** Every eigenstate with E <= N has spatial plaquette average at most C/beta, in every volume. Two such states whose averages differ by a fixed d are impossible once beta > C/d. **This is much weaker than F47's (a):** the excess allowed is C N/beta in total. At large beta all plaquette averages are of order 1/beta, so a first-order transition of the natural size is not excluded.

## 5. What is left
1. **The missing link:** an exact lattice identity for n -> n + 1, or a path from box n + 1 to box n through actions with positive transfer matrix. Without it Lemma 2 does not help (CS).
2. E[A(0) A(2t)] <= C t^(-12) for the remainder of dimension 6, t of order n, while b(n) >= b_*. Balaban's setting with two insertions.
3. The same at b(n) of order 1, the seed size. (NH) sits here. No method.
Code: step_check.py.
