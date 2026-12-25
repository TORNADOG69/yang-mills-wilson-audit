# REVIEW-M118 (fresh adversarial review, Dec 25; reviewer did not write the draft)
Read: DRAFT-M118.md, D36, X62 + its REVIEW, D37 (incl. D37b/c and review correction), BOARD grep (D28, B61, TILE, M117).

OVERALL: HOLD WITH FIXES. The lemma is fine as an elementary bound. Four things are wrong or overstated: the localization (c) as stated, the L¹-locality NOTE, §3's units and its attribution, and the window claim in (iii). None of them breaks the main conditional reading. The draft does not hide the gap: its Net is honest. But it leaves out that (a) is open at every j.

## Per claim
1. Lemma M118.1 (single-block bound): OK. The split over B_j and its complement is right. The constant is max(C_k, C·C_k′).
   FIX (cite): the trivial bound |κ_k| ≤ C_k′‖X‖^k with C_k′ ≈ (k−1)!·C^k comes from the moment–cumulant formula, not from
   Leonov–Shiryaev, which handles cumulants of products.
   FIX (scope): D36's k-point identity needs E_V[∏_{B∈π} κ_B(X|V)], with Y's as the singleton blocks. The lemma bounds only
   E κ_k for one block. For products, on B_{B1} you lose B2's decay unless one bad set is defined for the whole collection.
2. Bad-set term with min over trees: FIX. A connected set that links the a_j-balls of x_1..x_k has at least
   (Steiner length − 2k·a_j)/a_j cells, and Steiner length ≥ (1/2) min_τ|τ|. So c_b drops by a factor of about 2, and a
   prefactor e^{Ck} appears. That prefactor matters for §5.
3. Kernel-derivative covariance: OK. ∂_ℓ Y_x = Cov_V(X_x, ∂_ℓ log K_j), and the normalizer N(κ|A(U)|) has no V in it. The
   derivative is bounded by κ_j|A| ≤ κ_j. FIX: carry the factor κ_j, which §3 needs to be of order β_j.
4. "Y quasi-local in L¹; L¹ is what the next step needs": FIX (downgrade the NOTE from V to C/OPEN).
   (i) An L¹(μ_j) bound on ∂Y is not a bound on finite differences Y(V) − Y(V′). The interpolation path leaves μ_j, and the
   bad set's weight along the path is not controlled.
   (ii) To iterate, Y_x must become a scale-(j+1) insertion. (a) is stated for bounded insertions, and higher cumulants need
   sup-norm or L^p tails. With L¹ + L^∞ you get L^p by interpolation, with the rate divided by p, so the rate goes to 0 for
   the all-k cumulants that TILE needs.
   (iii) Y's non-locality sits on B_j, a function of V_j, and V_j is in the fiber at step j+1. So the bad sets are inherited
   across scales: this is Bałaban's multi-scale large-field structure again.
5. "Retention needs only the V-average; the sup was buying locality of Y": OK for k = 2. FIX for the rest: the sup also buys
   the multi-block partition terms (item 1), and with them TILE's 2n-point sums, plus the iteration in item 4.
