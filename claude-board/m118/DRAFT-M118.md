# M118: R3′ stated exactly, and what it buys (main, Dec 25; DRAFT for fresh adversarial review)
Inputs: D36 §1–4 (R1–R5, retention identities), X62 (center-sheet O(3) heuristic, reviewed), D28 (large-field density at the window),
chain #93/#126 (one-step large-field suppression), B61 (β* ≈ 0.10). Stays off X63 (abelian sheet, Lane C) and planted numerics (Lane D).
Labels V / C / N / GUESS / OPEN.

## 0. Result
(i) (V, elementary) R3′ = "uniform fiber clustering outside a LOCALIZED bad set, plus a Peierls weight bound on that set" implies the
    averaged two-point retention that D36 actually uses, at rate min(c, c_b)/a_j, and quasi-locality of the conditional means in L¹.
(ii) (C) X62's mechanism forces the bad set to be a neighbourhood of radius ρ_j ≳ J_j/(c² κ_j) of center-sheet orbits; it is a genuine
    large-field set (ρ_j small) only if the kernel strength scales with the coupling, κ_j ≥ C β_j.
(iii) (C/OPEN) The weight bound (b) holds at the FIRST step at large β by chessboard estimates for Wilson plus the kernel's product
    structure; for j ≥ 2 it is Bałaban's multi-step large-field bound (the known wall). At the last steps, which D36 places at the window
    independently of D37c's withdrawn scale, the bad set is not rare (D28: 0.92–0.99), so R3′ there is R3 on all V: no gain.
(iv) (C) For R4 (all cumulant orders, TILE) the bad part's trivial bound grows like k!·C^k against only exponential Peierls decay in the
    tree length; whether TILE tolerates this is the same open question as for the good part, not a new obstruction (OPEN check).
Net: R3′ removes X62's counterexample at the weak-coupling steps, conditionally on multi-step large-field control and κ_j ≳ β_j; the
obstruction at the last steps (uniform-over-V fiber clustering at O(1) coupling) is unchanged.

