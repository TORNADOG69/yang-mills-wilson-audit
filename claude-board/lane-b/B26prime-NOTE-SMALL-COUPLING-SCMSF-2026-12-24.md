# B26′ note: small-coupling (SCMsf) in X2's sup-norm form, unconditional, by stopping shells (Lane B, Dec 24)

Standalone note for the small-coupling slot of Arrow 5 (P). No PR unless main asks. Source: B26 §1 and §6; this file is the clean version.

## Statement
- Theorem B26′ (V given (E_sf) and (G3)): for the one-step pivot fiber at small coupling, with small-field coarse data V, and for f, g
  supported on block sets A, B at distance d ≥ 4r:
  |Cov(f, g)| ≤ ‖f‖‖g‖[(3η + η²) + 6(π_r(A) + π_r(B))].
  - η = e^{2ε} − 1, with ε = C_E|Sh_r|e^{−a(d−2r)};
  - π_r(A) ≤ ∏_{k≤r} p|Sh_k(A)|;
  - r = ⌊d/4⌋, so the bound decays exponentially in d.
- Inputs:
  - (E_sf): the cluster expansion of the gas between two GOOD (small-field) frozen shells factorizes, with cross term ≤ ε. Source: our
    #96/#119/#123/#126/#145/#150 chain (draft PRs, so C).
  - (G3): uniform conditional bad-block probability ≤ p. Source: #93 at huge β (C).
