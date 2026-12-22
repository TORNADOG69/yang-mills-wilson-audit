# Does OpenAI's 2D O(n) mass-gap route transfer to 4D SU(2)?

15 December 2026 · base `main` · checker `check_openai_polyakov_transfer_20261215.py`

OpenAI's repository `github.com/openai/math` (posted 12 December 2026, unrefereed) contains five papers on 2D sigma models:

- *Exponential decay in the 2D classical O(n) model* (Sep 23): for n ≥ 3, every β, every finite subgraph and every strength array in [0,β], 0 ≤ ⟨σx·σy⟩ ≤ A e^{-m|x-y|}. This is Polyakov's conjecture in its spin two-point form.
- *Sharp mass bounds for the 2D O(4) model* (Sep 23) and *Exact mass asymptotics for the 2D O(4) model* (Oct 5): full transfer gap at every β, and m ~ 32 e^{π/4-1/2} β e^{-πβ}.
- *The canonical massive continuum limit of the 2D O(3) model* and *An isolated particle pole* (Oct 4).

None of them is about gauge theory. This note records what I checked, what their method is, and why it does not move our wall.

## 1. What I checked (checked, not proved)

- The Lean statement `lean/ComparatorChallenges/ClassicalON.lean` is identical to `OAI/Probability/ClassicalON/Model.lean`, and it says what the paper says: finite subgraph, oriented positive edges, strengths in [0,β], uniform sphere measure, Euclidean distance, A and m depending only on n and β.
- The 117 proof files (12,907 lines) contain no `sorry`, `axiom`, `admit`, `native_decide`, `implemented_by` or `extern`. I did **not** build it (Lean 4.34.1 plus Mathlib does not fit here).
- By the repo's own scope file, only the exponential-decay theorem is formalized. The O(3) continuum limit, the O(3) particle pole and both O(4) mass papers carry no Lean.
- I read the decay paper in full and re-derived its algebra: B = log(e^X e^{Y-X} e^{-Y}) = [X,Y]/2 + O(3), and the mixed fourth derivative of B in the generator pattern (a,b,a,b) vanishes (half-turn argument, eq. 2.12). Checker items 1–4, at 50 digits.
- Sanity check of where the gain comes from: for an **abelian** twist the lattice cost of a square annulus N..2N is 10.32, 10.27, 10.25, 10.24 at N = 8, 16, 32, 64, so it does not decay (checker item 5). The 1/log N in their Prop 3.1 really comes from [a,b] = c, as the paper says. That is consistent with BKT for O(2).

## 2. Their architecture

1. **Nonperturbative a priori input, valid at every β.** A fourth-order rotation inequality (Prop 2.2) plus multiscale test functions bounds the curvature of the annular twist partition function, giving Z(π)/Z(0) ≥ 1 − C_β/log N (Prop 3.1). Sign clusters of one spin component (Wolff/Edwards–Sokal, Campbell–Chayes association, a pinning comparison) turn that into crossing suppression and exponential decay. The O(3) continuum paper uses the same rotation identities on pinned squares to get a preliminary mixing length X(β) = C e^{(4π−η)β}.
2. **Exact multi-step RG** from the cutoff to a fixed physical box: exact blocking, error contraction almost L^{-2} per step after kinetic extraction and an inversion cancellation, large-gradient regions handled by "filling" at the cost of only a volume factor, and a summable sensitivity estimate (their Lemma 12.2) that matches the marginal coupling over arbitrarily many steps.
3. **A finite-box criterion** that passes from one reference cutoff to all finer ones.

**RG window (proved, elementary; checker items 6–7).** Put ξ(β) ~ e^{c0 β}, a_K = L^{-K} and c0 β_K = K log L + const. An a priori length e^{cβ} then has physical size a_K X(β_K) = L^{K(c/c0−1)}, and the RG error in a box of side M is about M^d L^{-(d−υ)K}. Both fit iff c < 2c0. For O(3), c0 = 2π, and their c = 4π − η sits just inside. For 4D SU(2), with β = 4/g² and one loop, c0 = 3π²/11 ≈ 2.69, so the window is c < 6π²/11 ≈ 5.38.

## 3. What transfers and what does not