## 1. Statement
Fix the D37 kernel family K_j (soft averaging, strength κ_j, product over coarse links), scale-j coarse marginal μ_j, fiber law μ_{j,V}.
Insertions X_x: gauge-invariant, supported within a_j of x, |X_x| ≤ ‖X‖ (the registered P_q is bounded: plaquettes are). For a tree τ on
points x_1..x_k write |τ| for its length.
(R3′) For each j ≤ K there are ρ_j ∈ (0, ρ*) and, for each set of points, a measurable set B_j(x_1..x_k) of coarse fields such that
 (a) [good set] for V ∉ B_j(x_1..x_k): |κ_k(X_{x_1},…,X_{x_k} | V)| ≤ C_k ‖X‖^k Σ_τ e^{−c|τ|/a_j}, and the same for k = 2 with one
     insertion replaced by a kernel-derivative observable ∂_{V_ℓ} log K_j (for quasi-locality of conditional means, D36's Y_i);
 (b) [weight] μ_j(B_j(x_1..x_k)) ≤ C e^{−c_b min_τ |τ|/a_j};
 (c) [localization] B_j(x_1..x_k) ⊂ {V : some connected set of coarse plaquettes with dist(V_p, −1) ≤ 4ρ_j (mod coarse gauge) links
     the a_j-neighbourhoods of all x_i}.
ρ* is fixed so that dist(V_p, −1) ≤ 4ρ* forces dist(V_p, 1) ≥ π/2 (a large field by any criterion).

## 2. Lemma M118.1 (V)
(a) + (b) ⇒ |E_{μ_j} κ_k(X | V)| ≤ C_k ‖X‖^k [Σ_τ e^{−c|τ|/a_j} + C e^{−c_b min|τ|/a_j}].
Proof: split E over B_j and its complement; on B_j use |κ_k| ≤ C_k′ ‖X‖^k (bounded variables, Leonov–Shiryaev). ∎
Consequences: k = 2 gives the averaged fiber term of D36's identity E[X₁X₂] = E[Y₁Y₂] + E[Cov(X₁,X₂|V)] at rate min(c, c_b)/a_j; the
kernel-derivative form gives ‖∂_{V_ℓ} Y_x‖ ≤ C e^{−c d(ℓ,x)/a_j} off B_j(x, ℓ) and ≤ C on it, so Y_x is quasi-local in L¹(μ_j) with
tail ≤ C e^{−min(c,c_b) d/a_j}. NOTE: the sup over V in D36's R3 is stronger than retention's two-point identity needs; what the sup
was buying is locality of Y for the next step, and L¹ locality is what (a)+(b) give.

## 3. The size of the bad set (C, from X62's C-level stiffness)
X62: on a near-center coarse V at distance d from a center-sheet orbit the axis field n feels an explicit breaking h ≈ κ_j d, so
ξ_eff ≈ min(ξ_O(3)(J_j), (J_j/h)^{1/2}) (fine units), J_j ≈ β_j up to logs. Clustering at rate c/a_j outside B_j needs ξ_eff ≤ a_j/c at
every V ∉ B_j, i.e. ρ_j ≳ c² J_j/(κ_j a_j²) in the units where h is per fine site; in X62's per-site normalization (h, J per fine
site) the condition reads κ_j ρ_j ≳ c² J_j. For ρ_j < ρ* this needs κ_j ≳ c² β_j/ρ*: the kernel must sharpen with the coupling.
At fixed κ (D37 uses κ = 32) and β_j → ∞, ρ_j must exceed ρ* and B_j stops being a large-field set: (R3′) then cannot hold with (c).
(GUESS for which of Bałaban's kernel conventions meet κ_j ≳ β_j; to check.)

## 4. The weight bound (b)
- j = 1 (C+): V_p near −1 on a coarse plaquette forces either the normalized fine block holonomy W_p = ∏ A_ℓ/|A_ℓ| to be near −1 or
  |A_ℓ| small (fine large fields on that coarse cell), or a kernel mismatch |V_ℓ − W_ℓ| ≳ ρ* on one of its links (V: quaternion fact
  X62 1(a) and the triangle inequality). The mismatch part is a product over coarse links given U (V: the kernel is a product) with
  each factor ≤ C(κ|A|)^{3/2} e^{−cκ|A|ρ*²}; the fine part has a chessboard bound for Wilson (reflection positivity; block events on
  2^4 cells, as in #121) ≤ q(β)^{N/c₀} with q(β) → 0. A linking set has N ≥ min|τ|/a_j cells and entropy ≤ μ^N, so (b) holds with
  c_b > 0 once μ (q(β) + e^{−cκρ*²})^{1/c₀} < 1, i.e. at large β and κ. (Small-|A| cells need their own chessboard factor: C.)
- j ≥ 2 (OPEN): μ_j is the scale-j effective measure, not reflection positive in general (D36: coarse RP is neither available nor
  needed elsewhere). The bound is Bałaban's multi-step large-field suppression; our chain proves one step only (#93: e^{−βη²/576},
  #126 at β ≥ 10^49.85, proved).
- Window steps (N/C): D28's block large-field density 0.92–0.99 by the crude criterion means q ≈ 1; no Peierls bound, B_j is typical,
  and (R3′) reduces to R3 for all V at those steps. Also X62's J is O(1) there, so the mechanism itself is weak (GUESS: no failure),
  but no method gives uniform-over-V clustering at β ≈ 2.5: Dobrushin fails (interior fiber links are unpinned, single-link methods
  reach β* ≈ 0.10, B61).

## 5. R4 and TILE (C/OPEN)
On B_j the k-th fiber cumulant has only the trivial bound C_k′ ‖X‖^k with C_k′ ≲ k^k, while (b) decays like e^{−c_b k δ/a_j}
(tree length ≥ (k−1)δ). The good part's tree sum also carries Cayley's k^{k−2}. So R4 in the form "(εV_s)^{|B|/2} e^{−c|τ|/a_K}
uniform in n" is not delivered by either part without a factorial gain; whether TILE's n-sum needs that is a check on TILE, not on R3′.

## 6. Falsifiers and next step
- U(1) (X62 §3): no axis, so B_j can be empty; (R3′) must reduce to R3 there (consistent).
- Fixed-κ kernel at large β: §3 predicts (R3′) with (c) fails; a planted near-center sheet with distance d should show ξ_eff ∝ (β/κd)^{1/2}
  (Lane D's planted test, κ = 8 vs 32, is the place; not run here).
- Next (main or a lane): the TILE n-sum check of §5, and the kernel-scaling check of §3 against Bałaban's averaging operators.
