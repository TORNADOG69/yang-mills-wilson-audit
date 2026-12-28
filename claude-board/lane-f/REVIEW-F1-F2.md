# Hostile review of F1 and F2 (Lane F), Dec 28 2026 (fresh subagent; versions of 03:26 UTC Dec 28)

Overall. F2 Theorem 1, Theorem 2, Prop. E, Lemmas 1 and 2, Prop. 3(a): **HOLD** (small fixes). F2 Prop. 3(b) as evidence that the statement uses d = 4: **FAILS**
(proof of the restricted continuum statement is right; it says nothing about the lattice, where the constant field is NOT a minimiser). F2 §8's U(1) column: **FAILS** as a minimum for ℓ = 16, B ≥ .4 and ℓ = 12, B = .8.
F1 theorem (a), (b), consequences, 2D U(1) proposition: **HOLD** (small fixes). Referee code: f2/review/ (screen5.c, u1start.c, randbdy.c).

## F2, item by item
**§2 (Prop. E ⇒ Thm 1): HOLDS.** Checked: interior links of Q_r have all their plaquettes in Q_r; plaquettes of X_r lie in Q_r and not in Q_{r−1}; (rD)^{3/4} ≥ E/C₀ − 1 ≥ E/2C₀; Bernoulli in the right direction,
(1−t)^{−1/3} ≥ 1 + t/3, gives E(n/2)^{−1/3} ≥ c/6; the product Π(1 − 1/(C₂r)) ≤ C(m/n)^{1/C₂}. (ii) needs C₁ ≥ C₀ and C₂ ≥ 1 (say so).

**§3 (Prop. E ⇒ Thm 2): HOLDS.** s ≤ ½(f⁰+4η)² ≤ 2s⁰ + 16η² right; frozen X_r plaquettes appear on both sides of Z_r(β/2)/Z_r(β); (3.1) follows with a = 4S_min + 2Cr⁴L + τ; tower property over the outer
links plus union over r ≤ n right; the recursion for Y = S − CΔ is right (once Y ≤ 0 it stays so, S being monotone in r). τ ≤ 1 is never needed; drop it from the statement. n absorbed by e^{−c n⁴ log(2+β)} right.

**§4 Lemma 1: HOLDS.** (a) Needs one sentence: when consecutive rounded points coincide on both paths the ladder cell is trivial, and since the cells of R (nearest vertex) are convex, a segment has O(1) changes near p; otherwise the N = Kλ steps over
a short segment look like unbounded multiplicity. Cone count ✓. (b) c(u,v) depends only on (u,v), so a ladder cell j is trivial unless the points differ at j or j+1 ✓; slab count (N/j)² ✓; P(w_i = w) ≤ Cλ^{−3}
✓ (one of the weights is ≥ ½); small j actually contribute 0 (a lattice point x is at distance ½ from the discontinuity set of R), so the "count ≤ CN²" remark is unnecessary; total N³λ^{−3}/(1+|x−p|) ✓. (c) ✓, constant 8/3 ≤ 3 ✓.
HLS: kernel |x|^{−2} on Z³, ℓ² → ℓ⁶ ✓. Hölder ✓. Morrey exponent 1 − 3/6 ✓. Corner charts: {max_{i∈J} σ_i x_i = r} is a graph over Z⁴/Z(Σσ_i e_i) ✓, J to be taken from the faces met by the K-ball, not by B.

**§5: HOLDS WITH FIXES (wording/constants).**
- "up to replacing ρ by the dyadic number below it" is unnecessary: ρ(x) > 1 forces λ₀(x) ≥ ρ(x) > 1, so λ₀(x) ≥ 2 is a genuine scale, and monotonicity gives ρS(B(x,K₁ρ)) ≤ ε directly.
- The frame on B(x_i, 8ρ_i) needs 8ρ_i S(B(x_i, 8Kρ_i)) ≤ ε₀: state K₁ ≥ 8K and ε ≤ ε₀/8. Order of constants: K, K₁, K₂, then c₁ (with K₁c₁ inside a chart), then δ, ε = δ², none depending on δ before δ is chosen.
- ρ = 1 vertices: every x with ρ(x) < 8 is itself a centre (its ball of radius ρ/8 is one vertex), so bad vertices are always centres ✓. 1 < ρ < 2 is covered by λ₀ ≥ 2 ✓. ρ_i = 1 with the condition true: ordinary frame on B(x_i, 8) ✓. (5.1) covers both
  meanings of λ₀(y) = 1 since then 2λ₀ fails in either case ✓. Kolmogorov, |X_r|^{1/4} = Cr^{3/4} ✓.
