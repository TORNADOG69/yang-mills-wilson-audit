# Hostile review of F5 and F3 (Lane F), Dec 28 2026 (fresh subagent; versions of 03:47 and 03:50 UTC Dec 28)
Referee code and outputs: f5review/ (mem.c, inst.c, common.h, mem.txt, inst.txt, landau.txt; binaries were built in /tmp, the folder's mount is noexec).

**Overall.** F5 Lemma 1 HOLDS (and its log can be deleted outright). F5 (a) HOLDS as stated, for MOST cells. F5 (b) HOLDS WITH FIXES (one ε/ε² slip). F5 (c) HOLDS as a sketch. F5 title and §5 bullet 1 FAIL as worded (nothing is proved
for a fixed cell from above). F3 items 1, 2, 3, 4 HOLD WITH FIXES; item 5's reasoning and one of its identifications FAIL; item 6 is contradicted by its own normalisation at tree level; the word "reduced" in the verdict FAILS.

## F5
**Lemma 1: HOLDS.** Checked:
- Counts: E = 4(2n)(2n−1)³, V = (2n−1)⁴, E − V = (6n+1)(2n−1)³; horizontal interior links 6n(2n−1)³ = E − V − (2n−1)³ ✓. The forest (x − e₄, x) is V paths rooted in X_n; fixing it to 1 (upper bound) or to U⁰ (lower bound) uses only gauge transformations at interior vertices ✓.
- Chain: the vertical sides of p(ℓ) are forest links or lie in a side face ✓; a horizontal link at height h enters only the kept plaquettes at h and h + 1, so top-down integration is legitimate ✓; ∫e^{−κβs(UW)}dU ≤ C(κβ)^{−3/2} for every W ✓. No link sits at height n ✓.
- Lower bound: f_p ≤ f_p⁰ + 4η, s_p ≤ (1+λ)s_p⁰ + C_λη² (C_λ ~ 8(1+1/λ)), β·C_λη²·Cn⁴ = C_λ n⁴ ✓. Frozen plaquettes: bounded by 1 above, counted with s_p⁰ ≤ (1+λ)s_p⁰ below ✓. Powers cancel up to β^{(3/2)(2n−1)³} ✓. Jensen (1.1) ✓. Needs β ≥ 1 only.
- **The n³ log β term is unnecessary.** Integrate the (2n−1)³ top vertical links too: for v(x) = (x, x + e₄), x₄ = n − 1, keep the plaquette p′(x) with corners x − e₁, x, x + e₄, x − e₁ + e₄. Among kept plaquettes v(x) enters only p′(x) and p′(x + e₁). Integrate in decreasing x₁ (x₁ = n − 1 first; the chain ends on the frozen
  link at x₁ = −n), before the horizontal links: each gives C(κβ)^{−3/2}, uniformly in the horizontal link at height n − 1. Then do the horizontal links as in the text. Total exactly E − V factors, so
  **E_ξ[e^{(1−κ)βS(Q_n)}] ≤ exp((1+λ)βS_min + C_{κλ}n⁴)** for all n, β ≥ 1, ξ. So D = n⁴/β everywhere, F2's Theorem 2 holds with L replaced by 1/β, all "n ≤ log β" discussions disappear, and Z ≤ Cβ^{−N/2} on Q_2 needs no Remark.
  Check (mem.c, n = 2, flat exterior): βE S = 533.6, 526.0, 526.4, 526.3, 525.4 at β = 10, 10², 10³, 10⁴, 10⁵; equipartition (3/2)(E−V) = 526.5. n = 3: 3562.8, 3555.9 against 3562.5. No log.

**(1.2): HOLDS.** With κ = ½, λ = 1 on Q_r: S(Q_r) ≤ 4S_min + CD + τ off probability e^{−cβτ}; F2 §2(i) with 1 replaced by 1 + D + τ, τ = 1 + D; union ≤ n·e^{−c(β+n⁴)} absorbed ✓; exceptional event adds ≤ Cn⁴e^{−c(β+n⁴)} ✓. (D here and D_r in F2 are different things; rename.)

**(a): HOLDS, for most cells.** E βS(Q_{n/2}) ≤ C(β + n⁴) ≤ Cn⁴ ✓; averaging over cells ✓; the event {βS(X_2(x)) ≤ K} depends only on X_2(x), is measurable for the conditioning, and contains {βS(Q_2(x)) ≤ K} ✓. X_2(x) ≅ S³ is simply connected; tree gauge gives links within C(K/β)^{1/2} ✓. Links of Q_1(x) are all interior to Q_2(x), so a gauge-invariant
function of them depends on u alone, not on the boundary data or on the gauge used to flatten them ✓. Density lower bound with constants depending on K only, K universal ✓. ν common to all ξ ✓. So δ is independent of β, n, ξ, ξ′ ✓. The Remark is correct (small-S region coercive, rest ≤ e^{−cβ}) but redundant after the log-free lemma. The good cells depend on (ξ, ξ′): say so.
- **What (a) does not give: a fixed cell, e.g. the centre, at ANY depth.** The averaging cannot be localised. F2's recursion with depth-dependent noise gives only E βS(Q_2(0)) ≤ C min_{n₀≤n}(βn₀^{−α} + n₀^{4−α}) ≈ β^{1−α/4}, unbounded unless α ≥ 4 (α is only known > 0).

**(b): HOLDS WITH FIXES.** Boundary loop frozen, holonomy angle 4θ ✓; 2 sin 2θ ≥ 4θ(1 − 2θ²/3) ✓; S ≥ 8θ²(1−2θ²)(1+1/(2n))², constant field ≤ 8θ²(1+1/(2n))² ✓; near-minimality ⇒ Σ(f − f̄)² ≤ C(λ+θ²)θ² ✓; bad fraction ≤ C(λ+θ²) ✓ ((2n+1)²4n² plaquettes against (2n−1)⁴ cells: ratio bounded from n = 2 on ✓).
- **Error (§3, "Test event" and the sentence "≤ ε/4"):** averaged failure ε/4 gives, by Markov, only a fraction 1 − √ε/2 of cells with failure ≤ √ε/2, not 1 − ε and 1 − ε. Repair: require the averaged failure probabilities under ξ_θ and under ξ′ to be ≤ ε²/8 each.
- Order of constants, to be written: ε → λ′, θ (with C(λ′+θ²) ≤ ε²/16) → κ, λ → C_{κλ} → c′ ≤ c·ε²λ′/C_{κλ} → c_ε. The threshold on β depends on ε in the present version (n³ log β ≪ β); either shrink c_ε so that c_εβ^{1/4} < 2 below it, or use the log-free lemma, which removes the issue.
- Say "cells" = x with Q_1(x) ⊂ Q_n. n = 2 is fine.
- Check (mem.c, n = 2, θ = ¼): P(f_p ≥ b/2) under flux/flat = .974/.567 at β = 10³, 1.0000/.0002 at 10⁴, 1.0000/.0000 at 10⁵; the same at the centre.
- **Free corollary worth adding (lower bound at the centre).** Let ε be small (1/40, say; n ≥ 4). Some good x has Q_{m}(x) ⊂ Q_n with m = ⌊n/2⌋. The two laws at x are mixtures over the links on X_m(x), and TV is jointly convex, so for some pair of exteriors of Q_m(x) the CENTRE cell has TV ≥ 1 − ε. So for 2 ≤ m ≤ c_εβ^{1/4}/2 the supremum over exteriors at the centre is ≥ 1 − ε.

**(c): HOLDS as a sketch (C).** n⁴ + n³log β ≪ βc₀²n² for n ≤ cβ^{1/2}, c ≪ c₀ ✓; F2 §6′(a) must be used for near-minimisers (S ≤ (1+λ)S_min), with θ, c₀, λ small depending on ε: say so. The comparison under flat ξ′ needs log β/n ≪ βc₀²/n² ✓ (also gone without the log). Only a lower bound for U(1); enough for the separation.

**Is "exact order β^{1/4}" justified?** Yes in this sense only: for the average (most) cell, sup over pairs of exteriors, and the threshold TV ≤ 1 − δ with δ tiny. Not proved: (i) TV ≤ ½ (or any threshold not near 1) at depth Cβ^{1/4}; (ii) any upper bound for a prescribed cell. Repair the title: "at weak coupling a typical unit cell …", and "So β^{1/4} is the exact
order of the depth from which a typical cell stops being able to resolve every exterior with near certainty".

**§5: bullet 1 FAILS as worded, rest HOLDS.** "from that depth on a single cell passes a Doeblin condition" → "for any two exteriors at least 80% of the cells do; for a prescribed cell this is open". Criteria with a supremum over exteriors use a prescribed cell, so (a) does not feed them yet; the lower bound does, via the corollary above.
"any criterion with a supremum over exteriors … must have depth" → "any criterion asking TV ≤ 1 − ε for an interior cell uniformly in the exterior". Bullet 2: overlap e^{−Cm⁴} is right but not "the same argument" (tree gauge loses powers of m; use F2's frames and Prop. E's small case); label C. The scaling √β(m/n)² ✓. Bullet 3 ✓.

## F3
**1. HOLDS WITH FIXES.** F1's implication is V. "The inequality to aim at is" and "the flow must stop at ℓ" are recommendations, not V: (BP_ℓ) is sufficient, not shown necessary, and F1 itself calls it gap-strength. Say it here.

**2. HOLDS WITH FIXES; conclusion right, and stronger than claimed.** Continuum: Q(interior) ∈ CS([A]) + Z, so a unique minimiser continuous in t contradicts winding 1 ✓. Two gaps: (i) loss of uniqueness is compatible with loss of compactness (bubbling), (ii) on the lattice the group SU(2)^{vertices} is connected and simply connected, so 𝒜/𝒢 has no
such loop; only the smooth part (small plaquettes) has, and a minimiser may slip through a dislocation. Repair: replace the loop by an explicit exterior. For A = ½g^{−1}dg on S³ (g of degree 1) the inner half of the instanton and of the anti-instanton (in the other gauge) both fill it with charge ±½ and action exactly half an instanton; every filling has |Q| ≥ ½, so both are
absolute minimisers. Lattice (inst.c, 8⁴ box, exterior = instanton of size ρ): two stable minima of opposite charge, S = 11.654/10.831 at ρ = 4.8, 10.557/12.043 at ρ = 5.2, so they cross near ρ ≈ 5.0 at S ≈ 11.2, max s_p ≤ .004. At fixed box two distinct isolated minima of equal action give a positive barrier, hence gap ≤ e^{−cβ} (N; provable near the continuum limit).
Requires that no single block update connects the two (true if each block leaves part of the patch interior where they differ); state it. "Only statements about the core can be uniform" is not proved: say "core statements are not excluded by this".

**3. HOLDS WITH FIXES.** Bounds quoted correctly (with probability; L → 1/β now). Overclaim: "This is the large-field half of a scale step". F2 leaves S = O(1), i.e. βS ~ β, far above a small-field region (βS ≲ polylog); only the core at depth ratio (m/n)^α ≲ 1/β is small. Say "an a priori bound for the large-field half".

**4. HOLDS WITH FIXES.** Adjoint charge 2b, −2b + 2π²/s² ✓. (i) With Dirichlet walls in the 12-plane as well the trial mode goes negative only at b s² ≈ 12.0 (landau.txt), so all that is known is 7.2 < threshold ≤ 12.0; "≈ π²" ignores a 20% effect. (ii) "The interior field equals the exterior one" needs the constant field to be the GLOBAL minimiser; local stability does not give it. For
b s² ≤ 1 F5 (b) gives it up to O(θ²); beyond that it is N. (iii) It holds for this one mode; other boundary data decay by power laws. Title it "for the constant mode".

**5. FAILS as an argument; the bare conclusion survives for a simpler reason.**
- (i) **"g ~ 1, i.e. where typical flux reaches the threshold" is wrong by a factor ~ 16 in g.** In the file's own normalisation (weight β|F|²/2, β = 4/g²) hypercubic symmetry gives, at tree level, rms |F₁₂ averaged over a box of side s|·s² = (3/(2β))^{1/2} = .61 g. It equals π² at β ≈ .015, g ≈ 16. At β_eff ≈ 1 it is 1.2. So the Landau instability is not reached by typical fields at the crossover.
- (ii) "At most a factor 1 − O(g_j²)" has no derivation (sign and size of the one-loop term are not computed: write 1 + O(g_j²)) and is not flow- or geometry-independent: on a periodic spatial box the zero modes give a gap ~ g^{2/3}/s (Lüscher 1983, from memory; the tensor channel included), i.e. a factor 1 − O(g_j^{2/3}) per scale, whose product is not a power of the coupling.
- (iii) The bookkeeping proves too much. One factor per octave, even a fixed q < 1, gives q^J = (a/ℓ)^{log₂(1/q)}: a power of the length, never an exponential, at strong coupling as well. So the product over scales is not the quantity that decides whether a scale supplies a rate; the rate is (number of ℓ-blocks) × (gain per block) at one fixed physical ℓ.
- (iv) "So no choice of flow gets a rate" is a universal statement drawn from one mode and one heuristic; "The required input is (BP_ℓ)" should be "a sufficient input". Constant-flux response is also not Polchinski's quantity (Hessian lower bounds), nor the shear correlator.
Repair: keep "typical flux ≈ .6 g_j, hence far below the threshold, hence the F2 mechanism is idle at weak coupling" (C), add (iii) as the reason why iterating over scales cannot by itself give a rate, delete "i.e. where typical flux reaches the threshold in 4", and label the general conclusion GUESS.

**6. Label GUESS is right; the naive form is contradicted at tree level by (i) above.** Typical fluctuations reach b s² ~ π² only at β_eff ~ .015. F4 moreover sees loss at b s² = 8, below the classical threshold, so the thermal threshold is not π². Say "disfavoured", not only "inconclusive".

**Verdict paragraph: FAILS as worded.** Nothing in F3 derives a gap from a flow plus (BP_ℓ); F1 alone says (BP_ℓ) ⇒ gap. So the route is REPLACED by a gap-strength sufficient condition, not "reduced" to it. (BP_ℓ) is also not a one-scale statement: K must be uniform in a, volume and period, over all conditional exteriors. Not circular, but no progress is implied. "Weak-coupling scales
supply no rate" is the standard expectation (C/GUESS), not a result; I could not refute it in infinite volume. "F2 removes one real obstacle (arbitrary exteriors)" → "bounds the action for arbitrary exteriors".

## Fix list (must)
F5: ε → ε² in §3; title, "exact order" sentence and §5 bullet 1 (typical cell, threshold 1 − δ, not a prescribed cell); near-minimisers in (c). Recommended: log-free Lemma 1, centre-cell corollary.
F3: item 5 (i)–(iv), item 6 wording, "reduced" and "required" in 5 and the verdict; item 2's lattice loop; item 3 "large-field half"; item 4 global versus local and the threshold value; item 1 label.