6. Localization (c), "links the a_j-neighbourhoods of all x_i": REFUTED as stated.
   Counterexample (from X62's own picture): a sheet that passes at distance r from both x and y, with |x−y| ≫ 2r. The axis
   sector couples to each insertion at strength about e^{−c r/a_j} and is slow along the sheet, so
   Cov ≈ e^{−c(r_x+r_y)/a_j} ≫ e^{−c|x−y|/a_j}. Yet V ∉ B_j(x,y).
   FIX: replace the good/bad dichotomy with a V-dependent metric. In (a), use the tree length with the bad segments at reduced
   cost, |τ|_V. Then E_V over the location of the linking set S gives Σ_S μ(S) e^{−c(|τ|−|S|)/a_j}. With Peierls this gives
   the min(c, c_b) rate again.
   Torus (OK): if V is near the center gauge orbit away from the near-−1 plaquettes, then mod-2 Bianchi makes those plaquettes
   form closed dual surfaces, or surfaces that end on plaquettes far from ±1 (themselves large fields). (c) imposes no closure,
   so it is consistent. Paired sheets: points on different sheets are not linked; that is fine if the bulk between them has
   rate ≥ c/a_j (item 8).
   GUESS: that X62 is the only failure mode, so the bad set sits only near −1. It is plausible when κ_j ∝ β_j: for a plaquette
   at angle θ, ξ² ~ βθ²/(κ sin θ), which is large only near θ = π. At fixed κ any θ ≳ κ/β is bad.
7. §0 (ii) formula: FIX (typo). It should read ρ_j ≳ c²J_j/κ_j, as in §3, not J_j/(c²κ_j).
8. §3 scaling: FIX (units and attribution).
   (a) Units: R3′ is a one-step statement. The fiber is the scale-(j−1) field, and a_j/a_{j−1} = 2, so a_j does not enter.
   "ρ_j ≳ c²J/(κ a_j²)" mixes in original-lattice units. Keep only κ_jρ_j ≳ c′β_j.
   (b) Attribution: κ_j ≳ β_j is forced before any sheet appears. The fiber Gaussian is (β/4)|dA|² + (κ/4)|QA − v|², so
   low-momentum fiber modes have mass² ~ κ/β (in units of the step before) and ξ_fiber ~ (β/κ)^{1/2}. At fixed κ = 32 and
   large β, R3 fails on typical V. This is D36's R2 (a slow mode in the kernel), and Bałaban's a/g_k² kernel width is the
   cure. X62 adds a radius, not the scaling.
   (c) With κ_j = Cβ_j the sheet radius is ρ_j ≈ c²/C, independent of β, so it is < ρ* for large C: OK.
   (d) Untreated: X62's review has a mismatch branch, where kernel mismatch carries the −1, with axis stiffness and breaking
   both ∝ κ. That gives ξ² ~ 1/d, so ρ_j ≳ c²·O(1) whatever C is. Then (c) caps the rate at c ≲ O(√ρ*). Treat it, or
   label it OPEN.
   (e) h linear in d is assumed. If the first order vanishes by symmetry, h ~ κd² and ρ_j ~ (c²/C)^{1/2} (GUESS).
9. §4, j = 1: mechanism OK, constants FIX.
   (a) With mismatch threshold ρ* and 4ρ* ≤ π/2: dist(W_p, −1) ≤ 8ρ*, so dist(W_p, 1) ≥ π − 8ρ*, which is 0 at ρ* = π/8.
   Use a mismatch threshold of ρ*/2, or ρ* ≤ π/16.
   (b) A_ℓ's staples leave the 2⁴ cell, so "fine small field ⇒ W_p ≈ 1" (2×2 Stokes plus staple averaging) needs an enlarged
   cell of about 4⁴. Reduce to fine-plaquette events by that deterministic implication. A chessboard/Peierls bound for RP
   plaquette events of the U-marginal (exactly Wilson, V) then applies. Overlaps go into c₀, with one orientation class at a
   time. The D37 paths need no reflection property.
   (c) Joint measure: OK (the kernel is a product given U, V). But the mismatch factor e^{−cκ|A|ρ²} needs |A| ≥ 1/2, so split T
   by |A|. The small-|A| cells must be shown to force fine plaquettes far from 1 (paths cancelling): still C, as the draft says.
   (d) Entropy: rooted *-connected plaquette animals ≤ (#roots)·μ^N. OK.
   (e) "as in #121": not checked here.
   Label C+ is fair with these fixes. For j ≥ 2, OPEN (Bałaban) is correct.
10. §4 window / (iii) "B_j is typical, R3′ = R3 on all V": FIX (unsupported).
    (a) D28 measures FINE negative plaquettes in 2⁴ blocks. (c) is a COARSE condition.
    (b) At ρ_j = ρ*, "dist(V_p, −1) ≤ π/2" means exactly "coarse V_p negative". The right data is D37b: about 86% of blocks
    touch at least one negative coarse plaquette. That is a density, not the *-percolation that the linking needs.
    (c) §3 says the needed ρ_j at the window is small (κ/β ≈ 13), so B_j may be a thin, possibly rare neighbourhood of −1.
    Unmeasured (N/OPEN).
    The obstruction at the window still stands, but for the reason in (a): no method gives uniform clustering off B_j at O(1)
    coupling. Not "B_j typical".
    B61 is cited loosely. It is the seed-method transfer gap of the FULL theory (β* ≈ 0.10), not Dobrushin for the pinned fiber.
    Keep "single-link methods fail (unpinned interior links)" as C by analogy.
    D36's window placement uses the in-model gap/6 number: GUESS for SU(2).
11. §5 R4/TILE: OK, sharpened. Both parts carry k!·C^k, from the trivial bound and from the trees, plus item 2's e^{Ck}. TILE
    takes lim_n(·)^{1/n} of 2n-point sums (Bell-number many partitions), so any (2n)! loss kills it. Say plainly: R3′ does NOT
    deliver R4 as D36 states it. "Same open question as for the good part" is fair.
12. §6: FIX. The planted-sheet falsifier must compare with the no-sheet baseline ξ_fiber ~ (β/κ)^{1/2} (item 8b). Otherwise a
    fixed-κ run at large β "confirms" §3 with no sheet at all. U(1): OK.

## Labels
- (i) V: the bound is V for one block and k = 2. L¹ locality is V only for ∂Y. "What the next step needs" is C/OPEN.
- (ii) "forces": X62 itself is a C heuristic, so write "under X62 (C)". κ_j ≳ β_j is already R2.
- (iii) Window sentence: N/OPEN, not C.
- Net must add: conditional also on (a), which is unproved at every j, the first step included (a small-field fiber cluster
  expansion uniform over V off B_j), and on (c), a GUESS that X62 is the only mechanism.