- Lemma 2: P(|ψ| < t) ≤ t⁴ ✓, both cases ✓, bounded dependency independent of δ ✓, LLL ✓. Gauge bound and (5.2) ✓ (|A| ≤ (π/2)|1 − a^h|; ρ^{−1}Σδ² ≤ CρS ✓).
- **Overclaim:** the bold sentence "The only use of the group and the dimension: k > d − 1", and "for SU(2) in d = 5, 4 > 4 fails (instanton number of the slice)". See Prop. 3(b): k > d − 1 only removes a logarithm. If the v_i are simply averaged, |A| ≤ C/(ρ|ψ|) and P(|ψ| < t) ≤ t^k give
  E ρ|A|⁴ ≤ Cρ^{−3}(1 + log ρ) for k = 4 in ANY d; only k < 4 costs a power (k = 2: ρ^{−1}). So the threshold that matters is k ≥ 4 (no monopoles, π₂(G) = 0), not d = 4. HLS + Morrey in Lemma 1 are also uses of d = 4 (slice dimension 3).

**§6 (filling, small case): HOLDS.** Tangential traces of W are single-valued so P*W integrates over links and Stokes holds (flat form) ✓; dχ bound uses ρ Lipschitz and r − |x| ≤ ρ ✓; support in |x|_∞ ≥ r − ρ ≥ r/2 needs c₁ ≤ ½ ✓ (nothing happens at r/2); |(dA)_p| ≤ f_p + C max|A|²
holds up to |A| = π (trivial once max|A| ≥ c) ✓; at a^h(e) = −1 pick a branch with A_{−e} = −A_e. Undoing h with interior h = 1 is an exact lattice symmetry ✓. Small case: approximate cocycle → coboundary by a spanning tree of the nerve, error O(η) ✓; ρ₀^{−1}Σ|A|² + ρ₀Σ|A|⁴ + ρ₀Σf² ≤ Cη² ✓.
Add: for r < 1/c₁ the bound 1 + (rM)^{3/4} is trivial (S ≤ C), which §5 needs since c₁r < 1 there.

**Prop. 3(a): HOLDS.** Boundary flux 4c₀n, side plaquettes flat, ΔΦ = 2π·charge, charged cubes ≤ CS, Cauchy–Schwarz excess (1/64 + 49/192)/(1/4) = 1.083 on a fixed fraction ✓. State "n ≥ n₀(c₀)", and that squares carrying many |f| > κ plaquettes are discarded by Markov.

**Prop. 3(b): proof HOLDS in the restricted class; the claim FAILS as used.** "Absolute minimisers" is true only among connections smooth inside. The lattice theory of Theorem 1 has no such restriction, and there the constant field is not a minimiser once n√B ≫ log(1/B). Proof with F2's own tools:
on X_r (dimension 4) take ρ = cB^{−1/2} everywhere, the explicit frames of the constant field, and average over v_i: E J ≤ C n⁴ρ^{−3}(1 + log ρ), and §6 verbatim gives S ≤ C n⁴B^{3/2}(1 + log 1/B) ≪ B²n⁵. (Continuum meaning: instanton charge ends on codimension-5 points in a layer of
width B^{−1/2}, just as U(1)₄ flux may end on monopoles, but here the point costs only its layer.) Numerics (screen5.c, d = 5, B₁₂ = B₃₄ = B, constant along x₅, noise start; upper bounds on the minimum):

| ℓ | B | free action: constant / found | inner half: constant / found |
|---|---|---|---|
| 8 | .8 | 13316 / 10086 | 1213 / 72.7 |
| 10 | .4 | 11509 / 11214 | 1949 / 1506 |
| 12 | .4 | 30260 / 26824 | 1949 / 210 |
| 12 | .8 | 116261 / 59256 | 7490 / 20.3 |

(ℓ = 12, B = .2 and ℓ = 8, B ≤ .4: the constant field is recovered.) So SU(2)₅ screens too. What does change in d = 5 is power counting: the natural bound is S(Q_{n/2}) ≤ C n^{d−4} (up to logs); the literal bound "≤ C" fails already for abelian fields with B ~ n^{−2}, S ~ n, by scaling alone.
Consequences to correct: header of Prop. 3 ("both fail outside SU(2), d ≤ 4"), "So the statement uses SU(2) and d = 4, as M157's filter demands", §7 bullet 2 ("instanton current for SU(2)₅ carries exterior data inwards").
**Minimal repair:** keep (a) (U(1)₄ is really excluded). Restate (b) as "among smooth interiors", say that on the lattice it is false for large n√B, and say that Theorem 1 passes the U(1)₄ and Maxwell parts of M157's filter but does NOT distinguish SU(2)₅ except by power counting.

**§1/§7/§9 overclaims.**
- Title "forgets arbitrary exterior fields": §7 itself says it does not forget. Say "has bounded interior action for every exterior".
- "Before this the sup over exteriors had no bound": false, S(Q_n) ≤ Cn⁴ always. Say "no bound better than the trivial n⁴".
- "the worst case over exteriors is harmless": proved only as a bound S ≤ C(1 + n⁴L); for n ≫ (β/log β)^{1/4} it is the trivial-type bound n⁴ log β/β (a log worse than equilibrium), and nothing is said on differences between two exteriors, which is what DS-type criteria use.
- "Any asymptotically free SU(2) theory … shares the statement, also with conformal matter": not proved (the proof uses the one-plaquette Wilson weight; fermions give a nonlocal weight). Mark GUESS.
- §9's citations are consistent with what I remember; not re-read. Also relevant (from memory): Petrache–Rivière on the Yang–Mills Plateau problem in supercritical dimension, which allows exactly the point singularities of 3(b).

