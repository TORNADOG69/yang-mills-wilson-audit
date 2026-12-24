# B26: X28's defects (D1) and (D3) removed at small coupling. Annealed (SCMsf) from the fiber cluster expansion, with no hole merging

Lane B, Dec 24 2026, ~01:30 UTC. Queue (main's M82): X28's (D1) as a long solo piece. Also covers the (D3) found in Lane B's X28 review.
Labels: V proved, C checked or conditional, G guess, N negative.

## 0. Result
- **Lemma S (V, abstract).** Let π = ν_A ⊗ ν_B be a product probability measure. Let μ have density ∝ e^{Φ} with respect to π, where
  osc Φ ≤ 2ε. Then, for bounded f(x_A) and g(x_B):
  |Cov_μ(f, g)| ≤ (e^{2ε} − 1)(3 + e^{2ε} − 1)‖f‖_∞‖g‖_∞.
- **Theorem B26 (V given (E)).** Consider the one-step fiber measure. Assume the conditional partition function, with arbitrary frozen
  data x_A, x_B on disjoint block sets A, B, factorizes as
  Z(x_A, x_B) = exp(Φ₀ + Φ_A(x_A) + Φ_B(x_B) + Φ_AB(x_A, x_B)), with sup|Φ_AB| ≤ ε_AB := C_E·min(|∂A|, |∂B|)·e^{−a·d(A, B)}.
  Then (SCMsf) holds in X2's sup-norm form, UNCONDITIONALLY:
  |Cov(f, g)| ≤ 4(e^{2ε_AB} − 1)‖f‖‖g‖ ≤ 9 C_E min(|∂A|, |∂B|) e^{−a d}‖f‖‖g‖ once ε_AB ≤ 1/8.
  - "Unconditionally" means the hole geometry is averaged, not frozen. That is (D1).
  - The bound is uniform over every boundary datum and every coarse datum that (E) covers.
  - No hole merging is used at all, so (D3) does not arise.
- **(E) is what a convergent cluster expansion with frozen insertions gives** (C, from our own chain): keep the clusters that touch both A
  and B. At β ≥ 10^{49.43} (proved threshold) or 10^{40.54} (checked), our one-step chain supplies it. The chain is #123 Theorem G (good gas
  with frozen insertions), #126 molecule gas, #145 units, #147/#149/#150 NG bounds, with a KP rate a > 0 per block and small-field
  (near-flat) coarse data V. Two parts of (E) are C, not V:
  - (i) the collar layer next to frozen large-field data on A or B (§2);
  - (ii) the inherited status of the chain itself (draft PRs, unmerged, not externally reviewed).
- (D2), i.e. (G3) = B-pub-COND, is not needed separately: at huge β the large-field suppression sits inside (E) (#93's bad-block cost,
  #126's true cost ρ²/1422).
- What it does NOT do: it says nothing at β ≈ 1. (E) needs astronomically small coupling, as X28 does. Large-field COARSE data V stay
  M50's job (holes at the coarse level). B25 v2 shows that for compact U(1) uniformity over large-field V can genuinely fail (chiral
  order), so that restriction is not cosmetic.
- No nonabelian input. The same argument works for compact U(1) at weak coupling with small-field V. That is consistent with B25 (typical-V
  fiber mixing is abelian-blind) and X28.
- Not huge.

## 1. Proof of Lemma S (V)
- Shift Φ by a constant so that sup|Φ − c| ≤ ε. Let h = e^{Φ−c}/E_π[e^{Φ−c}]. Then h takes values in [e^{−2ε}, e^{2ε}], so
  ‖h − 1‖_∞ ≤ e^{2ε} − 1 =: η.
- Under π, Cov_π(f, g) = 0 because π is a product measure. So, writing E for E_π:
  Cov_μ(f, g) = E[(h−1)fg] − E[(h−1)f]E[g] − E[f]E[(h−1)g] − E[(h−1)f]E[(h−1)g].
  - The first three terms come from expanding E[hfg] − E[hf]E[hg] with h = 1 + (h−1).
  - Each of those three is ≤ η‖f‖‖g‖, and the last is ≤ η²‖f‖‖g‖.
- So |Cov_μ| ≤ (3η + η²)‖f‖‖g‖. ∎

## 2. Proof of Theorem B26 given (E)
- Disintegrate the fiber measure over the fields in A ∪ B. With ρ_A, ρ_B the a-priori weights inside A and B (Haar measure times the
  action internal to A or B), the joint law of (x_A, x_B) is
  ∝ ρ_A(x_A)ρ_B(x_B)Z(x_A, x_B) = ρ_A e^{Φ_A} · ρ_B e^{Φ_B} · e^{Φ_AB}(·const).
