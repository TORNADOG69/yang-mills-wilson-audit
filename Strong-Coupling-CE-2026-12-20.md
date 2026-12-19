# (CE) with explicit constants: SU(2) character-expansion gas with two source plaquettes

Labels: **PROVED** (complete here), **PROVED (finite check)** (exhaustive enumeration in `strong_coupling_ce_constants_20261220.py`, Part 0),
**STANDARD** (cited theorem, stated exactly), **GUESS**. Numbers: `python3 strong_coupling_ce_constants_20261220.py [delta]` (default delta = 1).

## 0. Result

(CE) holds in a corrected form, with every constant proved. The source plaquettes must be **excluded** from the size that
carries the decay. Write N(C) := number of non-source plaquettes in the support of C. Then, uniformly over all tori and
cylinders with spatial sides >= 3 (time side P >= 4 or Z), and all |lambda_A|, |lambda_B| <= R:

    sum over clusters C with A in supp C and N(C) >= n of |w^T(C)|  <=  K_s e^{-tau n},
    tau(beta) = log(1/gamma(beta)) - 4.0946,   K_s = 0.13486,   R = 0.015651   (valid for beta <= 1e-3).

The report's form ("support >= n plaquettes", sources counted) follows with K_s e^{2 tau}. For Theorem SC, the constant that
actually enters is the summed two-point constant K_2 = R^{-2} e^delta coth(delta/2)^3 K_s = 1.517e4 (delta = 1), with
tau_1 = tau - delta. Rate condition (R) 2 g tau_1 > m_up = 4 log(1/u) + log 16 holds for

    g = 3: beta < beta_0 = 3.60e-9  (tau_1 = 14.35, m_g = 43.0, m_up = 86.1);
    g = 4: beta < beta_0 = 4.70e-6  (tau_1 = 7.17,  m_g = 28.7, m_up = 57.4).

(delta = 1/2 gives 1.61e-8 and 1.28e-5, with K_2 = 6.2e4.) The report's K_s <= 4 is replaced by a proved, larger K_2.
That is harmless: eps = 48 K_2 = 7.3e5 is far below cosh(m_g) - 1 (>= 1.4e12). (N) is not redone here (§7).

## 1. Setting and notation

Lattice: Lambda_L x Z_P (P >= 4) or Lambda_L x Z, with all spatial sides L_i >= 3. Plaquettes have 4 unoriented links.
Wilson weight per plaquette: e^{-beta} e^{(beta/2) chi_{1/2}(U_p)}, with chi_{1/2} = tr (fundamental). The constant e^{-beta}
is dropped. Spins j in {0, 1/2, 1, ...}, d_j = 2j+1, and chi_j(U) = sin(d_j theta)/sin(theta) when U ~ diag(e^{i theta}, e^{-i theta}).
Sources: S = {A, B}, two distinct spatial plaquettes. O_A = (1/2) chi_{1/2}(U_A), |O_A| <= 1.
For lambda = (lambda_A, lambda_B) in C^2:  Z(lambda) := ∫ prod_p e^{(beta/2)chi_{1/2}(U_p)} (1 + lambda_A O_A)(1 + lambda_B O_B) prod_l dU_l.
Then <O_A O_B> - <O_A><O_B> = d_A d_B log Z |_{lambda=0}.  PROVED (direct differentiation).

## 2. Character expansion, source coefficients, activity bound

**Lemma 1 (expansion). PROVED.** e^{(beta/2)chi_{1/2}(U)} = c_0 [1 + sum_{j>=1/2} d_j a_j chi_j(U)], with c_0 = (2/beta) I_1(beta),
a_j = I_{2j+1}(beta)/I_1(beta) > 0. *Proof:* with Haar measure (2/pi) sin^2(theta) d theta on [0, pi], the coefficient of chi_j is
(2/pi)∫ e^{beta cos theta} sin(d_j theta) sin(theta) d theta = I_{d_j - 1} - I_{d_j + 1} = (2 d_j / beta) I_{d_j}(beta). ∎
Put u := a_{1/2}, gamma := sum_{j>=1/2} d_j^2 a_j, gamma_1 := sum_{j>=1/2} d_j a_j (all finite, since I_n(beta) <= (beta/2)^n e^beta / n!).