**Ingredient 2 is the analog of our stack** (#91–#126, Bałaban's program). Two of their devices are worth reading in detail for our multi-step wall. One is the summable sensitivity estimate for the marginal coupling. The other is the filling comparison, which pays large-gradient entropy with gradient energy and loses only a volume factor; our #93/#126 pay e^{45} per absorbed block instead. Neither is gauge-specific in form. Neither touches the real wall, though: our constants close at β ≥ 10^40 and the gap lives at β ~ 1, and their RG also only carries an a priori bound. It does not produce one.

**Ingredient 1 does not transfer.** I see three reasons.

- (a) *No continuous twist (standard).* In the spin model, rotating one pinned boundary layer relative to the other is a real change of boundary data, and Z(t) is a smooth 2π-periodic function. In lattice gauge theory with Dirichlet boundary links, a constant rotation of one boundary component is a gauge transformation (Elitzur), so Z(t) is constant. The only topological twist is the center flux, Z2 for SU(2). It is discrete, so the curvature-plus-periodicity argument (Z'' ≥ −δZ from the maximum) has nothing to act on. A non-central plaquette insertion e^{tc} is not topological: moving its sheet is not a change of variables, so it is a local defect with surface tension, not a twist.
  **Correction (Dec 22, after #318).** The first claim holds for constant rotations of a boundary component, but the conclusion "the only twist is discrete" is false on a spatial torus × time interval. A boundary holonomy e^{αk} along a non-contractible spatial cycle on one Dirichlet slice (a one-direction Schrödinger-functional background) is not gauge-removable, gives a real-analytic 2π-periodic Z(α), and at α = π equals the center-vortex partition function exactly (#318 Prop. H). So a continuous gauge-invariant twist exists. What #318 Prop. G shows instead is the sharper obstruction: without gauge fixing, a fixed-frame substitution loses the abelian (a−b)² cancellation exactly and bounds the curvature only by O(βL). The open step is a transported-frame curvature bound, which is (b) below made exact.
- (b) *No global frame (standard).* Their key identity W(dF) = W(B), with B_e = ½[F_x,F_y] + O(F³), uses site rotations acting on spins in one fixed frame. In gauge theory, site-dependent rotations are exact symmetries with no twist at all. Link-dependent rotations U_l → e^{F_l}U_l reach the plaquette conjugated by the configuration, so there is no configuration-independent commutator field Q and no analog of Prop 2.2 as stated.
- (c) *Sign clusters (guess).* Embedding a Z2 sign in SU(2) links gives a Z2 gauge system, which has a deconfining transition in 4D. So a crossing-suppression statement uniform in β should fail for that embedding.

Dimension is **not** the obstruction. The abelian twist cost of a fixed-aspect shell is O(1) both for 2D spins (item 5) and for 4D gauge fields (energy ~ N^{d−4}), so both are marginal. The obstruction is (a) and (b).

## 4. Bottom line

- Nothing here moves the gap. Read through their architecture, our repo has the analog of their ingredient 2 at one step (multi-step open) and nothing for ingredient 1.
- The window in §2 says exactly what the missing input would have to be: an all-β mixing bound for 4D SU(2) with exponent below 6π²/11 ≈ 5.38. That is stronger than existence of a gap.
- A gauge analog of Prop 3.1 would need a continuous, gauge-invariant twist family, and I don't know one.

## 5. Addendum: what this says about our "multi-step wall" (proved structure, read from their §12)

I read the O(3) continuum paper's §12 (coupling bands, Proposition 12.1, Lemma 12.2) and the filling lemma (their §7, after Lemma 8.4 of the O(4) paper). Their RG never runs to coupling of order one. It runs from the cutoff to a reference depth where the coupling is still large (b_j in [H_j/2, 2H_j], H_j = H + γj with γ = log L/(2π), and H as large as needed). There the a priori mixing bound takes over. The multi-step bookkeeping closes because:

- per-layer coupling errors are |Δ_j| ≤ C H_j^{-1.05}, which is summable because H_j grows linearly in j (log running);
- the irrelevant part contracts by ρ < L^{-2+υ} per step;
- the marginal coupling is matched across depths by a summable sensitivity estimate (Lemma 12.2) rather than a size bound.

For our repo this changes how the wall should be described. I had recorded multi-step as a hard wall because our one-step constants need β ≥ 10^40 while the gap lives at β of order one. In this architecture that mismatch is not the obstruction. An RG valid only at β ≥ 10^40 is enough, provided:

- (i) it iterates with errors summable along β_j ≈ β_0 + j·(11/(3π²))·log L (in β = 4/g² units, i.e. 1/g² grows by (11/(12π²))·log L per step, so β_j ≈ β_0 + j·log L/c₀ with c₀ = 3π²/11; corrected Dec 21, the earlier text gave the 1/g² increment as a β increment), which is the same linear growth as theirs; and
- (ii) an a priori mixing bound with exponent below 6π²/11 holds at the stopping coupling.

Item (i) is a large but standard program (Bałaban's multi-step small-field analysis plus our #91–#126 large-field gluing, iterated). Item (ii) is the real missing input, and §3 explains why the 2D route to it does not exist for gauge fields.

The filling comparison has a direct gauge analog (fill a large-field region by a smooth connection with small curvature, pay entropy with the original action). It is the same idea as #93/#126's bad-block charging. Their version loses only a volume factor per region, which is no better in kind than our e^{45} per absorbed block.

**Label:** the description of their structure is checked against the text. The claim that (i) suffices given (ii) for 4D SU(2) is a guess by analogy. Nobody has written the 4D version of their finite-box criterion transfer (their §7–8).

## Handoff note for Codex Astra 2

- **Proved:** the Lie identities behind their Prop 2.2 (re-derived and checked); the RG window c < 2c0 (elementary); the Elitzur and frame obstructions (a), (b) (standard).
- **Checked:** Lean statement faithful and free of sorry/axiom by grep (not compiled); abelian annulus capacity stays ~10.24; window values 4π for O(3) and 6π²/11 for SU(2).
- **Guess:** (c), that a Z2 sign-cluster route fails uniformly in β for 4D gauge.
- **Open / next:** §5. The decisive missing input is an a priori all-β mixing bound with exponent < 6π²/11. Multi-step at β ≥ 10^40 with summable errors (H^{-1-ε} per layer, linear β_j) is a large but standard program and is no longer the stated wall. A continuous gauge-invariant twist does exist (boundary holonomy, #318); a gauge Prop 3.1 needs a transported-frame curvature bound δ(L)→0, open (#318 §2, §4).
- **Run:** `python3 check_openai_polyakov_transfer_20261215.py` (numpy, scipy, mpmath; about 4 s; 7 PASS).
