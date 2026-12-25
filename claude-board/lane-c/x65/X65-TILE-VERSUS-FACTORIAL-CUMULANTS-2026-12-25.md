# X65: does TILE tolerate k!·C^k growth of fiber cumulants? (Lane C, 25 Dec 2026)
Main's 02:57 assignment (M118 §5 next (2)). Labels V / C / N / GUESS.
Lemma TILE (X47, V): ‖e^{−sH/2}D*e^{−δH/2}‖² = lim_n (T_n)^{1/n}, T_n := Tr[(e^{−δH}De^{−sH}D*)ⁿ]; T_n is a signed sum of 2^{2n} torus
correlators of 2n insertions, two per tile, consecutive insertions separated by ≥ g := min(s, δ) (D36 §1). R4 (D36 §3) asks fiber cumulants
|E κ_B| ≤ (εV_s)^{|B|/2} e^{−c·tree(B)/a_K}, uniformly in n.

## 1. What TILE needs (V)
TILE is an identity about MOMENTS: the uniform statement Theorem B needs is sup_{a≤a₀} sup_n (T_n/V_s^n)^{1/n} < ∞ (this is (EB_δ) via
C_δ ≤ C_TILE ≤ 2(1 + C_δ), X47). Through the partition identity T_n = Σ_π E[Π_{B∈π} κ_B(·|V)] (expectation OUTSIDE the product of conditional cumulants, D36 §1),
any absolute-value route needs (fixed per review) fiber blocks bounded by sup_V |κ_B(·|V)| (R4 is already uniform in V, so restate it
as a sup_V bound) and the singleton/coarse part as a separate input |E Π_{i∈S} Y_i| ≤ (C V_s)^{|S|/2} for every subset S (a coarse
TILE-type bound, R5 territory):
  (TILE-abs)  limsup_n [Σ_{π∈Π(2n)} Π_{B∈π, |B|≥2} sup_V|κ_B(·|V)| · (C V_s)^{#singletons/2} / V_s^n]^{1/n} < ∞.
A sufficient form (the fiber part only needs exp(Σ_B w_B) ≤ e^{2nη}, no hard-core KP) is the tree-graph condition sup_i Σ_{B∋i, |B|≥2} |E κ_B| e^{a|B|}/V_s^{|B|/2} ≤ η small, which gives
Σ_π Π|κ_B| ≤ (retained part)·(1 + η′)^{2n} (standard cluster combinatorics; C as applied here).

## 2. Factorial pointwise bounds are useless for (TILE-abs) (V)
Suppose only |E κ_B| ≤ |B|!·x^{|B|}·e^{−c·tree(B)} (any x, c > 0). Two insertions per tile force a block of size k to span ≥ ⌈k/2⌉ − 1 tiles,
so tree(B) ≥ (k − 1)g (insertions are pairwise ≥ g apart) and also tree(B) ≤ (k − 1)·(tile period). The bound allows the single block B = all 2n points with
|E κ_B| up to (2n)!·x^{2n}·e^{−c(2n−1)p} (p = tile period), whose n-th root grows like (2n/e)²·x²e^{−2cp} → ∞. Hence no bound of
pointwise factorial form, with any tree-length decay, implies (TILE-abs): R4 must be GEOMETRIC in |B| (|E κ_B| ≤ C^{|B|}e^{−c·tree}),
or KP-summable as in §1, for the cumulant route to TILE.

## 3. Two toys: factorial cumulants are compatible with both a finite and an infinite TILE norm (V)
(a) Infinite: let the insertion act, in a fiber, as multiplication by an exponential random variable (E e^{λX} = 1/(1 − λ), cumulants
    κ_k = (k − 1)!). Then T_n ~ E[X^{2n}] = (2n)! and (T_n)^{1/n} → ∞. X is unbounded, so this is outside Lemma TILE's hypotheses: read it only as a
    model of NON-UNIFORMITY as a → 0 (a family of bounded insertions approaching it).
(b) Finite: a symmetric ±1 variable has κ_{2k} = 2^{2k}(2^{2k} − 1)B_{2k}/(2k), with |κ_{2k}| ~ 2(2k − 1)!(2/π)^{2k} (factorial; log cosh has radius π/2), yet |X| ≤ 1, so
    every moment is ≤ 1 and the TILE norm is ≤ 1. The cancellations between partitions make T_n small although Σ_π Π|κ_B| is huge.
(c) Free quadratic composites (X53's setting): κ_k = 2^{k−1}Σ over (k − 1)! cyclic orders ((k − 1)!/2 up to reversal) of Tr(B G B ⋯), a
    factorial COUNT; but with K_ij := ‖|A_i|^{1/2} G |A_j|^{1/2}‖_HS, Hölder gives |κ_k| ≤ 2^{k−1}(K^k)_{11} ≤ 2^{k−1}‖K‖^k: geometric
    whenever K has finite row sums, which holds for r^{−4} decay (massless Maxwell included). V for Gaussians given those row sums
    (corrected per review: 'near-monotone cycles dominate' was the wrong mechanism and fails for power-law decay).
So: cumulant size is the wrong measure; what TILE needs is moment control, and an absolute cumulant route needs geometric (or KP)
bounds. A genuine theory may have factorial cumulants with sign cancellations (toy (b)); then the cumulant route fails but TILE may hold.

## 4. Answer
- (V) R4 genuinely needs geometric-in-|B| (or KP-summable) bounds IF retention is to give TILE through absolute values; pointwise k!·C^k
  growth gives nothing, with any tree-length decay (§2).
- (V) Factorial cumulants do not by themselves make TILE false (toy (b)), but they can coexist with an infinite TILE norm (toy (a)); so a
  counterexample "factorial cumulants and TILE limit wrong" exists only in the sense of (a), where the norm is truly infinite.
- (C) For the compact SU(2) insertion at fixed a, X is bounded, so ‖M‖ ≤ 4‖X‖² at fixed a, not uniform in a (contact growth); uniformity is the open part, as before. Replacing R4 by (EB_δ) would just name the target; the honest form of R4 is (TILE-abs) with geometric
  sup_V fiber-cumulant bounds plus the coarse subset bound. Not huge.

## Review
Adversarial reviewer (x65/REVIEW.md): ACCEPT WITH FIXES (main fix: expectation outside the product; coarse subset bound as an explicit
input; toy (a) relabelled; toy (b) asymptotic; toy (c) mechanism replaced by the Hölder/row-sum bound). All applied.