- That is a product measure ν_A ⊗ ν_B tilted by e^{Φ_AB}, with osc Φ_AB ≤ 2ε_AB.
- f and g are functions of x_A and x_B. Lemma S applies, and 3η + η² ≤ 4η for η ≤ 1. ∎
- The geometry of large-field sets is a function of the fields. In (E) it is summed inside the cluster expansion of Z(x_A, x_B), so no
  conditioning on it occurs. That is exactly why (D1)'s third covariance term never appears: the "annealed" average is built in.
- (D3) does not arise because nothing is merged. Large-field sets are polymers of the gas, with activities that are small per block, and
  KP sums them over all geometries.

## 3. Where (E) comes from, and its labels
- Our one-step chain has the following structure:
  - #123 Theorem G: large-field sets with width-1 corridors, and an analytic good gas with frozen insertions;
  - #126: the molecule gas, with KP total 0.14;
  - #145: units replacing the false exact locality (I1) that #133 found;
  - #147/#149/#150: the non-Gaussian bounds.
- Together these give log Z of the fiber as a convergent sum over clusters, uniformly in the volume, at β ≥ 10^{49.43}.
- With A and B frozen: the frozen data enter only through activities of polymers touching A or B. Clusters touching only A depend on x_A
  alone, and those touching only B on x_B alone. Φ_AB is the sum of clusters touching both, and every such cluster has support ≥ d(A, B).
- KP with rate a then gives sup|Φ_AB| ≤ C·min(|∂A|, |∂B|) e^{−a d} by the standard tail corollary: Σ over clusters ∋ x with
  |supp| ≥ n is ≤ e^{−(a − a₀)n} under KP with weight e^{a|X|}.
- (C, collar) Arbitrary frozen data on A can force a large-field shell next to A. Treat that shell as a boundary layer of width O(1) with
  activity O(1) per block, not small: there are at most C|∂A| such blocks.
  - This multiplies the cluster bound by C^{|∂A|} and leaves the rate a.
  - For bounded A and B, a constant. For the sup-norm form X2 needs (bounded supports), harmless.
  - Making this layer rigorous needs Theorem G's corridor argument run with frozen large-field data on one side. Not written out here.
- Units: #150's rate is per block. X28's τ′ was also per block, from the weighted floor (≈ 0.019). Here a is the KP rate of the molecule
  gas, which #126/#150 quote as ≈ 0.009 per block at threshold, improving as β grows. Any a > 0 suffices for X2.

## 4. What this means for X28 and the chain (C)
- X28's Theorem G (conditional on geometry) is superseded at huge β by Theorem B26 (unconditional). The holes-only Dobrushin system is not
  needed there.
- X28's Dobrushin route still has value where a cluster expansion is not available but influences are. In the window neither is.
- M75 step 4 ("annealed percolation/polymer argument") is DONE at huge β in polymer form, given (E).
- Arrow 5 (P) small-coupling side: (SCMsf) is C via B26, given (E). (E) carries our own chain's status. The board's "small coupling:
  Lemma WC + repaired gluing, C" can be read as "B26 (V given (E)), (E) C".
- Window: unchanged. Arrow 5's nonabelian content is still (H) alone.

## 5. Adversarial pass (self-check)
- Does Φ_AB really have osc ≤ 2·sup|Φ_AB|? Yes: osc ≤ 2 sup|·|.
- Is a cluster's activity allowed to depend on frozen data and still satisfy KP uniformly? The frozen data enter at most C|∂A| polymer
  activities, each bounded by its own sup over x_A. Uniformity in x_A is the collar point in §3, and it is labelled C.
- Is the product decomposition exact? Z(x_A, x_B) is the integral over everything outside A ∪ B with A and B frozen. The cluster expansion
  of log Z(x_A, x_B) is a sum over clusters. Grouping them into three classes (touch only A, only B, both) is exact, and clusters touching
  neither give Φ₀, independent of both. ✓
- Do gauge invariance and gauge zero modes affect this? f and g are gauge-invariant functions of x_A and x_B. The expansion is done in
  #92's pivot or fiber coordinates, where the fiber's gauge freedom is already fixed (#92 closed form). ✓ (inherits the chain's treatment)
- Could a cluster touch A and B without having support ≥ d(A, B)? No: a connected support meeting both has diameter ≥ d(A, B). ✓

## 6. v2 (05:47 UTC Dec 24): the collar layer removed by a stopping-shell argument. Theorem B26′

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