**Lemma 2 (source plaquette). PROVED.** chi_j chi_{1/2} = chi_{j+1/2} + chi_{j-1/2} (chi_{-1/2} := 0). This holds because
2 cos(theta) sin(n theta) = sin((n+1)theta) + sin((n-1)theta). So, for |lambda| < 1/u,
  e^{(beta/2)chi_{1/2}(U)} (1 + (lambda/2) chi_{1/2}(U)) = c_0 (1 + lambda u) [1 + sum_{k>=1/2} b_k(lambda) chi_k(U)],
  b_k(lambda) = [d_k a_k + (lambda/2)(d_{k-1/2} a_{k-1/2} + d_{k+1/2} a_{k+1/2})] / (1 + lambda u),   with d_0 a_0 = 1.
Using sum_{k>=1/2} d_k d_{k-1/2} a_{k-1/2} = 2 + gamma + gamma_1 and sum_{k>=1/2} d_k d_{k+1/2} a_{k+1/2} = gamma - gamma_1 - 2u:
  gamma_s(R) := sup_{|lambda|<=R} sum_{k>=1/2} d_k |b_k(lambda)|  <=  [gamma + R(1 + gamma - u)] / (1 - R u).
So a source plaquette carries weight O(R), not O(beta). The factors c_0 and (1 + lambda u) do not depend on the configuration.

**Lemma 3 (polymer representation). PROVED.** Expand prod_p [1 + sum_j c_p(j) chi_j(U_p)], with c_p(j) = d_j a_j for an ordinary
plaquette and b_j(lambda_p) at a source. Sum over Q = {p : j_p != 0}. Split Q into maximal link-connected components X_1..X_m.
These have pairwise disjoint link sets, so by Fubini the Haar integral factors, and links outside Q integrate to 1. Hence
  Z(lambda) = c_0^{|plaq|} (1 + lambda_A u)(1 + lambda_B u) Xi(lambda),   Xi = sum over families of pairwise compatible polymers of prod w(X_i),
  w(X) = sum_{j: X -> {1/2,1,...}} ∫ prod_{p in X} c_p(j_p) chi_{j_p}(U_p) prod_{l in L(X)} dU_l.
Here X and Y are **compatible** iff L(X) ∩ L(Y) = ∅ (L(X) = links of X). A family of link-disjoint connected sets is exactly
the component decomposition of its union, so the correspondence is a bijection.

**Lemma 4 (vanishing, Haar step). PROVED.** If some link l in L(X) lies in only one plaquette p of X, then w(X) = 0 identically
in lambda. *Proof:* integrate U_l first. By cyclicity chi_j(U_p) = chi_j(U_l^{±1} V), with V independent of U_l. By invariance of
Haar measure under inversion and translation, ∫ chi_j(U_l^{±1} V) dU_l = ∫ chi_j dU = delta_{j,0} = 0 for j >= 1/2. ∎
So the polymer set is **Gamma** := {X finite, link-connected, every l in L(X) lies in >= 2 plaquettes of X}. Unions inherit
the defining property, so the support of any cluster lies in Gamma.

**Lemma 5 (activity bound). PROVED.** For X in Gamma and |lambda_A|, |lambda_B| <= R:
|w(X)| <= wbar(X) := prod_{p in X} gamma_p, with gamma_p = gamma for ordinary p and gamma_p = gamma_s(R) for p in S.
*Proof:* Haar measure is a probability measure. |chi_j(U)| <= d_j, since chi_j is a sum of d_j unimodular eigenvalues. Apply the
triangle inequality, then sum_j prod_p = prod_p sum_j (absolute convergence). For an ordinary p this gives sum_j d_j (d_j a_j) = gamma,
and for a source p it gives sum_j d_j |b_j| <= gamma_s(R). ∎
Each w(X) is analytic in |lambda_i| < 1/u, because the j-series converges uniformly there by the same bound.

## 3. Lattice geometry and counting

