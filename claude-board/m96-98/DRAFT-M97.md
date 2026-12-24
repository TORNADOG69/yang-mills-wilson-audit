# M97 DRAFT: the shortest set of unproved statements that still gives the full gap

Goal: a set Σ of statements, as small as we can make it, with (i) Σ ⇒ Theorem G (registered shear target, ordered limits mesh → 0 then
period → ∞, volume = period) AND the continuum neutral transfer gap, (ii) Arrow 7′ and Arrow 8 handled inside Σ, (iii) no member that is
the continuum gap or the target again, and (iv) each member escaping every closed route of M96. Labels: V proved here, C argued, OPEN.

## The set (three statements and one parameter)
Fix a coupling g* > 0 (the hand-over coupling) and a physical block length l_B, related by the asymptotic-freedom tuning.

Σ1 (UV, perturbative, uniform in a). For the AF-tuned bare coupling, Bałaban's k-step RG from spacing a to l_B produces, on every torus of
   period P ≥ P₀ (in units of l_B) and in infinite volume, an effective measure μ_{a,P} on the lattice of spacing l_B and a pull-back map for
   gauge-invariant fine observables, such that
   (1a) μ_{a,P} lies in a class 𝒜(g*, ε*) defined in Σ3, uniformly in a ≤ a₀ and P;
   (1b) every fine local gauge-invariant observable A is represented as A ↦ A_B + R_A with A_B local at scale l_B and R_A a sum of polymers
        decaying at the Bałaban rate of the scale they live at (Lemma O style, complex sources), with constants that may depend on A and a.
   Content: Bałaban's conditional Theorem 1 + Lemma TRAJ's inputs (T-a), (T-b), (T-0) (Dot's Q1–Q8) + checklist B4, B6 + the history
   resummation into one marginal density (M57). Status: B-pub-COND plus OPEN read-off; provable only for g* ≤ g_Bał (tiny).

Σ2 (the nonperturbative core, ONE coupling, finite lattice). Every μ ∈ 𝒜(g*, ε*) on ℤ⁴ (spacing 1 = l_B) and on every torus of side ≥ P₀ is
   completely analytic in the Dobrushin–Shlosman sense, uniformly over the class and over boundary conditions (periodic included): there are
   m_B > 0, C, R such that for all boxes Λ, all boundary data, and local gauge-invariant F, G with supports at distance d,
        |Cov_{μ,Λ}(F, G)| ≤ C ‖F‖ ‖G‖ min(|supp F|, |supp G|) e^{−m_B d},
   and the infinite-volume state is unique. Status: OPEN. This is the only member that is false for weak-coupling U(1) and O(2).

Σ3 (acceptance class). 𝒜(g*, ε*) = measures e^{−(1/g²)S_W − E} with g ≤ g* in a band fixed by Lemma TRAJ, E a sum of gauge-invariant polymers
   (small-field polymers analytic in Bałaban's strips, large-field regions with frozen insertions and cost ≥ e^{−κ/g²} per block) of norm ≤ ε*,
   chosen so that (1a) holds. Σ3 is the statement that Σ1's actual output, history-resummed, has this form: M83's acceptance class (OPEN).
   Σ3 is a definition plus a check against Bałaban's output; it carries no dynamics.

## Σ ⇒ G and the gap (V given Σ, standard steps; C where marked)
1. Fine gap at each a. By Σ2 on tori and in infinite volume, uniformly in boundary data, and Σ1's pull-back (1b) with polymer locality,
   |Cov_{a,P}(A, τ_t B)| ≤ C_{A,B,a} e^{−m t} with m = m_B/l_B − δ(g*) (δ from polymer tails), uniformly in P ≥ P₀ and in a (C: the polymer
   bookkeeping for (1b) with large-field regions is Bałaban's, not re-derived).
   Spectral step (V): if ⟨ψ_A, e^{−tH}ψ_A⟩ ≤ C e^{−mt} then the spectral measure of ψ_A gives ∫_{[0,m−ε)} dμ_A ≤ C e^{−εt} → 0; the vectors ψ_A
   of local observables are dense in Ω^⊥, so spec(H_a) ∖ {0} ⊂ [m, ∞), uniformly in a. Uniqueness (Σ2) gives a unique vacuum.
2. Period → ∞ without extraction (Arrow 8). The torus and infinite-volume states differ by ≤ C e^{−m(P − n)} on observables at time
   separation n, uniformly in a (Σ2 on tori, DS uniqueness). So lim_P lim_a G_{a,P}(n) equals every subsequential mesh limit of G_{a,∞}(n):
   (c1′) of M91 holds, which is the extraction-free form (M87, M91). Mesh limits exist along subsequences by Σ1's UV bounds (compactness;
   existence of the full limit is not needed because the target is an inequality closed under limits).
3. Target. Every subsequential limit G(n) = ∫_{[m,∞)} e^{−En} dν(E) with ν ≥ 0 (RP of the limit, OS reconstruction in the time direction only),
   so G(n + b) ≤ e^{−mb} G(n): q = e^{−mb} < 1 in physical units (M44's argument, V). No source normalization (W), (RTC), (CR-T) is needed:
   the target is a ratio and the gap is proved directly, not read off the target.
4. Arrow 7′. Σ2's uniqueness gives one infinite-volume state, so the Gelfand spectrum of the ground-compression algebra (M90) is one point and
   inf over phases of Δ = Δ > 0. The gap is uniform over #64's characters because the bound in Σ2 is uniform over boundary data.
5. Continuum gap. The limit Schwinger functions of smeared local observables decay at rate ≥ m in the time direction; by step 1's spectral
   argument the OS Hamiltonian has spec ∖ {0} ⊂ [m, ∞) on the closure of those vectors. This is the continuum neutral transfer gap; Lorentz
   restoration and the Wightman axioms are NOT included (out of scope, stated).

## What was removed, and why
- (H) / (H_min): not removed but made precise: Σ2 is X29's (H_min) at one coupling in DS form (it implies (H_min), and modulo abelian-blind
  pieces (H_min) ⇔ gap, X29). By R7 + X29 any complete set must contain one item of this strength; Σ2 is that item in its FINITE,
  single-coupling form. It is not the continuum gap: it involves no a → 0 and no period limit, and a DS-type finite-box condition can certify it.
  M96 row 22 calls (H*′) "the fixed-cutoff lattice gap plus robustness" and lists it as a restatement. M97 keeps it on purpose: it is the
  unavoidable nonabelian item, and only its single-coupling form is checkable.
- (W), (RTC), (CR-T), (STD): needed only for the converse Arrow 7 (target ⇒ physical gap). Step 3 goes the other way.
- (A8a), (A8b), (U∞), (c1′): consequences of Σ2's uniformity on tori (step 2).
- 7′: consequence of Σ2's uniqueness (step 4).
- REG (κ = 1 thermal term, Δ_sel < 2m): not needed for the target at fixed n after period → ∞; needed only for statements at n ~ P.
- (P) pull-back, (SCM-s), (SCMsf), D1–D3: inside Σ1 at weak coupling (B26/B26′, C given the chain) once the hand-over is at g*; (SCM-s) in the
  window is needed only if the hand-over is in the window.
- Steps 2, 3 (small box, fixed-box device), Step 6 (strong side): off the path. Dot's surface sums are one possible way to prove Σ2 at β ≲ 1.

## Which closed obstruction each member escapes (M96 rows)
- Σ1: rows 6, 7 (no comparison with an explicit coarse map: Bałaban's effective action is exact, with controlled remainders); row 10 (Σ1
  claims only (T)(U) at weak coupling, which Bałaban supplies); row 17 (no O(1)-coupling step); row 3/11/31 (Σ1 is true for U(1) too, and it
  claims no gap, so a U(1) counterexample to Σ1 alone cannot exist and is not needed).
- Σ2: class (a) (false for weak-coupling U(1) Villain and O(2): both have algebraic decay, so neither is completely analytic); row 29 (a
  statement on the coarse ACTION's measure, not a fiber property); row 31 (quantitative, not structural); row 11 (a DS-type all-boundary
  mixing hypothesis is not a small-box GAP, and free Maxwell fails it); row 12 (sees the neutral sector directly); rows 1, 2, 9 (equilibrium,
  not dynamics, Poincaré or variational); row 27 (uniformity comes from Gibbs uniqueness, not from (K) + (M)); row 28 (period-uniform decay is
  exactly what M91 says gives (c1′)). It does NOT escape row 18 by itself: link-metric DS stalls at β ≈ 0.3 and single-site DS fails at
  β₃ = 3; a proof needs a gauge-quotient or gauge-fixed block metric at physical block size. That is M98's question.
- Σ3: row 23 (X7: Dot's neighbourhoods accept no RG output) is escaped by DEFINING the class from the output; the price is that Σ2 must
  then be proved for a class containing large-field regions with frozen insertions.

## A shorter set, from M98 (Dot's seed is block-map invariant)
M98 shows (V) that Dot's purity defect z(n) is the same number for the fine lattice and for any exact block marginal, at the same physical
torus shape, and that the seed criterion needs only the partition functions. So Σ2 + Σ3 can be replaced by ONE statement with no acceptance
class and no pull-back:
Σ2′ (seed, uniform in a). There is a physical length L such that for every mesh a ≤ a₀ of the registered sequence, with n₀(a) = L/a,
   z_a(n₀) := max_i [2 log Z_a(shape axis i = n₀, others 2n₀) − log Z_a(all sides 2n₀)] ≤ 0.022.
Dot's theorem (V; core steps checked in M60, rational majorants by Dot's checker) then gives, for every a, a transfer gap ≥ log(500/473)/L
≈ 0.055/L in physical units on every periodic slice with sides ≥ 2n₀, and a nondegenerate ground state. Steps 1–5 above go through with
m = 0.055/L (step 1's spectral argument is not even needed: the gap is spectral already). Σ1 is then needed only for the existence of mesh
limits and their nontriviality (UV stability), not for any decay.
So the shortest complete set on the board is {Σ1 (UV stability only), Σ2′}. Σ2′ is a countable family of finite inequalities, each between
partition functions of two finite tori; it fails for free Maxwell at every size (M98: z → 1.94) and for the SU(2) ⊗ U(1) product, so it
escapes class (a); it is not a small-box GAP (row 11); it gives 7′ (nondegenerate vacuum) and Arrow 8 (volume-uniform) directly.
What Σ2′ is, plainly: by D19's thermodynamic reading (C), z ≈ 2(V_s/T)p(T) at T = 1/L on an aspect-2 torus, so Σ2′ says the finite-volume
thermal excess at temperature ≈ √σ/4.2 is below ≈ 1e−2 uniformly in the cutoff. With a gap and a density-of-states bound this holds for L
large, and conversely it implies the gap. It is the gap in FINITE-BOX THERMAL FORM: equivalent to it modulo a density-of-states bound, as any
finite criterion that implies the gap must be. Its value is that each instance is a finite computation.

## The one real gap in Σ
Σ1 is provable (conditionally) only for g* ≤ g_Bał, deep at weak coupling (our constants: β ≳ 10^40). Σ2 is certifiable by finite-box
methods only where the DS box is affordable: a box of physical size ≈ 4/√σ is about 22 lattice units at β ≈ 2.5 (a√σ ≈ 0.18) and, under
asymptotic scaling, grows by a factor ≈ e^{(3π²/11)Δβ} ≈ e^{2.7Δβ} (times a power of β) per step Δβ toward weak coupling. Σ needs ONE g* for both. That is R7's (U) in its sharpest form: either
Σ1 with explicit constants down to β ≈ 2.5–3 (closed as an exact computation, row 17; certified approximate tensor RG not ruled out), or Σ2 at
weak coupling with a box exponentially large in β (needs an inductive, multi-scale DS, which is Σ1 again). No route on the board closes it.

In the seed form the same gap appears as uniformity in a: each z_a(L/a) is finite, but L/a → ∞. Reducing the family to finitely many checks
needs the blocked measures at a scale l_B with L/l_B small to converge as a → 0 in per-site sup norm with c(a) < η/(32 (L/l_B)⁴) (Dot §4
robustness), which is RG control at l_B√σ ~ 1, i.e. the crossover (M98).
