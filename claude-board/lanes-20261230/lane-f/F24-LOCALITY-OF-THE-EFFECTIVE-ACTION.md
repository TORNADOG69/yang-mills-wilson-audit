# F24. Where the output is good, the effective action forgets far links exponentially
Lane F, Dec 30 2026. Continues F22, F23. Labels: V proved, C conditional or sketch, OPEN. **Not a gap proof.** Holds for every compact group, U(1) included.
Setting: original Wilson measure, SU(2), d = 4, beta >= 1, 0 < kappa <= 1, one blocking step with L odd, torus longer than 2d + 4 cells. S_eff(V) = -log of the output density.

## 0. The map used here: averaged over the face
Cells, centres, faces and straight paths as in F21. For a coarse link e = (x, y) let Qbar_e = average over the L^3 fine links l_w crossing the face of the path products A_w U_(l_w) B_w, Q_e = Qbar_e/|Qbar_e| (any value where Qbar_e = 0). V_e has density constant times exp(-kappa beta (1 - Sc(V_e^* Q_e))).
So this is a genuine average with noise, normalised by a constant; no random tags. The random-tag map of F21 to F23 is not covered by section 3 below (its pin is a mixture and need not be convex: C).
**Lemma 0 (V).** F22 (Theorem, Corollary) and F23 (Theorem 1, A to D) hold for this map, with other C, a.
*Proof.* The kernel uses only its own two cells. For each w, |Q_e - A_w U_(l_w) B_w| <= C L^a sum of |U_q - 1| over plaquettes in the two cells and across the face: if the sum is below c L^(-a) all products are close to one another and projecting is Lipschitz; otherwise the bound is trivial for large C.
Filling: kernel paths are tree paths, so in the filled field every path product of a link with an end in D equals V_e exactly: cost 0, also between D and S. A held kernel gives |u'' - V_e| <= (2c_e/(kappa beta))^(1/2) + C L^a sum |U_q - 1|, all held terms of Y_S.
The perturbation step starts from path products equal to V_e, so Qbar stays near V_e and the projection is Lipschitz there. Qbar = 0 is a null set. []

## 1. Statement
Good at level delta in a set G of cells: |V_p - 1| <= delta for all coarse plaquettes touching G. Write R for the radius of F22 and
  R_1 = R_1(d) = C (L^a/kappa) log(2 L beta d/kappa).
**Theorem (V).** There are C, c, a such that the following holds if, with r = d,
  (H)  beta L^2 R^4 delta^2 + R^4 L^4 log(2 L beta d/kappa) <= c beta (kappa/L)^a.
Let 0 <= rho < d and let V be good at level delta in the shell B_d(x) minus B_rho(x) of cells. Let V' be ANY output that agrees with V on all coarse links with an end in B_d(x). (Outside B_d(x), V and V' are arbitrary; inside B_rho(x) they are equal but may be bad.) Then for every coarse link e with an end in x, with D_e the derivative along a unit direction of that link,
  **|D_e S_eff(V) - D_e S_eff(V')| <= 16 kappa beta 2^(-(d - rho)/(R_1 + 1)).**
**Reading.** (H) allows delta up to a power of kappa/L over logs, L up to a power of beta, d up to exp(beta^c). The decay length R_1 is a power of L/kappa times a logarithm, in coarse units. It contains log d, and beyond d* = exp(beta^c) the bound stays at its value at d*: a tiny floor, no further decay. So as it stands it is not summable over an infinite volume.
**Corollary (V).** For a change of V at links near x (along a path of outputs that stay good in B_d(x)) and any change at links with no end in B_d(x), the mixed difference
  |S_eff(V) - S_eff(V^x) - S_eff(V^y) + S_eff(V^(xy))| <= 16 kappa beta (length of the path, summed over the changed links) 2^(-(d - rho)/(R_1 + 1)).
For d beyond exp(beta^c) use the bound at the largest allowed d.

## 2. Reduction to forgetting the exterior
D_e S_eff(V) = E[h_e | V], h_e = -kappa beta D_e Sc(V_e^* Q_e), |h_e| <= kappa beta, a function of the fine links of the two cells of e, invariant under gauge transformations at non-central sites.
Given V and the fine field outside a ball, the law inside is the same for V and V'. So the left side is at most 2 kappa beta times the largest total variation distance, over two exteriors eta, eta' of B_(d-1)(x), between the laws of the fine field in the cells near x modulo non-central gauge transformations.
**Proposition (V).** Under (H), for r <= d with r - 5R_1/4 - 1 >= rho + R, and ANY two exteriors of B_r(x), the laws modulo gauge of the fine links in the layer Lambda of cells at distance exactly r - R_1 from x (links with both ends in the layer) are at total variation distance at most 1/2.
*Proposition implies Theorem.* Couple the two layers optimally. If they agree up to gauge, the inside laws are the same up to gauge (all terms have range one cell), and we are done. If not, start again with the ball inside the layer; its exteriors are arbitrary, which the Proposition allows. The next ball has radius r - R_1 - 1. Each round fails with probability at most 1/2, and there are at least (d - rho)/(R_1 + 1) - 3 rounds. []

## 3. Proof of the Proposition
Let h = R_1/4, R_1 >= 8R, and let W be the set of cells at distance between r - R_1 - h and r - R from x. Lambda is h cells from the inner end of W and more than h from the outer end. Links of W are those with both ends in W. Goodness of V is used only within R of W.
**Step 1, both fields are small in W.** In each cell use the frame g_y of the straight tree from the centre. In frames write a fine link inside a cell as e^X, tree links having X = 0, and a link across the face e as e^X V_e. The frames at non-central sites are independent Haar variables and drop out.
By F22's Theorem (its cube of radius R fits inside B_r) with s = C log(2 L beta r/kappa), and a union over the at most C r^4 cells of W: with probability at least 15/16 every cell of W has action at most A_0 = left side of (H) times C. Then |X_l| <= C L^a (A_0/(kappa beta))^(1/2) =: eps_2 for all links of W (nonabelian Stokes, and the kernel for the crossing links). By (H), eps_2 <= c (kappa/L)^(a').
Let K = {|X_l| <= eps_2 for all links l of W}, a product of balls. P(K) >= 15/16 for both exteriors.
**Step 2, convexity.** Let H(X) be the sum of all terms containing a link of W, plus minus the log of the Haar density (convex, so it helps). On K, for every direction Y (Y = 0 on tree links and on links held at the two ends of W),
  Hess H(Y, Y) >= m |Y|^2, m = c kappa beta L^(-a), and Hess H has range one cell and norm at most C beta L^a.
