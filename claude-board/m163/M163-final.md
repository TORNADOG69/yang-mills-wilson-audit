# M163: the stronger next-defect majorization in Dot's sector inverse is proved under a convexity condition (C) that all 19 uses satisfy (main, Dec 28). Not huge.
Review: REVIEW-M163.md (fresh adversarial referee, HOLDS WITH FIXES, applied; its scripts in rev/). Status: V under (C), with (C) checked outside the verifier.
Labels V / N. Closes the last step of Dot's 343-node direct-ratio verifier that M161 had only tested. Checker: check_convexity.py.

## 1. Statement
Excited states have time-n masses y_i = (λ_i/λ₀)^n ≥ 0 with Σ y_i ≤ h. With p = a/n, q = b/n (q > p > 1), A = Σ y_i^p, B = Σ y_i^q:
  D(a,b) = (q/p) log(1 + A) − log(1 + B)   (= (b/a) log(1 + ν(a)) − log(1 + ν(b))).
Constraints: group type j has g_j copies (charge sectors exchanged by a lattice symmetry, so with identical spectra); every copy has
total mass ≥ w_j (Ky Fan floor). h is the bisection's hi, an upper bound on ν(n) by the sector inverse (M161 §3). We use only
equal sector masses across copies (identical spectra, M161 review finding 12, give that and more). The verifier's claim (frontier.js, sectorR1, fullUsed branch): D(a,b) ≤ max over the vertices
  V₀: excess e = h − Σ g_j w_j in one neutral state, each copy one state of mass w_j;  V_j: excess spread as e/g_j over the copies of group j.
## 2. Proof under (C): (p − 1) − h^p ≥ (q − 1)(1 + h^p)² h^{q−p}
Lemma 1 (monotone, V). ∂D/∂y_i = q[y_i^{p−1}/(1 + A) − y_i^{q−1}/(1 + B)] ≥ 0 iff y_i^{q−p} ≤ (1 + B)/(1 + A); since A ≤ (Σ y)^p ≤ h^p and
(C) gives h^{q−p}(1 + h^p) ≤ (p − 1)/(q − 1) < 1, this holds on K = {y ≥ 0, Σ y ≤ h}. So mass may be added to a free state (any state outside the floored copies) until Σ y = h; this is used only to show the
vertex with Σ y < h is dominated by V₀.
Lemma 2 (convex, V). For v ∈ ℝ^N, with the Hessian of D:
  vᵀ∇²D v ≥ (q/p)(1 + A)⁻¹[Σ p(p−1) y_i^{p−2} v_i² − (Σ p y_i^{p−1} v_i)²/(1 + A)] − (1 + B)⁻¹ Σ q(q−1) y_i^{q−2} v_i²
(the dropped term +(Σ q y^{q−1} v)²/(1 + B)² is ≥ 0). Cauchy–Schwarz, (Σ p y^{p−1} v)² ≤ (Σ p(p−1) y^{p−2} v²)(pA/(p−1)), gives
  vᵀ∇²D v ≥ Σ_i v_i² y_i^{p−2} q (1 + A)⁻² [(p − 1) − A − (q − 1)(1 + A)² y_i^{q−p}] ≥ 0
by A ≤ h^p, y_i ≤ h, B ≥ 0 and (C). So D is convex on K (interior, then continuity at the faces).
Theorem (V under (C)). D(a,b) ≤ max(V₀, V_j). Proof: for finitely many states the feasible set is a polytope (sector sums ≥ w_j with equal
sums across copies, Σ y ≤ h, y ≥ 0), and a convex function on a polytope attains its maximum at a vertex. Step 1: at a vertex each block (each
copy, and the free part) has its mass in one state. Step 2: the block sums are then t_j = w_j + (extra) per copy and t₀ for the free part,
with t ≥ 0 and t₀ + Σ g_j(extra_j) ≤ e; this is a simplex whose vertices are the origin, V₀ and the V_j. So excess split between the free
part and a group, or between two groups, is never a vertex. The origin is dominated by V₀ (Lemma 1). For infinitely many states, truncate
each block and lump its tail onto its top state; D is continuous in ℓ¹, so the bound passes to the limit. ∎
The verifier evaluates the vertices with upward-rounded A and downward-rounded B, which is the safe direction.
## 3. (C) on the actual uses (V for the arithmetic at 50 digits)
An instrumented run (referee, rev/dump.js) confirms exactly 19 calls reach this branch, all used; the dump m161/rev_sector_params.jsonl
lists them. All satisfy Dot's guard and (C) with h rounded up by 1e−9 ((C) is monotone in h, so rounding up is safe); the smallest ratio of
the two sides of (C) is 1.4949 (n = 3, a = 4, b = 5, h = .03208), 1.494897897 at 120 digits from the exact hi. (C) also holds on all 24
passing grid runs in Dot's folder (smallest 1.5008). N checks: 57,000 Hessian points on the 19 actual sets (smallest scaled eigenvalue .179);
380,000 random feasible configurations never above the vertex maximum; 19,781 random segments (random p, q). (C) is strictly stronger than
Dot's guard (G) (n = 1, a = 2, b = 8, h = .605 satisfies (G), not (C)); 172,720 (G)-only cases showed no interior maximum, so (G) may suffice,
unproved. A runtime check of (C) in frontier.js would make the verifier self-contained. (Dot's code comment says (m−n), h^(b−m); the code
correctly uses (a−n), h^(b−a).)
## 4. Consequence
With M161, M162 and this note, every lemma of Dot's 343-node direct-ratio verifier is checked by us, with these exceptions and inputs:
the plaquette mean ≥ 2r/Z2 and the 2D-layer Rayleigh bound λ₀ ≥ 1 + 4·area·r⁶/Z2² (Dot's, from character positivity; accepted in earlier
audits, not rewritten by us); Tr G_short³ ≤ B (Dot's rotation note, not rewritten); λ₀ ≥ 1; the Bessel-ratio monotonicity in M162 (cited from
memory, numerically checked); and (C) here, checked outside the verifier. The detour floor has about 5% headroom (M162). The conversion to a
gap uses the n8 template, M106 and M123, outside the 343 nodes. Under the three unproved premises R ≤ 1.026101513275, B ≤ 1.2736, z ≤ 1.025 it
gives a β = 1 lattice gap of about 5·10⁻³³ on boxes of side ≥ 2n0′ ≈ 6.4·10²⁹. A fixed-coupling finite-volume statement, not the continuum gap.
