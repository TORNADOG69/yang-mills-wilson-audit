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
| coarse piece Δ_a is almost all of (R) (2.50, 2.63, 2.66, 2.68 at n = 1..4); rank 4, so 4 linear solves | **checked** (n <= 4) |
| Lemma A: gauge part of Δ_a equals ε C_n(z)(χ e_1), a 4x4 scalar block-spin variance; depth terms fall 16x per level | **proved**; decay **checked** |
| Lemma PH: hierarchical Poincaré |χ|^2 <= 16^{n-1}/(b c0^2) · 16θ/(16θ-1) · E(χ), c0 = 0.4304 | **proved**; within 8% of measured |
| near k = 0, (R) for the gauge coarse piece reduces to a comb-norm bound κ_n (checked 0.99 to 1.06); away from k = 0 this split fails (κ_n grows ~5x per level) | **checked** obstruction |
| Lemma T: depth-d gauge coarse term = comb-weighted sum of depth-0 terms of the (n - d)-system; c_{d+e} <= c_d c_e | **proved**; d = 1 exact to 7e-14, d = 2 checked |
| c_1, c_2, c_3 = 1.977, 0.628, 0.166, so gauge coarse piece <= 4.32 R0 at every k, n (θ = 1) | **checked** on grids |
| Lemma CC: c_1 <= 2.108, c_2 <= 0.651, c_3 <= 0.172, so gauge coarse piece <= 4.54 R0 (θ = 1) | **proved** (Section 5j: maximum principle in the shift, exact trigonometric degree, grid + derivative bound; double precision) |
| Lemma CR: Corollary R0 k-sup <= 200 jointly in k (box search, 5.05M boxes), so R0 <= 51.3 before the complex-momentum factor | **proved** (Section 5j; double precision); Prop C inputs certified in Section 5k |
| R0 (depth-0 gauge coarse term) 5.255, 5.253, 5.249 for m = 1..3 | **checked**; uniform-in-m proof **open** |
| Lemma F: depth-0 term = (a/16) λ_max of a comb-symbol form; Mg scale invariant | **proved**; equals dense at size 2, flat 5.254 to 5.247 for sizes 1..4 |
| Prop C: two-level symbol recursion contracts in a weighted norm (T1 <= 1, T2 <= 0.86, κ = 0.8), so R0 <= 19.8 for every size | induction **proved**; constants **proved** in Section 5k (T2 <= 1 certified, 0.86 checked); 19.8 is a grid value |
| Lemma HX: closed form of the harmonic weight h; Σ_l h = 1 and Σ_paths h h = 1 exactly | **proved** (Section 5k) |
| Lemma TC: T1, T2, A11 <= 1 and κ S1 <= 1 for every real P (near-0 expansion + box search) | **proved** (Section 5k; double precision) |
| Lemma CZ: complex momenta cost N <= 1.2265 in a weighted norm (λ = 4.02), factor 1.906 on R0 | **proved** (Section 5k) |
| certified: R0 <= 97.7 and gauge coarse piece <= 444 (rho_a,gauge/nu <= 21.1) for every n, real k, |s| <= nu (θ = 1) | **proved** (Lemmas CC, CR, HX, TC, CZ; double precision, no interval arithmetic) |
| gauge part of the coarse piece <= 4.32 · 19.8 ≈ 86 for every n, k (θ = 1), rho_a,gauge/nu <= 9.3 | **checked** constants (true about 2.4); the certified version is 444 |
| Lemma DF: divergence-free coarse piece <= (Σ_i sqrt τ_i)^2 over per-level terms (telescoped shift) | **proved**; split bound 1.54, 2.18, 2.58 at the corner for n = 2..4 |
| divergence-free coarse piece D itself: 0.74, 1.01, 1.23, 1.38 (corner), 1.01, 1.05, 1.20, 1.32 (k near 0), n = 1..4 | **checked**; uniform bound **open**, convergence a **guess** |
| plain transverse (Landau) slice of the same quantity grows about 0.27 (corner) and 1.1 (k near 0) per level, i.e. like log L | **checked** obstruction (exact alias-sum formula **proved**) |
| Q_m >= W for all m (comb Stokes factorization, λ_max Σ K K^* <= 16) | **proved** (#172 Lemma S, Schur test on the real-space Stokes kernel); bound sharp at p = 0 |
| Lemma M: τ_d(n) <= τ*_d (smallest system), so D(n) <= (Σ_d sqrt τ*_d)^2 for every n | **proved**; τ*_d = 0.68, 0.42, 0.20, 0.07 at the corner (**checked**), decay **open** |
| Lemma RC: exact 8x8 recursion for τ*_d from the 16 children (Gaussian marginalization) | **proved**; equals dense at sizes 1, 2 and CG at 3, 4 |
| τ*_d at the corner 0.74, 0.45, 0.21, 0.073, 0.022 (d = 0..4), ratios toward 1/4; slow part is the smooth coarse-gauge direction | **checked** |
| Lemma RS: τ*_d = Schur part + regression part ≤ a_d^2 4^{-d}; Schur part obeys the Lemma T alias recursion plus a remainder R >= 0 | **proved**; reduction to A_* = sup a_d < ∞ (finite |s| <= ν) **proved** (Lemma FW, Theorem RS': K_W <= 1450, X_0 <= 3747, X_{d+3} <= 0.1719 X_d + 3793 A_*² 4^{-d}) |
| a_d (normalized regression coefficient) 0.4 to 0.70 on grids, d <= 3 (5^4 grid sups 0.659, 0.686, 0.697, 0.573) | **checked**; uniform bound **open** (plain norm contraction fails, 7.95 at the corner) |
| Lemma YP: in the limit s → 0, a_d = L ∘ Ext_d explicitly; transverse output ‖P Y_d‖ <= 1.8 · 10⁴ at every depth | **proved** (linearization); finite s **checked** within 4%; gauge-direction output: Lemma GO |
| Lemma GO: gauge output of a_d bounded at every depth (s → 0): |γ_d| <= 5.6 · 10³, η_d <= 2.5 · 10⁹, so a_d <= 2.6 · 10⁹ | reductions **proved**; Lyapunov V **checked** (2.9 · 10⁷-point grid, sampled Lipschitz); supersolution W **checked** at d <= 3; finite s: Lemma YS |
| Lemma YS: finite shift s is the same tree with complex-shifted combs; covariance, row splitting and the ω factor transfer exactly; a_d(s)/a_d(0) in [0.96, 1.04] at |s| = 0.05 | identity **checked** (1e-12); transfers **proved**; finite-s bound **open** (naive perturbation fails, M = 7.97 > 2); size **checked** |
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

### 5d. The coarse piece of (R): rank 4, a proved Poincaré bound, and where the norm split breaks (Dec 16 follow-up)

Split Δ into its coarse piece Δ_a = sqrt(a') (C_n(z) - C_n(k)) and the local pieces (curl and level terms). Since the pieces are stacked, rho^2 <= rho_a^2 + rho_loc^2. Checked (a = 16, b = 1, nu = 0.05, per unit rate, k = (0.01, 0, 0, 0)):

| n | rho (all) | rho_a | rho_loc |
|---|---|---|---|
| 1 | 2.591 | 2.500 | 0.732 |
| 2 | 2.652 | 2.625 | 0.554 |
| 3 | 2.672 | 2.661 | 0.668 |
| 4 | | 2.681 | |

So the coarse piece is essentially all of (R). It is rank 4 (one coarse link per direction), so rho_a^2 = a' λ_max((C(z) - C(k)) H^{-1} (C(z) - C(k))^*) needs only 4 linear solves with H. That is how n = 4 (65,536 fine sites per coarse cell) was reached; n <= 3 agree with the dense values to 4 digits. The increments 0.125, 0.036, 0.020 shrink by about half per step (limit about 2.70; checked, not proved).

**Lemma A (gauge part of the coarse piece), proved.** For a gauge-sector field dχ with χ = 0 on Λ_n,

    (C_n(z) - C_n(k)) d(k) χ = C_n(z) (d(k) - d(z)) χ = ε C_n(z) (U χ e_1),   ε = e^{∓ nu/L} - 1,

where U is a diagonal unitary (Bloch phases) and χ e_1 is χ placed on the direction-1 links. Proof: C_n(z) d(z) χ = d_n(z)(χ|Λ_n) = 0 (Lemma GF at complex momentum, test 1), and d(z) - d(k) multiplies each direction-1 link by e^{iq_1}(e^{∓nu/L} - 1). Consequently the gauge part of rho_a^2 is a' |ε|^2 λ_max(C_n(z) U e_1 K e_1^T U^* C_n(z)^*), K the inverse of the scalar hierarchical energy E(χ) = Σ_j w_j |f_j|^2: a 4x4 block-spin variance of a scalar Gaussian field. Since E is diagonal in the level data f_j (Lemma S), this is a sum over levels of positive 4x4 terms, so it is at most Σ_d r_a(d). Checked: r_a(d) = 5.249, 0.328, 0.0205 at d = 0, 1, 2 (n = 3, theta = 1), a factor 16.0 per level, independent of n (5.253, 0.328 at n = 2). The whole gauge part is 5.040 / 5.597 (two signs) at n = 3 and 5.043 / 5.596 at n = 4 (theta = 1).

**Lemma PH (hierarchical Poincaré for the gauge sector), proved.** For χ = 0 on Λ_n, in fiber norms,

    |χ|^2 <= P* E(χ),   P* = 16^{n-1} / (b c0^2) · 16θ / (16θ - 1),

uniformly in n for θ > 1/16, with c0 = 0.43044 the lowest eigenvalue of the unit-step Laplacian on Z^4 restricted to the odd sites (even sublattice pinned) at Bloch momentum 0.
Proof. (i) Level j datum: χ^{(j)}_j = (R_j Δ_j R_j^*)^{-1} f_j on Λ_j \ Λ_{j+1}. The Dirichlet operator is 8 - A(p) with |A(p)| <= A(0) entrywise and A(0) >= 0, so its lowest eigenvalue at any Bloch momentum p is at least the one at p = 0 (Perron-Frobenius), which is c0. So |χ^{(j)}_j| <= |f_j|/c0. (ii) Extension to finer levels: each finer level solves a Dirichlet problem with zero datum, so every odd-site value is a harmonic-measure average of the even-site values, χ(x) = Σ_y h(x, y) χ(y), h >= 0, Σ_y h = 1. By Jensen |χ(x)|^2 <= Σ_y h(x, y)|χ(y)|^2, and by translation symmetry Σ_x h(x, y) = 15 for every even y. So one level of extension multiplies |.|^2 by at most 16, and |χ^{(j)}|^2 <= 16^j |f_j|^2 / c0^2. (iii) χ = Σ_j χ^{(j)}; Cauchy-Schwarz with weights w_j = b θ^{n-1-j} gives |χ|^2 <= (Σ_j 16^j / (w_j c0^2)) E = P* E (the fiber factors 16^n cancel). ∎
Checked: measured P_n / 16^n = 0.337, 0.333, 0.332 (θ = 1, n = 1..3) against the bound 0.360; 0.337, 0.353, 0.355 (θ = 1/2) against 0.386.

**Corollary (near k = 0).** r_a,gauge <= a' |ε|^2 ||C_n(z) e_1||^2 P* / nu^2 = a κ_n(z) · 16 / (15 b c0^2) e^{O(nu)} with κ_n(z) = ||C_n(z) e_1||^2 / 4^n. Checked κ_n = 0.99, 1.05, 1.06 (n = 1..3) at k = (0.01, 0, 0, 0); the bound is 5.3 to 5.9 against the true 5.0 to 5.6.

**Obstruction (checked): the norm split fails away from k = 0.** At generic coarse momentum κ_n grows about 5x per level, also after restricting to χ = 0 on Λ_{j+1}: at k = (3,3,3,3), 0.53, 12.0, 65.3 for n = 1, 2, 3; at random k, 4.6 to 6.8 (n = 2) and 24 to 37 (n = 3). The cause is the comb's transverse detours: the forward detour of one coarse link and the backward detour of the next sit on the same fine links with opposite signs, which cancel only at k = 0. The true gauge coarse piece at the corner is small (0.24, 0.21 at n = 1, 2) because the cheap (coarse, harmonically extended) gauge fluctuations do not excite the detours. So a proof for all k cannot bound the comb and the Poincaré constant separately; it has to pair them level by level (the detour at level i against the level-i datum).

What this changes: (R) at k near 0 now reduces to a bound on κ_n(z) (a property of the comb alone, checked flat). What is still open: the coarse piece away from k = 0 (needs the level-by-level pairing above), the divergence-free part of the coarse piece, and the local pieces (small, 0.55 to 0.73, not proved).

### 5e. Transfer recursion: the gauge coarse piece at every k reduces to its depth-0 term (Dec 16 follow-up)

Section 5d left the gauge part of the coarse piece open away from k = 0, because a global comb norm grows about 5x per level there. The fix is to not take a global norm: the depth-d term is exactly a comb-weighted sum of depth-0 terms of smaller systems, and the comb sum decays.

**Lemma T (exact transfer), proved.** Fix the coarse momentum k, z = k ± i nu e_1, and depth d (level j = n - 1 - d). Write V^{(m)}(p, s) for the unnormalized 4x4 depth-0 gauge coarse variance of the m-level system at coarse momentum p with shift s (so the depth-0 term is λ_max(V)/s^2). Then the depth-d term of the n-level system is

    r_a(d; n, k) = 16^{-d} nu^{-2} λ_max( Σ_{m ∈ {0..2^d - 1}^4} B_m V^{(n-d)}(p_m, nu/2^d) B_m^* ),
    p_m = (k + 2π m)/2^d,   B_m = β(2^{d-1} q_m) ··· β(2 q_m) β(q_m),   q_m = (z + 2π m)/2^d,

when θ = 1 (for general θ the right side gains θ^{-d}).
Proof. On the gauge sector the energy is Σ_i w_i |f_i|^2 (W and the a'C^*C term vanish on dχ with χ = 0 on Λ_n, Lemma GF), so a field with data only at level j is a field on the (n - d)-level system Λ_0 ⊃ ... ⊃ Λ_{j+1} with data only at its top level and weight w_j = b θ^d. Its coarse piece passes through C_n = (top d comb steps) ∘ C_{n-d}. In Fourier the top d steps act on the Λ_{j+1}-scale links at the 16^d aliases p_m of k by the product symbol B_m, and the aliases are orthogonal, so the variance is the B-weighted sum. The prefactor 16^{-d} is a'/a'_{n-d}; the shift ε = e^{∓ nu/2^n} - 1 is the same as that of the (n - d)-system with shift nu/2^d. ∎
Checked: d = 1 against the dense n = 2 depth-1 term, relative error 7e-14 at k = (0.01,0,0,0) and (3,3,3,3) (test 12); d = 2 against dense n = 3, 0.0205 = 0.0205.

**Corollary T.** Normalize r0^{(m)}(p, s) = λ_max(V^{(m)}(p, s))/s^2 and set

    c_d = sup_{k real, |s| <= nu} 64^{-d} Σ_m ||B_m(k + i s e_1)||^2,     R0 = sup_{m >= 1, p, |s| <= nu} r0^{(m)}(p, s).

Then r_a(d) <= c_d R0 (θ = 1; c_d θ^{-d} otherwise), and c_{d+e} <= c_d c_e (split B into its last d and first e factors; each alias sum factors). So for every n and every k,

    gauge coarse piece <= Σ_d r_a(d) <= R0 (1 + c_1 + c_2)/(1 - c_3).

**Constants (checked on grids, not certified).**

| d | c_d | grid | where the sup sits |
|---|---|---|---|
| 1 | 1.977 | 9^4 on [0, π]^4, both signs | corner k = (π,π,π,π), shift -nu |
| 2 | 0.628 | 7^4 on [0, π]^4 and on [-π, π]^4 (same value) | corner |
| 3 | 0.166 | 5^4 on [0, π]^4 | corner |

At k = 0 exactly, Σ_m ||β(q_m)||^2 = 4, so c_1(0) = 1/16: the 16^{-d} fall of Section 5d is the k = 0 value. The sup grows monotonically with the shift (c_1 = 1.929, 1.941, 1.953, 1.977 at s = 0, nu/4, nu/2, nu). With these, Σ_d c_d <= 3.605/0.834 = 4.32.

R0 (checked): depth-0 gauge coarse term 5.255 (m = 1, sup over 625 grid points plus 100 random p, three shifts), 5.253 (m = 2), 5.249 (m = 3) near p = 0. So the gauge coarse piece is <= 4.32 · 5.26 ≈ 22.7 at every k and n (true values about 5.0 to 5.6), i.e. rho_{a,gauge}/nu <= 4.8. Loose, but uniform, and it covers the corner where Section 5d's split failed.

Limits. θ must be large enough that c_3 θ^{-3} < 1, i.e. θ > 0.55; the 5d tuning used θ = 1/2, which this lemma does not cover (θ = 1 is fine for Theorem U). The grid sups are not certified (no interval arithmetic). R0 is a sup over all system sizes m: it is the depth-0 term, whose field is harmonically extended through m - 1 finer levels, so it still needs a uniform-in-m proof (checked flat to 3 digits for m <= 3). That is the next step.

What this changes: the gauge part of the coarse piece of (R) is now reduced, for all k and n, to one depth-0 quantity R0. Still open: R0 uniformly in m, the divergence-free part of the coarse piece, the local pieces, and certification of c_1, c_2, c_3.

### 5f. The depth-0 term R0 is bounded for every system size (Dec 16 follow-up)

Section 5e reduced the gauge part of the coarse piece, at every k and n, to R0 = sup over system sizes m of the depth-0 term. Here that term gets a closed symbol formula and a size-uniform bound.

**Lemma F (symbol formula), proved.** In the m-level system a depth-0 gauge field is χ = harmonic multigrid extension of its data on the odd sites of Λ_{m-1} (all finer level residuals vanish). In Fourier the extension multiplies by

    h(q') = (1/16) Σ_{r ∈ {0,1}^4} φ_r(2q') e^{-i q'·r}   per level,

where φ_r(P) is the 2-cell harmonic extension of a unit even-site Bloch wave (φ_0 = 1, the 15 odd values from the Dirichlet problem). Its energy matrix is scale invariant, Mg^{(m)} = 16^{-(m-1)} Mg^{(1)} (the energy is w_{m-1} |f_{m-1}|^2 and f_{m-1} sees only Λ_{m-1}). Hence

    R0^{(m)}(k, s) = (a/16) s^{-2} λ_max(Ã Mg^{(1)}(k)^{-1} Ã^*),   Ã(t) = β(P_t + i s' e_1) F_{m-1}(P_t),   P_t = (k + 2π t)/2,
    F_0(q) = ε_0 e^{i q_1} e_1,   F_{j+1}(P) = Σ_{l ∈ {0,1}^4} β(q_l^z) h(q_l) F_j(q_l),   q_l = (P + 2π l)/2,

restricted to the 15-dimensional top data with zero sum (ε_0 = 1 - e^{∓ s/2^m}). F_j is the comb image, at scale j, of the harmonically extended unit field. Checked: Mg scaling to 5e-16; the formula equals the dense depth-0 term at size 2; values 5.2544, 5.2530, 5.2491, 5.2467 for sizes 1..4 at k = (0.01,0,0,0) (test 13). At other k R0 falls with size (corner 0.26, 0.012, 0.0018, 0.0008).

Two exact facts drive the bound: β(0) = 2I, and h(q_l) = δ_{l0} + O(|P|^2), because the 2-cell harmonic extension reproduces linear functions (they are discrete harmonic).

**Proposition C (two-level contraction).** Normalize F̂_j = F_j/ε_j and split F̂ = a e_1 + f_⊥. Let s(P) = (Σ_μ sin^2(P_μ/2))^{1/2}, κ = 0.8, and ||F̂||_κ = sup_P max(|a(P)|, κ |f_⊥(P)|/s(P)). By the triangle inequality on the recursion, two levels satisfy

    |a_{j+2}(P)| <= T1(P) ||F̂_j||_κ,   κ |f_⊥,j+2(P)|/s(P) <= T2(P) ||F̂_j||_κ,

with T1(P) = (1/4) Σ_paths |h h| (|B_11| + |B_1⊥| s(q)/κ) and T2(P) = (1/4) Σ_paths |h h| (κ |B_⊥1| + ||B_⊥⊥|| s(q))/s(P) over the 256 two-level paths. Checked on 9^4 grid points, 2000 random points and 65 directions at four radii near P = 0: T1 <= 1, with equality only at P = 0 (T1 = 1 - 0.55 |P|^2 near 0), and T2 <= 0.86. One level from F̂_0 (pure e_1, |a| = 1) gives |a_1| <= 1 and κ|f_⊥,1|/s <= 0.8 · 0.5. So by induction, for every j and P,

    |a_j(P)| <= 1,   |f_⊥,j(P)| <= 1.25 s(P),

up to a factor e^{O(nu)} from the complex momenta and the ratios ε_j/ε_{j+1} (T1 moves to 1.019 at shift 0.05 on a 2-block, and the shifts at level j scale like 2^{j-m}, so the product over levels stays below about e^{0.05} at nu = 0.05).
Why one level is not enough: the one-level sup-norm constant is 1.39 at the corner and the one-level T1 is 1.34 there. Two levels average the corner's detours over 256 paths, which is the level-by-level pairing that Section 5d asked for.

**Corollary R0 (uniform in size).** With these bounds on F̂,

    R0^{(m)}(k, s) <= (a/16) |1 - e^{∓ s/2}|^2 s^{-2} · Σ_t ||β(P_t^z)||^2 (1 + s(P_t)^2/κ^2) / λ_min(Mg^{(1)}(k)) · e^{O(nu)},

and the right side is at most 19.8 over a 7^4 grid plus axis lines in k (true R0 at most 5.26).

**Together with Section 5e.** The gauge part of the coarse piece is at most 4.32 · 19.8 ≈ 86 (times e^{O(nu)}) for every n and every k at θ = 1, so rho_{a,gauge}/nu <= 9.3. The true value is about 2.4. Loose, but uniform in n, which is what Theorem U needs.

Status. Lemma F, the recursion, the induction and Corollary R0 are proved; the inputs c_1, c_2, c_3, T1, T2, the one-level constants and the k-sup of the corollary are checked on grids, not certified (no interval arithmetic). Still open for (R): the divergence-free part of the coarse piece (checked about 1.05), the local pieces (checked 0.55 to 0.73), and certification of the grid constants.

### 5g. The divergence-free part of the coarse piece: level split, and why the gauge slice matters (Dec 16 follow-up)

Sections 5d to 5f bound the gauge part of the coarse piece of (R). This section is about the other part, D(n, k) = sup over divergence-free v (all level residuals zero, Lemma S) of |(C_n(z) - C_n(k)) v|^2 / (nu^2 (W(v) + a'|C_n v|^2)). It is not yet bounded uniformly in n. What is here: one proved reduction, one exact formula, one obstruction, and the measured values.

**Measured (checked, CG to 1e-12, max over the two shift signs).**

| n | k = (0.01,0,0,0) | k = (3,3,3,3) | k = (1.5,-0.7,2.2,0.4) |
|---|---|---|---|
| 1 | 1.008 | 0.738 | 0.48 |
| 2 | 1.049 | 1.010 | |
| 3 | 1.203 | 1.229 | 0.677 |
| 4 | 1.320 | 1.380 | |

The increments at the corner are 0.27, 0.22, 0.15. Guess: D converges (to about 1.7 if the increments keep shrinking at that rate), but four sizes cannot rule out slow growth. Size 5 at the corner is running.

**Lemma DF (level split), proved.** Telescope the shifted comb per fine alias:

    C_n(z) - C_n(k) = Σ_{i=0}^{n-1} T_i,   T_i = [Π_{l>i} β(2^l q_z)] (β(2^i q_z) - β(2^i q)) [Π_{l<i} β(2^l q)]

(exact; checked to 1e-14). T_i v depends on v only through its level-i block field y_i = C_i v. For divergence-free v, W(v) >= Q_i(y_i) (definition of Q_i as a minimum) and a'|C_n v|^2 = a'|C^{(n-i)} y_i|^2, so

    D <= (Σ_i sqrt(τ_i))^2,   τ_i = sup_v |T_i v|^2 / (nu^2 (W(v) + a'|C_n v|^2))   over divergence-free v.

Equivalently τ_i is the same sup over fields whose residuals vanish only at levels >= i: the lower-level residuals can be removed by a gauge transformation with χ = 0 on Λ_i (Lemma GF), which changes neither W, nor C_n v, nor y_i. Checked at n = 2 against a dense computation both ways.

Per-level terms (checked, shift sign +; depth d = n - 1 - i):

| | depth 0 | depth 1 | depth 2 | bound (Σ sqrt τ)^2 | true D |
|---|---|---|---|---|---|
| n = 2, k near 0 | 0.541 | 0.106 | | 1.125 | 0.916 |
| n = 3, k near 0 | 0.462 | 0.085 | 0.020 | 1.236 | 1.046 |
| n = 2, corner | 0.346 | 0.423 | | 1.535 | 0.934 |
| n = 3, corner | 0.266 | 0.263 | 0.201 | 2.179 | 1.139 |
| n = 3, random k | 0.289 | 0.114 | 0.077 | 1.324 | 0.603 |
| n = 4, corner | 0.244 | 0.222 | 0.143, then 0.069 at depth 3 | 2.585 | 1.280 |

Two regularities (checked, not proved). The per-level gauge terms do not depend on n at all (corner: 0.242, 0.349, 0.200, 0.068 at depths 0..3 for every n that has them). The divergence-free depth-d terms decrease as n grows at fixed d (corner depth 0: 0.346, 0.266, 0.244 for n = 2, 3, 4), and the deepest one nearly equals the gauge term at that depth (0.0195 vs 0.0185, 0.201 vs 0.200, 0.077 vs 0.078, 0.069 vs 0.068). If both hold in general, τ_d(n) <= (1 + small) g_d with g_d the size-independent gauge term, and Lemma DF gives a uniform bound as soon as Σ_d sqrt(g_d) converges.

Near k = 0 the depth terms fall about 5x per level, so Lemma DF gives a uniform bound there if that persists. At the corner they barely fall over the first three depths, so the triangle inequality loses a factor that grows with n there. The gauge analogue, Lemma T, is not exact here: the one-step transfer of depth-0 blocks (the right side of Lemma T with divergence-free depth-0 matrices) gives 0.056 near k = 0 against the true depth-1 term 0.106, and 0.434 against 0.423 at the corner. The reason is that the divergence-free subspace of the n-system is not the alias sum of the (n-1)-systems' divergence-free subspaces, and the a' regularization sits at a different level.

**Exact alias-sum formula on plain transverse fields, proved.** On fields t with fine divergence zero at each alias (Σ_μ conj(g_μ(q)) t_μ(q) = 0), W is alias-diagonal. With W_T(q) its restriction to the transverse 3-plane, C_s = sqrt(a') C_n, δC_s = sqrt(a')(C_n(z) - C_n(k)) and S(X, Y) = Σ_q X(q) W_T(q)^+ Y(q)^*, Woodbury gives

    sup_t |δC t|^2/(nu^2 (W(t) + a'|C t|^2)) = λ_max( S(δC_s, δC_s) - S(δC_s, C_s)(I + S(C_s, C_s))^{-1} S(C_s, δC_s) ) / nu^2.

Three 4x4 alias sums. Matches the dense transverse computation to 1e-16 at n = 1, 2 (test 14).

**Obstruction (checked): the plain transverse slice grows like log L.** Call the quantity above D_T. At the corner D_T = 0.522, 0.783, 1.052, 1.321 for n = 1..4 (sign -), increments 0.26 to 0.27; near k = 0 it is 0.94, 2.02, 3.17, 4.36, increments 1.08, 1.14, 1.20. So D_T is linear in n = log_2 L. The hierarchical slice does not grow like that (table above). For n >= 2 a transverse field is not residual-free (its level-1 residual is about 0.5 in norm: the comb block spin does not commute with the divergence), and the two slices differ by a gauge transformation from levels 1 and up. Since C_n(z) - C_n(k) is not gauge invariant, the slice matters, and the hierarchical gauge-fixing energy Σ_j w_j |res_j|^2 is what removes the log. Consequence: (R) cannot be proved by working in Landau (transverse) gauge and dropping the residual terms; an argument has to use the hierarchical gauge.

**What is proved, checked, guessed.** Proved: Lemma DF, the alias-sum formula. Checked: all numbers above, the log growth of D_T. Guess: D converges as n grows.

**Next.** Bound D uniformly. Two routes. (a) Lemma DF plus the two regularities: prove τ_d(n) <= C g_d and Σ_d sqrt(g_d) < ∞ (at the corner g_d falls 0.57x then 0.34x per level from depth 1 to 3). This needs τ_d in terms of the tree-level symbol of Q_i at the 16^{d+1} aliases with the hierarchical constraint. (b) Write the hierarchical slice as transverse plus an explicit gauge correction χ(t) solving the residual equations level by level, and show the correction cancels the log in D_T. This is the free-field part of Bałaban's propagator bounds in his hierarchical (axial-type) gauge (Comm. Math. Phys., mid 1980s, "Propagators and renormalization transformations for lattice gauge theories" I and II); checking whether his bounds apply to this comb block spin as stated is worth doing before re-deriving them.

### 5h. The blocked action dominates W, so per-level terms shrink with size (Dec 16 follow-up)

Section 5g left the per-level terms τ_d(n) (depth d = n - 1 - i) of Lemma DF depending on n. This section removes the n-dependence: each is at most its value in the smallest system that has it.

**Lemma Q (one step), proved (it is #172 Lemma S in Fourier form).** The comb satisfies an exact Stokes factorization: for each fine alias q_l of a coarse momentum p there is K_l(p) with

    Cop(p) β(q_l) = K_l(p) Cop(q_l)

(Cop is the plaquette curl symbol). It exists because the kernel of Cop(q_l) is the gradients and β maps fine gradients to coarse gradients (test 1). Take K_l = Cop(p) β(q_l) Cop(q_l)^+ (checked to 3e-15). For x = C u, Cauchy-Schwarz over the 16 aliases gives |Cop(p) x|^2 <= λ_max(S(p)) Σ_l |Cop(q_l) u_l|^2 with S(p) = Σ_l K_l K_l^*, so with the recursion's normalization (16 at p = 0)

    Q̂_1(p) >= (16 / λ_max S(p)) W(p) >= W(p),   since λ_max S(p) <= 16.

Checked: λ_max S <= 15.9976 on a 6^4 grid plus 200 random points, = 16 at p = 0. The bound is sharp: the true min of Q̂_1/W equals 16/λ_max S to 6 digits on 63 test points. (Correction, Dec 16: the real-space proof is already in #172 Lemma S. There the coarse curl is L applied to the fine curvature, L has weights (1/16)(1,2,1)x(1,2,1) in plane and 1 on the 2x2 transverse positions, row sums 4 and column sums 1/4, so ||L|| <= 1 by the Schur test. That is λ_max S <= 16 for every p. The grid check stays as a consistency test.)

**Corollary Q (all m), proved given Lemma Q.** The one-step map Q ↦ Q' (minimize the finer action at fixed block field) is monotone, so Q_{m-1} >= W implies Q_m >= Q_1 >= W. Checked directly: min Q̂_m/W = 1.00002 (m = 1, 2) on grids, approached at small momentum; at the corner Q̂_1/W = 4 (#172).

**Lemma M (size monotonicity), proved given Corollary Q.** In the n-system the level-i field y = C_i v of a divergence-free v ranges over fields that are divergence-free at levels >= i, and minimizing W over the finer levels gives the energy 16^{-i} Σ_P y_P^* Q̂_i(P) y_P (Lemma SH normalization, a' = a/16^n). Multiplying numerator and denominator of τ_i by 16^i turns it into the finest-level term of the (d+1)-system with W replaced by Q̂_i. By Corollary Q the denominator only grows, so

    τ_d(n) <= τ*_d := τ_d(d + 1)   (the finest-level divergence-free term of the (d+1)-system),

and with Lemma DF

    D(n) <= ( Σ_{d=0}^{n-1} sqrt(τ*_d) )^2   for every n.

Checked: τ_d(n) decreases in n in every case computed (corner depth 0: 0.679, 0.346, 0.266, 0.244; depth 1: 0.423, 0.263, 0.222; k near 0 depth 0: 0.889, 0.541, 0.462), and test 15 checks the size 1 to 2 step at two momenta.

So uniformity of the divergence-free coarse piece is now a statement about one fixed-size sequence: Σ_d sqrt(τ*_d) < ∞ uniformly in k. This is the same shape as Lemma T for the gauge part.

**The sequence (checked, sign +).**

| d | τ*_d corner | τ*_d k near 0 | τ*_d random k | gauge analogue g_d corner | g_d k near 0 |
|---|---|---|---|---|---|
| 0 | 0.679 | 0.889 | 0.428 | 0.242 | 4.72 |
| 1 | 0.423 | 0.106 | | 0.349 | 0.296 |
| 2 | 0.201 | 0.020 | 0.077 | 0.200 | 0.0185 |
| 3 | 0.069 | | | 0.068 | |

At the corner the ratios are 0.62, 0.47, 0.35, so the series converges if this continues; the partial bound through d = 3 is (2.19)^2 = 4.8 (true D at n = 4 is 1.28). For d >= 2 τ*_d is within 2% of the finest-level gauge term g_d, which is a scalar problem and cheap (g_3 = 0.068 at the corner took under 3 minutes).

**Status.** Proved: Stokes factorization, the reduction Lemma Q ⇒ Corollary Q ⇒ Lemma M ⇒ D(n) <= (Σ sqrt τ*_d)^2. λ_max S <= 16 is proved by #172 Lemma S (Schur test). Open: decay of τ*_d (a fixed-size finest-level quantity; plausible route: a Lemma F type symbol formula for the finest-level divergence-free term, or a proof that τ*_d <= C g_d plus geometric decay of g_d), uniformly in k.

### 5i. Exact 8x8 recursion for τ*_d, and a reduction of its decay to one bounded sequence (Dec 16 follow-up)

Section 5h reduced the divergence-free coarse piece to the fixed-size sequence τ*_d. This section (1) finds where the slow part lives, (2) gives an exact finite-dimensional recursion that computes τ*_d to depth 4 in two minutes, and (3) reduces geometric decay of τ*_d to a uniform bound on one normalized sequence a_d.

**Where the slow part lives (checked).** Split the numerator direction into u = g(k)/|g(k)| (the coarse gauge direction) and its complement. At the corner, sizes 1 to 3, the g(k) component of the full divergence-free piece is 0.673, 0.933, 1.138; the complement stays near 0.12, and its per-level terms fall 5 to 10x per level (0.0714, 0.0057, 0.0011 at size 3). The maximizer at size 3 sits on the 16 smoothest fine aliases (q about (±0.4)^4). So the slow part is a smooth coarse-gauge mode, not lattice-scale structure. The residual-free harmonic gauge mode alone carries only about 0.02 at the corner (0.06 to 0.19 near k = 0).

**Lemma RC (exact recursion), proved.** Fix depth d and shift s. Let v range over divergence-free fields of the (d+1)-system with energy W + a'_d |C v|^2, a'_d = a/16^{d+1}. Put

    T v = finest-level perturbation (the τ*_d numerator), normalized by sqrt(a'_d),   Y v = C v (top block field),

and Γ_d(k, s) = [T; Y] H^{-1} [T; Y]^* restricted to divergence-free v (an 8x8 Hermitian matrix). Then τ*_d = λ_max(Γ_ww)/s^2, and Γ_{d+1}(k, s) is computed from the 16 children Γ_d(p_m, s/2), p_m = (k + 2πm)/2:

    J_m = Γ_d(p_m)^{-1} - diag(0, (a/16^{d+1}) I),      F = blockdiag(J_m) + a'_{d+1} |Σ_m β(p_m) y_m|^2,
    Γ_{d+1} = [T; Y] F^{-1} [T; Y]^* on {y : top-level residuals (e^{-ip_m} - 1)·y_m minus their mean vanish},
    T = (1/4) Σ_m β(p_m^z) w_m,   Y = Σ_m β(p_m) y_m,   p_m^z = p_m + i(s/2) e_0.

Proof: Gaussian marginalization. The children are independent given their block fields; Γ_d^{-1} is the joint precision of (w_m, y_m) in the d-system, and J_m removes the child's own top coupling, which the parent replaces by a'_{d+1}|Y|^2. Divergence-freeness splits into the children's own constraints (already inside Γ_d) plus the top-level residual condition. Checked: recursion equals the dense operator at sizes 1, 2 to machine precision (test 16) and the large CG runs at sizes 3, 4 (corner 0.2008, 0.0694; k near 0 0.1057).

**The sequence to depth 4 (checked, sign + / sign -).**

| d | corner (3,3,3,3) | k = (0.01,0,0,0) | random (1.5,-0.7,2.2,0.4) |
|---|---|---|---|
| 0 | 0.6791 / 0.7375 | 0.8890 / 1.0077 | 0.4277 / 0.4785 |
| 1 | 0.4233 / 0.4511 | 0.1057 / 0.1209 | 0.1754 / 0.1872 |
| 2 | 0.2008 / 0.2128 | 0.0195 / 0.0227 | 0.0765 / 0.0815 |
| 3 | 0.0694 / 0.0730 | 0.0045 / 0.0052 | 0.0256 / 0.0271 |
| 4 | 0.0208 / 0.0218 | 0.0011 / 0.0013 | 0.0076 / 0.0080 |

Corner ratios 0.62, 0.47, 0.35, 0.30, heading toward 1/4. Partial sum Σ_{d<=4} sqrt(τ*_d) at the corner (sign -) is 2.41. Grid sups on 5^4 (same values on 7^4 for d <= 1): sup_k τ*_0 = 1.0078 (at k = 0), sup_k τ*_1 = 0.4528 (at the corner).

**Lemma RS (regression split), proved.** Write Γ_ww = Ξ + A Γ_yy A^* with A = Γ_wy Γ_yy^{-1} and Ξ the Schur complement (conditional covariance of w given y).

1. λ_max(Γ_yy) = 16^{d+1}/a. Reason: Γ_yy^{-1} = (Q̂ + a)/16^{d+1} with Q̂ the blocked action of Section 5h, Q̂ >= W by Corollary Q, and Q̂ g(k) = 0 (a coarse gradient extends to a fine gradient with zero action). Checked to 6e-10.
2. Define a_d by ‖A_d‖ = a_d |s| sqrt(a/16^{d+1}) 2^{-d}. Then the regression part is ≤ a_d^2 4^{-d} s^2, i.e. it contributes ≤ a_d^2 4^{-d} to τ*_d.
3. Schur recursion (exact): Ξ_{d+1}(k) = (1/16) Σ_m β(p_m^z) Ξ_d(p_m) β(p_m^z)^* + R_{d+1}, with R_{d+1} = Cov(Σ_m (1/4) β(p_m^z) A_m y_m | Y) >= 0 (law of total covariance). Checked R >= 0 (corner R/Ξ = 0.43, 0.33, 0.20; near k = 0 about 0.001 to 0.011).
4. A recursion (exact): A_{d+1} = (1/4) Σ_m β(p_m^z) A_m H_m, with H_m = E[y_m | Y] the Q̂-harmonic extension.

**Reduction (sketch; constants checked, not certified).** The first term of 3 is the same alias average that Lemma T controls for the gauge terms, so its three-step norm is at most c_3 = 0.166 times the previous sup. R_{d+1} is a conditional covariance of the regression part of the children, so it is at most c̃_1 K a_d^2 4^{-d} s^2, with K the ratio of the replaced top coupling to the child energy (checked 4.16 corner, 4.02 near 0, 6.29 at a random k; a cruder W-based bound gives 8.0, 4.03, 9.36). Hence

    ξ_{d+3} <= c_3 sup ξ_d + O(a_*^2 4^{-d}),   τ*_d <= ξ_d + a_d^2 4^{-d},

so **τ*_d decays geometrically, uniformly in k, provided a_* = sup_{d,k} a_d < ∞.** With Lemma M and Lemma DF that bounds the divergence-free coarse piece uniformly in n and k.

**Lemma FW and Theorem RS' (the reduction made rigorous), proved (Dec 17).** This replaces the grid constants c̃_1 and K of the sketch with proved ones. Throughout, ν = 0.05, a = 16, c_1 = 2.1081, c_2 = 0.6513, c_3 = 0.1719 are the certified comb sums of Lemma CC, and A_* = sup a_d(k, s) over d, k and |s| <= ν (the finite-shift a_d of Lemma YS). Write X_d = sup over k and |s| <= ν of λ_max Ξ_d / s².

*Setting.* Given the parent field Y, the 16 children y_m (one 4-vector per alias l, child momenta q_l = (k + 2πl)/2) are a Gaussian conditioned on the 20 linear constraints Σ_l β(q_l) y_l = 0 (4 rows) and ⟨ḡ(q_l), y_l⟩ − mean_l = 0 (16 rows, 15 independent), with ḡ(q) = e^{iq} − 1. Call the 45-dimensional constraint space S. The children's precision is ⊕ Q̂_m / 16^{d+1} on S, and Q̂_m >= W(q_m) by Corollary Q, so Cov(y | Y) <= (16^{d+1}/λ_W) I with λ_W = λ_min over S of ⊕ W(q_l). Put K_W = a/λ_W.

*Step 1 (remainder).* By 3 of Lemma RS and the line above, R_{d+1} <= (16^{d+1} K_W / a)(1/16) Σ_m ‖β(p_m^z)‖² ‖A_m‖², so after normalizing, R_{d+1}/s² <= K_W c_1 A_*² 4^{-d}. Checked: R >= 0 and R/bound <= 0.074 at d <= 1.

*Lemma FW: K_W <= 1450 for every k.* (a) W(q) = |g(q)|² I − ḡḡ^* exactly (checked 2e-15), so W kills ḡ(q) and is |g|² on its complement. Write y_l = c_l ĝ_l + t_l with ĝ_l = ḡ(q_l)/|g(q_l)| and t_l ⊥ ĝ_l; then the energy is E = Σ_l |g_l|² |t_l|². (b) The residual rows force |g_l| c_l = κ for one number κ. The Y rows give κ c ḡ(k) + Σ_l β(q_l) t_l = 0 after gauge covariance β(q)ḡ(q) = ḡ(k), with c = Σ_l 1/|g_l|². Project on ĝ(k): by the row splitting (Lemma XB(e)), ĝ(k)^* β(q_l) t_l = ρ_l^* t_l with |ρ_l| <= 3|g_l|, so by Cauchy-Schwarz |κ|² c² |g(k)|² <= (Σ_l |ρ_l|²/|g_l|²) E <= 144 E, and Lemma CG (c|g(k)|² >= 4) gives |κ|² c <= 36 E (sampled ratio at most 0.015 of this). (c) For l ≠ 0, |g_l|² >= 2, so Σ_{l≠0} |t_l|² <= E/2. (d) For t_0, either |t_0|² <= E/|g_0|², or use the transverse part of the Y rows: P_T(k) β(q_0) t_0 = −P_T(k) Σ_{l≠0} β(q_l) t_l, whose right side has norm² at most (Σ_l ‖β(q_l)‖²)(Σ_{l≠0}|t_l|²) <= B² E/2 with B² = 64 c_1 = 134.9 (Lemma CC). With σ_0 the third singular value of P_T(k) β(q_0) P_T(q_0), |t_0|² <= B² E/(2σ_0²). Since β(0) = 2I, σ_0 >= 2cos²(r/4) − ‖Dβ(0)‖ r/2 − L_2 r²/8 on |k| <= r, with ‖Dβ(0)‖ = (Σ_μ ‖∂_μβ(0)‖²)^{1/2} <= 4.378 and L_2 = 18.47 the Schur constant of Σ|c||x|² over the comb's terms; for |k| >= r, |g_0|² >= 0.2026 |k|². At r = 0.302: σ_0 >= 1.117 and |t_0|² <= 54.12 E. (e) So |y|² = |κ|² c + Σ|t_l|² <= (36 + 0.5 + 54.12) E, i.e. λ_W >= 1/90.62 and K_W <= 16 · 90.62 = 1450. Checked: K_W is exactly 4 at k = 0, 8 at (π,0,0,0), 7.6 at the corner, sampled max 10.1; σ_0 >= 1.99 on |k| <= 0.302.

*Step 2 (depth 0).* ξ_0 is the sup over v ∈ S_0 with Yv = 0 of |Tv|²/(s²E), with T = sqrt(a/16) Σ_l Δ_l v_l and Δ_l = β(q_l^z) − β(q_l). The same split gives Tv/sqrt(a/16) = κ G + Σ_l Δ_l t_l with G = Σ_l Δ_l ĝ_l/|g_l|, and Cauchy-Schwarz with (b)-(e) gives ξ_0 <= (a/16)(Σ_l ‖Δ_l‖²/s²)(6 + sqrt(54.62))² <= 179.3 Q, where Q = 20.90 bounds Σ_l ‖Δ_l‖²/s² by grouping the comb's terms into alias classes mod 2 (each term's s-derivative is at most |c| |x_1|/2 · e^{ν|x_1|/2}). So X_0 <= 3747 (sampled sup 0.73).

*Theorem RS'.* X_{d+1} <= c_1 X_d + 1450 c_1 A_*² 4^{-d}, and iterating three steps with Lemma CC,

    X_{d+3} <= 0.1719 X_d + 1450 c_1 (c_2 + c_1/4 + 1/16) A_*² 4^{-d} = 0.1719 X_d + 3793 A_*² 4^{-d},
    τ*_d <= X_d + A_*² 4^{-d}.

So **τ*_d <= C (0.556)^d uniformly in k, with C explicit in A_* (X_0 <= 3747), whenever A_* < ∞.** The reduction no longer has unproved constants: what is left of Section 5i is exactly A_* < ∞ at finite |s| <= ν (Lemma GO gives it at s → 0 given two checked certificates; Lemma YS sets up the finite-s version). Constants are crude by a factor about 100 to 5000 (sampled K_W 10, ξ_0 0.73). Checker T28.

**The one open input: a_*.** (Dec 17: bounded in the limit s → 0 by Lemmas YP and GO, given two checked Lyapunov certificates; see Section 5l.) Checked flat: corner 0.50, 0.59, 0.43, 0.38 (d = 0..3); near k = 0, 0.53 to 0.57; grid sups 0.66 (d = 0), 0.69 (d = 1) on 5^4. Near k = 0 the normalized A is the same matrix at every d (diagonal -0.245, first row -0.245, 0.239, 0.239, 0.239; singular values 0.53, 0.245, 0.245, 0.114). The plain norm contraction Σ_m ‖β(p_m^z)‖ ‖H_m‖ fails (7.95 at the corner, 1.025 near 0), so a proof needs a structured norm, in the spirit of Prop C for the gauge part, or the representation A_d = T ∘ Ext_d (finest perturbation applied to the tree minimizer) with a smoothness bound on the tree extension.

**Attempts at a_* (checked obstructions, Dec 16).** (i) The tree extension has bounded L^2 norm: with G̃_d(k) the normalized Gram matrix of Ext_d (1 for constant fields), λ_max G̃_d at the corner is 1.99, 3.27, 4.31, 4.84 for d = 0..3 (increments 1.27, 1.05, 0.53) and 1.60, 1.97, 2.13, 2.20 at the random k; it obeys the exact recursion G̃_{d+1}(k) = 4 Σ_m H_m^* G̃_d(p_m) H_m. But Cauchy-Schwarz |T Ext Y| <= ||T|| ||Ext Y|| loses: the bound on a_d is 2.9, 11.5, 29 at the corner (true 0.52, 0.62, 0.46), because ||T|| concentrates on aliases the extension does not use. (ii) The scalar induction a_{d+1}(k) <= Σ_m ||β(p_m^z)|| a_d(p_m) ||H_m(k)|| gives 0.52, 4.7, 22.6 at the corner. (iii) The blocked action gives an exact right contraction, 16 Σ_m H_m^* Q̂_m H_m = Q̂ (checked to 1e-10), and λ_max Σ_m H_m^* H_m <= 0.61 on a 5^4 grid plus 300 random points at d = 1 (0.25 at k = 0), but the left factor λ_max Σ_m β(p_m)β(p_m)^* reaches 122 at the corner, so a weighted sup norm with weight (Q̂ + λ)^{1/2} does not close. Neither does the weight (Q̂ + λ)^{-1} as a supersolution for G̃ (one-step ratio up to 16). Bounded G̃ is the floor (P) restricted to extension fields, so a proof of a_* < ∞ likely needs the scale-by-scale floor as well. Next idea: a commutator (Leibniz) expansion of T against M C with M = ∂_0β(0)β(0)^{-1}; level-i commutators [β(2^i q), M] are O(|k| 2^{i-d}), so only the coarsest levels cost O(1).

**Status.** Proved: Lemma RC, Lemma RS (1 with the one-line argument above, 2 to 4 exactly). Checked: the τ* table, the grid sups, R >= 0, a_d flat. Proved (Dec 17): the reduction to A_* < ∞ with explicit constants (Lemma FW, Theorem RS'). Open: A_* < ∞ at finite |s| <= ν.

### 5j. Certified comb sums (Dec 16 follow-up)

Section 5e's constants c_1, c_2, c_3 were grid sups. Here they are certified, with a short exact argument and a separate script.

**Lemma CC (certified comb sums), proved (double precision, no interval arithmetic).** With nu = 0.05,

    c_1 <= 2.1081,   c_2 <= 0.6513,   c_3 <= 0.1719,   so   Σ_d c_d <= (1 + c_1 + c_2)/(1 - c_3) <= 4.540.

Proof. Bound ||B_m||^2 by the Frobenius norm and set p_d(k, s) = 64^{-d} Σ_m ||B_m(k + i s e_1)||_F^2.
1. Maximum principle in the shift. For fixed real k_2, k_3, k_4, each entry of B_m is an exponential polynomial in z_1, so |entry|^2 is subharmonic and p_d is subharmonic in z_1. It is 2π periodic in Re z_1 (the shift permutes the aliases), so on the strip |Im z_1| <= nu it is a subharmonic function on an annulus, and its max sits on s = +nu or s = -nu.
2. Exact degree. The comb displacements lie in [0, 3]^4, so an entry of B_m has displacements x with x_μ in [0, 3(2^d - 1)]. In |entry|^2 the alias sum keeps only differences x - x' ≡ 0 mod 2^d, at frequency (x - x')/2^d, and |x_μ - x'_μ|/2^d < 3. So for fixed s, p_d is a trigonometric polynomial in real k of degree at most 2 in each coordinate (at most 1 for d = 1).
3. Sup of a trigonometric polynomial. Its Fourier coefficients a_x are exact from S^4 samples with S >= 5 (no aliasing). For any k there is a point of the M^4 grid within π/M in each coordinate, and |∂_μ p| <= Σ_x |x_μ||a_x|, so sup p_d <= max over the grid + (π/M) Σ_μ Σ_x |x_μ| |a_x|.
With S = 7 (d = 1, 2; the sampled degree-3 modes vanish to 1e-17, a check of step 2) or S = 5 (d = 3) and M = 48, the grid maxima are 2.0495, 0.6312, 0.1665 and the derivative terms add at most 0.06, 0.02, 0.006. The sup sits at s = -nu, as the grids in 5e found. ∎

Frobenius costs almost nothing here: at the corner the Frobenius sums are 2.049, 0.631, 0.167 against operator-norm sums 1.977, 0.628, 0.166, because the corner's B_m are close to rank one.

So Corollary T now reads: gauge coarse piece <= 4.54 R0 at every k and n (θ = 1), with no grid constant on the comb side.

**The Corollary R0 denominator.** λ_min Mg^{(1)}(k) equals λ_min D(k)^2, with D(k) the Dirichlet odd-site Laplacian of Lemma PH (spectra agree to 1e-12 at sample k, checked), and λ_min D(k) >= λ_min D(0) = c0 by Perron-Frobenius (Lemma PH (i), proved). The script also certifies c0 >= 0.4304 by an exact rational Cholesky factorization of D(0) - 0.4304 I (integer matrix). The same three steps certify the numerator of Corollary R0 (a trigonometric polynomial once |sin(P/2)|^2 is continued as |sin(P^z/2)|^2): its sup is 560 (Frobenius). But numerator and denominator cannot be bounded separately: the ratio peaks near k ≈ (0.48, 0.55, 0.36, 0.43), where λ_min D is about 0.63, and the decoupled bound gives 775 against the joint grid value 19.8. So the k-sup is bounded jointly, next.

**Lemma CR (joint k-sup of Corollary R0), proved (double precision, no interval arithmetic), given Prop C's constants.** Write N~(k, s) = Σ_t Σ_j |h_j(P_t^z)|^2 for the numerator, with h_j the entries of β and of β sin(P_μ/2)/κ continued analytically in z_1. Then for every real k and |s| <= nu,

    N~(k, s) / λ_min D(k)^2 <= 200,   so   R0 <= (a/16) · 0.25634 · 200 = 51.27,

and the gauge coarse piece is at most 4.540 · 51.27 ≈ 233 at every n and k (θ = 1), against the grid value 86 and the true value about 2.4.

Proof. (a) Shift. Taylor in s to second order at s = ±nu: N~(k, s) <= max(N~(k, nu), N~(k, -nu)) + E2 with E2 = (nu^2/2)(2 sup Σ|h'|^2 + 2 sqrt(sup Σ|h|^2 · sup Σ|h''|^2)), where ' is ∂_{z_1}. Each of the three sums is a trigonometric polynomial in k (step 2 of Lemma CC), certified by step 3 at 559.87, 86.80, 91.90, so E2 <= 0.7841. (b) Boxes. On a box of half-width r around c (sup norm in k), λ_min D(k) >= λ_min D(c) - 4r, because ∂_μ D is a phase times a partial permutation (norm 1, four directions), and N~(k, ±nu) <= N~(c, ±nu) + Σ_x |a_x| min(2, |x|_1 r) from the exact Fourier coefficients a_x of (a). (c) Branch and bound. Start from 8^4 boxes on the torus; a box passes if 200 (λ_min D(c) - 4r)^2 >= N~(c) + slope term + E2, otherwise split it in 16. All 5.05 million boxes pass; the smallest have r = 0.0123 (five splits), near the peak. ∎

So the k-sup in Corollary R0 is no longer a grid value; what remains a grid value is the bound on F̂ it starts from (T1 <= 1, T2 <= 0.86 and the e^{O(nu)} shift factor of Prop C). Target 200 is not tight: the joint grid sup of the ratio is 105.8 (R0 27.1). Targets 150 and 120 need far more boxes near the peak with these crude slopes (stopped at 1.5 million unresolved).

Run: `python3 certify_fiber_comb_sums_20261216.py` (numpy only, about 4 minutes, prints Lemma CC, Lemma CR and PASS).

**Status.** Proved: Lemma CC (c_1, c_2, c_3, hence Σ c_d <= 4.54), c0 >= 0.4304, Lemma CR (Corollary R0 k-sup <= 200, so R0 <= 51.3 and gauge coarse piece <= 233, given Prop C's constants). Checked: λ_min Mg^{(1)} = λ_min D^2. Still grid values here: T1 <= 1, T2 <= 0.86 and the e^{O(nu)} shift factor in Prop C. Section 5k certifies all three.

### 5k. Prop C certified: the closed form of h, the two-level constants, and the shift factor (Dec 16 follow-up)

Section 5f proved the induction of Prop C but took three inputs from grids: T1 <= 1, T2 <= 0.86, and an e^{O(nu)} factor for complex momenta. This section proves all three (double precision, no interval arithmetic), so Lemma CR's chain has no grid constant left.

**Lemma HX (closed form of the harmonic weight), proved.** The 2-cell harmonic extension weight is

    h(q) = [1/(8 - 2 Σ_μ cos q_μ)] / Σ_{σ ∈ {±1}^4} 1/(8 - 2 Σ_μ σ_μ cos q_μ).

So h is real, even, in (0, 1], and h(0) = 1. For every P,

    Σ_{l ∈ {0,1}^4} h((P + 2π l)/2) = 1,   Σ_{256 paths} h(q_l) h(2 q_l) = 1   (q_l = (P + 2π l)/4).

Proof. On the 2-cell the Dirichlet operator is M = 8 - Σ_μ A_μ with A_μ = [[0, 1 + e^{-iP_μ}], [1 + e^{iP_μ}, 0]], P = 2q. Each A_μ has eigenvectors u_± = (1, ±sgn(cos q_μ) e^{i q_μ})/√2 with eigenvalues ±2|cos q_μ|. The tensor-product eigenbasis diagonalizes M with eigenvalues 8 - 2 Σ σ_μ |cos q_μ|. The Fourier pairing with (1, e^{i q_μ}) in each direction meets only the eigenvector whose signed eigenvalue is 2 cos q_μ, which gives the numerator, and (M^{-1})_{00} = (1/16) Σ_σ 1/(8 - 2 Σ σ cos q) gives the normalization. For the 16 points q_l = (P + 2π l)/2, cos q_{l,μ} = ±cos(P_μ/2) with the sign set by l_μ, so the 16 numerators run over the 16 terms of one shared denominator, and the first sum is 1. The second follows by grouping the 256 paths by l mod 2. ∎

Checked against the Dirichlet solve to 8e-17 and the two sums to 2e-16. Consequences: the two-level weights w = h(q) h(2q)/4 sum to W2 = 1/4 exactly, the one-level weights h/2 to W1 = 1/2. Also T(-P) = T(P) (real coefficients, path l ↔ -l, h even), so a search over P_0 >= 0 covers the torus.

**Lemma TC (Prop C's constants), proved.** For every real P, with κ = 0.8,

    T1(P) <= 1,   T2(P) <= 1,   A11(P) <= 1,   κ S1(P) <= 1,

where A11 = Σ_16 (h/2)|β_11| and S1 = Σ_16 (h/2)|β_⊥1|/s(P) are the one-level quantities of the base step. (The true sup of T2 is 0.86; 1 is all the induction needs.)

Proof. Near P = 0 by explicit expansion: the main path (l = 0) is bounded by a second-order Taylor bound with third and fourth moment remainders of the exact coefficient tables, h by an interval bound on its closed form, and every off path (l ≠ 0) vanishes at P = 0 (its coefficient sum is exactly 0) and is bounded by its first moment times |P| plus the second moment. This covers T1 for |P| <= 0.3 (worst (bound - 1)/|P|^2 = -0.226; on [0, 1e-3] the leading term 0.537 |P|^2 beats the remainder 0.345 |P|^3), A11 for |P| <= 0.7, T2 <= 0.987 for |P| <= 0.1 and κ S1 <= 0.549 for |P| <= 0.3. Away from 0 by branch and bound on boxes P_c ± r (sup norm): every entry of β(2q)β(q) is bounded on the box by |a| plus the first-order slope (exact derivative tables) plus E2 r^2 (exact second moments of the coefficient table), h and s(q) by interval bounds on their closed forms, ||B_⊥⊥|| by its centre value plus the gradient norm times r plus the second-moment term, and s(P) from below exactly. A box passes when every bound it still needs is below target; boxes inside a near-0 ball are done. Start from 8^4 boxes with P_0 > 0, split failures in 16. All 1,867,504 boxes pass (four quarters by the signs of P_1, P_2; seven splits, smallest r = 0.0031). Before the last split every unresolved box was a T2 box within about 13 r of P = 0, which is why the near-0 bound is needed. Worst passing box bounds: T1 0.99998, T2 0.9999996, A11 0.9988, κ S1 0.972. ∎

**Lemma CZ (complex momenta), proved.** With complex momenta the symbols are evaluated at q^z = q + i η e_1, with η_j = s/2^{m-j} at level j. Use the weighted norm

    N_j = sup_P max(|a_j(P)|, κ |f_⊥,j(P)| / (s(P) + λ |η_j|)),   λ = 4.02.

Write ρ_j = 4 ε_j/ε_{j+2} <= e^{1.5|η_j|} (AM-GM), and |C^z - C| <= |η| D entrywise with D = Δ(η_max)/η_max, Δ(η) = Σ_y |CY_y| (e^{|η| y_1} - 1) (increasing in η). Using |s(q^z)| <= 2 and Lemma TC, one two-level step gives

    |a_{j+2}| <= N_j e^{K|η_j|},   K = 1.5 + W2 (D_11 + 2||D_1⊥||/κ) + λ (U + W2 ||D_1⊥|| η_max)/κ,

and the f_⊥ bound closes with the same factor once

    λ = W2 (κ ||D_⊥1|| + 2||D_⊥⊥||) / (4 - V - W2 ||D_⊥⊥|| η_max).

Here V = sup Σ w ||C_⊥⊥|| <= 1.985 and U = sup Σ w |C_1⊥| <= 0.691 (certified on 16^4 boxes with the same box bounds), D_11 = 18.48, ||D_1⊥|| = 16.70, ||D_⊥1|| = 3.48, ||D_⊥⊥|| = 14.63, so λ = 4.0216, K = 20.16. The one-level base step has K_b = 0.5 + W1 D^β_11 = 1.889 and closes because κ W1 ||D^β_⊥1|| = 0 <= 2λ. With nu = 0.05 the two-level shifts sum to at most nu/6 (η_max = nu/8), the base shift is at most nu/4, and the level-0 phase e^{i q_1^z} adds e^{nu/4}. So for every size m and every j,

    N_{m-1} <= exp(nu/4 + K nu/6 + K_b nu/4) = 1.2265.

In Corollary R0 the weight s(P) + λ|η| enters as (1 + x^2) → 1 + (x + y)^2 <= (1 + y)^2 (1 + x^2) with y = λ nu/(2κ) (the difference is 2y(1 + x^2 - x) + y^2 x^2 >= 0), a factor 1.2671. ∎ (Condensed: each step is the triangle inequality on the recursion with the bounds named; the constants are recomputed by the script.)

This corrects Section 5f's e^{0.05} remark: the honest factor on R0 is N^2 (1 + y)^2 = 1.906, not about 1.1.

**Corollary (certified gauge coarse bound).** With Lemma CR,

    R0 <= (a/16) · 0.25634 · 200 · 1.2265^2 · 1.2671 = 97.7,   gauge coarse piece <= 4.540 · 97.7 = 444

for every n, every real k and |s| <= nu (θ = 1, a = 16), so rho_a,gauge/nu <= 21.1. No grid constant is left in this chain. The checked values are 19.8 (R0 bound on grids) and about 2.4 (true gauge coarse piece), so the certified constant is loose by about 185x, but it is uniform in n, which is what Theorem U needs.

Run: `python3 certify_fiber_prop_c_20261216.py` (numpy only; prints Lemma HX, Lemma TC, the covering, Lemma CZ and PASS; about 40 minutes on 4 cores; the box search is 37 of them. Division warnings come from boxes touching P = 0, whose bound is inf or NaN and so fails and splits).

What this does not do: the divergence-free part of the coarse piece (a_* < ∞, Section 5i) and the local pieces are still open, so (R) is not proved.

### 5l. The tree-extension Gram matrix: the floor (P) reduces to it, and a checked supersolution (Dec 17 follow-up)

Section 5i noted that bounded G̃ is the floor (P) restricted to extension fields. This section makes the converse precise, shows that the recursion for G̃ is autonomous, and gives a checked supersolution that bounds G̃_d at depths 1 to 3. It also records two more failed routes to a_*.

**Lemma FG (floor from the Gram matrix), proved as an identity; units checked at n <= 2.** Let x_0 be the finest field (Gaussian, hierarchical gauge) and x_j = C^j x_0 its level-j block field. Each x_{j'} with j' > j is a function of x_j, so the chain x_0, x_1, ..., x_n is Markov in the coarse direction, and the law of total covariance gives exactly

    Var(x_0 | x_n) = Σ_{j<n} Ext_{0←j} Var(x_j | x_{j+1}) Ext_{0←j}^*,

with Ext_{0←j} = E[x_0 | x_j] the tree extension (checked on a random nested chain to 1e-15, test T3, and on the full hierarchical operator H_n at n = 2 to 1e-14, test T8). The floor needs the full variance, Var(x_0) = H_n^{-1}, so add the top term Ext_{0←n} Var(x_n) Ext_{0←n}^*.

**Units (checked, Dec 17).** Three facts fix the bookkeeping.

1. The extension is the same object as in 5i. E[x_0 | x_j] minimizes the quadratic form subject to C_j x_0 = x_j. The a' term and the level terms at levels >= j are functions of x_j, and the lower level terms vanish at the minimizer (that is why Q_n does not depend on a, b, theta, test 2 of the base checker). So Ext_{0←j} is the residual-free harmonic extension of 5i, and g_j := 4^j ‖Ext_{0←j}‖² = sup over level-j momenta of G̃_{j-1}, with g_0 = 1. Checked: the top extension at the corner gives 1.9926 (n = 1) and 3.265 (n = 2), the G̃_0 and G̃_1 corner values of 5i.
2. The top variance is exact: λ_max Var(x_n) = L^4/a, attained on the coarse gauge direction g(k) where the blocked action vanishes (checked to 1e-8). So the top term is at most G̃_{n-1}(k)/a times L².
3. The per-level variance, in level units v~_j = λ_max Var(x_j | x_{j+1}) / 16^j, is set by the gauge penalty, not by W. At θ = 1 its maximum is 2.3232/b at k -> 0 (6^4 grid plus a radial scan; the maximizer is a pure fine gauge mode with zero W energy, and the value halves when b doubles). The physical directions sit at 0.25. At n = 2 the level-1 value matches the n = 1 value, 2.32. For θ < 1 the gauge penalty at level j is b θ^{n-1-j}, so v~_j grows like θ^{-(n-1-j)}; the sum below still converges for θ > 1/4.

Putting these together (θ = 1):

    λ_max Var(x_0) / L² <= G̃_{n-1}(k)/a + Σ_{j<n} 4^{j-n} g_j v~_j <= sup_d λ_max G̃_d · (1/a + 2.3232/(3b)).

Checked at n = 1, 2 on four momenta each (test T8): the true value is at most the middle expression everywhere. The ratio true/bound is 0.64 near k = 0 at n = 1 and 0.44 to 0.46 at n = 2 (k = (0.35, 0, 0, 0): true 1.123, bound 2.43); at the corner it is 0.11 and 0.024, where the floor is far from binding. With a = b = 1 and the checked sup G̃ <= 61 (depths <= 2; 67 at depth 3, see the correction below) this gives the floor (P) >= 1/108 = 0.0092, against the true 0.85. The loss is the sup over d of G̃ (61 against the true 4.8) and the 2.3232 gauge factor. Earlier drafts of this lemma used #151's fiber floor for v_j; that is the wrong object (the maximizer is a gauge mode, which #151's fiber does not see), and it is not needed. **Lemma LV (per-level variance), proved given one grid number.** At θ = 1, v~_j <= sup_k v_1(k), where v_1(k) is the one-step conditional variance λ_max Var(x_0 | x_1) of the n = 1 operator. Proof: integrating out the levels below j leaves x_j with precision Q_j (the blocked action; the lower level terms vanish at the minimizer, as in fact 1), plus the level-j gauge term, plus terms that are functions of x_{j+1}. The last ones drop out of Var(x_j | x_{j+1}). At θ = 1 the level-j gauge term in level units is the n = 1 level-0 term. So Var(x_j | x_{j+1}) / 16^j is the n = 1 one-step variance with W replaced by Q_j, and Q_j >= W (Corollary Q) makes it smaller: conditional variance on a fixed fiber is monotone in the precision. ∎ Checked: the identity holds at n = 2 to 1e-15 relative on three momenta, and the Q_1 value is below the W value (0.236 against 0.477 at the corner; equal near k = 0, where the maximizer is a gauge mode that both actions ignore), test T9. The grid number is sup_k v_1 = 2.3232/b (6^4 grid plus a radial scan, maximum at k -> 0; not certified). So the floor bound above holds for every n, given sup_d G̃_d and this one-step sup.



**Lemma AU (autonomy), proved.** H_m = E[y_m | Y] is the Q̂-harmonic extension of the parent field: it minimizes Σ_m y_m^* Q̂_m y_m over residual-free children with Σ_m β(p_m) y_m = Y. So H at depth d depends only on the 16 child matrices Q̂_{d-1}(p_m). Proof: Gaussian marginalization of Lemma RC; the child's own w-variables integrate out and leave exactly the child's Q̂ on y. (Q̂ has a gauge zero mode, so the numerics add Y^*Y, which is constant on the constraint set and does not move the minimizer.) Checked against the full recursion to 1.5e-12 (d = 1) and 2.3e-10 (d = 2), test T2. With the exact contraction 16 Σ_m H_m^* Q̂_m H_m = Q̂ (5i, test T1), the pair (Q̂_d, G̃_d) evolves by one fixed map:

    G̃_{d+1}(k) = T_d G̃_d,   (T_d X)(k) = 4 Σ_m H_m(k)^* X(p_m) H_m(k),

and T_d is a positive map. Checked: Q̂_d settles geometrically, maximum relative change per level 0.44, 0.18, 0.053 (d = 1, 2, 3, nine points) and 0.50, 0.25, 0.086 on the checker's four points including the corner (test T7).

**Why a plain supersolution fails, and the frame (proved).** A bound G̃_d <= λ F for all d follows from G̃_0 <= λ F and T_d F <= F (positivity of T_d). The obvious candidates F = I + μ Q̂ fail near k = 0: T(I) - I has an imaginary first-order part, |Im T(I)| / |k| = 0.33 to 0.35, and through the gauge Schur complement it forces μ ~ 1/k². The fix is to work in a frame V(k): replace H_m by V(p_m)^{-1} H_m V(k). The first-order part cancels when herm(N_1 + L/2) = 0, where H_0 ≈ (I + N_1)/2 and N_1 = (i/4) Σ_μ k_μ (-I + e_μ f_μ^T), f_μ = 1 - e_μ. We use

    V(k) = exp(-(i/4) w(k) Σ_μ sin(k_μ) A_μ),   A_μ = e_μ f_μ^T - f_μ e_μ^T,   w(k) = Π_ν cos²(k_ν/2).

V is Hermitian positive definite and 2π periodic. Since Σ_μ s_μ A_μ = s 1^T - 1 s^T, the generator has eigenvalues ±ρ(k), 0, 0 with ρ = (w/4) sqrt(4|s|² - (Σ s)²), s = sin k (proved; checked to 1e-15). Its maximum is ρ* = 0.39366 at cos k_μ = 0.8 with alternating signs (numerical maximization from 300 starts; the symmetric critical point gives exactly 0.9^4 · 0.6), so ‖V‖ <= e^{ρ*} = 1.4824 and the condition number is at most e^{2ρ*} = 2.1975. V removes the first-order part (|Im T(I)| / |k| = 1.8e-7 at |k| = 1e-3, against 0.35 with no frame; test T4). Two earlier frames failed: the infinite comb product Π_{j>=1} β(k/2^j)/2 also removes the first-order part but is not periodic and has ‖Ψ^{-1}‖ up to 35, so the final bound was 1490; the undamped V (w = 1) has condition e² = 7.39 at k = (±π/2)^4 with Σ k = 0, and its fitted supersolution (bound 294 to 415) kept missing there by 1% to 6% after every refit. The damping weight w = 1 + O(k²) keeps the cancellation and cut the bound to 57.5.

**The supersolution (checked, not certified).** In the frame, with g(k) = e^{-ik} - 1, σ = Σ sin²(k_μ/2) and c_p = Π cos^p(k_μ/2),

    F = c_I I + c_Q Q + c_Qc c_2 Q + c_g c_2 gg^* + c_g4 c_4 gg^* + c_g8 c_8 gg^* + c_s σ c_2 I,   Q = V^* Q̂ V, gg^* in the frame,

with coefficients (c_I, c_Q, c_Qc, c_g, c_g4, c_g8, c_s) = (1, 0.3278, 0.5998, 1.5633, -3.5521, 2.7185, -0.0017) from a linear program with cutting planes (F >= I, T F - F + 0.01 σ c_2 I <= 0, minimize λ_max F). Results on fresh points (test T5 reruns smaller samples):

| depth | fresh points | max rel eig(T F - F) | sup λ_max(V^{-*} F V^{-1}) |
|---|---|---|---|
| 1 | 8,081 (random, thin slabs, log-radial, 81 corners) | -2.4e-8 (at k = 1e-4) | 43.4 |
| 1 | 3,000 near {0, ±π/2, π}^4 (mixed hunt) | -2.9e-3 | |
| 1 | 2,000 near (±π/2)^4 | -0.14 | |
| 2 | 681 | -2.3e-8 | 57.5 |
| 3 | 40 | +4.4e-6 at |k| = 1e-3 (round-off, see below) | 46.3 |

Near k = 0 the margin is rel ≈ -0.48 |k|² along the d = 3 worst direction at both d = 2 and d = 3 (-0.432, -0.479, -0.484, -0.485 |k|² at |k| = 0.3, 0.1, 0.03, 0.01). At d = 3 the child matrices have condition number 6e9, and below |k| = 3e-3 the computed value drifts (-0.44 |k|² at 3e-3, +2.1 |k|² at 1e-3); at d = 2 (condition 3e7) the same scan stays at -0.489 |k|² down to 1e-3. We read the d = 3 positive value as round-off, not a miss, but it is not certified.

The depth-0 start satisfies G̃_0 <= λ F_0 with λ = 1.0569 on 20,081 points (1.0562 on the checker's 4,081; test T6). So **sup_k λ_max G̃_d <= 1.057 sup_k λ_max(V^{-*} F_d V^{-1})** at every depth where T F <= F has held. That sup sits at the corner on all samples, where the frame is trivial and only the Q̂ term survives, so it equals 1 + 0.32783 λ_max Q̂_d(π, π, π, π) exactly: 22.0, 43.4, 57.5, 62.9, 64.4 for d = 0..4, with Q̂_d(corner) = 16 × (4, 8.09, 10.77, 11.80, 12.10), the Q_n corner values of #172. **Correction (Dec 17):** the earlier text claimed 61 for d <= 3, but 57.5 is the depth-2 value. The checked bound is 61 for d <= 2 and 1.057 × 62.9 <= 67 at d = 3; the corner values settle (increments 21.4, 14.0, 5.4, 1.6), so the limit is about 65 and the bound about 69. A proved but crude uniform bound on sup F_d follows from #173 (Q_n <= (π/2)^12 W at every depth) and the frame norms, so the size of F_d is not the issue; T_d F_{d-1} <= F_d at every depth is. Compared with true G̃ values 1.99, 3.27, 4.31, 4.84 at the corner. The margin is O(k²) near k = 0 (relative 1e-7 at |k| = 1e-3), so a certificate there needs a second-order expansion like Lemma TC. **Depth 4 (checked, Dec 17):** radially along two directions the relative margin is −0.45|k|², −0.40|k|², −0.29|k|² at |k| = 0.1, 0.3, 0.6, the same as at depth 3. Below |k| = 0.1 the double-precision recursion cannot decide: the exact contraction 16 Σ H^* Q̂ H = Q̂ is off by 29% at depth 3 and by more than 100% at depth 4 for |k| <= 0.03, and Q̂_4 there has spurious negative eigenvalues of size 7e-4, because Qh multiplies an inverse by 16^{d+1}. Those points show a positive "margin" of about 1e-3 that does not scale with |k|. A depth >= 4 check near k = 0 needs the recursion rewritten in rescaled variables or higher precision. **Stable recursion and depth 4 (checked, Dec 17).** Lemma AU gives the recursion without the 16^{d+1} rescaling: Q̂_parent = 16 Σ_m H_m^* Q̂_child,m H_m, where H is the Q̂-harmonic extension from the 16 children, started from Q̂_0. Every step is a solve on a bounded 64 × 64 system, so nothing is multiplied back up. It agrees with the old recursion to 1.5e-12 (depth 1) and 1.8e-10 (depth 2) at moderate k, and its only zero eigenvalue is the gauge mode (min eigenvalue below 1e-12 in size). With it the supersolution margin is clean down to |k| = 0.003 and scales with |k|²:

| depth | along u = (0.4, 0.8, −0.4, 0.2)/‖·‖, \|k\| = 0.003, 0.03, 0.3 | along e_0, \|k\| = 0.003, 0.03, 0.3 | far points (3,3,3,3), corner, (π/2,−π/2,π/2,−π/2), (1.5,−0.7,2.2,0.4) |
|---|---|---|---|
| 2, 3 | −0.451, −0.451, −0.398 (× \|k\|²) | | |
| 4 | −0.451, −0.451, −0.398 (× \|k\|²) | −0.305, −0.304, −0.266 (× \|k\|²) | −0.687, −0.689, −0.191, −0.291 (relative) |
| 5 | −0.451 at \|k\| = 0.003 (× \|k\|²) | −0.304 at \|k\| = 0.03 (× \|k\|²) | not run (28 minutes for these two points) |

So T_4 F_3 <= F_4 holds on every sampled point, with the same second-order coefficient as at depths 2 and 3, and depth 5 repeats it near k = 0. The corner F-bound at depth 4 is 64.44, matching 1 + 0.32783 × 193.52. The positive values reported above for depth 4 near k = 0 were round-off of the old recursion. Script: `qrec.py` logic is folded into checker test T11. This is sampled, not a certificate; the certificate near k = 0 still needs the second-order expansion.

**Second-order structure at k = 0 (checked, Dec 17).** Write M_d(k) = F_d^{-1/2}(T_d F_{d-1} − F_d)F_d^{-1/2} in the frame, so T_d F_{d-1} <= F_d means λ_max M_d(k) <= 0.
- *Leading term of Q̂.* Q̂_d(k) = |k|² I − k kᵀ + O(|k|³), the transverse projector times |k|², with the same O(|k|³) coefficient (0.271) at depths 0 to 3, and Q̂_d − Q̂_0 = O(|k|⁴) with coefficient 0.029 to 0.038 (converging). So near k = 0 every depth sees the same Gaussian fixed point.
- *Quadratic coefficient.* The even part of M_d is Σ k_μ k_ν M_μν + O(|k|⁴), and the odd part is O(|k|³). The 16 Hermitian 4 × 4 coefficients M_μν (finite differences at h = 2e-3 and 4e-3 with Richardson; correction 9e-6) agree at depths 1 and 2 to 3.7e-8. An adaptive cover of the eight cube faces of R⁴ with a Lipschitz bound shows **λ_max(Σ v_μ v_ν M_μν) <= −0.30 |v|² for every v** (1.66 million boxes, worst centre −0.3016, double precision with slack 1e-4; checker test T12). The least negative directions lie near the coordinate axes (−0.305 along e_0), the most negative is −0.62.
- *Remainder.* ‖M_d(k) − Σ k_μ k_ν M_μν‖ <= 0.59 |k|³ at |k| = 0.01, rising to 0.87 |k|³ at |k| = 0.3 (24 directions), with the same numbers at depths 1, 2 and 3.
- *Depth dependence.* ‖M_2 − M_1‖ <= 0.0049 |k|⁴ and ‖M_3 − M_2‖ <= 0.0012 |k|⁴ for |k| <= 0.6 (8 directions), shrinking about 4 times per level. Summed geometrically, ‖M_d − M_1‖ <= 0.0066 |k|⁴ at every depth, if the factor 4 persists.

So near k = 0 the supersolution question is a depth-1 question: λ_max M_d(k) <= −0.30|k|² + 0.9|k|³ + 0.0066|k|⁴ < 0 for |k| < 0.33, given (i) the cubic remainder bound for the explicit depth-1 function and (ii) the depth-uniform |k|⁴ bound. (i) is a finite computation of the type of Lemma V1 (a Taylor bound on an explicit function on a ball). (ii) needs a proof that Q̂_d converges near k = 0 at rate |k|⁴ 4^{−d}; it is checked on samples only. Away from k = 0 the depth dependence is not of this small size (the corner value of F moves from 43 to 64), so the global statement still needs a separate argument there.

**Lemma PB (two-sided perturbation of the Q̂ map), proved.** Let Φ send 16 child matrices Q = (Q_m) to the parent matrix, Y^*Φ(Q)Y = min 16 Σ_m y_m^* Q_m y_m over residual-free children with Σ_m β(p_m) y_m = Y (Lemma AU), and let H(Q) be the minimizer map. Then for any two admissible families Q, Q',

16 Σ_m H(Q)_m^* (Q_m − Q'_m) H(Q)_m <= Φ(Q) − Φ(Q') <= 16 Σ_m H(Q')_m^* (Q_m − Q'_m) H(Q')_m.

Proof: H(Q')Y is admissible for the problem with Q, so Y^*Φ(Q)Y <= 16 Σ (H'Y)_m^* Q_m (H'Y)_m = Y^*Φ(Q')Y + 16 Σ (H'Y)_m^*(Q_m − Q'_m)(H'Y)_m. Swap the roles for the lower bound. ∎ Checked to 4e-11 relative on 50 momenta (Q = Q̂_1, Q' = Q̂_0 children), test T13. Since Q̂_d increases with d (Corollary Q and monotonicity), the increments Δ_d = Q̂_d − Q̂_{d−1} >= 0 obey the linear transfer inequality **Δ_{d+1}(k) <= 16 Σ_m H_{d,m}(k)^* Δ_d(p_m) H_{d,m}(k)**, with the depth-d extension. Two facts make this transfer small near k = 0 (checked at d = 1): the low child has H_0 = I/2 + O(|k|) (‖H_0 − I/2‖ = 0.200|k|), which turns an increment of size ε|p|⁴ into ε|k|⁴/4, the observed factor 4 per level; and for the 15 high children H_m = |k| × (gauge direction) + O(|k|²), with ‖(I − P_g)H_m‖ = 0.062|k|², while every Δ_d(p_m) kills the gauge direction g(p_m) exactly (both Q̂'s do). So the high children feed at most 16 · 15 · 0.062² |k|⁴ sup Δ_d = 0.92 |k|⁴ sup Δ_d into the low-momentum increment. A proof of the |k|⁴ 4^{-d} rate near k = 0 thus needs a depth-uniform bound on ‖(I − P_g)H_m‖/|k|² and a summable bound on sup_p Δ_d(p) (checked relative rates 0.50, 0.25, 0.086 per level, test T7).

**Corollary PB (relative increments do not grow), proved.** If Δ_d <= c Q̂_{d−1} at every momentum, then Δ_{d+1} <= c Q̂_d at every momentum. Proof: by Lemma PB with the depth-d minimizer H_d, Δ_{d+1} <= 16 Σ_m H_{d,m}^* Δ_d(p_m) H_{d,m} <= c · 16 Σ_m H_{d,m}^* Q̂_{d−1}(p_m) H_{d,m} = c Q̂_d, the last step being the exact contraction identity. ∎ So r_d = sup_k λ_max(Q̂_d^{+1/2} Δ_{d+1} Q̂_d^{+1/2}) (pseudo-inverse roots off the gauge mode) is non-increasing, and Q̂_{d+1} <= (1 + r_d) Q̂_d: the map is nonexpansive in Thompson's metric. Checked on 72 momenta: r_0, r_1, r_2 = 1.023, 0.331, 0.096, each attained at the corner, a factor of about 0.3 per level. A proof of a strict factor (a Birkhoff-type contraction for the positive linear maps Δ ↦ 16 Σ H_d^* Δ H_d, which would give geometric convergence of Q̂_d in Thompson's metric, uniformly in k) is the natural next step for the tail in d. The one-step map does not mix momenta (a parent sees 16 children only), so such a contraction can only come from several steps or from the structure at the corner, where the sup sits; this is a guess.

**Lemma SH (a share bound halves the relative increments), proved; the share bound itself is checked.** Write S_m(k) = 16 H_{d,m}^* Q̂_{d−1}(p_m) H_{d,m} for the share of child m, so Σ_m S_m = Q̂_d(k) by the contraction identity, and for a direction μ let S_μ^hi = Σ_{m: l_μ = 1} S_m (the eight children shifted by π in direction μ). Share bound (S_d): λ_max(Q̂_d^{+1/2} S_μ^hi Q̂_d^{+1/2}) <= sin²(k_μ/4) for every μ and every k in [−π, π]^4. Let φ(k) = (1/4) Σ_μ sin²(k_μ/2) and c_d(k) = λ_max(Q̂_d^{+1/2} Δ_{d+1} Q̂_d^{+1/2}) (pseudo-inverse roots off the gauge mode). Claim: if (S_d) holds and c_{d−1} <= A φ, then c_d <= (A/2) φ. Proof. Lemma PB with the depth-d minimizer gives Δ_{d+1}(k) <= Σ_m c_{d−1}(p_m) S_m <= A Σ_m φ(p_m) S_m. With p_m = (k + 2π l_m)/2, sin²(p_{m,μ}/2) equals s_μ = sin²(k_μ/4) if l_μ = 0 and 1 − s_μ if l_μ = 1. So 4 Σ_m φ(p_m) S_m = Σ_μ [s_μ (Q̂_d − S_μ^hi) + (1 − s_μ) S_μ^hi] = Σ_μ [s_μ Q̂_d + (1 − 2 s_μ) S_μ^hi]. Since 1 − 2s_μ >= 0, (S_d) bounds each bracket by s_μ Q̂_d + (1 − 2s_μ) s_μ Q̂_d = 2 s_μ (1 − s_μ) Q̂_d = (1/2) sin²(k_μ/2) Q̂_d. Summing over μ, Σ_m φ(p_m) S_m <= (φ(k)/2) Q̂_d(k). ∎ The bound is sharp: at k_μ = π the two halves are mirror images and each carries exactly 1/2 = s_μ, and at k_μ = 0 the high half carries nothing.
- (S_1), checked: 2,400 momenta (one fifth of them near 0), largest ratio share/sin²(k_μ/4) 0.9998, approached only as |k_μ| → π; for |k_μ| < 1 it is at most 0.51 to 0.54, for 2.8 <= |k_μ| it reaches 0.9996 to 0.9999.
- (S_2), checked: 840 momenta, largest ratio 0.9998, again only as |k_μ| → π; for |k_μ| < 1 at most 0.41 to 0.47. The same operator inequality written as Σ_m sin²(p_{m,μ}/2) S_m <= (1/2) sin²(k_μ/2) Q̂ holds at d = 1 and 2 up to round-off (smallest scaled eigenvalue −2e-7, in the gauge direction).
- The resulting transfer P φ(k) = λ_max(Q̂^{+1/2} Σ φ(p_m) S_m Q̂^{+1/2}), checked directly: sup P φ/φ = 0.50000 at d = 1 (27,080 momenta) and d = 2 (4,130 momenta) and d = 3 (Dec 17, N = 350 grid, same sups), attained at (0, 0, π, π) and (0, π, π, π). For φ² the sup is 0.25000, but φ² fails the base near k = 0.
- Base, checked: c_0 <= 1.537 φ on samples with |k| >= 0.02 (below that the increment, about 1e-14, sits under round-off).
- A pairwise version is false: comparing each high child with its low partner alone fails badly, because the two children's push-forward forms do not have the same range. (S_d) is a statement about the whole parent problem.

**Lemma SS (the share bound for the free scalar field), proved.** Take the free scalar field on Z^4 with propagator 1/ŝ(q), ŝ(q) = Σ_ν 4 sin²(q_ν/2), and the product block average over 2^d-blocks. The blocked covariance at coarse momentum k is Σ_n |D(q_n)|² / ŝ(q_n) over q_n = (k + 2πn)/N, N = 2^d, n ∈ {0, ..., N−1}^4, where |D|² = Π_ν sin²(k_ν/2) / (N² sin²(q_{n,ν}/2)) is the Dirichlet kernel. The top-level children with l_μ = 1 are exactly the terms with n_μ odd, and the energy share of a group of children is its share of this sum (the minimizer is ψ_m ∝ G β^* λ), so (S_d) reads R_odd <= tan²(k_μ/4) R_even. Proof. Fix the other coordinates, put r = Σ_{ν≠μ} 4 sin²(q_ν/2) >= 0 and t = k_μ ∈ [0, π] (the case t < 0 is the mirror image), and drop the common positive factors. It remains to show Σ_{n odd} w_n <= tan²(t/4) Σ_{n even} w_n for w_n = 1/(σ_n(4σ_n + r)), σ_n = sin²(θ_n/2), θ_n = (t + 2πn)/N. Write w_n = (1/r)[1/σ_n − 4/(4σ_n + r)]. The even n are the points (t/2 + 2πj)/N' and the odd n the points (t/2 + π + 2πj)/N', N' = N/2. Two classical sums, Σ_j 1/sin²((x + 2πj)/(2N')) = N'²/sin²(x/2) and Σ_j 1/(2 cosh α − 2 cos((x + 2πj)/N')) = N' sinh(N'α)/(2 sinh α (cosh N'α − cos x)) with 2 cosh α = 2 + r, give with s = sin²(t/4), c = cos²(t/4), y = cos(t/2) = c − s >= 0, X = cosh(N'α) and C = N' sinh(N'α)/(2 sinh α) > 0:
  r Σ_even w = N'²/s − 4C/(X − y),  r Σ_odd w = N'²/c − 4C/(X + y).
The claim r Σ_odd w <= (s/c) r Σ_even w cancels the N'²/c terms and becomes (s/c)/(X − y) <= 1/(X + y), i.e. s(X + y) <= c(X − y), i.e. X(c − s) >= y(c + s), i.e. X y >= y, which holds since X >= 1. ∎ Equality holds exactly at t = π (y = 0), as in the gauge case, and the bound becomes an equality in the limit r → 0 only to first order. Without the propagator (w = 1/σ) the ratio is exactly tan²(t/4) at every depth: the block kernel splits the parent evenly by this rule, and the propagator, which decreases away from q = 0, can only move weight towards the even (low) side. This is the mechanism we expect in the gauge case too; there the block-spin is the comb (not a product), the propagator is matrix-valued and there is the residual gauge constraint, so (S_d) for the Wilson fiber is still only checked (d = 1, 2). The two sums and the inequality are checked in T14. A first probe of the gauge case (checked, 60 momenta per depth): the composed comb kernel B_D(q) = β(2^{D−1}q)···β(q) alone does not split by tan²(k_μ/4) (odd/even ratios up to 4e6 times tan², because of the comb's gauge components), but after the coarse curl, Σ_{n_μ odd} C(k)B B^*C(k)^* <= tan²(k_μ/4) Σ_{n_μ even} C(k)B B^*C(k)^* holds at D = 1, 2, 3 with largest ratio exactly 1. So the gauge-invariant part of the comb kernel has the scalar splitting rule as an inequality. Turning this into (S_d) still needs the propagator step (for the Wilson form, C W^+ C^* is a projector rather than a decreasing scalar, so the scalar monotonicity argument does not carry over as is); this is a guess.

Consequence, given (S_d) at every depth: c_d <= 1.54 · 2^{−d} φ(k), so Q̂_d <= Q̂_{d+1} <= (1 + 1.54 · 2^{−d} φ(k)) Q̂_d and Q̂_d converges in Thompson's metric, uniformly in k, with d_T(Q̂_d, Q̂_∞) <= 3.08 · 2^{−d} φ(k), which near k = 0 is about 0.19 · 2^{−d} |k|². The predicted c_1 <= 0.77 and c_2 <= 0.38 sit above the measured r_1 = 0.331 and r_2 = 0.096 (5l above), so the factor 1/2 is not sharp at the corner, and near k = 0 the measured depth changes shrink by about 4 per level. This turns open item (b) into two pieces: a proof of (S_d) for all d (a guess: it would follow from a monotonicity of the parallel sum of the two halves under the comb block-spin, not yet found), and a Lipschitz bound for the supersolution margin in Thompson's metric of Q̂, which together with the −0.30 |k|² margin at k = 0 and the 2^{−d} rate would close the tail after finitely many checked depths.

**Tail reduction (proved) and the margin's depth dependence (checked, Dec 17).** Let m_d(k) be the relative top eigenvalue of T_d F − F at depth d (the quantity of 5l, a function of Q̂_{d−1} at the children and Q̂_d at the parent). Suppose (1) (S_j) holds for all j, (2) the margin is Lipschitz in Thompson's metric in φ-units: |m(Q̂') − m(Q̂)| <= L φ(k) sup d_T over the parent and its 16 children, and (3) m_{d0} <= −a φ at every k. Then m_d <= −(a − 3.08 L · 2^{1−d0}) φ for every d >= d0, because Lemma SH bounds the Thompson distance from Q̂_{d0−1} to every later Q̂ by 3.08 · 2^{1−d0} φ at the child momenta, and φ(p_m) <= 1. (Child momenta have their own φ; the crude bound φ(p_m) <= 1 is used, so this is uniform but not sharp near k = 0, where a finer version would need φ(p_m) <= 4φ(k)-type control for the low child only.) So the supersolution reduces to a certificate at one fixed depth with a margin proportional to φ, the share bound, and a Lipschitz constant. Measured on 66 momenta (50 random, 6 on two axes at |k| = 0.05, 0.2, 0.6, 4 corners and edges): min |m_3|/φ = 0.280; max |m_2 − m_1|/φ = 0.061 and max |m_3 − m_2|/φ = 0.016, a factor of about 4 per level (relative changes 0.146 and 0.031). Against the Lemma SH bound on the increments this is an effective L of about 0.04 (0.061/1.54 and 0.016/0.77), and the measured tail from d = 3 on is about 0.005 φ, far below 0.28 φ. Items (2) and (3) are not proved: (2) needs a perturbation bound for the harmonic extension and for F in Q̂, (3) a box certificate with a relative (φ-scaled) margin. The relative form helps (3): near k = 0 both sides scale like |k|², so the box search no longer has to resolve an absolute margin of 1e-3.

**Lemma ML (the margin moves linearly in the Q̂ increments), proved; constants checked.** This replaces hypothesis (2) above by explicit constants at one depth. Fix a depth d0 and a momentum k with children p_m. Unperturbed data are the depth-d0 objects: child forms Q_m = Q̂_{d0−1}(p_m), parent Q = Q̂_{d0}(k), extension H, child weights F_m = F(p_m, Q_m) and parent weight F_p = F(k, Q), so T(u) = 4 Σ_m ‖Hh_m u‖²_{F_m} <= (1 + m) ‖u‖²_{F_p} with m = m_{d0}(k). Perturbed data are the same objects built from any Q_m' with Q_m <= Q_m' <= (1 + ε_m) Q_m (by monotonicity and Lemma SH this covers every later depth, with ε_m <= A' φ(p_m)). Constants at depth d0: γ = inf over the constraint-difference space Z = {Σ β_m z_m = 0, all g_m · z_m equal} of z^* (⊕ Q_m) z / z^* (⊕ F̃_m) z (F̃_m the child weight in the parent's coordinates); κ = sup λ_max(F^{−1/2} V^* Q V F^{−1/2}) (parent and children); C_Q = sup_k λ_max(F_p^{−1/2} [4 Σ_m φ(p_m) Hh_m^* G_m Hh_m] F_p^{−1/2}) / φ(k), where G_m = (0.3278 + 0.5998 cw²(p_m)) V^* Q_m V is the part of F_m that depends on Q_m; κ_G = 0.928 κ, so G_m <= κ_G F_m; and P φ² <= φ²/4 at depth d0. Claim: if m <= −a φ(k) then the perturbed margin satisfies m' <= −(a − A' L) φ(k) (1 − (a − A'L) φ/4) with L = C_Q + sqrt(κ (1 + A' κ_G) / (4γ)), so m' < 0 as soon as a > A' L. Proof. (i) The extension moves linearly. Both H v and H' v lie in the same affine set, so δ = (H' − H) v ∈ Z, and harmonicity gives ⟨z, Q H v⟩ = ⟨z, Q' H' v⟩ = 0 for z ∈ Z (energy inner products, weight 16). Hence ‖δ‖²_{Q'} = −⟨δ, (Q' − Q) H v⟩ <= Σ_m ε_m ‖δ_m‖_{Q_m} ‖H_m v‖_{Q_m} <= ‖δ‖_{Q'} (Σ_m ε_m² v^* S_m v)^{1/2}, so E_Q(δ) <= v^* Σ ε_m² S_m v <= A'² v^* Σ φ(p_m)² S_m v <= (A'² φ(k)²/4) Q̂(v) <= (A'² φ²/4) κ ‖u‖²_{F_p} (v = V(k) u). (This is linear in ε; the plain Pythagoras bound E_Q(δ) <= Q̂'(v) − Q̂(v) only gives a square root.) (ii) The weights move linearly: F_m' <= F_m + ε_m G_m and F_p' >= F_p, because F is affine in Q̂ with positive coefficients on the Q̂ terms. (iii) With N_m = F_m + ε_m G_m and (x + y)² <= (1 + η)x² + (1 + 1/η)y², T'(u) <= (1 + η)[T(u) + 4 Σ ε_m ‖Hh_m u‖²_{G_m}] + (1 + 1/η) 4 Σ ‖δh_m u‖²_{N_m}. The first bracket is at most (1 + m + A' C_Q φ) ‖u‖²_{F_p}; the second sum is at most (1 + A' κ_G) E_Q(δ)/(4γ) <= D ‖u‖²_{F_p} with √D = (A' φ/2) sqrt(κ (1 + A'κ_G)/(4γ)). Optimizing η gives 1 + m' <= (sqrt(1 + m + A' C_Q φ) + √D)², and with m <= −aφ, sqrt(1 − x) <= 1 − x/2 this is 1 − (a − A'L) φ + (a − A'L)² φ²/4. ∎
Measured (fresh momenta: 150 random, 15 on three rays at |k| = 0.01 to 1, two corners): at d0 = 1, γ = 0.861, κ = 2.980, C_Q = 0.176 (largest at the corner; below 1e-4 for |k| < 0.1); at d0 = 2, γ = 0.903, κ = 2.997, C_Q = 0.179. γ does not degenerate at k = 0 (it is about 2.2 there): the constraint-difference space contains no soft gauge mode. So L = 0.18 + 0.93 sqrt(1 + 2.8 A'), about 1.1 to 1.3.
What this gives. With the proved Lemma SH rate (A' = 3.08 · 2^{1−d0} e^{3.08 · 2^{1−d0}}) and the measured a = 0.28: A' L = 0.13 < 0.28 at d0 = 6, while d0 = 5 just fails (0.32). With the measured increments instead (sup relative increment 0.096 at depth 2, shrinking about 0.3 per level, so A' about 0.16 from d0 = 3) A' L is about 0.21 < 0.28 at d0 = 3. So, at tree level, the uniform supersolution (hence a depth-uniform floor (P)) follows from: (S_j) for all j (Lemma SH), a φ-scaled margin certificate at one depth d0, and certified values of γ, κ, C_Q and P φ² <= φ²/4 at that depth. All four are numbers at a single depth. Checked, not certified: γ, κ, C_Q, P φ² (0.25000 at d = 1, 2) and the margin a.

**Lemma LR (the propagator recursion is linear), proved; Lemma SC (share comparison), proved; Lemma SH' (a relaxed share bound is enough), proved. Constants checked (Dec 17).** Write Γ_d(k) = Q̂_d(k)^+ (pseudo-inverse; the null direction of every Q̂ is the gauge direction conj(g), g = e^{−ik} − 1) and P(k) = I − ḡḡ^*/|g|² for the projector onto its range. *Lemma LR:* Γ_d(k) = (1/16) Σ_m P(k) β(p_m) Γ_{d−1}(p_m) β(p_m)^* P(k). This is the Gaussian fact that the covariance of a block average is the block average of the covariance: Q̂_d is the effective form of the blocked field, Γ_d its covariance. Checked against the Lemma AU recursion to 1e-15 at d = 1, 2 (T16). So Γ_d = T^d Γ_0 for one fixed positive *linear* map T, and Thompson's metric is non-expanding under T: d_T(T A, T B) <= d_T(A, B). In the same terms, the shares are S_m = Q̂ X_m Q̂ with X_m = (1/16) P β(p_m) Γ_{d−1}(p_m) β^* P, so the share fraction of the children shifted by π in direction μ is t_μ(k) = λ_max(Γ_d^{−1/2} X_μ^hi Γ_d^{−1/2}) and (S_d) reads t_μ <= sin²(k_μ/4). *Lemma SC:* if c₁ R(p) <= Γ_{d−1}(p) <= c₂ R(p) for all p, then t_μ(k) <= (c₂/c₁) t_μ^R(k), where t^R is the share fraction of the family R. (X^hi <= c₂ X^{hi,R} <= c₂ t^R X^R <= (c₂/c₁) t^R X.) Taking R = the Wilson-start recursion Γ^W_j = T^j Γ^W_0, Γ^W_0(q) = P(q)/|g(q)|², the ratio κ_j = κ(Γ_j, Γ^W_j) (sup over all momenta of the largest over the smallest eigenvalue ratio) is non-increasing in j, so t_μ at depth d <= κ_j t^W_μ at depth d for every j < d. *Lemma SH':* if t_μ(k) <= C sin²(k_μ/4) for every μ, then P φ <= λ(C) φ with λ(C) = max over s in [0, 1/2] of [1 + (1 − 2s) C]/(4(1 − s)) = (1 + C)/4 for C >= 1; so any C < 3 still gives a geometric rate. (Same three lines as Lemma SH: Σ φ(p_m) X_m = Σ_μ [s X + (1 − 2s) X^hi_μ]/4 and φ_μ = s(1 − s), s = sin²(k_μ/4).) Also t <= 1 always, which alone gives λ = 1/(4s) < 1 once |k_μ| > 2π/3.

Checked: κ_0 = 3.99, κ_1 = 2.01, κ_2 = 1.33 (400 momenta; eigenvalue ranges [1.000, 3.99], [1.000, 2.015], [1.000, 1.327]). The Wilson-start share fraction t^W/sin²(k_μ/4) has max 0.9987, 0.9991, 0.9991 at d = 1, 2, 3, and at most 0.84, 0.79, 0.73 on |k_μ| <= 2.4. The true-start one has max 0.4973 near k_μ = 0 and stays below 0.55 there even after random relative perturbations of size 0.3 of every child form (below 1.3 at size 1), so the share bound is not tied to the exact values. So from depth 3 on, (S_d) with C = 1.33 C_W follows from the Wilson-start bound t^W <= C_W sin²(k_μ/4), and C_W <= 2.25 is enough (measured C_W <= 1, rate λ = 0.58 at C_W = 1). The open piece is now one explicit statement about composed comb kernels: for every depth, Σ over depth-d descendants q of the shifted children of P(k) K(k, q) K(k, q)^* P(k)/|g(q)|² <= C_W sin²(k_μ/4) times the full sum, where K(k, q) is the composed comb kernel (product of the β's along the chain). The fine gauge direction drops out exactly: P(k) β(p) ḡ(p) = 0 (checked to 1e-15), so P β P(p) = P β. This is the gauge analogue of Lemma SS with slack 2.25.

**Lemma BS (bootstrap from one finite depth), proved; its two inputs checked (Dec 17).** The all-depth share bound is not needed: two numbers at one depth give it. Let ε_d(k) be the smallest number with Γ_d(k) <= (1 + ε_d(k)) Γ_{d+1}(k) (finite because Γ_{d+1} <= Γ_d with the same range, Lemma PB), A_d = sup_k ε_d(k)/φ(k), and τ_d = sup_k max_μ t_μ(k)/sin²(k_μ/4) for the share fractions of Γ_d. Two one-step facts:
(i) *Contraction.* If τ_{d+1} <= C with 1 <= C < 3, then A_d <= λ(C) A_{d−1}. By Lemma LR, Γ_d − Γ_{d+1} = T(Γ_{d−1} − Γ_d), and Γ_{d−1} − Γ_d <= ε_{d−1}(p) Γ_d(p) <= A_{d−1} φ(p) Γ_d(p) at every child p. T is positive, so Γ_d − Γ_{d+1} <= A_{d−1} Σ_m φ(p_m) X_m, and the three lines of Lemma SH' bound the right side by A_{d−1} λ(C) φ(k) Γ_{d+1}(k).
(ii) *Shares move by the increment.* τ_{d+1} <= (1 + A_{d−1}) τ_d. Lemma SC with R = Γ_{d−1}: Γ_d <= Γ_{d−1} <= (1 + A_{d−1}) Γ_d, since φ <= 1.
*Lemma BS:* if A_j <= A and τ_{j+1} <= τ with τ exp(A/(1 − λ(C))) <= C for some C in [1, 3), then for every n >= 0, τ_{j+1+n} <= τ Π_{i<n}(1 + λ^i A) <= C and A_{j+n} <= λ^n A, λ = λ(C). (Induction on n, using (ii) then (i).) So (S_d) holds with constant C at every depth past j, and the relative increments after depth j sum to at most λA φ/(1 − λ): Q̂_d converges geometrically in Thompson's metric, uniformly in k, with no all-depth hypothesis left. The condition needs A <= max over C of (3 − C) ln(C/τ)/4, which is 0.177 at τ = 1 (C = 1.855).
Checked inputs: A_0 = 1.50, A_1 = 0.347, A_2 = 0.0956 (largest at the corner k = (π, π, π, π); 150 random and 46 corner- and edge-targeted momenta), and τ_3 = 0.9997 (45 momenta weighted toward |k_μ| near π and near 0; the true-start depth-3 share fraction is at most 0.75 on |k_μ| <= 2.4). With j = 2 the condition holds with room, and the self-consistent constant is C = 1.243, λ = 0.561: (S_d) with constant 1.243 for all d >= 3, and Σ_{d>=3} ε_d <= 0.122 φ. Feeding that into Lemma ML with the depth-3 constants (γ 0.915, κ 3.002, C_Q 0.180, checked) gives A'L = 0.161 < 0.28 = the measured depth-3 margin, so the tail closes from depth 3. Status: the reduction is proved; A_2, τ_3 and the depth-3 margin are numerical sups over the torus (checked, not certified). A box certificate for those three functions at depth 2 and 3 is what is left for uniform convergence plus the tail. Checker T17 checks (i) and (ii) pointwise at depth 1 to 2, recomputes A_2 and τ_3 on a few momenta, and redoes the arithmetic (35 s).

**Lemma WS (the Wilson-start share bound, every depth), proved (Dec 17).** The open piece above is closed with C_W = 1. Two exact facts about the comb symbol do it. (a) *The transverse part of the comb is diagonal:* P(k) β(p) = P(k) diag(a(p)) with a_m(p) = 2 e_m(p) Π_ν e_ν(p), e_ν(p) = (1 + e^{ip_ν})/2. (The comb's teeth enter as (1 − e^{2ip_m}) times a fixed row, a coarse gradient in the coarse index, which P(k) kills; checked to 1e-15.) (b) diag(a(p)) ḡ(p) = (Π_ν e_ν(p)) ḡ(k), so P(k) diag(a(p)) P(p) = P(k) diag(a(p)) and every inner projector in the chain drops. Hence Γ^W_d(k) = 16^{−d} P(k) Δ_d(k) P(k) with Δ_d diagonal, Δ_{d,mm}(k) = Σ_n |D(q_n)|² · sin²(k_m/2)/sin²(q_{n,m}/2) / ŝ(q_n), the scalar Dirichlet sum of Lemma SS with one extra factor 1/sin²(q_m/2) in direction m (checked against the recursion to 1e-15 at d = 1, 2). Since Δ is diagonal and the high-μ children carry the part Δ^hi of the same sum, P Δ^hi P <= c P Δ P whenever Δ^hi_mm <= c Δ_mm for each m, so t^W_μ <= max_m Δ^hi_mm/Δ_mm. For m ≠ μ the μ-direction weight is the scalar one and Lemma SS applies verbatim (the m-factor is a common positive factor once the other coordinates are fixed). For m = μ it remains to show Σ_{n odd} w_n <= tan²(t/4) Σ_{n even} w_n for w_n = 1/(σ_n²(4σ_n + r)). Write 1/(σ²(4σ + r)) = 1/(rσ²) − 4/(r²σ) + 16/(r²(4σ + r)) and add a third classical sum, Σ_{j<M} csc⁴(y + πj/M) = M⁴ csc⁴(My) − (2/3)(M⁴ − M²) csc²(My) (differentiate the csc² sum twice). In the notation of Lemma SS (N' = N/2, s, c, y, X, C):
  r² Σ_even w = r N'⁴/s² − (2/3) r (N'⁴ − N'²)/s − 4N'²/s + 16C/(X − y),  r² Σ_odd w = the same with s → c and X − y → X + y.
The claim cancels the (2/3) and 4N'² terms and becomes −r N'⁴ y/(s c²) + 16 C y (X − 1)/(c (X² − y²)) <= 0, i.e. G := r N'⁴ (X² − y²) − 4C(X − 1)(1 − y²) >= 0 (sc = (1 − y²)/4). G is linear in y² ∈ [0, 1]; at y² = 1 it is r N'⁴ (X² − 1) >= 0, and at y = 0 it reads, with b = N'α, sinh α >= α and sinh(α/2) >= α/2, 2 sinh b (cosh b − 1) <= b³ cosh² b. That holds because 2 sinh b (cosh b − 1) = 8 sinh³(b/2) cosh(b/2) <= b³ cosh⁴(b/2) (tanh u <= u) and cosh²(b/2) = (cosh b + 1)/2 <= cosh b. ∎ So t^W_μ(k) <= sin²(k_μ/4) at every depth d >= 1 and every k (measured max 0.9999; equality only as k_μ → π, and to first order as r → 0).

Consequences. By Lemma SC with R = the Wilson start, if c₁ Γ^W_j <= Γ_j <= c₂ Γ^W_j everywhere then (positivity of T) the same holds at every later depth, so τ_d <= κ_j for every d > j, with κ_j the global condition number. Measured κ_0 = 4.00, κ_1 = 2.023, κ_2 = 1.327 (400 momenta; κ_0 and κ_1 rechecked on 3,000 momenta weighted toward k = 0, the corner and the axes: the generalized eigenvalues of Γ_j against Γ^W_j lie in [0.250, 1.000] at j = 0 and [0.494, 1.000] at j = 1, top at k = 0, bottom at the corner (π, π, π, π)). The top value 1 says Γ_j <= Γ^W_j, i.e. Q̂_0 >= W on the transverse range, checked; so κ_1 < 3 comes down to Γ_1 >= c Γ^W_1 with c > 1/3, a lower bound whose worst case is the single corner point. So: (S_d) holds with constant κ_1 = 2.023 for every d >= 2 and with κ_2 = 1.327 for every d >= 3, *proved given those two numbers*. By Lemma BS (i) alone, A_d <= 0.756 A_{d−1} for d >= 1 and A_d <= 0.582 A_{d−1} for d >= 2, so Q̂_d converges geometrically in Thompson's metric, uniformly in k, from any finite A_0 (A_0 = 1.50): no smallness condition, no bootstrap, no all-depth hypothesis. The only numerical input left for uniform convergence is one depth-1 number, κ_1 < 3 (κ_0 = 3.99 is not enough, since λ(C) < 1 needs C < 3). For the tail: from depth 3, Σ_{d>=3} ε_d <= 0.582 A_2 φ/0.418 = 0.133 φ, and Lemma ML with the depth-3 constants gives A'L = 0.18 < 0.28. Status: Lemma WS proved; κ_1, κ_2, A_2 and the depth-3 margin checked, not certified. Checker T18 (exact identities (a), (b), the Δ formula, the three closed-form sums, G >= 0 and the sinh inequality on random parameters, and t^W <= sin²(k_μ/4) at depths 1 to 4 through the Δ formula).

**Lemma EX (the true recursion is the Wilson start shifted by one depth), proved; checked to 4e-11 (Dec 17).** Γ_0 = Γ^W_1. That is, the covariance of the depth-0 blocked field is exactly one comb-blocking of the free transverse Wilson propagator P/|g|². Proof. By definition (5i, Lemma RC), Q̂_0(k) = 16 Y_b^{-1} − a, where Y_b = C M^{-1} C^* is the coarse block of the depth-0 covariance, C = (β(q_l))_l stacks the 16 comb symbols of the children q_l = (k + 2πl)/2, and M = W + (a/16) C^*C is restricted to residual-free fine fields x = (x_l) (those whose child divergences g(q_l)^* x_l are all equal). (i) The variational form of the inverse block: Y^* Y_b^{-1} Y = min{x^* M x : Cx = Y} = min{x^* W x : Cx = Y} + (a/16)|Y|², so Y^* Q̂_0 Y = 16 min{x^* W x : x residual-free, Cx = Y}. (ii) The Wilson form is W(q) = Curl(q)^* Curl(q) = |g(q)|² P(q) at each child, gauge invariant. Adding gauge modes x_l → x_l + c_l ḡ(q_l) changes neither W nor P(k)Cx, because P(k) β(q_l) ḡ(q_l) = P(k) diag(a(q_l)) ḡ(q_l) = Π_ν e_ν(q_l) P(k) ḡ(k) = 0 (Lemma WS (a), (b)). With those 16 free parameters any x can be made residual-free, and the remaining one-parameter residual-free gauge family moves Cx only along ḡ(k) (by (b) again) with a nonzero coefficient, so the ḡ(k) component of Y is free. Hence Y^* Q̂_0 Y = 16 min{x^* W x : P(k) C x = P(k) Y} over all fine x, which is 16 (PY)^* (P C W^+ C^* P)^+ (PY). (iii) W^+ = P(q)/|g(q)|² = Γ^W_0(q), and P C Γ^W_0 C^* P = Σ_l P β(q_l) Γ^W_0(q_l) β(q_l)^* P = 16 Γ^W_1(k) by Lemma LR's formula. So Q̂_0 = 16 (16 Γ^W_1)^+ = (Γ^W_1)^+, i.e. Γ_0 = Γ^W_1. Checked: Γ_0 against Γ^W_1 to relative error 4.2e-11 on 60 momenta (10 of them with |k| near 1e-2), and Γ_1 against Γ^W_2 to 7.6e-11. Since T is linear (Lemma LR), the depth-0 identity gives Γ_d = T^d Γ_0 = T^{d+1} Γ^W_0 = Γ^W_{d+1} for every d. So by Lemma WS, Γ_d = 16^{−(d+1)} P Δ_{d+1} P: every Q̂_d is the pseudo-inverse of an explicit diagonal Dirichlet sum on the transverse range. Nothing about the true recursion is implicit any more.

Consequences. (1) *(S_d) holds at every depth with C = 1, with no numerical input.* The share fractions of Γ_d are those of Γ^W_{d+1}, and Lemma WS gives t^W <= sin²(k_μ/4) at every depth. So the κ_1 route above is not needed: κ(Γ_j, Γ^W_{j+1}) = 1. (2) *Uniform geometric convergence.* Lemma SH with C = 1 (λ = 1/2) gives A_d <= A_{d−1}/2, so A_d <= 2^{−d} A_0 and Q̂_d converges geometrically in Thompson's metric, uniformly in k, at rate 1/2 per depth. The only input is A_0 < ∞. (3) *A_0 is an explicit trig-sum ratio.* Γ_0 and Γ_1 are both P(diagonal)P with the same P, so ε_0(k) <= max_m D_{1,mm}(k)/D_{2,mm}(k) − 1 with D_d = 16^{−d} Δ_d. Its sup over φ is 2.28 to 2.32 on 3,000 momenta weighted toward k = 0 (the true A_0 is 1.50); the same bound one depth down is 0.48 to 0.50 (true A_1 0.347). Certifying that one ratio of finite trig sums (by a box certificate, or by the closed forms of Lemma WS) would make uniform convergence fully proved. Lemma DR below does this, with no numerical input. (4) *Tail.* Σ_{d>=3} ε_d <= A_2 φ with the checked A_2 = 0.0956, and Lemma ML with the depth-3 constants gives A'L = 0.115 < 0.28. From the proved A_2 <= A_0/4 alone it is 0.55, not enough, so the tail still leans on the depth-2 number or on starting it deeper. Status: Lemma EX and consequences (1), (2) are proved; A_0 finiteness is proved by Lemma DR below (A_0 <= 338.5); the depth-2 and depth-3 numbers used by the tail are checked, not certified. Checker T19 (both identities, and the explicit ratio sups below 2.5 and 0.55; 2 s).

**Lemma DR (the Dirichlet sums obey an exact one-step recursion, so A_0 is finite), proved (Dec 17).** Write Δ_{d,i}(k) for the diagonal Dirichlet sum of Lemma WS at depth d (N = 2^d; at d = 0 it is Δ_0 = 1/(16φ)), let p_a = (k + 2πa)/2 for a ∈ {0, 1}⁴ be the children, and c_{a,i}(k) = 4 cos²(p_{a,i}/2) Π_ν cos²(p_{a,ν}/2). (a) *Recursion.* Δ_{d+1,i}(k) = Σ_a c_{a,i}(k) Δ_{d,i}(p_a) for every d >= 0. Proof: split the depth-(d+1) index as n = a + 2b, so q = (k + 2πn)/2^{d+1} = (p_a + 2πb)/2^d. The Fejér prefactor sin²(k_ν/2)/(4 sin²(p_{a,ν}/2)) equals cos²(p_{a,ν}/2) because sin(k_ν/2) = ±sin p_{a,ν}, and the extra factor in direction i gives 4 cos²(p_{a,i}/2). Also Σ_a c_{a,i} = 4(cos⁴(k_i/4) + sin⁴(k_i/4)) <= 4, because for ν ≠ i the two children in direction ν carry cos²(k_ν/4) and sin²(k_ν/4). (b) *Increments.* The explicit increment e_d = 16Δ_d − Δ_{d+1} is linear in the sums, so (a) gives e_d(k) = Σ_a c_a(k) e_{d−1}(p_a), hence sup e_d <= 4^d sup e_0. (c) *e_0 <= 6.* e_0 is 2π-periodic, so take p ∈ [−π, π]⁴ and u_ν = sin²(p_ν/4) ∈ [0, 1/2]. Then 16Δ_0(p) = 1/Σu(1−u), and keeping only the child a = 0 in Δ_1(p) = Σ_a c_a Δ_0(p_a) leaves Π'/Σu with Π' = (1 − u_i) Π_ν (1 − u_ν). So e_0 <= [(1 − Π')Σu + Π'Σu²]/(Σu(1−u) · Σu) <= 3(Σu)²/((1/2)(Σu)²) = 6, using 1 − Π' <= u_i + Σu <= 2Σu. (d) *Floor.* φ(k) Δ_{d+1,i}(k) >= 16^{d+1} (2/π)^{10}/(4π²), from the n = 0 term alone (Fejér factor >= 2/π as in Lemma XB (c), 4Σ sin²(k_ν/2N) <= |k|²/N², φ >= |k|²/(4π²)). Consequence: by Lemma EX (3), ε_d <= max_m D_{d+1}/D_{d+2} − 1 = e_{d+1}/Δ_{d+2}, so A_d <= 6 · 4^{d+1} · 4π²/(16^{d+2} (2/π)^{10}) = 338.5 · 4^{−d}. So A_0 <= 338.5 is proved with no numerical input, and the increments decay at rate 1/4 per depth by themselves, without the share bound of Lemma SH: Σ_{j>=d} ε_j <= 451 · 4^{−d} φ(k). With the monotonicity Q̂_d <= Q̂_{d+1} (Corollary Q, as used for Lemma PB), d_T(Q̂_d, Q̂_∞) <= 451 · 4^{−d} φ(k), uniformly in k. The constants are crude: on samples the explicit ratio sup is 2.26 at d = 0 and 0.48 at d = 1 (proved 338.5 and 84.6), e_0 lies in [0.667, 2.996] (proved <= 6), and inf φ Δ_{d+1}/16^{d+1} is 0.0058 (proved >= 2.8 · 10⁻⁴). The true A_0 = 1.50, A_1 = 0.347, A_2 = 0.0956 already fall by about 4 per depth, as (b) says they must. What it does not do: the depth-3 tail of Lemma ML needs A_2 near 0.1, and the proved A_2 <= 21 is far from that; that tail belongs to the supersolution route, which Theorem GU no longer uses. Free field (tree level) only. Checker T24 (2 s).

**Lemma GX (the tree extension is explicit, and G̃ splits into a Landau part and a gauge part), proved; sizes checked (Dec 17).** By Lemma EX the children of a depth-d node carry Q̂_{d−1} = (Γ^W_d)^+. So the harmonic extension of Lemma AU is the same variational problem as in the proof of Lemma EX, one depth up, and it has the same two-piece answer. For a parent vector Y at momentum k with children p_m: H_m Y = Γ^W_d(p_m) β(p_m)^* (16 Γ^W_{d+1}(k))^+ P(k) Y + κ(Y) ḡ(p_m)/|g(p_m)|². The first piece is the Landau extension, the conditional expectation of the free transverse Wilson field given the transverse part of its block. The second is the one residual-free gauge mode, with κ(Y) fixed by matching the ḡ(k) component of Y. (Matching is possible because P(k) of the residual is zero and v = Σ_m β(p_m) ḡ(p_m)/|g(p_m)|² is a nonzero multiple of ḡ(k), by Lemma WS (a), (b).) At depth 0 the children are fine Wilson momenta and the same formula gives Ext_0. Composing down the tree: Landau pieces compose to the one-shot free-field conditional expectation (tower property), a gauge vector extends to pure gauge vectors only (P kills it, so its Landau piece is zero), and Landau mismatches only ever create gauge vectors. At each fine momentum the Landau part lies in the range of P(q) and the gauge part along ḡ(q), so they are orthogonal and the Gram matrix splits exactly:

    G̃_d = G̃^L_d + G̃^g_d,   G̃^L_d(k) = 4^{d+1} (P Δ_{d+1} P)^+ P Δ^{(2)}_{d+1} P (P Δ_{d+1} P)^+,   G̃^g_d >= 0,

where Δ^{(2)} is the diagonal Dirichlet sum of Lemma WS with ŝ(q_n)² in place of ŝ(q_n). The Landau part is explicit: no recursion and no linear solve beyond a 4×4 pseudo-inverse. As d → ∞ it has a continuum limit G̃^L_∞, the same formula with the lattice sums replaced by sums over k + 2πℤ⁴ (weights Π_ν sin²(k_ν/2)/((k_ν + 2πm_ν)/2)², one extra factor in direction m, and |q|², |q|⁴ in place of ŝ, ŝ²). Checked: G̃^L_d increases with d and stays below G̃^L_∞ at every sampled k (17 momenta, d <= 3; 43 momenta, d <= 4). The corner values are 2.00, 3.03, 3.87, 4.28, 4.42, 4.45 for d = 0..5, with limit 4.466. The sup of G̃^L_∞ over 400 random momenta and the edges is at the corner, 4.47. The gauge part on the same samples has λ_max at most 1.00, 1.00, 1.27, 1.50 for d = 0..3. It is still growing, by about 0.23 per depth at its worst point (1.72, −2.04, 1.55, −1.60), and is about 0.5 at the corner. It equals 1 on the gauge direction as k → 0, where G̃ → I. True sup λ_max G̃_d: 2.14, 3.44, 4.46 for d = 0..2 (140 momenta).

What this buys for the floor (P). The 7-term supersolution above gave sup G̃_d <= 61 to 67 (checked). Lemma GX replaces that with sup G̃_d <= sup G̃^L_∞ + sup_d G̃^g_d, which is 4.47 plus a gauge part checked at 1.5 for d <= 3. The first term is one explicit lattice sum, certifiable by a box search plus a tail bound. The second is a scalar problem: a pure gauge vector of amplitude α at node k gives its children amplitudes α/(c(k)|g(k)||g(p_m)|), with v = c(k) ḡ(k), so G̃^g is a scalar tree recursion fed by the Landau mismatches at each level. Status: the split and the formula for G̃^L are proved. Monotonicity in d, the continuum sup 4.47 and every gauge-part number are checked, not certified. The gauge part's depth-uniform bound is open (it may converge; the data for d <= 3 does not show it yet). Checker T20 (explicit H against Lemma AU at d = 1, 2, 4e-15; G̃_0 against the depth-0 start, 7e-15; G̃^g >= 0; G̃^L monotone and below the continuum limit; corner 4.468; 7 s).

**Theorem GU (G̃_d is bounded uniformly in depth), proved (Dec 17): with the checked constants below the bound is 213; Lemmas HK and XB below remove every checked input, with bound 3.47 · 10⁷.** Three exact facts and one share bound give a depth-uniform bound on the gauge part, so the floor (P) no longer needs a supersolution.
*Lemma LI (the Landau part is invariant), proved.* One step of the G̃ recursion maps G̃^L_{d−1} at the children exactly onto G̃^L_d: 4 Σ_m H_m^* G̃^L_{d−1}(p_m) H_m = G̃^L_d(k). Proof: G̃^L_{d−1}(p) has range P(p) and P(p) ḡ(p) = 0, so the gauge mode of H drops out, and the Landau pieces compose to the one-shot conditional expectation (tower property for the nested block averages of the free transverse Wilson field, whose block covariances are Γ^W_j by Lemma EX). Checked to 8e-15 at d = 1, 2. So the gauge part obeys the same linear recursion, G̃^g_d = T_d ⋯ T_1 (G̃^g_0), with a single source at depth 0: G̃_0 = G̃^L_0 + 4 c(k) κ^*κ (checked to 6e-15), c(k) = Σ_m 1/|g(p_m)|².
*The gauge mode, exactly.* Since P(k) ĝ(k) = 0, x_L(ĝ) = 0 and κ(ĝ) = v^* ĝ/|v|² = 1/(c(k)|g(k)|) at every depth (v = c(k) ḡ(k)). So a pure gauge vector β ĝ(k) at a node goes to amplitudes β/(c(k)|g(k)||g(p_m)|) at the children and nothing else, and its leaf energy is |β|² Ψ_d(k) with Ψ_0 = 4/(c|g|²) and Ψ_d(k) = 4 Σ_m Ψ_{d−1}(p_m)/(c(k)² |g(k)|² |g(p_m)|²).
*Lemma CG, proved.* c(k) |g(k)|²/4 >= 1, with equality only as k → 0. Proof: put s_μ = sin²(k_μ/4) and P(l) = Π_μ P_μ(l_μ) with P_μ(0) = 1 − s_μ, P_μ(1) = s_μ. Cauchy–Schwarz gives c = Σ_l 1/X_l >= 1/Σ_l P(l)² X_l with X_l = |g(p_l)|² = Σ_μ 4 sin²(p_{l,μ}/2). In the sum, coordinate μ contributes (1 − s_μ)² 4 s_μ + s_μ² 4(1 − s_μ) = 4 s_μ(1 − s_μ) = sin²(k_μ/2) times Π_{ν≠μ} [(1 − s_ν)² + s_ν²] <= 1, so Σ_l P(l)² X_l <= |g(k)|²/4. ∎ (In one dimension it is the identity 1/sin²(x) + 1/cos²(x) = 4/sin²(2x).) Hence Ψ_d <= sup Ψ_{d−1} · 4/(c|g|²) <= 1 at every depth: the pure gauge part never grows. Checked: min c|g|²/4 = 1.000000 on 220,000 momenta, max Ψ_j = 0.99995 for j <= 3 (near k = 0 it stays near 1; Ψ_j settles to a fixed profile, 0.73 at |k| = 0.5, 0.06 at |k| = 2).
*Injection and Landau transport.* Every other gauge vector is injected by the Landau mismatch κ_P = κ P(k) at some node. A node of subtree depth j with Landau component L injects leaf energy L^* S_j L, S_j = [4 Σ_m Ψ_{j−1}(p_m)/|g(p_m)|²] κ_P^* κ_P <= 4c κ_P^* κ_P (Ψ_{−1} = 1). Let σ = sup over j and k of 4c μ_j(k)/φ(k), μ_j = κ_P G̃^L_j{}^+ κ_P^*, φ(k) = Σ_μ sin²(k_μ/2)/4. Checked: σ = 3.985 at j = 0, 1 (sup approached as k → 0, where 4cμ ≈ |k|²/4 and φ ≈ |k|²/16; μ_j hardly depends on j). Then S_j <= σ φ G̃^L_j. The Landau energy of the nodes at subtree depth j is carried up by the share-weighted average: by Lemma LI, T_L(φ G̃^L_{j}) = Σ_m φ(p_m) X_m with Landau shares X_m summing to G̃^L_{j+1}. *Landau share bound, checked:* the share of the eight children shifted by π in direction μ is at most sin²(k_μ/4). It is the diagonal Dirichlet-sum ratio of Lemma WS with ŝ² in place of ŝ (the shares are P Δ^{(2),hi} P inside the same (P Δ P)^+ sandwich), max ratio 0.9992, 0.9983, 0.9969, 0.9970 at d = 1..4. *Proof for the entries m ≠ μ:* fixing the other coordinates as in Lemma SS, the weight is w_n = 1/(σ_n (4σ_n + r)²) = −∂_r [1/(σ_n(4σ_n + r))], so it suffices that G_A(r) = τ Σ_even 1/(σ(4σ+r)) − Σ_odd 1/(σ(4σ+r)), τ = tan²(t/4), is non-increasing in r. The Lemma SS closed forms give G_A = 4 C y (X − 1)/(r c (X² − y²)) (notation of Lemma SS, M = N' >= 1, 2cosh α = 2 + r). Then ∂_α log G_A = M coth(Mα) − coth α + M coth(Mα/2) − coth(α/2) − 2M sinh(Mα)cosh(Mα)/(cosh²(Mα) − y²), and the last term is at most −2M tanh(Mα) (its value at y = 0). With u = Mα, coth u + coth(u/2) − 2 tanh u = (cosh u + 2)/(sinh u cosh u), and coth α + coth(α/2) = (2cosh α + 1)/sinh α. So ∂_α log G_A <= ψ(Mα)/α − (2cosh α + 1)/sinh α with ψ(u) = u(cosh u + 2)/(sinh u cosh u) = (u/sinh u)(1 + 2/cosh u), a product of two positive decreasing functions. Since Mα >= α, ψ(Mα)/α <= ψ(α)/α = (cosh α + 2)/(sinh α cosh α) <= (2cosh α + 1)/sinh α (equivalent to cosh²α >= 1). So ∂_α log G_A <= 0. ∎ *The entry m = μ* (weight 1/(σ²(4σ + r)²)) reduces the same way, through the Lemma WS closed forms, to monotonicity in α of G_B = (1/r)[y M⁴/(c² s) − 4 G_A] (checked in 50-digit arithmetic on a grid, M up to 1024, all t, α from 1e-6 to 1e4); it is proved by Lemma HK below, which gives all four share bounds (SS, WS and both Landau entries) at once. With it the three lines of Lemma SH give T_L(φ G̃^L_j) <= (φ/2) G̃^L_{j+1}, so the injection made δ levels below the top carries energy E <= σ 2^{−δ} φ(k) Y^* G̃^L_d Y.
*The bound.* Leaf gauge fields from different levels add as vectors, so by the triangle inequality, for Y = P(k)Y + β ĝ(k): Y^* G̃_d Y <= ℓ + (sqrt(σ φ ℓ)/(1 − 2^{−1/2}) + |β|)², ℓ = Y^* G̃^L_d Y <= Λ |PY|². With φ <= 1, σ <= 4 and Λ = sup G̃^L = 4.47 this gives **sup_d λ_max G̃_d <= 213 at every depth** (the 2x2 eigenvalue problem in |PY| and |β|). Status: Lemmas LI and CG and the reduction are proved, and so is the Landau share bound for every entry and every depth (m ≠ μ above, m = μ by Lemma HK). σ <= 4 and Λ <= 4.47 are checked, not certified; Lemma XB proves σ <= 144(π/2)^{12} and Λ <= (π/2)^{10}, which give the unconditional bound 3.47 · 10⁷. With them, floor (P) >= 1/(213 (1/a + 5/3)) for every n at tree level, with a = 16. The true sup is about 5, so the constant is crude but finite. Checker T21 (9 s).

**Lemma HK (heat-kernel share bound), proved (Dec 17).** Let N = 2M, t ∈ (0, π], σ_n = sin²((t + 2πn)/(2N)) for n < N and τ = tan²(t/4). Then h(v) := τ Σ_{n even} e^{−4vσ_n}/σ_n − Σ_{n odd} e^{−4vσ_n}/σ_n >= 0 for every v >= 0. *Consequence.* For w = σ^{−p}(4σ + r)^{−q} with p ∈ {1, 2}, q >= 1 and r >= 0, τ Σ_even w − Σ_odd w = (1/Γ(q)) ∫_0^∞ v^{q−1} e^{−rv} h_p(v) dv >= 0, with h_1 = h and h_2(v) = 4 ∫_v^∞ h (because σ^{−1}e^{−4σv} = 4∫_v^∞ e^{−4σv'} dv'). The case p = q = 1 is Lemma SS, p = 2, q = 1 is Lemma WS, and q = 2 gives both Landau entries of Theorem GU, so the share bound t^L_μ <= sin²(k_μ/4) holds for every entry at every depth, and every share difference is completely monotone in r. *Proof.* (1) With x = t/4 and φ_j(x) = (x + πj)/M, the even points have σ = sin²φ_j(x) and the odd points σ = sin²φ_j(x + π/2). Put U(x) = sin²x Σ_{j<M} e^{−4v sin²φ_j}/sin²φ_j; U is even and π-periodic, and h >= 0 reads U(x) >= U(x + π/2) = U(π/2 − x) for x ∈ [0, π/4]. So it is enough that U is non-increasing on [0, π/2]. (2) U(x) = M² C(2x), where C(θ) = Σ_q ν(q) e^{iqθ}, ν(q) = μ(qM) and μ = S * T with S(k) = e^{−2v} I_k(2v) (Skellam law, generating function e^{v(z + 1/z − 2)}) and T(k) = (1 − |k|/M)_+ (generating function the Fejér kernel F(ψ) = sin²(Mψ/2)/(M sin²(ψ/2))). This is aliasing: Σ_q μ(qM) e^{iqθ} = (1/M) Σ_j μ̂(ψ_j), ψ_j = (θ + 2πj)/M = 2φ_j, and sin²(Mψ_j/2) = sin²(θ/2) = sin²x on these points. (3) ν is a Pólya frequency sequence (its Toeplitz matrix is totally positive): ν(q − q') = Σ_k T(k − qM) S(k − q'M). The kernel S(k − l) is totally positive (Skellam is the convolution of a Poisson law and a reflected Poisson law, both Pólya frequency sequences) and stays so on l ∈ MZ. The kernel T(k − qM) = N(k/M − q), N the hat function, is the transposed collocation matrix of the linear B-splines on the knots MZ, which is totally positive (Karlin, *Total Positivity*, 1968; de Boor, 1976). Cauchy–Binet makes the composition totally positive. (4) By Edrei's theorem (Trans. AMS 74, 1953), a doubly infinite totally positive sequence whose Laurent series converges in an annulus has generating function C w^k exp(γ₁w + γ₂/w) Π(1 + α_i w)(1 + δ_i/w)/Π(1 − β_i w)(1 − ε_i/w), all parameters >= 0. Here ν decays faster than geometrically, so the series converges on C \ {0} and there are no poles. On |w| = 1 the modulus of every factor is a non-decreasing function of cos θ (|1 + αe^{iθ}|² = 1 + α² + 2α cos θ). C(θ) is real and >= 0, so C(θ) = |C(θ)| is non-increasing on [0, π], and U is non-increasing on [0, π/2]. ∎ Checked independently: every zero of C(w) in the annulus 0.02 < |w| < 50 lies on the negative real axis (argument-principle count equals the number of sign changes on that axis, M = 3, 4, 5, v = 0.5, 2, 6); Toeplitz minors of ν of orders 2 to 4 are >= 0; U never increases (max relative step 1e-14, rounding); h and the four share differences are >= 0 on random parameters. The earlier direct proof of the m ≠ μ entry (through ψ) stays as a second route. Checker T22 (1 s).

**Lemma XB (explicit depth-uniform bounds; Theorem GU with no checked input), proved (Dec 17).** Notation: N = 2^{d+1}, s_ν = sin²(k_ν/2), Δ = Δ_{d+1}(k) and Δ^{(2)} the diagonal sums of Lemmas WS and GX, written Δ_ii = Σ_n w_{n,i}/X_n and Δ^{(2)}_ii = Σ_n w_{n,i}/X_n² with X_n = |g(q_n)|², q_n = (k + 2πn)/N, n ∈ {0, …, N − 1}⁴, and w_{n,i} = Π_ν [s_ν/(N² sin²(q_{n,ν}/2))] · s_i/sin²(q_{n,i}/2) > 0. Take k ∈ [−π, π]⁴; then X_n >= X_0 for every n.
(a) *Fejér sums.* W_i := Σ_n w_{n,i} = N² − (2/3)(N² − 1) s_i <= N². (The other three directions give Σ_a csc²(θ + πa/N) = N² csc²(Nθ) = 1 after normalization; the direction i gives Σ_a csc⁴(θ + πa/N) = N⁴ csc⁴(Nθ) − (2/3) N² (N² − 1) csc²(Nθ), from differentiating the first identity twice, with Nθ = k_i/2.)
(b) *Landau part from below: G̃^L_d >= P.* Cauchy–Schwarz on each diagonal entry gives Δ_ii² <= W_i Δ^{(2)}_ii, so PΔ^{(2)}P >= PΔW^{−1}ΔP >= (PΔP)(PWP)^+(PΔP) (operator Cauchy–Schwarz with X = W^{1/2}P, Y = W^{−1/2}ΔP). Sandwiching with A = (PΔP)^+ gives G̃^L_d = N² A PΔ^{(2)}P A >= N² (PWP)^+ >= P, since W <= N².
(c) *Landau part from above: G̃^L_d <= (π/2)^{10} P.* Δ^{(2)} <= Δ/X_0 and Δ >= diag(w_{0,i})/X_0 (one term), so G̃^L_d <= (N²/X_0) A <= N² (P diag(w_0) P)^+ <= N² P/min_i w_{0,i}. With F(x) = sin x/(N sin(x/N)) >= 2/π on [0, π/2], w_{0,i} = Π_ν F(k_ν/2)² · N² F(k_i/2)² >= (2/π)^{10} N². So **Λ := sup_d λ_max G̃^L_d <= (π/2)^{10} < 91.5** (checked 4.47).
(d) *Two-sided bounds on the blocked Wilson propagator.* Γ^W_d(q) = 16^{−d} PΔ_d P (Lemma WS) with N = 2^d satisfies Γ^W_d(q) <= P(q)/|g(q)|², because Δ_ii <= W_i/X_0 <= N²/X_0 and X_0 >= |g(q)|²/N² (sin(x/N) >= sin(x)/N). And 16 Γ^W_{d+1}(k) >= 16 (2/π)^{12} P(k)/|g(k)|², because Δ_{d+1,ii} >= w_{0,i}/X_0 and X_0 <= (π²/4)|g(k)|²/N².
(e) *The comb in closed form.* β(p) = diag(a(p)) − ḡ(k) f(p)^T with f_i = (1/2) Π_{j<i} e_j(p), e_j = (1 + e^{ip_j})/2, a_i = 2 e_i Π_j e_j, k = 2p and ḡ(k) = e^{ik} − 1 (the comb from the coarse site and the reversed comb from its neighbour differ by the factor 1 − e^{2ip_m}; the straight part is a_m). Gauge covariance β(p) ḡ(p) = ḡ(k) follows from the telescoping sum f^T ḡ(p) = Π e − 1. With v = β(p)^* ḡ(k) = 4 Π_j ē_j D_e ḡ(p) − |g(k)|² f̄, D_e = diag(cos²(p_i/2)), and P(p) ḡ(p) = 0: |P(p) v| <= 8 Π_j |cos(p_j/2)| (Σ_i s_i³)^{1/2} + |g(k)|² |f| with s_i = sin²(p_i/2). Since s_i³ Π_j cos²(p_j/2) <= s_i · s_i(1 − s_i), |f| <= 1 and |g(k)|² = 16 Σ s_i(1 − s_i) <= 4|g(p)|², both terms are at most a multiple of |g(p)||g(k)|: **ρ(p) := |P(p) β(p)^* ḡ(2p)|²/(|g(p)|² |g(2p)|²) <= 9** (checked sup 4).
(f) *The gauge mismatch.* For transverse Y, κ_P(Y) = −Σ_m ḡ(k)^* β(p_m) x_m/(c|g(k)|²) with the Landau pieces x_m = Γ^W_d(p_m) β(p_m)^* S^+ P Y, S = 16 Γ^W_{d+1}(k) (Lemma GX; v = c ḡ(k) by gauge covariance). Cauchy–Schwarz with Σ_m β_m Γ^W_d(p_m) β_m^* = S on range P gives |κ_P(Y)|² <= [Σ_m v_m^* Γ^W_d(p_m) v_m] · Y^* S^+ Y/(c|g|²)². By (d) and (e) the bracket is at most Σ_m 9|g(k)|² = 144|g(k)|² and S^+ <= (π/2)^{12} |g(k)|²/16, so |κ_P|² <= 9 (π/2)^{12}/c². With (b), μ_j <= |κ_P|², and Lemma CG (c|g|² >= 4) with φ = |g|²/16 gives **σ = sup_{j,k} 4cμ_j/φ <= 144 (π/2)^{12} < 32,500** (checked 3.985; the Cauchy–Schwarz step alone gives 6.6, so the loss is in the crude one-term bounds of (c) and (d), which are worst at the corner).
*Consequence: Theorem GU with no checked input.* With σ and Λ from (c) and (f), the 2x2 eigenvalue problem of Theorem GU gives **sup_d λ_max G̃_d <= 3.47 · 10⁷ at every depth and every k, proved**, so by Lemma FG the floor (P) >= 1/(3.47 · 10⁷ (1/a + 5/3)) >= 1.6 · 10⁻⁸ for every n at tree level (the one-step variance bound 5 of Lemma V1 enters here; its certificate is a double-precision grid with an interpolation bound, not interval arithmetic). This is the free-field (Gaussian) floor only: no interaction, no large fields, not the mass gap. The constant is crude (true sup about 5; 213 with the checked σ and Λ; 4,357 with the checked σ and the proved Λ). Checker T23 (all of (a) to (f) on samples, d <= 3, and the Cauchy–Schwarz bound on κ_P against the actual κ_P; 27 s).


**Two more failed routes to a_* (checked obstructions).** (i) The Haagerup row-column bound for the a_* transfer A ↦ Σ_m β(p_m^z) A_m H_m is worse than the plain bound at the corner (7.8 against 7.3). (ii) Pairing two levels before taking norms grows with depth (7.3 at one level, 15.8 at two). Bounded G̃ does not give a_* by itself: Cauchy-Schwarz through the extension loses (5i).

**Lemma YP (a_d in the limit s → 0 is explicit, and its transverse output is bounded at every depth), proved for the linearization; the gauge output stays open (Dec 17).** Write Y_d(k) for the limit of the normalized regression coefficient as s → 0 (a_d = sup ‖Y_d‖ in that limit). (a) *Explicit form.* Y_d = L ∘ Ext_d, where Ext_d is the composed tree extension of Lemma GX and, at a leaf q, L(q) = (i/2) C_top(q) ∂_0β(q) with C_top(q) = β(2^d q) ⋯ β(2q) the chain of comb symbols above q. Equivalently Y_0 = (i/2) Σ_l ∂β(p_l) H_l and Y_d = Σ_l β(p_l) Y_{d−1}(p_l) H_l. Checked against the finite-s recursion of Section 5i: at s = −10⁻³ the entry moduli agree to 2.8 · 10⁻⁴ (d = 0, 1, 2); at s = −0.05 the finite-s values are 1.6%, 2.5%, 3.7% higher. Only the linearization is proved; the finite-s version is checked. (b) *Landau part, exact.* By Lemma WS (a), P(k) C_top = P(k) D_top with D_top(q) = Π_{j=1}^d diag(a(2^j q)), and ∂β = ∂diag(a) − 2i e^{2iq_0} e_0 f^T − ḡ(2q) ∂f^T, whose last term P kills. So P Y^L_d P = P F P (P Δ P)^+ with F = Σ_q (i/2) D_top(q) ∂β(q) A(q)^*/|g(q)|² and Δ the Dirichlet sum of Lemma WS (checked to 1e-15). (c) *Landau bound.* ‖P Y^L P‖ <= max_i θ_i sqrt(cond PΔP) + sqrt(E_r/λ_min), θ_i² = Σ_q |A_i|² |∂_0 log a_i|²/(4X)/Δ_ii, |∂_0 log a_i| = (1 + δ_{i0})/(2|cos(q_0/2)|), E_r = Σ_q |D_top,0|²/X. Pair q_0 with q_0 + π (they share every higher factor): Σ w sec² <= 2W_i, so θ² <= (π/2)^{10}/2; cond <= (π/2)^{10} by Lemma XB; Σ_q |D_top,0|² <= 32 W_0 gives the rank-one term <= 4√2 (π/2)^5. Total <= (π/2)^{10}/√2 + 4√2 (π/2)^5 ≈ 118.8. Checked chain value 3.54, 2.71, 2.09, 1.69 (d = 0..3); true sup about 0.57. (d) *Pure gauge identity.* (∂β) ḡ(q) = 2i e^{iq_0} ε e_0 + (i/2) e^{iq_0} ḡ(2q) with ε = e^{iq_0} − e_0 Π e = ḡ_0/2 − e_0 f^T ḡ, |ε| <= 1.5 |g(q)| (checked on 2,000 random q to 1e-12). So L(q) ḡ(q) = −e^{iq_0} ε C_top e_0 − (1/4) e^{iq_0} ḡ(k), and P(k) C_top e_0 = D_top,0 P(k) e_0. Fejér gives Σ_q |D_top,0|² <= 16 · 4^d, hence |P(k) L Φ| <= 3 ‖Φ‖ for every pure gauge leaf field Φ (‖Φ‖² = 4^{d+1} Σ_q |Φ(q)|², the G̃ normalization). (e) *Consequence.* Ext v = Ext^L v + Φ(v) with ‖Φ(v)‖² <= v^* G̃ v <= 3.47 · 10⁷ |v|² (Lemma GX, Theorem GU), so **‖P(k) Y_d(k)‖ <= 118.8 + 3 sqrt(3.47 · 10⁷) ≈ 1.8 · 10⁴ for every d and k, proved in the limit s → 0.** The transverse output of a_d is bounded uniformly in depth. *What stayed open (now Lemma GO):* the ḡ(k) output, ĝ^* Y_d. Plain leaf Cauchy-Schwarz grows like 4^d at the corner (2.5, 29, 142, 595 and 4, 65, 335, 1427 for its two pieces, d = 0..3), and the injection term needs a Σ|λ| bound that ‖Φ‖ does not give. Measured pieces (d = 0..2): P Y^L P 0.57, ĝĝ^* Y^L P about 0.6, Y ĝ 0.46/0.25/0.25, injections 0.43 to 0.53, full 0.64. So a_* is reduced to the gauge-direction output in the s → 0 limit, plus the finite-s comparison. Checker T25 (the limit, the Landau formula, the bound chain, the pure gauge identity, and the gauge-leaf bound at d = 1).

**Lemma GO (the gauge output of a_d is bounded at every depth, so a_* < ∞ in the limit s → 0), reductions proved; two Lyapunov certificates checked (Dec 17).** Notation as in Lemma YP. Let k_0 = k and run the gauge Markov chain k_{j+1} = p_l(k_j) with probability Λ_l(k_j) = 1/(c |g(p_l)|²) (by gauge covariance H_l ḡ(k) = Λ_l ḡ(p_l), so Ext_d ḡ(k) = P(q) ḡ(q) at the leaf q = k_{d+1}, with P the path probability). Write a(p) for the comb diagonal, β(p) = diag(a) − ḡ(k) f^T, and ‖a‖_∞ = max_i |a_i|.

(a) *Row splitting, proved.* ĝ(k)^* β(p) = (|g(k)|/|g(p)|) ĝ(p)^* + ρ^*, with ρ = P(p) β^* ĝ(k) and |ρ| <= 3|g(p)| (Lemma XB (e)). A transverse row stays transverse: τ^* P(k) β(p) = τ^* P(k) diag(a(p)), and diag(a(p)) ḡ(p) is parallel to ḡ(k) (gauge covariance). So the leaf row u(q) = ĝ(k)^* C_top(q) is (|g(k)|/|g(k_d)|) ĝ(k_d)^* + τ_d with |τ_j| <= ‖a(k_j)‖_∞ |τ_{j−1}| + 3|g(k)| |g(k_j)|/|g(k_{j−1})|.

(b) *Gauge-to-gauge entry, exact.* By Lemma YP (d), γ_d = ĝ^* Y_d ĝ = −(1/4) E[e^{iq_0}] − E[e^{iq_0} ε(q) u(q) e_0]/|g(k)|, E over the chain. Hence |γ_d| <= 1/4 + 1.5 S_d with S_d = E[|g(q)| |u(q)|]/|g(k)|. (Checked to 8e-15 at d = 0, 1.)

(c) *Three one-line bounds, proved.* With Σ_l 1/|g(p_l)|² = c and Lemma CG (c|g|² >= 4): R(x) = E_Λ|g(p)|/|g(x)| <= 4/sqrt(c|g|²) <= 2 (Cauchy-Schwarz); E_Λ|g(p)|² = 16/c <= 4|g(x)|²; and ω(x) = E_Λ[‖a(p)‖_∞ |g(p)|]/|g(x)| <= 1, because |a_i(p)| <= 2 Π_ν |cos(p_ν/2)| and Σ_l Π_ν cos²(p_{l,ν}/2) = Π_ν (cos²(x_ν/4) + sin²(x_ν/4)) = 1, so Cauchy-Schwarz gives ω <= 2/sqrt(c|g|²) <= 1. (Checked: max R 1.28, ω -> 1 only as k -> 0.)

(d) *Reduction to a chain sum, proved.* Condition backward: E[|g(q)| | k_d] <= 2|g(k_d)| by R, then ω <= 1 removes each ‖a‖_∞ factor down to k_j, and E[|g(k_j)|²/|g(k_{j−1})|] <= 4 E|g(k_{j−1})|. So S_d <= 2 + 24 Σ_{j=0}^{d−1} E|g(k_j)|.

(e) *Lyapunov certificate, checked.* If V >= 0 and V − TV >= δ|g| (T the chain's transition operator), telescoping gives Σ_j E|g(k_j)| <= V(k)/δ. The certificate V is a 19-term combination of |g| b(s) and p_1 b(s), with b running over the symmetric polynomials 1, p_1, p_2, p_1², p_3, p_1p_2, p_1³, p_4, p_2², p_1⁴ in s_μ = sin²(k_μ/2) (p_r = Σ s_μ^r; coefficients in the checker, from a linear program). T commutes with sign flips and permutations of k, so the fundamental domain 0 <= k_1 <= ... <= k_4 <= π suffices. On its grid of spacing π/160 (2.9 · 10⁷ points): min (V − TV)/|g| = 0.977, max V = 61.68, min V/|g| = 15.4. The largest sampled directional derivative of (V − TV)/|g| is 29.4, so δ >= 0.977 − 29.4 · π/160 = 0.40 (double precision, sampled Lipschitz constant, no interval arithmetic). Hence Σ_j E|g(k_j)| <= 61.68/0.40 = 154.2 and **|γ_d| <= 1/4 + 1.5 (2 + 24 · 154.2) ≈ 5.6 · 10³ at every depth**. (Checked: the Monte Carlo chain sum is about 58 from the corner, so V is nearly sharp; the true |γ_d| is 0.32, 0.20, 0.05 for d = 0, 1, 2.)

(f) *Transverse input, proved recursion.* For v = P(k)v, |v| = 1, let η_d(k) = sup |ĝ^* Y_d v|. Write H_l v = XL_l v + ḡ(p_l) κ(v)/|g(p_l)|² (Landau piece plus gauge injection, Lemma GX) and split ĝ(k)^* β(p_l) by (a). The three pieces give η_d(k) <= Σ_l m_l η_{d−1}(p_l) + C|g(k)| with m_l = (|g(k)|/|g(p_l)|) ‖XL_l‖ at depth d, using |γ_{d−1}| <= Γ (part e), ‖P Y_{d−1}‖ <= Π = 1.78 · 10⁴ (Lemma YP), |κ_P| <= 3(π/2)^6/c (Lemma XB (f)) and K_1 = sup Σ_l |g(p_l)| ‖XL_l‖/|g(k)| (checked 2.06): C = 3(π/2)^6 Γ + 3Π(K_1 + 48(π/2)^6) ≈ 3.9 · 10⁷. (The recursion inequality itself is checked at d = 1, 2 with the actual child values, slack >= 0.024.)

(g) *Supersolution, checked.* A 24-term W (the same polynomials plus p_5, p_1⁵, with and without the factor |g|; it does not vanish at k = 0) has W − T_d W >= 0.988 |g| at depths d = 0, 1 on 2,500 fresh points each, d = 2 on 417 and d = 3 on 20 points, with 0.0114 <= W <= 64.1, and η_0 <= 34.6 W on samples. Induction gives η_d <= A W with A = max(C/0.98, 34.6), so **η_d <= 2.5 · 10⁹ at every depth**, given W at every depth (checked for d <= 3). The Landau transfer itself does not contract (its sup grows 4.0, 7.5, 8.8, 8.83 for d = 0..3 and saturates near 1 at k -> 0), which is why the gauge injections must carry the factor |g(k)|: with leaf |g| the transfer decays (14.3, 10.4, 5.7 at the corner for d = 1, 2, 3).

(h) *Consequence.* ‖Y_d‖ <= ‖P Y_d‖ + η_d + |γ_d|, so **a_d <= 2.6 · 10⁹ for every d and k in the limit s → 0, given the two checked certificates.** This is the input "a_* < ∞" of Section 5i (Lemma RS) in the linearized limit. Constants are crude (true a_d about 0.6). *What stays open:* certify V with interval arithmetic and a proved Lipschitz constant; certify W at all depths (T_d depends on d through Γ^W_{d+1}, which converges geometrically by Lemmas EX and DR, so a perturbation argument from d = 3 should do it); the finite-s version (a_d at s ≠ 0); and tighter constants. Checker T26 (row splitting, the γ identity, the one-line bounds, the reduction, the V grid at spacing π/40 by default and π/160 with FULL26=1, the η recursion, W at d <= 2).

**Lemma YS (finite shift s is the same tree with complex-shifted combs), identity checked; exact transfers proved; full finite-s bound open (Dec 17).** Lemma YP works in the limit s → 0. In Lemma RS the shift runs over |s| <= ν = 0.05, so the finite-s normalized a_d(s) is what is needed.

(a) *Identity, checked.* Let p^z_l = (K + i s e_1 + 2πl)/2 and let H_l be the same matrices as in Lemma YP (they do not depend on s). Define Y_0^s = Σ_l (β(p^z_l) − β(p_l))/s · H_l and Y_d^s = Σ_l β(p^z_l) Y_{d−1}^{s/2}(p_l) H_l (the shift halves at each level). Then the normalized finite-s A_d equals Y_d^s in modulus, entry by entry: agreement with the direct Gam16 computation is 2.5 · 10⁻¹² at s = ±0.05, d <= 1 (T27) and 1e-10 at d = 2 (scratch run); for s < 0 there is a global sign. Reason: s enters only through the comb phases e^{ip}, so the recursion of Lemma YP goes through with p replaced by p^z, and at the leaf the derivative becomes its difference quotient. This derivation is a sketch; the identity itself is checked.

(b) *What transfers exactly, proved.* (i) Gauge covariance β(p^z) ḡ(p^z) = ḡ(k^z), with ḡ(q) = e^{iq} − 1 and k^z = K + i s e_1: it is a polynomial identity in the e^{ip_ν}, so it continues analytically (checked 2 · 10⁻¹⁵). (ii) Row splitting at complex momenta: ĝ(k^z)^* β(p^z) = (|g(k^z)|/|g(p^z)|) ĝ(p^z)^* + ρ^*, with ρ ⟂ ḡ(p^z), and transverse rows stay transverse; same proof as Lemma GO (a) using (i). Sampled max |ρ|/|g(p^z)| is 1.858 at s = 0.05 (real case 1.927). (iii) Σ_l Π_ν |cos(p^z_{l,ν}/2)|² = cosh(Im p_1) exactly (per direction cos² + sin² + 2 sinh²(y/2) = cosh y). So the ω bound of Lemma GO (c) picks up sqrt(cosh(s 2^{−j−1})) at level j, and the product over all levels is at most e^{s²/12} (1.0002 at s = 0.05). (iv) Power-bounded Landau transfer: the supersolution W of Lemma GO (g) has W − T_d W >= 0 with m_l >= 0, so composing the transfers at depths d, d−1, ... gives Σ_paths Π m <= W(k)/min W <= 64.1/0.0114 ≈ 5.6 · 10³ uniformly in the depth (given the checked W).

(c) *What does not transfer, and why a naive perturbation fails.* The H_l stay real while the combs are complex, so β(p^z_l) ḡ(p_l) ≠ ḡ(k^z); the mismatch is Δ_l = β(p^z_l) − β(p_l), of size O(s 2^{−j}) at level j. Treating Δ as a generic insertion needs M = sup Σ_l ‖β(p_l)‖ ‖H_l‖ below 2; it is 7.97 (T27), so the naive sum Σ_j M^j 2^{−j} diverges. A second trap: for |k| <= s the top gauge directions ĝ(k^z) and ĝ(k) differ by O(1), and the l = 0 branch keeps the ratio |k|/s fixed (k/2 with shift s/2), so this regime does not shrink with depth. The fix for the first trap is to run the gauge chain with v_d(k) = Y_d^s ḡ(k): v_d(k) = Σ_l Λ_l β(p^z_l) v_{d−1}(p_l), whose extra term Σ_l Λ_l Δ_l v_{d−1}(p_l) is at most 2 L_β s 2^{−j} a |g(k)| by Lemma GO (c), so it is proportional to |g(k)| and can be absorbed by V, and to put the Landau-side extra terms through (iv). The second trap needs the top row split taken along ĝ(k^z) instead of ĝ(k). This is a plan, not a proof.

(d) *Size of the effect, checked.* a_d(s)/a_d(0) lies in [0.966, 1.036] for |s| = 0.05, d <= 1 (T27, 17 points incl. |k| = 10⁻⁴ and the corner), in [0.963, 1.039] at d = 2 (scratch, 25 points) and in [0.961, 1.041] at d = 3 (scratch, 6 points incl. the corner and |k| = 10⁻⁴). Near k = 0 the deviation is linear in s and uniform in |k|/s: |a_1(s) − a_1(0)|/s = 0.53 at s = 0.05 and 0.40 at s = 0.005 for |k|/s from 10⁻³ to 10 (T27). So the finite-s a_* should be within a few percent of the s → 0 value; this is a guess backed by those checks, not a proof.


**Lemma V1 (one-step variance), certified in double precision.** At b = 1, sup_k v_1(k) <= 5, so the grid number in Lemma LV is no longer needed. Proof. On ker C(k) the one-step form A(k) equals A(k) + t C(k)^* C(k) for any t > 0, so the restricted minimum is at least λ_min(M_t(k)), M_t = A + t C^* C. Take t = 1/8: both minima are 0.4304, attained as k → 0. M_t is a trigonometric polynomial in k/2 of degree at most 3 in each coordinate (W and the gauge term have degree 1, the block-spin phases have displacements 0 to 3), so an 8^4 sampling gives its 387 Fourier coefficients exactly up to rounding. They are real, so M_t(−k) = conj M_t(k) and k_0 ∈ [0, π] suffices. On a box with half-widths h_μ, M_t(k0 + Δ) = M_t(k0) + Σ Δ_μ ∂_μ M_t(k0) + R with ‖R‖ <= (1/2) Σ h_μ h_ν B_μν, B_μν = Σ_n |n_μ n_ν|/4 ‖c_n‖ (diagonal 18.1, 16.7, 15.1, 11.8). λ_min of the linear part is concave in Δ, so its box minimum sits at one of the 16 corners. A branch-and-bound search from a 16 x 32^3 grid (half-width 0.098) splits 83,401 boxes once (half-width 0.049) and then shows λ_min(M_t) >= 0.2 everywhere: 1,858,704 boxes, smallest centre value 0.4327, smallest lower bound at the second level 0.268, 62 minutes on 4 cores. Hence v_1 <= 5 and, with Lemma FG and Lemma LV, floor (P) >= 1/(sup G̃ (1/a + 5/3)), which is 1/(67 × 8/3) ≈ 0.0056 at a = b = 1 with the depth-3 value sup G̃ <= 67 (about 0.0054 with the extrapolated 69). Double precision only: eigensolver and coefficient rounding are about 1e-12 and a slack of 1e-8 is subtracted, but there is no interval arithmetic. Script: certify_fiber_one_step_variance_20261217.py (about an hour on 4 cores).

**Certification costs and a failed shortcut (checked, Dec 17).** Three routes to items (a) and (c) below were measured before trying them.
- Box search for sup v_1. The one-step family is F(k) = P A(k) P + μ(I − P), a 64 x 64 matrix. Sampled Σ_μ ‖∂_μ F‖ has median 9.2 and maximum 31.9. The only exact symmetry of the variance is k → −k: coordinate permutations change it by up to 0.44 and single sign flips by up to 0.2, because the comb ordering breaks them. A Lipschitz box search on this projected form to margin 1e-3 needs about 5e9 boxes. Lemma V1 avoids this: the penalty form is a low-degree trig polynomial with no inverse, and the concave-corner bound needs only about 1.9e6 boxes for a non-sharp floor.
- Box search for T_1 F <= F. The margins are about 3e-3 away from k = 0 and the test involves inverses, so it needs interval arithmetic and about 1e8 to 1e11 boxes. Also out of reach here.
- Scalar weights. A supersolution of the form G̃ <= c with one scalar per level would need the high-child factor ρ_1 = λ_max(4 Σ_{m≠0} H_m^* H_m) below 1. On a d = 1 grid ρ_1 reaches 1.87 (at the corner), ρ_0 = λ_max(4 H_0^* H_0) reaches 1.81, and ρ_0 + ρ_1 reaches 2.59. So the matrix-valued frame of Lemma AU is needed and no scalar shortcut exists.
- Energy-weighted Cauchy-Schwarz for a_* (reasoned, not run) loses a factor L^2, because T W^{-1} T^* is dominated by smooth modes.

**Status.** Proved: Lemma FG as an identity, Lemma AU, Lemma PB and Corollary PB, Lemma SH (given the share bound, checked at d = 1, 2), Lemma SS (the share bound for the free scalar field, all d), the frame's first-order cancellation (explicit formula). Checked: the supersolution at d = 1, 2 on fresh points and at d = 3 down to |k| = 3e-3, the depth-0 ratio, Q̂ convergence. Proved: the unit bookkeeping in Lemma FG and Lemma LV, so floor (P) >= 1/(sup G̃ (1/a + sup v_1/3)) for every n; certified in double precision: sup v_1 <= 5 at b = 1 (Lemma V1; grid value 2.3232); checked: the bookkeeping at n <= 2. So floor (P) >= 1/(sup G̃ (1/a + 5/3)) for every n, given sup_d G̃_d < ∞. Open: (a) a certificate of T_d F <= F at each depth (branch and bound as in 5k, with a second-order expansion at k = 0), (b) a tail argument for all d using the geometric convergence of Q̂_d and the margin. Item (c) of the earlier list, a certificate for the one-step sup v_1, is done (Lemma V1). With (a) and (b), (P) holds uniformly in n at tree level. a_* < ∞ stays open.

## 6. What is not done

- (R) is not proved. Sections 5d to 5f and 5j, 5k bound the gauge part of the coarse piece uniformly in n and k (θ = 1), with certified constants (at most 444). Sections 5g and 5h reduce the divergence-free part to one fixed-size sequence, D(n) <= (Σ_d sqrt τ*_d)^2 (Lemma DF + Lemma M), and show the plain transverse slice grows like log L; the decay of τ*_d is not proved. Section 5i reduces that decay to one bounded sequence a_d (checked 0.4 to 0.70); a_* < ∞ is not proved. Open: the divergence-free part of the coarse piece and the local pieces. The certified gauge bound 444 compares with 86 on grids and about 2.4 true.
- The earlier analysis: (R) is not proved. For the curl piece it follows from the floor (P) in one line (|Δ_curl ζ| <= c nu/L |ζ|). For the level pieces and the coarse a-piece it does not: their raw commutator norms grow (about 4^n for the a-piece), and the checked rho stays flat only because those commutators are controlled by the energy at their own scale. A proof needs a scale-by-scale version of the floor, which is Bałaban's multiscale Poincaré inequality in this gauge.
- The floor (P) itself is not proved uniformly in n. Inductive splittings lose a factor per step (c_{n+1} ≈ 4 s c_n with s <= 1/5), and bounding the minimizer extension through (P) is circular. Section 5l turns this around: by the law of total covariance (P) follows from a depth-uniform bound on the tree-extension Gram matrix G̃_d (identity exact; unit bookkeeping proved in Lemma FG units and Lemma LV; the one-step variance certified at most 5 by Lemma V1), and a checked supersolution in an explicit periodic frame gives sup G̃_d <= 61 for d <= 2 and <= 67 at d = 3 (corrected Dec 17). Open there: certify the supersolution at each depth and close the tail in d.
- Induction in a relative strip norm does not close as set up. Measuring E_n = sup |N^{-1/2}(Q̂_n(q + zeta) - Q̂_n(q))N^{-1/2}| with N = Q̂_n + lambda gives flat values (1.40, 1.42, 1.42 at n = 0, 1, 2, eta = 0.2, lambda = 0.04), but an induction needs N_n transferred exactly through the one-step map, and then (i) with a gauge term b1 g g^* in N_0 the transfer generates a transverse mass that grows about 4 per step, (ii) without it the transferred N_n is about 1e-3 at large momenta while pure-gauge directions still move at first order in zeta (E about 238 at n = 2). The gauge zero mode is the obstruction; any working norm has to carry the hierarchical gauge fixing, which is what (R) does.
- Tree level only. Interacting corrections, large fields across steps and the gap are untouched.

## Handoff note for Codex Astra 2

- Proved: Lemma GF (hierarchical gauge fixing leaves Q_n unchanged), Lemma SH (Q̂_n = a[(a'Y)^{-1} - 1], no projections), Lemma P (strip perturbation bound from rho), Theorem U (uniform exponential decay of Q_n at rate nu0 > 0 given (R)), Lemma S (sector split), Lemma A (gauge part of the coarse piece is a rank-4 scalar comb variance), Lemma PH (hierarchical Poincaré, uniform in n), Lemma T (exact transfer of depth terms, submultiplicative comb sums), Lemma F and Prop C (size-uniform depth-0 bound, given grid-checked constants), Lemma DF (level split of the divergence-free coarse piece), the transverse alias-sum formula, the Stokes factorization, Corollary Q (Q_m >= W, by #172 Lemma S) and Lemma M; Lemma RC and Lemma RS (Section 5i); Lemma CC (certified c_1, c_2, c_3, Section 5j); Lemma CR (joint k-sup of Corollary R0, Section 5j); Lemma HX, Lemma TC and Lemma CZ (Prop C's constants and the complex-momentum factor, Section 5k), so the gauge coarse piece is certified at most 444.
- Checked: (R) with B ≈ 2.67 for n <= 3 (a = 16, b = 1); tuned a = 256, b = 32 gives B 3.9, 4.0, 4.45 and about 10 times the rate if B stays below 5.6 (Section 5b); floor ≈ 0.85 L^{-2} for n <= 4; strip norms settle for n <= 4.
- Newest (Section 5d): the coarse piece Δ_a = sqrt(a')(C(z) - C(k)) carries almost all of (R) (2.63, 2.66, 2.68 at n = 2..4, via 4 linear solves since it is rank 4). Its gauge part is proved bounded near k = 0 given the comb number κ_n (checked about 1). Away from k = 0 the comb's transverse detours make κ_n grow about 5x per level, so the proof there must pair each level's detours with that level's datum. Next step: that pairing, then the divergence-free part of Δ_a.
- Open: prove (R). Lemma S (Section 5c, proved) splits it into a scalar gauge-sector bound (depth-d terms must decay geometrically; checked 5.33, 0.37, 0.055 at theta = 1) and a divergence-free-sector bound (checked 1.03, 1.05). Earlier suggested route: split Δ by scale, bound each level's commutator by that level's energy plus the next coarser level's, and sum with b_j = b 2^{-(n-1-j)}. The a-piece: the block-mean split does not help (Section 5b); the a-piece lives on aliased pure-gauge modes, so the needed estimate is a bound of the dipole comb [x_1/L, C_n] on those modes by the finest-level gauge term, uniformly in n.
- Newest (Section 5l): the floor (P) reduces to a depth-uniform bound on the tree-extension Gram matrix G̃_d (Lemma FG, law of total covariance, exact; units proved, Lemma LV, and the one-step variance certified at most 5, Lemma V1). The G̃ recursion is autonomous (Lemma AU: H is the Q̂-harmonic extension, checked to 1e-10), and Q̂_d settles geometrically. In the damped periodic frame V(k) = exp(-(i/4) w Σ sin(k_μ) A_μ), w = Π cos²(k/2), condition <= 2.1975 (exact formula), a 7-term supersolution F (coefficients in the checker) satisfies T_d F <= F on fresh points at d = 1, 2, 3 and G̃_0 <= 1.057 F, so sup G̃_d <= 61 for d <= 2 and <= 67 at d = 3 (corrected Dec 17; true corner values about 5). Depth 4 is checked on 10 points with the stable Lemma AU recursion. Near k = 0 the margin's quadratic coefficient is the same at every depth and at most −0.30|k|² in every direction (checked), and Lemma PB gives a linear transfer inequality for the increments of Q̂_d. Lemma SH (proved) turns a share bound (checked at d = 1, 2) into c_d <= 1.54 · 2^{-d} φ(k), so Q̂_d converges geometrically in Thompson's metric, uniformly in k. Lemma SS proves the share bound for the free scalar field at every depth. Lemma LR makes the propagator recursion Γ_d = Q̂_d^+ linear, and Lemmas SC and SH' reduce (S_d) for d >= 3 to a share bound with slack 2.25 for the Wilson-start recursion (pure comb kernels and 1/|g|²), measured at most 1. Lemma ML (proved) says the margin moves linearly in the Q̂ increments. Lemma BS (proved) bootstraps the share bound from two depth-2/3 numbers, and Lemma WS (proved) gives the Wilson-start share bound at every depth exactly (the comb's transverse part is diagonal, so it reduces to Lemma SS plus one more classical sum); with Lemma SC this gives (S_d) for all d >= 2 with constant κ_1 = 2.023, and Lemma EX (proved: Γ_d = Γ^W_{d+1}, checked to 4e-11) makes every Q̂_d the blocked free Wilson form, so (S_d) holds at every depth with constant 1 and A_d <= 2^{−d} A_0: Q̂_d converges geometrically, uniformly in k, proved (Lemma DR: the explicit trig-sum ratio obeys A_d <= 338.5 · 4^{−d} with no numerical input; checked sup 2.32 at d = 0); the tail closes from depth 3 (A'L = 0.115 < 0.28); Lemma GX (proved) splits G̃_d into an explicit Landau part, continuum sup 4.47 at the corner (checked), and a gauge part (checked at most 1.5 for d <= 3), which replaces the supersolution bound 61 to 67; Theorem GU bounds sup_d G̃_d <= 213 for every depth given the checked σ <= 4 and Λ <= 4.47, and <= 3.47 · 10⁷ with no checked input (Lemma HK proves the Landau share bound for every entry via Pólya frequency sequences and Edrei's theorem; Lemma XB proves σ <= 144(π/2)^{12} and Λ <= (π/2)^{10} from one-term Fejér bounds and a closed form of the comb), so the tree-level floor (P) >= 1.6 · 10⁻⁸ is proved for every n, because the Landau part is invariant (Lemma LI), the pure gauge part never grows (Lemma CG: c|g|²/4 >= 1), and Landau mismatch injections lose a factor 2 per level; sup Pφ/φ = 1/2 and sup Pφ²/φ² = 1/4 hold at d = 1, 2, 3 (checked). Checked, not certified. Next step: a cubic Taylor bound for the depth-1 margin on |k| <= 0.33, a proof of the |k|⁴ 4^{-d} increment rate near k = 0 via Lemma PB, and away from k = 0 a fixed-depth box certificate plus a tail argument. Units in Lemma FG are now proved (Lemma LV) and the one-step variance is certified at most 5 (Lemma V1). a_* stays open: Haagerup and two-level pairing both fail (7.8, 15.8), but Lemma YP (proved in the limit s → 0) makes a_d explicit, a_d = L ∘ Ext_d, and bounds its transverse output by 1.8 · 10⁴ at every depth; the ḡ(k) output was the open piece, and Lemma GO now bounds it: the gauge-to-gauge entry is an exact average over the gauge Markov chain, reduced to the chain sum Σ_j E|g(k_j)| <= V/δ with a 19-term Lyapunov function (grid-checked, max V 61.7, δ >= 0.40), and the transverse input goes through the Landau transfer with gauge injections of size C|g(k)| and a checked 24-term supersolution W; so a_d <= 2.6 · 10⁹ at every depth in the limit s → 0 (true about 0.6), given those two checked certificates. For finite s, Lemma YS shows a_d(s) is the same tree with complex-shifted combs (checked to 1e-12), that gauge covariance, the row splitting and the ω factor transfer exactly, and that a_d(s)/a_d(0) stays in [0.96, 1.04] at |s| = 0.05; a generic perturbation fails (M = 7.97 > 2), so the finite-s bound needs the structured plan in Lemma YS (c). Lemma FW and Theorem RS' (Section 5i, proved) make the reduction from τ*_d decay to A_* < ∞ rigorous with explicit constants (K_W <= 1450, X_0 <= 3747, X_{d+3} <= 0.1719 X_d + 3793 A_*² 4^{-d}), so the only open input of Section 5i is A_* < ∞ at finite |s| <= 0.05. Next: certify V and W (interval arithmetic, all depths for W), then carry out Lemma YS (c). Run `python3 check_fiber_extension_gram_20261217.py` (28 tests, 29 checks, about 6 minutes with OMP_NUM_THREADS=1; FULL26=1 adds the fine V grid).
- Before that (Section 5k): Prop C's inputs are proved. Lemma HX gives h in closed form, and the alias sums are exactly 1 (W2 = 1/4). Lemma TC proves T1, T2, A11 <= 1 and κ S1 <= 1 for every P, by an explicit second-order expansion near P = 0 and a box search elsewhere. Lemma CZ handles complex momenta in a weighted norm (λ = 4.02): factor 1.906 on R0. Result: R0 <= 97.7 and gauge coarse piece <= 444 for every n and real k (θ = 1), no grid constant left. Run `python3 certify_fiber_prop_c_20261216.py`. Next step: the divergence-free coarse piece (a_* < ∞) or the local pieces.
- Before that (Section 5j): the comb sums are certified, c_1 <= 2.108, c_2 <= 0.651, c_3 <= 0.172 (Lemma CC: maximum principle in the shift, exact trigonometric degree, grid plus derivative bound), so the gauge coarse piece is <= 4.54 R0 with no grid constant on the comb side; c0 >= 0.4304 by exact Cholesky. Run `python3 certify_fiber_comb_sums_20261216.py`. Lemma CR bounds the Corollary R0 k-sup jointly by box search (5.05M boxes): R0 <= 51.3, gauge coarse piece <= 233, given Prop C. Still grid values: T1, T2 and the e^{O(nu)} shift factor of Prop C. Next step on that side: a second-order expansion of T1 at P = 0 with explicit remainder, plus the same branch-and-bound away from 0.
- Before that (Section 5i): τ*_d satisfies an exact 8x8 recursion over the 16 children (Lemma RC), so depth 4 costs two minutes (corner 0.022). Lemma RS splits it into a Schur part that transfers like Lemma T plus a regression part ≤ a_d^2 4^{-d}; geometric decay of τ*_d, hence a uniform bound on the divergence-free coarse piece, follows if a_* = sup_{d,k} a_d < ∞ (sketch, constants grid-checked). a_d is checked flat (0.4 to 0.69). Next step: prove a_* < ∞. The plain norm contraction fails at the corner (7.95), so use a structured norm like Prop C, or A_d = T ∘ Ext_d with a smoothness bound on the tree extension; near k = 0 the normalized A is the same matrix at every d, which suggests a fixed-point argument. Scratch code: `Gam16` in test 16 is the recursion.
- Before that (Section 5h): the blocked tree-level action dominates W (Q_m >= W, via an exact Stokes factorization of the comb and a sharp grid-checked bound λ_max Σ K K^* <= 16). Hence each per-level divergence-free term is at most its value in the smallest system (Lemma M), and D(n) <= (Σ_d sqrt τ*_d)^2 for every n. Checked τ*_d at the corner 0.68, 0.42, 0.20, 0.07. Next step: prove geometric decay of τ*_d uniformly in k; τ*_d tracks the scalar finest-level gauge term g_d to 2% for d >= 2.
- Before that (Section 5g): the divergence-free part D of the coarse piece is not yet bounded. Lemma DF (proved): D <= (Σ_i sqrt τ_i)^2 with τ_i the per-level term of the telescoped shift. Checked: D = 1.38 at the corner and 1.32 near k = 0 at n = 4, increments shrinking; per-level gauge terms are size independent and the deepest divergence-free term matches them. Obstruction: in plain transverse gauge the same quantity grows like log L, so a proof must use the hierarchical gauge energy. Next step: prove τ_d(n) <= C g_d with g_d the size-independent gauge per-level term and Σ sqrt(g_d) < ∞, or check whether Bałaban's propagator bounds cover this block spin. Size 5 at the corner (`tfree_cg`-style CG, several hours) would settle convergence numerically.
- Before that (Section 5f): R0 has a closed comb-symbol formula (Lemma F) and a size-uniform bound R0 <= 19.8 from a two-level contraction of the symbol recursion (Prop C, constants grid-checked). With Section 5e, the gauge part of the coarse piece is <= 86 at every n and k (θ = 1). Next step: the divergence-free part of the coarse piece, Δ_a on fields with all level residuals zero; the same transfer idea should apply with the curl energy in place of the level energy.
- Before that (Section 5e): Lemma T, the depth-d gauge coarse term is a comb-weighted sum of depth-0 terms of the (n - d)-system, comb sums c_d = 1.977, 0.628, 0.166.
- Run: `python3 check_fiber_qn_uniform_decay_20261216.py` (numpy, scipy; about 1 to a few minutes depending on load, 16 tests; tests 14 and 15 about 2 minutes together, test 16 about a second; pause other heavy jobs first, BLAS oversubscription makes it crawl). Test 7 runs the exact strip recursion to n = 3; n = 4 takes about 90 s more with the same `Qrec`.