**§8 numerics: FAILS for U(1), HOLDS WITH FIXES for SU(2).**
- The U(1) column is a local minimum only (the noise start falls back to the constant field). Starting from free links = 1 (u1start.c): ℓ = 16, B = .4: free action 4026 < 4547, inner 44.6 instead of 409; B = .8: free 6485 < 17470, inner .63 instead of 1572; ℓ = 12, B = .8: free 2850 < 5285, inner 2.7 instead of 535. (These too are only upper bounds on the minimum.) So at B ≥ .4 U(1) screens as well (monopoles are affordable once Bn ≳ 3),
  and "(U(1): 4)" is wrong. The U(1)/SU(2) contrast is only legitimate for Bn ≲ 1–2 (B ≤ .2 here), consistent with Prop. 3(a), where c₀ is small. Fix the table and add this caveat.
- "total" contains the frozen boundary plaquettes, which are exactly ∝ 1 − cos B and are more than half of it at B = .8. Free action for ℓ = 16: 70.9, 234, 674, 1780, 4253, ratios 3.31, 2.88, 2.64, 2.39: it goes below 2^{3/2} (lattice saturation), so "falling towards 2.8" is an artefact.
- Self-dual row: inner 17.7 contradicts "stays below 5" unless that sentence is restricted to B₃₄ = 0.
- Prop. E passes: (free + boundary)/(1 + (rM)^{3/4}) is 2.0–4.5 for random and Haar-random boundaries, ℓ = 8, 12, 16, flat in ℓ at fixed roughness; inner action ≤ 2.8. No sign against exponent 3/4.

## F1, item by item
**(a) detectability lemma + locality: HOLDS.** ‖(1−P_b)P_k w‖ bounds ✓; κ² ✓; δ = 1/(1+Kκ²) ✓; Q^k has ≤ 2gk layers, support grows ≤ R per layer ✓; Chebyshev: 1/T_k((1+δ)/(1−δ)) ≤ 2e^{−2k√δ} ✓. Add: P_b maps gauge-invariant functions to gauge-invariant ones (needed since the hypothesis is only on those).

**(b) Langevin: HOLDS.** s‖∇_b u_b‖² ≤ d_b/2 uses that ‖∇_b e^{−τL_b}w‖ is nonincreasing (add); vector-valued contraction and [∇_b, L_k] = (∇_b∇_k S)·∇_k with S including β ✓; s = 1/β gives Σ‖∇_b Df‖² ≤ CβΣd_k and δ ≥ c/(1+βC_P) ✓. Same gauge-invariance remark for e^{−sL_k}.

**Transfer gap / physical-block corollary: HOLDS WITH FIXES.** Say that K must be uniform as P → ∞. m ≥ c/(ℓ√K) needs K ≥ c (true: a function living in O(1) blocks forces it, since E Var_b f ≤ Var f). "Maxwell has K ~ (L/ℓ)²": the lower bound K ≥ c(L/ℓ)² follows from the theorem; the upper one is not shown, label C.

**R1 bullet: wording.** "γ ~ β(am)² gives rate ~ am" is a conditional; the file's own proposition shows that γ ~ β(am)² fails in 2D U(1). Write "if".

**2D U(1) proposition: HOLDS.** β = 1/(e²a²) ✓; gap per step (L/a)·log(I₀/I₁) ≈ (L/a)/(2β) = a·e²L/2 ✓. F: jumps of 1[Q ≥ 1] only where some |f_p| = π, where ζ = 0 ✓; |∇F|² ≤ C on {max|f| ≥ π/2} ✓; P ≤ C a^{−2}√β e^{−β} (conditioning on Σf ∈ 2πZ costs a bounded factor at fixed e²·area) ✓; Var F ≥ c(e²·area) ✓. So C_P ≥ c a²e^{cβ} ≫ K/(βa²) ✓.
Say that c, C depend on e²·area.

**SU(2)₄ extrapolation: GUESS, weaker than written.** (aΛ)^{22/3} is the weight of a continuum instanton action 8π²/g². With the Wilson action, charge can change through lattice dislocations of smaller action s·8π²/g²; the rate is then (aΛ)^{22s/3 − 4}, and it is ≪ (aΛ)² only if s > 9/11 ≈ .82, which is not known here
(old SU(2) work reports low-action dislocations, from memory). So "would very likely prove something false" is not supported for SU(2)₄ Wilson: say "may". "Which is what a Polchinski/Bakry–Émery criterion delivers" is C.

## Fix list (must): F2 Prop. 3(b) + its consequences in §1, §5, §7; F2 §8 U(1) column and "total" reading; F2 §7 "no bound", "harmless", "any AF theory"; title. F1: "if" in the R1 bullet, dislocation caveat, uniformity in P. Everything else is a clarifying sentence.