**Lemma 6. PROVED; (b2) PROVED (finite check).** On every lattice of §1:
(a) Each link lies in exactly 6 plaquettes. Two distinct plaquettes share at most one link: two links of one plaquette, whether
opposite or adjacent, determine it once all sides are >= 3. So each plaquette shares a link with exactly Delta = 20 others.
(b1) X in Gamma implies |X| >= 5. Each p in X needs a partner for each of its 4 links, and the partners are distinct by (a).
(b2) |X| != 5. If |X| = 5 and p0 is in X, then X = {p0} plus one partner per link of p0. That leaves 5^4 cases per orientation,
all checked exhaustively on every side pattern in {3,4,5}^3 x {4,5}. The 5 plaquettes use coordinates in a window of width 4,
so sides >= 4, and Z, behave exactly as side 4. **Hence |X| >= 6** (the unit 3-cube boundary attains it).
(c) X in Gamma implies |L(X)| <= 2|X|, by double counting: 4|X| = sum_l #{p in X : l in p} >= 2|L(X)|.

**Lemma 7 (animals). PROVED, with STANDARD Lagrange inversion.** The number of link-connected n-sets containing a given plaquette
is at most T_n := (1/n) binom(20n, n-1), which is <= (20e)^{n-1}.
*Proof:* fix an ordering of each plaquette's 20 neighbours. Map a connected set to its BFS tree, labelling each child by its
index in the parent's list. This is an injection into the subtrees, containing the root, of the infinite rooted tree with 20
ordered child slots per node. Their generating function satisfies T = z(1+T)^20. Lagrange inversion (e.g. Graham-Knuth-Patashnik,
*Concrete Mathematics*, §7.5, t-ary trees) gives [z^n]T = (1/n) binom(20n, n-1). ∎
The radius of convergence is z_c = 19^19/20^20 = 0.018868. Brute-force counts 1, 20, 458, 11132 (n = 1..4) lie below T_n = 1, 20, 590, 20540.
Define Phi_0(z) := sum_{n>=6} T_n z^n = T(z) - sum_{n<=5} T_n z^n, computed from the fixed point.

## 4. Kotecky-Preiss verification

