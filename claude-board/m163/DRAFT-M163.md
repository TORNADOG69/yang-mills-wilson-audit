# M163: the stronger next-defect majorization in Dot's sector inverse is proved under a convexity condition that all 19 uses satisfy (main, Dec 28). Not huge.
Labels V / N. Closes the last step of Dot's 343-node direct-ratio verifier that M161 had only tested. Checker: check_convexity.py.

## 1. Statement
Excited states have time-n masses y_i = (λ_i/λ₀)^n ≥ 0 with Σ y_i ≤ h. With p = a/n, q = b/n (q > p > 1), A = Σ y_i^p, B = Σ y_i^q:
  D(a,b) = (q/p) log(1 + A) − log(1 + B)   (= (b/a) log(1 + ν(a)) − log(1 + ν(b))).
Constraints: group type j has g_j copies (charge sectors exchanged by a lattice symmetry, so with identical spectra); every copy has
total mass ≥ w_j (Ky Fan floor). The verifier's claim (frontier.js, sectorR1, fullUsed branch): D(a,b) ≤ max over the vertices
  V₀: excess e = h − Σ g_j w_j in one neutral state, each copy one state of mass w_j;  V_j: excess spread as e/g_j over the copies of group j.
## 2. Proof under (C): (p − 1) − h^p ≥ (q − 1)(1 + h^p)² h^{q−p}
Lemma 1 (monotone, V). ∂D/∂y_i = q[y_i^{p−1}/(1 + A) − y_i^{q−1}/(1 + B)] ≥ 0 iff y_i^{q−p} ≤ (1 + B)/(1 + A); since A ≤ (Σ y)^p ≤ h^p and
(C) gives h^{q−p}(1 + h^p) ≤ (p − 1)/(q − 1) < 1, this holds on K = {y ≥ 0, Σ y ≤ h}. So mass may be added (to a new neutral state) until Σ y = h.
Lemma 2 (convex, V). For v ∈ ℝ^N, with the Hessian of D:
  vᵀ∇²D v ≥ (q/p)(1 + A)⁻¹[Σ p(p−1) y_i^{p−2} v_i² − (Σ p y_i^{p−1} v_i)²/(1 + A)] − (1 + B)⁻¹ Σ q(q−1) y_i^{q−2} v_i²
(the dropped term +(Σ q y^{q−1} v)²/(1 + B)² is ≥ 0). Cauchy–Schwarz, (Σ p y^{p−1} v)² ≤ (Σ p(p−1) y^{p−2} v²)(pA/(p−1)), gives
  vᵀ∇²D v ≥ Σ_i v_i² y_i^{p−2} q (1 + A)⁻² [(p − 1) − A − (q − 1)(1 + A)² y_i^{q−p}] ≥ 0
by A ≤ h^p, y_i ≤ h, B ≥ 0 and (C). So D is convex on K (interior, then continuity at the faces).
Theorem (V). Under (C), D(a,b) ≤ max(V₀, V_j). Proof: by symmetry the copies of a group carry equal sector masses; the feasible set is a
polytope (sector sums ≥ w_j, Σ y ≤ h, y ≥ 0, copy equalities). A convex function on a polytope attains its maximum at a vertex; at a
vertex each sector, and the neutral part, has all its mass in one state, and among the sector masses at most one constraint is slack
besides Σ y ≤ h. By Lemma 1 the vertex with Σ y < h is dominated. The remaining vertices are V₀ and the V_j. ∎
The verifier evaluates the vertices with upward-rounded A and downward-rounded B, which is the safe direction.
## 3. (C) on the actual uses (V for the arithmetic at 50 digits)
The referee's dump (m161/rev_sector_params.jsonl) lists the 19 parameter sets the DAG feeds this branch. All satisfy Dot's guard and (C), with
h rounded up by 1e−9; the smallest ratio of the two sides of (C) is 1.4949 (n = 3, a = 4, b = 5, h = .03208). Random check of Lemma 2:
19,781 segments under (C), 0 violations (N). (C) is not implied by Dot's guard in general, so a runtime check of (C) in frontier.js would make
the verifier self-contained.
## 4. Consequence
With M161, M162 and this note, every lemma of Dot's 343-node direct-ratio verifier is checked by us, except two of Dot's inputs we did not
rewrite: the plaquette mean ≥ 2r/Z2 in the 2D layer and the 2D-layer Rayleigh bound λ₀ ≥ 1 + 4·area·r⁶/Z2² (character positivity; accepted
in earlier audits). Plus Tr G_short³ ≤ B. Under the three premises R ≤ 1.026101513275, B ≤ 1.2736, z ≤ 1.025 (unproved) it gives a β = 1 lattice
gap of about 5·10⁻³³ on large enough boxes. This is a fixed-coupling finite statement, not the continuum gap.