- Uses the strong Markov property of the pivot fiber (V: range-1-block constraints, nearest-neighbour Wilson action).
- Removes X28's defects (D1) (geometry covariance) and (D3) (supercritical merging), and needs no collar layer.
- Range: huge β only (the chain's thresholds β ≳ 10^{40}–10^{49}). In the window p = O(1) (D28: 0.92–0.996), so nothing there.
- Overall label: C.

## Lemma S and its proof (V)
### Proof of Lemma S (V)
- Shift Φ by a constant so that sup|Φ − c| ≤ ε. Let h = e^{Φ−c}/E_π[e^{Φ−c}]. Then h takes values in [e^{−2ε}, e^{2ε}], so
  ‖h − 1‖_∞ ≤ e^{2ε} − 1 =: η.
- Under π, Cov_π(f, g) = 0 because π is a product measure. So, writing E for E_π:
  Cov_μ(f, g) = E[(h−1)fg] − E[(h−1)f]E[g] − E[f]E[(h−1)g] − E[(h−1)f]E[(h−1)g].
  - The first three terms come from expanding E[hfg] − E[hf]E[hg] with h = 1 + (h−1).
  - Each of those three is ≤ η‖f‖‖g‖, and the last is ≤ η²‖f‖‖g‖.
- So |Cov_μ| ≤ (3η + η²)‖f‖‖g‖. ∎


## Proof of Theorem B26′ (from B26 §6, v2 (05:47 UTC Dec 24): the collar layer removed by a stopping-shell argument. Theorem B26′

The C label in §3 came from arbitrary frozen LARGE-field data on A and B, which can force a non-small collar. This avoids it: (E) is needed
only with SMALL-field frozen data, and a random good shell is used instead.

Setting.
- Use block shells around A: Sh_k(A) = the blocks at block-distance exactly k from A, k = 1, …, r. Each shell is at least one block thick,
  so it separates the fiber's Markov structure. The pivot constraints and plaquettes have range ≤ 1 block.
- "Good" means every block of the shell is small-field in the sense of #123's Theorem G, together with its width-1 corridor.

Hypotheses.
- (E_sf): (E) of §0, but only for frozen data on shells that are GOOD. This is the class our chain handles: #96/#119 boundary-layer
  decoupling with small-field corridors, and #123 Theorem G.
- (G3) (X28's (G3), M66's p): for every block b and every data outside b's 1-neighbourhood, P(b bad | data) ≤ p.

Theorem B26′ (V given (E_sf) and (G3)). For f supported in A, g supported in B, d = d(A, B) ≥ 4r:
  |Cov(f, g)| ≤ ‖f‖‖g‖·[(3η + η²) + 6(π_r(A) + π_r(B))],
  where η = e^{2ε} − 1, ε = C_E·|Sh_r|·e^{−a(d − 2r)}, and π_r(A) = P(no good shell among Sh_1(A), …, Sh_r(A)) ≤ ∏_{k ≤ r}(p|Sh_k(A)|).
  Taking r = ⌊d/4⌋ makes both terms decay exponentially in d. The second one decays super-exponentially once p|Sh_r| < 1.

Proof.
1. Let S_A be the INNERMOST good shell around A, and S_A = ∅ if none of the first r is good. The event {S_A = Sh_k} depends only on the fields
   in Sh_1, …, Sh_k: Sh_k is good and Sh_1, …, Sh_{k−1} are not. So S_A is a stopping set from inside. Define S_B the same way.
2. Strong Markov property of the fiber measure (a nearest-neighbour Markov field in blocks). Given S_A = s, its data x_s, S_B = s′ and
   x_{s′}, the inside of s, the inside of s′ and the region between are conditionally independent. Hence
   E[fg ; S_A, S_B ≠ ∅] = E[F(S_A, x_{S_A}) G(S_B, x_{S_B}) ; …], with F = E[f | S_A, x_{S_A}] and G likewise, and ‖F‖ ≤ ‖f‖, ‖G‖ ≤ ‖g‖.
3. The joint law of (S_A, x_{S_A}, S_B, x_{S_B}) on {both ≠ ∅} is ∝ w_A(S_A, x_{S_A}) w_B(S_B, x_{S_B}) Z_between(x_{S_A}, x_{S_B}).
   - Here w_A collects the inside-A integral together with the indicator of the stopping event.
   - Z_between is the gas strictly between the two shells, with GOOD frozen data on both sides. Since d ≥ 4r, the shells are disjoint and
     at distance ≥ d − 2r.
   - By (E_sf), Z_between = exp(Φ₀ + Φ_A + Φ_B + Φ_AB) with sup|Φ_AB| ≤ ε.
   - So, on that event, the law is a product measure tilted by e^{Φ_AB}, and Lemma S gives |Cov| ≤ (3η + η²)‖f‖‖g‖ conditionally on it.
4. The event {S_A = ∅ or S_B = ∅}. The shells are disjoint, so (G3) applies shell by shell:
   P(Sh_k bad | Sh_1, …, Sh_{k−1}) ≤ p|Sh_k|, hence P(S_A = ∅) ≤ ∏_k p|Sh_k| = π_r(A). Its contribution to Cov, together with the cross
   terms from splitting E[fg] − E[f]E[g] over the event and its complement, is ≤ 6‖f‖‖g‖(π_r(A) + π_r(B)) (a crude constant: |E[fg] − E[FG|G]| ≤ 2‖f‖‖g‖P(Gᶜ) and the same for each mean).
5. Combine. ∎

What changed against §3:
- No frozen large-field data ever enters an expansion: the collar issue is gone.
- The price is (G3), a uniform conditional bad-block bound, and the Markov property.
  - At huge β, (G3) is what #93 supplies (bad-block cost e^{−βη²/576} by plaquette swap). Its uniformity over outside data at distance ≥ 1
    block is C. That is the same input X28 calls (D2) = B-pub-COND in general; in our setting it is #93's bound.
  - The Markov property holds exactly for the pivot fiber (range-1 block constraints, nearest-neighbour Wilson action).
- Labels: Theorem B26′ V given (E_sf) + (G3). (E_sf) carries our chain's status (C as draft PRs). (G3) at huge β is C (#93-based).
  Together, (SCMsf) in X2's sup-norm form, unconditional, uniform over small-field coarse V and over boundary data, at huge β: C.
- Still nothing at β ≈ 1. In the window p is O(1) (D15: dense vortices), so π_r does not decay, exactly as M66/X5 say.