**Theorem KP. STANDARD.** (Kotecky-Preiss, CMP 103 (1986) 491; restated as Ueltschi, Moscow Math. J. 4 (2004) 511, Thm 1;
Friedli-Velenik, *Statistical Mechanics of Lattice Systems* (2017), Thm 5.4.)
Let Gamma be countable, ≁ a reflexive symmetric relation, and w: Gamma -> C. For a sequence Y = (Y_1..Y_k), let G(Y) have
edges {ij : Y_i ≁ Y_j}, and put phi^T(Y) = sum over connected spanning subgraphs G of G(Y) of (-1)^{|E(G)|}.
*If* a, d: Gamma -> [0, ∞) satisfy  sum_{Y' ≁ Y} |w(Y')| e^{a(Y') + d(Y')} <= a(Y)  for every Y in Gamma   (KP),
*then* for every Y in Gamma:  sum_{k>=1} (1/k!) sum_{(Y_1..Y_k): some Y_i ≁ Y} |phi^T(Y_1..Y_k)| prod_i |w(Y_i)| e^{d(Y_i)} <= a(Y)   (KP').
For finite Gamma, moreover Xi != 0 and log Xi = sum_k (1/k!) sum_{Gamma^k} phi^T prod w(Y_i), absolutely convergent.
A "cluster" below is a sequence with G(Y) connected, weighted by w^T = (1/k!) phi^T prod w.

**Setup. PROVED.** Parameters: zeta in (0, z_c), R in (0, 1/u), a > 0. Put zeta_s := gamma_s(R) e^a and rho := max(1, zeta_s/zeta).
- Activities: the majorants wbar of Lemma 5. KP' for wbar bounds the same sums for w, uniformly in |lambda| <= R.
- Add **ghosts** G_A, G_B with w = 0, with G_A ≁ Y iff L(Y) ∩ L(A) != ∅. This changes no cluster sum.
- a(Y) = a|Y| and d(Y) = tau |Y \ S| for Y in Gamma. The decay weight sits **only on non-source plaquettes**, with
  tau := log(zeta/gamma) - a (require tau >= 0). For the ghosts: a(G_A) = a(G_B) = K_s := (20 + 2 rho^2) Phi_0(zeta) and d = 0.

**Lemma 8 (KP holds). PROVED.** If a >= (12 + rho^2/3) Phi_0(zeta), then (KP) holds for every polymer and both ghosts.
*Proof.* wbar(Y) e^{a(Y)+d(Y)} = prod_{p in Y\S} (gamma e^{a+tau}) prod_{p in Y∩S} (gamma_s e^a) <= rho^{|Y∩S|} zeta^{|Y|} <= rho^2 zeta^{|Y|}.
(i) Source-free Y ≁ X contain a plaquette q at some link of L(X). By Lemma 6(a,c) there are <= 6|L(X)| <= 12|X| pairs (l, q).
By Lemma 7 and |Y| >= 6, the sum over Y through q is <= Phi_0(zeta). Contribution: <= 12|X| Phi_0.
(ii) Y meeting S, whether incompatible with X or not: <= sum_{Y ∋ A} + sum_{Y ∋ B} <= 2 rho^2 Phi_0.
Since |X| >= 6: LHS(X) <= 12|X| Phi_0 + 2 rho^2 Phi_0 <= (12 + rho^2/3) Phi_0 |X| <= a|X|.
For G_A, the source-free Y must contain one of the 20 neighbours of A, so LHS(G_A) <= 20 Phi_0 + 2 rho^2 Phi_0 = a(G_A). ∎

**Theorem CE. PROVED (given KP).** For any two distinct source plaquettes A, B, any lattice of §1, all |lambda_A|, |lambda_B| <= R
and all n >= 0:  sum over clusters C with A in supp C and N(C) >= n of |w^T(C)|  <=  K_s e^{-tau n}.
*Proof:* such clusters are ≁ G_A, and e^{d(C)} = e^{tau sum_i |Y_i \ S|} >= e^{tau N(C)} >= e^{tau n}. Apply KP' at G_A. ∎
*Corollary (the report's wording):* counting all support plaquettes, N >= n - 2 gives the bound K_s e^{2 tau} e^{-tau n}.

**Choice of constants** (`ce_constants.py` Part 1). Maximise log zeta - a with rho = 1 and a = (12 + 1/3) Phi_0(zeta).
This gives zeta = 0.017972, Phi_0 = 0.0061302, a = 0.075606, and tau = log(1/gamma) - 4.0946.
rho = 1 requires gamma_s(R) e^a <= zeta. With beta <= 1e-3 (gamma_s grows with beta), this gives R = 0.015651.
Then K_s = 22 Phi_0 = 0.13486. Since gamma(beta) ≈ beta, tau ≈ log(1/beta) - 4.09.

## 5. From cluster weights to correlations; slab, distance and lift lemmas

**Lemma 9 (Cauchy). PROVED.** Let F be a sum of w^T(C) over clusters selected by a condition on supp C alone, with
A, B in supp C and N(C) >= n. Then F is analytic on the open polydisc of radius R and continuous on the closed one, since the
majorant series converges uniformly. Cauchy's estimate on the torus |lambda_i| = R gives |d_A d_B F(0)| <= R^{-2} K_s e^{-tau n}.
Clusters with B not in their support do not depend on lambda_B, and likewise for A. Hence, by §1 and Lemma 3,
<O_A O_B>_c = d_A d_B [sum over clusters with A, B in supp] at 0, and any sub-sum selected by support obeys the bound above.

**Lemma 10 (slab lemma). PROVED; the report's version is correct.** Let Sigma in Gamma be the support of a cluster.
(a) If Sigma has a time-like plaquette in slab [s, s+1], it has >= g of them, where g = min(4, min_i L_i).
(b) On the cylinder, if Sigma contains spatial plaquettes at times 0 and t >= 1, then it has time-like plaquettes in every
slab 0..t-1. Hence N >= g t. On the torus, a Sigma meeting every slab has N >= g P.
*Proof:* a temporal link at (v, [s, s+1]) lies only in the time-like plaquettes e x [s, s+1] with e ∋ v. These are never
sources. In the spatial-torus graph whose edges are those e, every vertex with an edge therefore has degree >= 2, because the
link is doubly covered (Lemma 4). The graph is simple when L_i >= 3, so it contains a cycle. Cycles have length >= 4 if
contractible and >= L_i if they wind in direction i, so the girth is g. A link-connected path from time 0 to time t must use
a time-like plaquette in each slab in between. ∎
**Lemma 11 (distance). PROVED.** Take A = p(x) at time 0 and B = p(y) at time t, with the same orientation. If both lie in Sigma,
then N >= d(x, y) - 1, where d is the l1 distance on the spatial torus. *Proof:* centres of link-sharing plaquettes differ by
(±e_r ± e_s)/2, which has l1 norm <= 1. A shortest A-B path in Sigma of length m has m - 1 interior non-source plaquettes
and d(x, y) <= m. ∎ (Also N >= 4 always, by Lemma 6.)

**Corollary CE1. PROVED.** Fix delta in (0, tau) and set tau_1 := tau - delta, K_2 := R^{-2} K_s e^delta coth(delta/2)^3.
On the cylinder, for t >= 1:  sum_y |<O_{p(x)}(0) O_{p(y)}(t)>_c| <= K_2 e^{-g tau_1 t}.
*Proof:* by Lemma 9 with n = max(g t, d - 1). Then tau max(gt, d-1) >= tau_1 g t + delta (d - 1), since a max dominates a
convex combination, and sum_y e^{-delta d(x,y)} <= (sum_{k in Z} e^{-delta|k|})^3 = coth(delta/2)^3. ∎
Since |f| <= 1, this gives |C_inf(t)| <= L^3 K_2 e^{-g tau_1 t}, once C_inf is identified with the cylinder sum (Lemma 12(i)).

**Lemma 12 (lift lemma). PROVED, given (TM); the report's version is correct up to the constant.** Take a torus and
1 <= t <= P-1, with B = p(y) at time t. Let B_k denote its lift to time t + kP on the cylinder.
- A torus cluster through A whose support misses some slab has a link-connected support. Lifting along paths, with A fixed
  at time 0, embeds the support injectively into the cylinder. The embedding preserves plaquette-link incidences and
  incompatibility in both directions, because the times involved differ by < P. Polymers, activities (as functions of lambda)
  and phi^T are therefore preserved. Projection inverts the lift on cylinder clusters crossing <= P-1 slabs.
- Such a lift contains exactly one B_k, and |t + kP| <= P-1 forces k in {0, -1}. The report's remainder "(iii) |k| >= 1"
  is empty.
- Torus correlation = cyl(A, B_0) + cyl(A, B_{-1}) - R_0 - R_{-1} + R_T. Here R_k collects the cylinder clusters through A
  and B_k crossing >= P slabs, and R_T the torus clusters meeting every slab. Each has N >= max(g P, d - 1) by Lemmas 10-11.
(i) As P -> ∞ at fixed t, cyl(A, B_{-1}) (N >= g(P-t)) and all remainders vanish. So lim_P torus = cyl(A, B_0).
Combined with (TM), C_inf(t) = sum_{x,y} f f cyl, and cyl(A, B_{-1}) gives C_inf(P - t) by time reflection.
(ii) |E_P(t)| <= 3 L^3 K_2 e^{-g tau_1 P}, by Corollary CE1's argument applied to each remainder.
**(TM) STANDARD** (Osterwalder-Seiler, Ann. Phys. 110 (1978) 440; Seiler, LNP 159 (1982)): the transfer matrix K is positive,
self-adjoint and trace class, with a simple top eigenvalue. Hence Tr(K^{P-t} S K^t S)/Tr K^P -> <0|S K^t S|0>. The report
already assumes this through its spectral representation.
Only 1 <= t <= P-1 is covered, since A = B (t = 0, x = y) would need a doubly modified plaquette. Assembly uses only t = H and
t = H - b, which are >= 1 because P >= 2b + 2.

## 6. Constants (`python3 strong_coupling_ce_constants_20261220.py`, delta = 1)

| quantity | value | status |
|---|---|---|
| Delta, z_c | 20, 0.018868 | PROVED |
| zeta, Phi_0(zeta), a | 0.017972, 0.0061302, 0.075606 | PROVED (arithmetic) |
| R (beta <= 1e-3), rho | 0.015651, 1 | PROVED |
| tau(beta) | log(1/gamma(beta)) - 4.0946 | PROVED |
| K_s (single source, non-source count) | 0.13486 | PROVED |
| K_2 (summed two-point; the report's "K_s" in eps = 48 K_s) | 1.517e4 | PROVED |
| beta_0 for (R), g = 3 / g = 4 | 3.60e-9 / 4.70e-6 | PROVED at beta_0 (bisection); margin > 0 for beta < beta_0 checked on an 80-point grid (it decreases in beta, since gamma'/gamma and u'/u are (1+O(beta^2))/beta and 2g > 4) |
| Theorem SC at beta_0, b = 1: sup omega <= | 1.6e-4 (g = 3) / 0.21 (g = 4) | PROVED given (N) and (TM) |
Compared with the report: its tau_1 = log(1/(579 gamma)) = log(1/gamma) - 6.36. Ours is log(1/gamma) - 5.09, and it is valid
with sources. The report's "(R) alone for gamma < 6e-7" becomes 4.7e-6 for g = 4. For g = 3 it becomes 3.6e-9.

## 7. Errors and gaps found in the report

1. **§3.4 KP arithmetic (error).** The weight e^{tau|X|} is put on every plaquette, and source plaquettes are given activity
   gamma. At a source the activity is gamma_s ~ R (Lemma 2). The per-plaquette KP factor there would be gamma_s e^{tau} ~ R/gamma >> 1,
   so (KP) fails near A and B for any R independent of beta. Fix: put decay only on non-source plaquettes and state (CE) with
   N(C). The report's form then holds only with K_s e^{2 tau}.
2. **§3.4 "the 1 absorbing the factor n from summing over the second source" (gap).** The sum over y is not controlled by the
   cluster size. The correct mechanism is Lemma 11 plus the split tau = tau_1 + delta, which costs e^delta coth(delta/2)^3.
3. **Missing step: cluster weight to correlation (gap).** A bound on cluster |weights| at |lambda| <= R bounds the connected
   correlation only after the Cauchy factor R^{-2} (Lemma 9). With items 1-2, the constant entering eps = 48 K_s is K_2 ≈ 1.5e4,
   not "K_s <= 4". The conclusion of Theorem SC survives, because cosh(m_g b) >> 48 K_2.
4. **Slab lemma: correct.** It should be stated for cluster supports, which inherit double coverage (Lemma 4). It needs L_i >= 3
   so that the spatial graph is simple. "This proves (CE1)" holds only with the constants of items 2-3.
5. **Lift lemma: correct in structure.** Remainder (iii) is empty. The identification of C_inf with the cylinder cluster sum
   needs (TM) and the P -> ∞ step of Lemma 12(i), which the report omits. It covers t >= 1 only, which suffices.
6. **(N), outside the requested check (gap).** "Every other cluster has >= 5 non-source plaquettes or 4 in rep >= 3/2" misses
   clusters made of repeated copies of the cube polymer (support = cube, N = 4). They sum to log(1 + w_cube) - w_cube, which is
   O(u^10) after d_A d_B (negligible against u^4/8) but absent from the stated inequality. Its error terms should carry K_2-type constants (R^{-2}).
   C_inf(0) <= L^3 (used in Lemma C) is asserted without proof. It follows from the diagonal term <= L^3/2 plus Lemma 9
   off-diagonal with N >= max(4, d-1). **GUESS:** with corrected constants, (N) binds near beta ~ 1e-15.
7. Not an error: the report's KP sum starts at n = 1. Using |X| >= 6 (Lemma 6) starts Phi_0 at n = 6, which is why a is small here.

## 8. What is not done

- (N) is not re-derived line by line (item 6). Odd P is not treated, as in the report.
- Constants are crude. GUESS: Fernandez-Procacci (CMP 274 (2007) 123) and using SU(2) recoupling to make the cube's
  activity exact would shift tau by O(1), not change log(1/beta) scaling.