*Proof.* The second variation of a plaquette term is beta |curl_V Y|^2 + O(beta (eps_2 + delta)) |Y|^2, curl_V the covariant lattice curl with transports V_e. That of a kernel is kappa beta |average over w of the covariant sum of Y along path w|^2 + O(kappa beta L^a eps_2)|Y|^2: for q_w = e^(x_w) one has 1 - Sc(Q) = |xbar|^2/2 + O(eps^3) with C^2 control, the spread of the x_w being removed by the projection.
The quadratic form dominates: a non-tree link inside a cell is a sum of at most C L curls of that cell; two crossing links of one face differ by at most C L^a curls and inside links; their average is pinned by the kernel. So |Y|^2 <= (C L^a/kappa)(sum |curl_V Y|^2 + kappa sum |average|^2). This is a sum of cell-wise bounds, so holding the ends fixed does no harm. The error terms are below half of m by (H). Terms that also contain links beyond W contain only held links of the end layers, so the region inside W enters only through omega_in. []
**Step 3, forgetting inside K.** Condition both laws on K, and on the fields omega = (omega_out, omega_in) in the end layers of W, which also lie in balls of radius eps_2. The law of X in between is e^(-H) on a product of balls. Compare omega and omega'.
Run the two reflected diffusions dX = -grad H dt + sqrt(2) dB + reflection with the same noise, each link reflected in its own ball. Put Z = X - X'. For each link the reflection terms contribute at most 0 to d|Z_l|^2, since the balls are convex.
grad H(X; omega) - grad H(X'; omega') = M Z + N (omega - omega'), M the average of Hess H along the segment, so M >= m, symmetric, range one cell, norm <= C beta L^a.
With weights e^(2 w_l), w growing by at most c m/(beta L^a) = c' kappa L^(-a'') per cell towards Lambda, the conjugated e^w M e^(-w) still has real part >= m/2 (Combes-Thomas). A stationary coupling exists (compactness, time averages; the reflected equation is well posed on convex sets, Tanaka), and the segment from (X, omega) to (X', omega') stays in K by convexity. In it
  E sum over l near Lambda of |Z_l|^2 <= (beta L/kappa)^C r^4 e^(-c h kappa L^(-a'')).
**Step 4, from close to equal.** Given the links of W outside Lambda, the law of X_Lambda has density e^(-H) on the same product of balls for both. Changing the neighbours by Z changes H by at most C beta L^a sum |Z_l|. So the total variation distance of the two laws of X_Lambda is at most C beta L^a E sum |Z_l| <= 1/8 (Cauchy-Schwarz over the at most C r^3 L^4 links), when h >= C (L^a/kappa) log(2 L beta r/kappa) with C large.
Averaging over omega, omega', and adding 1/16 twice for the conditioning on K: at most 1/2. []

## 4. What is and is not done
- With F22 and F23 this gives, for the face-averaged map and L up to a power of beta: fine fields good where V is good; isolated bad outputs suppressed; S_eff local, with exponential decay up to distance exp(beta^c), across any shell where V is good, whatever V is inside and outside the shell. In particular a bad region surrounded by a thick good shell decouples from everything outside it, up to that small error.
- Not given: the form of S_eff at short distance (leading quadratic form and first correction). Dot's identity treats V = 1; Step 2 above with standard Gaussian comparison is the natural route (C).
- Decay across regions where V is bad: no statement. Clusters of bad outputs: F25.
- Nested steps: the intermediate fields can be added as further variables with their own pins (C, not written).
- Same in U(1). So this makes a step repeatable in structure; it does not produce a mass.

## Referee note
One fresh pass, Dec 30: theorem upheld after repairs. Corrected: the position of the shell W, the count of rounds and the constant, the torus size, the missing remark on the floor beyond exp(beta^c). The version for a good shell around a possibly bad core is the referee's observation (the proof only uses goodness near W).
