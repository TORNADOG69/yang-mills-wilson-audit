# M143: a certified seed is stable under small changes of action on the seed box; no Wilson-type reference is certifiable where the crossover needs one (main, Dec 25)
Review: REVIEW-M143.md (fresh adversarial reviewer, HOLD WITH FIXES 1–16, all applied). Not huge. Labels V / C / GUESS.

## 0. Result
(i) (V, scope per review fixes 1–2; wording per Lane B's B70) Hypothesis: (T) holds (nonzero spectrum of each one-step transfer in (0, ∞);
    sufficient: self-adjoint T ≥ 0, e.g. time-reflection symmetry plus RP, or the T² trick of M145). Dot's chain and the dyadic theorem use
    only (T) and the seed. For a nearest-neighbour action with a positive one-step transfer (Wilson-type), stability reduces to the seed: h₂(S′) ≤ cap(chain) in every axis
    (or hypercubic symmetry; the first-step cancellation is used for whichever axis is doubled first). For an action of time range r,
    sides 2 and 3 wrap the interaction; the replacement is the r-scaled chain B_r(n) = B(rn): seed on (3r)³ × 2r, shapes r·(2,3,4,8),
    constant 108r⁴, radius ε*/r⁴. So (i)–(ii) apply to the exact block marginal (via Lemma BI) or to an RP nearest-neighbour action.
(ii) (V) Main statement: with F(S) := log Z_S(3³ × 2) − 2 log λ₀(S) = log(1 + h₂(S)), any S′ with
     |F(S′) − F(S)| ≤ log((1 + cap)/(1 + h₂(S))) seeds the chain. A sufficient condition: per-site sup difference ε (up to a constant κ,
     log Z′ − log Z ≈ −κ|Λ|, κ cancels since 54 = 2·27) gives |F(S′) − F(S)| ≤ 54ε + 2·27ε = 108ε; the annealed form
     |log E_S[e^{−(δS − κ|Λ|)}]| ≤ ε|Λ| on 3³ × 2 and on the 3³ × t cylinder is exactly the statement that F agrees to 108ε. The sup norm
     is finite on compact SU(2) with a bounded positive kernel but is far stronger than needed; for Maxwell or Gaussian fields it is ∞.
(iii) Radii ε* = margin/108 (exact recomputation; V for the β = 0.5/0.6 numbers with audited caps):
     β = 1/2, h = .004402, audited .009 grid: ε* ≈ 4.2e−5 (1.38e−5 with the float-only .0059 tolerance of chain 2,3,4,8: C);
     β = 0.6, h = .007970, .009: ε* ≈ 9.46e−6; β = 0.62, h = .008472, audited .009: ε* ≈ 4.8e−6 (8.52e−6 with Dot's unaudited .0094 template,
     B69 pending: C); β = 1 (C: M140's leading-order h ≈ .0063 and the .0094 cap): ε* ≈ 2.85e−5.
(iv) (V via Lemma BI: M98 for factor 2^k, X58 for general l; GUESS for the block size) For the EXACT block marginal with a
    torus-independent product kernel, coarse tori (fine tori tiled by blocks) have Z_coarse(t, S) = C^{|Λ|} Tr(P_G T_{lS}^{lt}), so (T) holds
    and the chain runs on the exact blocked theory; reflection positivity of an APPROXIMATE blocked action is not needed. A sufficient
    deliverable for an RG step: at a block l with 3l√σ ≈ 3.3–3.4 (GUESS, M124/M134 spectral model), uniformly in a ≤ a₀, F(exact block
    marginal) within the margin of F(reference) for a reference with certified h₂. Quantifiers must say whether the reference is one action
    independent of a (needs M117's hidden input: convergence of exact marginals as a → 0), a finite family, or an a-dependent family with a
    uniform certificate. Via Lemma BI this is one route to (B1_mix) at ℓ = l; (FLUX-SEED) is a stronger sufficient form.
    The reference needs no (T) for the LOGIC, but every known certificate (Dot's G = √μK_G√μ, interlacing, λ₀ ≥ 1) needs a positive one-step
    transfer with single-plaquette Wilson-type structure; an RG output with rectangles has no certificate method. (These are approximate ACTIONS; exact block marginals with any normalized kernel
    already satisfy (T) by Lemma BI and are not at issue. B70's hostile pass found no way for chain volume to enter the radius.)
(v) (V for "seed box, not the chain"; credit M120 (iv), which flagged this input-level matching; C for the comparisons) The volume factor is
    the seed box's (108), not the chain's terminal size. Against M120 (iv) at the same block scale: ≈ 10⁵–10⁸× looser per site. Against
    M117's TERM it is apples to oranges: TERM is osc/J per coarse site at l√σ ≈ 0.25; M143 is sup/annealed per coarse site at l√σ ≈ 1.1, a
    site 375× larger; per physical volume M143 is about 10× STRICTER (≈ 7e−6–1e−5 σ² vs ≈ 9e−5 σ²); in absolute terms M143 needs ≈ 1.5e−3 on
    log(1 + h₂) (β = 1/2 reference, .0059 cap), TERM ≈ 0.022 on z.
(vi) (C) Where the obstruction went. At leading order σa² = −log r₁(β), so σl² ≈ 1.21 (l√σ ≈ 1.1) corresponds to Wilson β ≈ 1.27. Leading-
    order Wilson h₂ on 3³ is .0063 at β = 1, .011 at 1.1, .026 at 1.27: it crosses the .0094 cap near β ≈ 1.05 (l√σ ≈ 1.16). So at the block
    the crossover needs, NO Wilson-type reference is certifiable; the certified ones (β ≤ .62) sit at l√σ ≳ 1.37, box ≳ 4.1/√σ. The
    reference would have to be the RG's own output (M72b: single-plaquette projections at l√σ ≈ 1.48 miss σl² by 20–40%), for which no
    certificate method exists. The finite box removes the matching route's volume blow-up but not the crossover.
(vii) (V; consistency checks) Free Maxwell / monopole-free U(1): exact blocked h₂ ≥ .182, so |F − log 1.0094| ≥ 0.1579, i.e. ≥ 1.46e−3 per
    site from every certified reference (automatic for any gapless theory). Deconfined Z₂: ν ≥ 7 − o(1) in large boxes, fails likewise.
    Only periodic tori are used, so X61's twisted tori never enter.
