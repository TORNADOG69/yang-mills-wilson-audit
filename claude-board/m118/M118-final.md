# M118: R3′ stated exactly, and what it buys (main, Dec 25)
Review: REVIEW-M118.md (fresh adversarial reviewer, HOLD WITH FIXES, all applied: (c) refuted as first stated and replaced, §3 units,
window claim downgraded). Inputs: D36 (R1–R5, retention identities, TILE), X62 + review (center-sheet O(3) heuristic), D37/D37b (kernel,
coarse negative-plaquette density), chain #93/#126. Stays off X63 (Lane C) and the planted numerics (Lane D). Labels V/C/N/GUESS/OPEN. Not huge.

## 0. Result
(i) (V, for one cumulant block, k = 2 and the conditional-mean derivative) R3′ — fiber clustering with a V-dependent tree length that
    charges bad segments at reduced cost, plus a Peierls weight bound on bad sets — gives the averaged fiber term of D36's two-point
    identity at rate ≈ min(c, c_b/2)/a_j.
(ii) (C, under X62) The kernel must sharpen with the coupling, κ_j ≳ β_j, already WITHOUT any sheet: the fiber Gaussian
    (β/4)|dA|² + (κ/4)|QA − v|² has ξ_fiber ~ (β/κ)^{1/2}, so at fixed κ (D37: 32) and large β R3 fails on TYPICAL V (an R2 failure;
    Bałaban's a/g²-width kernels are the cure). X62 then only adds a bad-set radius ρ_j with κ_jρ_j ≳ c²J_j ~ c²β_j, i.e. ρ_j ≈ c²/C for
    κ_j = Cβ_j. OPEN: X62-review's kernel-mismatch branch, whose stiffness and breaking are both ∝ κ, which would cap c at O(√ρ*).
(iii) (C+ at j = 1, OPEN for j ≥ 2) The weight bound holds at the first step at large β and κ (chessboard for the exactly-Wilson
    U-marginal via a deterministic Stokes reduction, plus the kernel's product structure). For j ≥ 2 it is Bałaban's multi-step
    large-field bound (the known wall).
(iv) (N/OPEN) At the window steps whether bad sets are rare is UNMEASURED: §3 itself makes ρ_j small there (κ/β ≈ 13 for D37), and D37b's
    86% of blocks touching a negative coarse plaquette is a density, not the percolation the linking needs. The window obstruction
    stands because no method gives uniform clustering OFF the bad sets at O(1) coupling, not because bad sets are typical.
(v) (C) R3′ does not deliver D36's R4: good and bad parts both carry k!·C^k (plus an e^{Ck} prefactor), and TILE takes
    lim_n(·)^{1/n} of 2n-point sums with Bell-number many partitions.
Net: R3′ removes X62's counterexample at the weak-coupling steps, conditionally on (a) (unproved at every j, the first included),
multi-step large-field control, κ_j ≳ β_j, and X62's sheet being the only slow mechanism (GUESS; at fixed κ any plaquette angle
θ ≳ κ/β is bad). The obstruction at the last steps is unchanged. The sup over V was buying more than D36's two-point identity uses:
locality of Y AND the multi-block partition terms; dropping it costs both (§2).

## 1. Statement
Kernel family K_j (soft averaging, strength κ_j, product over coarse links), scale-j coarse marginal μ_j, fiber μ_{j,V}. Insertions X_x
gauge-invariant, supported within a_j of x, |X_x| ≤ ‖X‖ (P_q is bounded). Tree τ on x_1..x_k, length |τ|.
Bad cells: coarse plaquettes p with dist(V_p, −1) ≤ 4ρ_j (mod coarse gauge), ρ_j < ρ* := π/16 (so dist(V_p, 1) ≥ π/2 survives the
mismatch threshold below). For a coarse field V let |τ|_V := |τ| − (length of τ's edges covered by connected bad sets meeting both ends'
a_j-neighbourhoods), i.e. a bad segment is free.
(R3′) For each j ≤ K:
 (a) for every V: |κ_k(X_{x_1},…,X_{x_k} | V)| ≤ C_k ‖X‖^k Σ_τ e^{−c|τ|_V/a_j}, and for k = 2 also with one insertion replaced by
     ∂_{V_ℓ} log K_j (|∂ log K_j| ≤ κ_j|A|, so its constant carries κ_j);
 (b) μ_j(a given connected set S of N coarse cells is all bad) ≤ C e^{−c_b′ N}.
(This replaces the first draft's (c), refuted in review: a sheet passing at distance r from both x and y with |x − y| ≫ 2r gives
Cov ≈ e^{−c(r_x+r_y)/a_j} ≫ e^{−c|x−y|/a_j} while V is outside any "linking" bad set.)
Torus (C): mod-2 Bianchi makes near-−1 coarse plaquettes close up, or end on plaquettes far from ±1, themselves large fields; paired
sheets are fine if the bulk between them clusters.

## 2. Lemma M118.1 (V for one block)
(a) + (b) ⇒ |E_{μ_j} κ_k(X | V)| ≤ C_k ‖X‖^k e^{Ck} Σ_τ e^{−min(c, c_b″)|τ|/a_j}, c_b″ ≈ c_b′/2 (a covering set has ≳ (Steiner length −
2k a_j)/a_j cells and Steiner length ≥ |τ|_min/2), provided Σ_S μ_j(S) e^{c|S|} converges (entropy μ^N against e^{−c_b′N}).
Proof: sum (a) over the bad sets S covering parts of τ, weight each by (b); bounded variables give |κ_k| ≤ (k−1)! C^k ‖X‖^k for the
crude terms (moment–cumulant formula). ∎
Scope (C/OPEN, review): D36's k-point identity needs E_V[∏_B κ_B(X|V)] with Y's as singleton blocks, so bad sets must be defined
jointly across blocks; the lemma covers one block only. ∂_ℓ Y_x = Cov_V(X_x, ∂_ℓ log K_j) gives Y quasi-local only in L¹(μ_j); finite
differences need sup or L^p tails (L¹ + L^∞ interpolation divides the rate by p, which goes to 0 for TILE's all-order cumulants), and
Y's non-locality sits on bad sets of V_j, which are inherited by the next step's fiber: Bałaban's inherited large-field structure.

## 3. Kernel scaling (C)
One step, a_j/a_{j−1} = 2, so a_j does not enter. Fiber Gaussian at small field: mass² ~ κ_j/β_j, ξ_fiber ~ (β_j/κ_j)^{1/2} fine
spacings, so uniform rate c needs κ_j ≳ c²β_j before any sheet appears. On a near-center V at distance d from a sheet orbit X62's
breaking is h ≈ κ_j d (linear in d is assumed; if the first order vanishes, h ~ κ_j d², GUESS), axis stiffness J_j ~ β_j, so
ξ_eff ~ (J_j/h)^{1/2} ≤ 1/c needs d ≳ c²J_j/κ_j; with κ_j = Cβ_j the radius ρ_j ≈ c²/C < ρ* for large C. Mismatch branch: OPEN.

## 4. The weight bound (b)
- j = 1 (C+): use enlarged cells (about 4⁴; the D37 staples leave the 2⁴ cell). V_p within 4ρ* of −1 forces, by the triangle inequality
  and X62 1(a), either some link with |V_ℓ − W_ℓ| ≥ ρ*/2 (mismatch) or W_p within 6ρ* of −1. Split mismatch links by |A_ℓ| ≥ 1/2
  (factor ≤ C(κ|A|)^{3/2}e^{−cκρ*²}, product over links given U: V) versus |A_ℓ| < 1/2 (needs its own fine large-field argument: C).
  W_p far from 1 forces, deterministically (Stokes on the enlarged cell), some fine plaquette in the cell with dist(U_p, 1) ≥ η₀;
  the chessboard estimate for the reflection-positive Wilson U-marginal bounds N such cells by q(β)^{N/c₀}, q(β) → 0, with no
  reflection property needed for the kernel's paths. Entropy μ^N; (b) holds at large β and κ. (#121's chessboard form not re-checked.)
- j ≥ 2 (OPEN): μ_j is not reflection positive in general; this is Bałaban's multi-step large-field suppression (our chain: one step,
  #93 e^{−βη²/576}, #126 at β ≥ 10^49.85, proved).
- Window steps (N/OPEN): see §0(iv). D36's placement of the last steps at the window rests on its in-model gap/6 number, GUESS for SU(2).
  For uniform clustering off bad sets at β ≈ 2.5 no method is known; single-link methods stop near β* ≈ 0.10 for the full theory (B61),
  cited only by analogy for the pinned fiber (C).

## 5. Falsifiers and next step
- U(1) (X62 §3): no axis; R3′ must reduce to R3 there (consistent).
- Fixed-κ at large β: compare a planted near-center sheet against the NO-SHEET baseline ξ_fiber ~ (β/κ)^{1/2}; only an excess over
  the baseline that grows as (β/κd)^{1/2} supports §3 (Lane D's planted test is the place; not run here).
- Next: (1) the mismatch branch of §3 (κ-set stiffness); (2) a TILE check of whether k!·C^k cumulant growth is fatal for D36's R4;
  (3) a measurement at β 2.5 of coarse negative-plaquette percolation (rarity of linking bad sets), Lane D territory.
