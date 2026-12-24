# B11a: SS-M_θ (θ = 0.27). Its exact logical status, the tools that bound correlations from above, and a class no-go (Lane B, Dec 23)

## 1. Logic (V)
- Chain: SS-M_θ at every flow weight, plus a base, gives m(ρ_β) >= θ^{n(β)} m_base, i.e. (A_c) with c = 4 ln(1/θ) = 5.24. (V)
- Single step versus (A_c). (A_c) for Wilson starts does NOT imply one step. A step compares m(ρ) with m(Mρ) for a non-Wilson ρ,
  and needs an upper bound on m(Mρ) and a lower bound on m(ρ). (A_c) supplies neither.
- The converse holds only in product form: Π_k (step ratios) <= C e^{5.24β} IS (A_c). So the per-step form is strictly stronger
  than (A_c) as a statement, and only a sufficient local condition for it.
- Can one step at fixed β be proved without a mass at that β? No, structurally.
  - Given m(Mρ) > 0 (the inductive input), SS-M_θ at ρ asserts m(ρ) >= θ m(Mρ) > 0, a lattice gap at ρ. So every proof of one
    step is a proof of a gap at ρ conditional on a gap at Mρ: a gap-transfer theorem.
  - Its only free ingredient is the RP upper bound m(Mρ) <= R_{Mρ}(t) (B8). The lower bound on m(ρ) is the content.
  - It is weaker than "the gap", since it is conditional and quantitative per step. But the conditional part is exactly where
    route W needs H3 (B10). Agrees with main's M22: in differential form it is d log ξ_true/dβ <= c_MK + slack, the gap's
    scaling. The slack (c up to 5.24 instead of 2.77) relaxes the constant, not the type of statement.

## 2. Correlation-upper-bound tools that could use the slack, and where nonabelian input would have to enter
(a) FM + perturbative comparison of the exact coarse action with Mρ. Needs m_V >= 0.54 m(Mρ).
    - Fails in counterexample B for a reason that is instructive. The exact coarse 3D U(1) action IS close to Mρ in sup norm:
      both are near-Villain at β/2, differing by compactness terms of size e^{-c'β}. But the mass depends on those terms
      like the square root of the monopole fugacity, so a small δS gives an unbounded mass ratio.
    - So any perturbative comparison needs mass STABILITY under small δS: |log m(ρ) - log m(ρ')| <= C||δS||. That fails exactly
      when the mass is nonperturbatively small.
    - Nonabelian input would have to be that the SU(2) mass is O(Λ) and stable, which is H3.
(b) Dobrushin-Shlosman comparison between the exact coarse theory and Mρ.
    - Needs Mρ to be DS-certifiable (only at strong coupling, the B9 ceiling β ≈ 0.25-0.3), and the two specifications to be close.
    - They are not close even at strong coupling: the exact coarse plaquette coefficient is ~u^4, MK's is 256u^4.
    - It can only push the base, not cross the wall. Group-blind, so not excluded by B, but confined to strong coupling.
(c) Lossy multiscale polymer / random-walk bounds (a constant loss per RG step).
    - At intermediate coupling the slack buys constants, not convergence: activities are O(1) per block at β ≈ 1-2.5.
    - Any version whose per-step estimate is group-blind and dimension-agnostic proves 3D U(1) ξ <= C β^p. That contradicts
      Polyakov / Göpfert-Mack's e^{cβ}, so it is false by B.

## 3. Class no-go (V as logic, C for B's inputs)
Let 𝒜 be any argument that proves SS-M_θ (any θ > 0) at a weak-to-intermediate coupling using only properties that hold for
3D compact U(1) at weak coupling:
locality; reflection positivity; positive character coefficients; Haar compactness; FM (conditional fluctuation decay); MK
flow to strong coupling (H2); a strong-coupling base; small-field Gaussian structure; any finite number of MK/decimation steps
with constants independent of the group.
Then 𝒜 is wrong, because 3D U(1) has all of these and violates SS-M_θ for every θ > 0 (B10 B).
Consequences:
- A valid proof must use a property 3D U(1) lacks. The candidates are (i) d = 4 power counting with a dimensionless coupling, and
  (ii) asymptotic freedom with dimensional transmutation (mass generated where the running coupling is O(1), with no extra
  e^{-cβ} suppression).
- (ii) is H3. (i) alone is not enough either: 4D U(1) has 4D power counting and no gap. So the input must be (i) AND (ii) together,
  i.e. control of the running coupling through the crossover, which is the β ≈ 1 wall itself (Bałaban's multiscale continued to
  O(1) coupling).
- Scope: in d = 4 there is no H2-compatible abelian counterexample (4D abelian MK flows have fixed lines or first-order
  transitions; main M22). So a d = 4-specific group-blind tool is not excluded by B. It would have to be a d = 4-only argument
  that never mentions the group and still separates SU(2) from 4D U(1). That is consistent only if it uses H2 essentially,
  since 4D U(1) at weak coupling fails H2. That makes it a theorem of the form "MK flows to strong coupling ⇒ the true theory
  is gapped", which B refutes in d = 3. Any such 4D argument must therefore use d = 4 in an essential, non-formal way.
Result: route W's step SS-M_θ is the gap transfer through the crossover. No tool class on the board can prove it. This agrees
with M22's closure and makes the reason group-theoretic and dimension-precise.
