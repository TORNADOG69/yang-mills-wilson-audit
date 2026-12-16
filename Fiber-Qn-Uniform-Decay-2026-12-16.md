# Uniform decay of the tree-level Q_n: reduction to one relative commutator bound

Stacked on #175. Works on the item that #172 and #174 left open: exponential decay of the tree-level output form Q_n, uniform in the number of steps n.

Setup (#172). Q_n(x) = min{ W(u) : C_n u = x }, where u is a fine field, x a field on the scale-n lattice (coarse units), W the Wilson quadratic form and C_n the n-fold comb block spin (#80, #158). Q_n is translation invariant on the coarse lattice, so it is a 4x4 symbol Q̂_n(k). Uniform decay of its kernel means: Q̂_n extends analytically to a strip |Im k| <= nu with a bound that does not depend on n.

Known before this PR: W <= Q_n (#172), Q_n <= (pi/2)^12 W, so sup_k ||Q̂_n(k)|| <= T := 225 x 16 = 3600 (#173). Kernel decay about e^{-1.34 d} with prefactor about 30 for n <= 6 (checked, #172). A crude norm recursion on the one-step Schur complement does not close (#174).

## Summary

| item | status |
|---|---|
| Lemma GF: hierarchical gauge fixing at every level leaves Q_n unchanged | **proved** |
| Lemma SH: Q̂_n = a[(a'Y)^{-1} - 1] with Y = C H^{-1} C^*, no projections, any a, b | **proved**; a, b independence checked to 6e-15 |
| Lemma P: perturbation bound in a strip, from one number rho | **proved** |
| Theorem U: if rho <= B nu uniformly in n, then Q_n decays at a rate nu0 > 0 uniform in n | **proved** (conditional on (R)) |
| (R) rho/nu = 2.588, 2.648, 2.669 at n = 1, 2, 3 | **checked** on sample momenta |
| strip norms of Q̂_n settle: ratio at rate 1 is 1.62, 2.10, 2.37, 2.47 for n = 1..4 | **checked** on sample momenta |
| single-level gauge fixing gives floor ~ L^{-4} (wrong), hierarchical gives ~ 0.85 L^{-2} | **checked** |
| Lemma S: u = dχ + v splits H orthogonally into a gauge sector (χ = 0 on Λ_n) and a hierarchically divergence-free sector; rho <= sqrt(rho_g^2 + rho_t^2), rho_g^2 <= Σ_depth r_d | **proved**; split bound within 1% of rho, checked n = 1, 2 |
| gauge-sector depth terms (theta = 1) 5.33, 0.37, 0.055; rho_t 1.03, 1.05 | **checked** (n <= 3 and n <= 2) |
| proof of (R) | **open** (the multiscale core; now two separate bounds) |

None of this is the gap. It is tree level (Gaussian) and only about the step-to-step bookkeeping of #174.

## 1. Lemma GF (hierarchical gauge fixing), proved

Let Λ_j be the scale-j sublattice (spacing 2^j), d_j the scale-j gradient, C_j the j-fold block spin, R_j restriction to Λ_j \ Λ_{j+1}. For any weights b_j > 0 put

    G_n(u) = sum_{j<n} b_j | R_j d_j^* C_j u |^2.

Then Q_n(x) = min{ W(u) + G_n(u) : C_n u = x }.

Proof. The right side is >= Q_n(x) since G_n >= 0. For the other direction, take any u with C_n u = x. Every comb path for a coarse link runs from Y to Y + 2e_m with total weight 1, so the block spin of a pure gauge is the pure gauge of the restriction: C_j dφ = d_j(φ|Λ_j) (checked as the symbol identity beta(q) g(q) = g(2q), error 2e-15, also at complex q). Look for φ with φ = 0 on Λ_n and G_n(u + dφ) = 0. The level-j condition is

    (d_j^* d_j ψ_j)(y) = -(d_j^* C_j u)(y) for y in Λ_j \ Λ_{j+1},   ψ_j = φ|Λ_j.

It involves φ only on Λ_j. Solve j = n-1 first: a Dirichlet problem for the scale-(n-1) Laplacian with zero data on Λ_n, uniquely solvable. Then j = n-2 with the values on Λ_{n-1} already fixed, and so on down to j = 0. Then W(u + dφ) = W(u), C_n(u + dφ) = x + d_n(φ|Λ_n) = x and G_n = 0. QED.

So the gauge zero modes of W can be removed level by level without changing Q_n. With gauge fixing only at the finest level (Λ_0 \ Λ_n), the floor of the fiber operator below is about L^{-4}: the bad modes are point charges on coarser sublattices (checked, L^2 λ_min = 1.0, 0.42, 0.10 at n = 1..3). With the hierarchy it is about 0.85 L^{-2} (table in Section 5).

## 2. Lemma SH (soft and hard constraint), proved

Fix a coarse Bloch momentum k. On the fine Bloch fiber (4 L^4 components, L = 2^n) put a' = a L^{-4} and

    H_n = W + G_n + a' C^* C,   Y(k) = C H_n^{-1} C^*   (4x4).

Minimizing W + G_n + a'|C u - x|^2 gives Q_soft = a' - a'^2 Y. The same minimum equals min_y [Q_n(y) + a'|y - x|^2], so Q_soft = Q_n (1 + Q_n/a')^{-1}. Solving for Q_n, in coarse units:

    Q̂_n(k) = a [ (a' Y(k))^{-1} - 1 ],   equivalently a' Y(k) = (1 + Q̂_n(k)/a)^{-1}.

No projection onto gauge or constraint subspaces is needed. H_n > 0 for k != 0: a zero mode must be pure gauge (W = 0), then harmonic level by level (G_n = 0), then C u = d_n(φ|Λ_n) = 0 forces φ|Λ_n constant, excluded at k != 0.

Checked: the result does not depend on a, b_j or the level weights (relative error 6.5e-15 at n = 1, 2), agrees with the one-step recursion used for n = 3, 4, and gives Q_1 = 4 W at the corner (#172).

## 3. Strip continuation and Lemma P, proved

Conjugating by e^{w}, w = (nu/L) x_1 in fine coordinates, is the same as moving k to z = k + i nu e_1 (nu in coarse units). Write H_n = D^* D with D the stack of square-root pieces: the curl, sqrt(b_j) 16^{j/2} P T_j for each level (P removes the Λ_{j+1} part), and sqrt(a') C. The continued operator is H_n(z) = D_L(z)^* D_R(z) with D_R(z) = D + Δ_R and D_L(z) = D + Δ_L. Put

    rho = max( ||Δ_R H_n^{-1/2}||, ||Δ_L H_n^{-1/2}|| ).

**Lemma P.** If delta := 2 rho + rho^2 < 1 and eta := (4 rho + 2 rho^2)/(1 - delta) < m := a/(a + T_n), with T_n = sup_k ||Q̂_n(k)||, then H_n(z) and Y(z) are invertible and

    || Q̂_n(z) || <= a [ 1/(m - eta) + 1 ].

Proof. H_n(z) = H^{1/2}(1 + K)H^{1/2} with K = H^{-1/2}(Δ_L^* D + D^* Δ_R + Δ_L^* Δ_R)H^{-1/2}. Since ||D H^{-1/2}|| = 1, ||K|| <= delta. With A = sqrt(a') C H^{-1/2} (||A|| <= 1 because a' C^*C <= H) and E = sqrt(a') ΔC H^{-1/2} (||E|| <= rho, the a-piece is one block of Δ):

    a' Y(z) = (A + E_R)(1 + K)^{-1}(A + E_L)^*,   ||a'Y(z) - A A^*|| <= (delta + 2 rho + rho^2)/(1 - delta) = eta.

A A^* = a'Y(k) = (1 + Q̂_n/a)^{-1} has all eigenvalues >= m. Weyl's inequality gives σ_min(a'Y(z)) >= m - eta, and Section 2's formula gives the bound. QED.

By Paley-Wiener, a strip bound M on |Im z_i| <= nu in each direction gives |Q_n(x)| <= M e^{-nu |x|_∞} entrywise.

## 4. Theorem U, proved given (R)

**(R)** There are B and nu1 > 0 such that rho_n(k, nu) <= B nu for all n, all real k and nu <= nu1 (fixed a, b_j = b 2^{-(n-1-j)}).

**Theorem U.** Under (R), with m = a/(a + 3600) (#173), let nu0 be the largest nu <= nu1 with eta(B nu) <= m/2. Then for every n

    |Q_n(x)| <= a (2/m + 1) e^{-nu0 |x|_∞}   (coarse units).

Numbers (checker test 8), a = 16, B = 2.7: nu0 = 2.0e-4 and prefactor 7.2e3 with the proved T = 3600. With the checked T ≈ 200 (Q_n/W -> about 12, #172): nu0 = 3.4e-3, prefactor 450. The true rate is about 1.3, so the lemma is lossy, but it is uniform in n, which is the point. Larger a should gain a factor of a few (rho grows like sqrt(a), the margin like a).

## 5. Checked numbers

Floor (P): L^2 λ_min(H_n) at real k, a = b = 1, minimum over a scan (smallest near k = (0.35, 0, 0, 0)):

| n | theta = 1 | theta = 0.5 | theta = 0.25 |
|---|---|---|---|
| 1 | 0.935 | 0.935 | 0.935 |
| 2 | 0.893 | 0.890 | 0.890 |
| 3 | 0.866 | 0.866 | 0.865 |
| 4 | 0.854 | | |

(theta is the level weight ratio, b_j = b theta^{n-1-j}.) The differences 0.042, 0.027, 0.012 point to a limit near 0.84.

Combes-Thomas real part, L^2 min Re<ζ, H_n(k + i nu) ζ>, nu = 0.5 coarse: theta = 0.5 gives 0.667, 0.578, 0.532 at n = 1..3; theta = 1 gives 0.667, 0.503, 0.299. Weighting the deep levels less matters, as the commutator count predicted (equal weights give about n nu^2).

(R): rho/nu at nu = 0.05, a = 16, theta = 0.5, six sample momenta, max of the two conjugation sides: 2.588 (n = 1), 2.648 (n = 2), 2.669 (n = 3, iterative solver). Increments 0.060, 0.021, so B = 2.7 looks safe. The worst sample is the smallest momentum (0.05, 0, 0, 0). n = 4 (262,144 unknowns per momentum) did not finish in 25 minutes.

Strip norms, max over 8 sample momenta of ||Q̂_n(k + i nu e_1)||:

| n | nu = 0 | nu = 0.5 | nu = 1 |
|---|---|---|---|
| 1 | 63.9 | 71.1 | 103.7 |
| 2 | 129.3 | 150.0 | 272.2 |
| 3 | 172.0 | 202.9 | 407.5 |
| 4 | 188.4 | 223.5 | 464.8 |

Ratios at nu = 1: 1.62, 2.10, 2.37, 2.47. The increments 0.48, 0.27, 0.10 shrink, consistent with a strip of width about 1 for all n. Poles appear between nu = 1.2 and 1.34 at some sample points, consistent with #172's rate 1.34.

### 5b. Tuning a and b (checked, Dec 16 follow-up)

Q_n does not depend on a or b (Lemma SH), but rho does, and Theorem U wants rho/nu small against the margin m = a/(a + T). Scan of rho/nu at nu = 0.05, theta = 0.5, max over 8 sample momenta and both sides (dense, n = 1, 2; iterative, n = 3 at the two worst momenta):

| a | b | n = 1 | n = 2 | n = 3 |
|---|---|---|---|---|
| 16 | 1 | 2.59 | 2.65 | 2.67 |
| 16 | 16 | 1.34 | 1.68 | |
| 256 | 32 | 3.90 | 4.01 | 4.45 |
| 1024 | 64 | 7.30 | 7.95 | 8.81 |
| 4096 | 256 | 14.03 | 15.84 | |

- The coarse a-piece is a gauge-mode effect: at small k it sits on the high-frequency pure-gauge components (aliases l != 0), which C nearly kills and only the level term b controls, so it scales like sqrt(a/b). Subtracting the block mean (the centroid shift m = ĉ(i nu/L e_1)ĉ(0)^{-1} - I, |m|/nu = 0.56 at n = 1, 0.85 at n = 2) leaves the remainder unchanged (2.44 of 2.50), so the "C u plus fluctuation" split suggested in the first handoff does not help.
- At fixed a/b, B grows like about 0.22 sqrt(a). theta in [0.25, 1] changes B by less than 1%.
- For a >= 256 the worst point moves to the corner k = (3, 3, 3, 3), and it still rises with n: increments 0.59, 0.43 (a = 256) and 0.65, 0.86 (a = 1024). A geometric fit with ratio about 0.73 gives limits near 5.6 and 11.3. That fit is a guess.

Theorem U rate with these values (T = 3600, the proved bound of #173):

| a | B used | nu0 | sup |Q̂(z)| bound |
|---|---|---|---|
| 16 | 2.7 | 2.05e-4 | 7248 |
| 256 | 5.6 (extrapolated) | 1.45e-3 | 7968 |
| 1024 | 11.3 (extrapolated) | 2.3e-3 | 10272 |

So tuning buys about a factor 10 in the rate if (R) holds with the extrapolated B. It does not change what is open.

### 5c. Sector split of (R) (Lemma S proved, sector numbers checked)

**Lemma S (orthogonal sector split).** Every field u at real k splits uniquely as u = dχ + v with
- χ = 0 on the coarsest lattice Λ_n (gauge sector), and
- T_j v = 0 for every level j < n (v hierarchically divergence-free),
and (u, H u) = (dχ, H dχ) + (v, H v).

Proof. Existence and uniqueness: solve for χ level by level, coarsest first: on Λ_j \ Λ_{j+1}, R_j Δ_j χ_j = T_j u with χ_{j+1} already fixed (χ_n = 0). This is a Dirichlet problem for the level-j Laplacian on the odd sites with the even sites as boundary, uniquely solvable. It uses T_j dχ = R_j Δ_j χ_j, which is C_j d = d_j(·|Λ_j) from Lemma GF. Orthogonality: curl dχ = 0 kills the W cross term; T_j v = 0 kills the level cross terms; C_n dχ = d_n(χ|Λ_n) = 0 kills the a cross term. ∎

**Corollary.** With rho_g, rho_t the sup of |Δw|/|w|_H over each sector, rho ≤ sqrt(rho_g^2 + rho_t^2). And inside the gauge sector, writing χ through its level data f_j = R_j Δ_j χ_j (the energy is Σ_j w_j |f_j|^2, orthogonal by level), rho_g^2 ≤ Σ_j r_j, where r_j is the sup of |Δ dχ|^2/E over fields with only f_j nonzero. So (R) follows from two separate bounds: Σ_j r_j bounded uniformly in n, and rho_t bounded uniformly in n.

Checked (a = 16, b = 1, nu = 0.05, max of both sides, per unit rate):

| n | rho (all) | rho_g | rho_t | sqrt(g^2 + t^2) |
|---|---|---|---|---|
| 1 | 2.591 | 2.406 | 1.029 | 2.616 |
| 2 | 2.652 | 2.463 | 1.052 | 2.678 |

(k = (0.01, 0, 0, 0), the worst sample; the split bound is within 1% of the true value.) Gauge sector by depth d = n - 1 - j, r_j/nu^2 at k = (0.01, 0, 0, 0):

| theta | n | d = 0 | d = 1 | d = 2 | sqrt(sum) |
|---|---|---|---|---|---|
| 0.5 | 1 | 5.786 | | | 2.406 |
| 0.5 | 2 | 5.399 | 0.898 | | 2.510 |
| 0.5 | 3 | 5.306 | 0.723 | 0.214 | 2.499 |
| 1 | 2 | 5.411 | 0.460 | | 2.423 |
| 1 | 3 | 5.327 | 0.367 | 0.055 | 2.398 |

The depth terms scale as r_d(theta) = r_d(1) theta^{-d}, and at theta = 1 they fall by 0.069, 0.15 per level. So the gauge-sector part of (R) reduces to a geometric decay of the depth-d terms, which is a scalar question (χ is a function, all operators explicit). What is open is a proof of that decay for all d, and a proof that rho_t stays bounded (checked only to n = 2).

## 6. What is not done

- (R) is not proved. For the curl piece it follows from the floor (P) in one line (|Δ_curl ζ| <= c nu/L |ζ|). For the level pieces and the coarse a-piece it does not: their raw commutator norms grow (about 4^n for the a-piece), and the checked rho stays flat only because those commutators are controlled by the energy at their own scale. A proof needs a scale-by-scale version of the floor, which is Bałaban's multiscale Poincaré inequality in this gauge.
- The floor (P) itself is not proved uniformly in n. Inductive splittings lose a factor per step (c_{n+1} ≈ 4 s c_n with s <= 1/5), and bounding the minimizer extension through (P) is circular.
- Induction in a relative strip norm does not close as set up. Measuring E_n = sup |N^{-1/2}(Q̂_n(q + zeta) - Q̂_n(q))N^{-1/2}| with N = Q̂_n + lambda gives flat values (1.40, 1.42, 1.42 at n = 0, 1, 2, eta = 0.2, lambda = 0.04), but an induction needs N_n transferred exactly through the one-step map, and then (i) with a gauge term b1 g g^* in N_0 the transfer generates a transverse mass that grows about 4 per step, (ii) without it the transferred N_n is about 1e-3 at large momenta while pure-gauge directions still move at first order in zeta (E about 238 at n = 2). The gauge zero mode is the obstruction; any working norm has to carry the hierarchical gauge fixing, which is what (R) does.
- Tree level only. Interacting corrections, large fields across steps and the gap are untouched.

## Handoff note for Codex Astra 2

- Proved: Lemma GF (hierarchical gauge fixing leaves Q_n unchanged), Lemma SH (Q̂_n = a[(a'Y)^{-1} - 1], no projections), Lemma P (strip perturbation bound from rho), Theorem U (uniform exponential decay of Q_n at rate nu0 > 0 given (R)).
- Checked: (R) with B ≈ 2.67 for n <= 3 (a = 16, b = 1); tuned a = 256, b = 32 gives B 3.9, 4.0, 4.45 and about 10 times the rate if B stays below 5.6 (Section 5b); floor ≈ 0.85 L^{-2} for n <= 4; strip norms settle for n <= 4.
- Open: prove (R). Lemma S (Section 5c, proved) splits it into a scalar gauge-sector bound (depth-d terms must decay geometrically; checked 5.33, 0.37, 0.055 at theta = 1) and a divergence-free-sector bound (checked 1.03, 1.05). Earlier suggested route: split Δ by scale, bound each level's commutator by that level's energy plus the next coarser level's, and sum with b_j = b 2^{-(n-1-j)}. The a-piece: the block-mean split does not help (Section 5b); the a-piece lives on aliased pure-gauge modes, so the needed estimate is a bound of the dipole comb [x_1/L, C_n] on those modes by the finest-level gauge term, uniformly in n.
- Run: `python3 check_fiber_qn_uniform_decay_20261216.py` (numpy, scipy; about 20 s to a few minutes depending on load, 10 tests). Test 7 runs the exact strip recursion to n = 3; n = 4 takes about 90 s more with the same `Qrec`.
