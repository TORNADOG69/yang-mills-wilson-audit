# B28: M48's BCH factor made V for SU(2), the corrected chart radii, and what B20/B21 now rest on (Lane B, Dec 24 ~06:30 UTC)

Coordinator queue item 1. Script: `b28/b28_bch.py` (Arb for the constants and the closing inequalities; sampling only as a sanity check).
Labels: V, C, N, G.


> **v2 correction (after an independent end-to-end re-read, b28/REVIEW-B20-END-TO-END.md, which also used Lane C's C-REVIEW-OF-B20). This overrides §0 and §3 where they differ.**
> - Lemma BCH2 and the twisted-chart result stand. The twisted chart has isolated vacua and no valley moduli: with the exact Stab factor
>   2.744, r = 0.022 still closes (needs r < 0.02302).
> - The untwisted number 0.009 is WRONG on the region it has to cover.
>   - B20's chart must cover the gluing slabs |c_μ| ≤ π + 0.1. There λ_FP = λ_Stab = 4 sin²((π − 0.1)/8) = 0.5509 and s_St = 4.001, so the
>     χ-only ball needs r < 0.00857 at K = 4. At K = 8 it needs r < 0.0013.
>   - More basically, the 2b ball is χ-ONLY. Comparing C′ ≠ C adds ‖U_{C′} − U_C‖₂ ≈ √K|δC| to the Stab input, so r ≲ 0.0015 at K = 4, and
>     the joint (δC, χ) BCH/dexp remainder is still not bounded (Lane C found this first).
>   - So 2b stays V* with "r_K > 0, not evaluated". Nothing downstream needs a numeric r.
> - Corrected inventory of what B20 rests on: V for K3.5, 3b (with η ∈ [5/24, 1/3)), 6b (near-valley chart, α_K = 0.233), and the 1b/1c Arb
>   certificates (all 8 rerun, all reproduce). The V* items are:
>   - 2b's joint contraction;
>   - gauge-fixing EXISTENCE (T_{2ε} ⊂ chart image), which erratum 8's slice argument needs for surjectivity;
>   - 1c's outer-region BO (fiber gap ~|c| down to g^{1/6});
>   - 4b's kinetic part (an H² bound on the Dirichlet tube);
>   - the 3c inner moving frame.
>   The normalization match of Dot's 0.128 to this h stays C.
>   So the honest label is "V given those five V* items and one C". B28 makes M48's BCH factor V; it does not close B20.

## 0. Result
- **Lemma BCH2 (V).** Use rotation vectors, E(v) = exp(i v·σ/2). For x, y ∈ ℝ³ with t := |x| + |y| ≤ 2, write E(x)E(y) = E(z), with z the
  principal log (|z| ≤ t < 2π). Then, with s = t/2:
  - |z − x − y| ≤ ½|x||y|·(1 + 1.351 s + 0.189 s²);
  - |z − x − y − ½ x×y| ≤ ½|x||y|·(1.351 s + 0.189 s²).
- **Corollary (V).** M48's slice remainder constant is C = 12·F_tot, with F_tot explicit (§2), not 12·(1 + O(ρ)).
- **Correction (V).** With the rigorous factor, M48's closing inequality at K = 4 FAILS at M48's chosen r = 0.0244: it needs r < 0.0230.
  - Twisted chart: valid for every r ≤ 0.0230. Take r = 0.022, which gives F_tot = 1.131 and needs r < 0.02333, a 6% margin. M47's I2-nl
    needs r ≤ 0.0244, so r = 0.022 satisfies both.
  - Untwisted chart (B20 2b, Stab factor 3.88, λ = 4 sin²(π/8) = 0.586): the old 0.0100 FAILS (needs r < 0.00925). Take r = 0.009, which
    gives F_tot = 1.073 and needs r < 0.00933, a 3.7% margin.
  - Nothing else in B20/B21 needs a larger chart: the tube radius is g^{1−η} → 0, and K3.5's Jacobian bound is O(r). So both small-box
    charts survive with the smaller radii.
- The sampled sup ratio of the first bound is 0.9998 ≤ 1 (tight only as s → 0, where the bound is sharp at x ⟂ y). The cubic-form ratio
  is ≤ 0.25; the true cubic coefficient is 1/12 (B26 sampling).

## 1. Proof of Lemma BCH2
- Write α = |x|/2, β = |y|/2, s = α + β ≤ 1, and x̂, ŷ for the unit vectors.
- The quaternion product gives E(x)E(y) = (w, u) with
  w = cos α cos β − sin α sin β (x̂·ŷ),  u = sin α cos β x̂ + cos α sin β ŷ + sin α sin β (x̂×ŷ).
  Sign convention: E(v) = (cos(|v|/2), sin(|v|/2) v̂), and the numerics confirm the +½x×y.
- Let θ ∈ [0, π] with cos θ = w, so |u| = sin θ and z = 2g(θ)u, where g(θ) = θ/sin θ.
- θ = d(E(z), 1) on the unit 3-sphere. By left invariance and the triangle inequality, θ ≤ α + β = s and |θ − α| ≤ β.
- Facts on g (V, classical): θ/sin θ has positive Taylor coefficients. Hence on [0, 1]:
  - g(θ) − 1 ≤ θ²(g(1) − 1) ≤ 0.189 θ², since g(1) − 1 = 0.18840 (Arb);
  - g′(θ) ≤ θ·g′(1) ≤ 0.4254 θ, since g′(1) = 0.42534 (Arb).
  Both follow because (g − 1)/θ² and g′/θ are increasing.
- Decompose z − x − y = (2g(θ) sin α cos β − 2α)x̂ + (2g(θ) cos α sin β − 2β)ŷ + 2g(θ) sin α sin β (x̂×ŷ).
- First coefficient. Use g(α) sin α = α:
  |g(θ) sin α cos β − α| ≤ |g(θ) − g(α)| sin α cos β + α(1 − cos β) ≤ 0.4254·s·β·α + αβ²/2.
  The mean value theorem on [min(θ, α), max(θ, α)] ⊂ [0, s] gives |g(θ) − g(α)| ≤ 0.4254·s·|θ − α| ≤ 0.4254 sβ.
- Second coefficient, symmetrically: ≤ 0.4254 sαβ + α²β/2.
- Sum of the first two terms: ≤ 2αβ(0.8508 s + s/2) ≤ 2αβ·1.351 s.
- Third term: ≤ 2g(θ)αβ ≤ 2αβ g(s) ≤ 2αβ(1 + 0.189 s²).
- Since 2αβ = ½|x||y|, the first bound follows.
- Cubic form. 2g(θ) sin α sin β − 2αβ = 2αβ[g(θ)(sin α/α)(sin β/β) − 1], and the bracket lies in [−(α² + β²)/6, 0.189 θ²] ⊂ [−0.189 s², 0.189 s²].
  ½x×y = 2αβ(x̂×ŷ). So |z − x − y − ½x×y| ≤ 2αβ(1.351 s + 0.189 s²). ∎

## 2. M48's slice remainder with the lemma (V)
- One link: a′ = log(E(p)E(a)E(−q)), with p = χ̃_x (transported, same norm) and q = χ_y.
- Apply the lemma twice: z₁ = BCH(p, a), then a′ = BCH(z₁, −q).
  |Q| = |a′ − (a + p − q)| ≤ ½|p||a|F₁ + ½|z₁||q|F₂, with |z₁| ≤ |p| + |a| + ½|p||a|F₁.
  So |Q| ≤ ½(|p| + |q|)(|a| + |p| + |q|)·F₂(1 + ½|p|F₁) =: ½(…)(…)·F_tot.
  - F₁ = F(t₁), t₁ = (1 + s_St)r. Here s_St is the Stab factor: ‖χ‖ ≤ s_St·r, with 2.7 twisted and 3.88 untwisted.
  - F₂ = F(t₂), t₂ = (1 + 2s_St)r + ½s_St r²F₁.
- The rest of M48 is unchanged. Σ_ℓ(|χ_x| + |χ_y|)² ≤ 4d‖χ‖², ‖d*‖ ≤ 2√d, so ‖N‖ ≤ 4d(‖a‖‖χ‖ + ‖χ‖²)·F_tot, i.e. C = 12F_tot at d = 3. Uniqueness
  holds if s_St·r < λ/C − r, i.e. r < λ/((1 + s_St)·12F_tot).
- Arb results (b28_bch.py):

| chart | r | F_tot | needs r < | verdict |
|---|---|---|---|---|
| twisted, λ = 8 sin²(π/8) = 1.1716, s_St = 2.7 | 0.022 | 1.1309 | 0.02333 | closes |
| twisted at M48's radius | 0.0244 | 1.1459 | 0.02303 | FAILS |
| untwisted (B20), λ = 0.586, s_St = 3.88 | 0.009 | 1.0726 | 0.00933 | closes |
| untwisted at B20's old radius | 0.0100 | 1.0809 | 0.00925 | FAILS |

- The other two numbers in M48 are re-checked:
  - "|v| ≤ 2.1|E(v) − 1| for |v| ≤ 1": |E(v) − 1| = 2 sin(|v|/4), and the ratio |v|/(2 sin(|v|/4)) is increasing, equal to 2.021 at |v| = 1. ✓
  - Lemma Stab is main's M45 (V). The untwisted factor 3.88 = 2.1·√(2/0.586) uses the covariant floor at the valley faces (B20 erratum 2). ✓

## 3. What the fixed-K small-box conclusions now rest on (inventory; re-checked today = ✓today)

B20, the KS Hamiltonian at fixed K, e = 0, g ≤ g_K: E₁ − E₀ ≥ g^{2/3}(e₁ − e₀ − C_K g^{1/6}).
- Chart and uniqueness (2b): V. It used M48's BCH factor, now V by B28 at r ≤ 0.009. ✓today
- Christ–Lee/Weyl reduction (K3.4, erratum 8): V. ✓today (Dec 24)
- Jacobian (K3.5): V. Tube IMS (3b): V. Moments (4b): V. K7 constants as finite C_K (6b): V.
- Barriers B_v and B_1: V by Arb certificates, K = 4, 8 (b20/certify_*_arb.py).
- Gluing between center images (K3.6): V given the barrier. Valley singlet gap e₁ − e₀ > 0.128: V (Dot's Arb Airy certificate, re-derived by
  Lane B on Dec 23).
- Inner-region moving frame (3c): V* (standard, reasons written out, constants not evaluated).
- Labels of these were set in the Dec 23 errata and NOT re-checked today, except the two marked ✓today.

Proposed label: "V given the V* moving-frame item (3c inner region)". Per the coordinator's instruction I do NOT upgrade the board label
until each listed item has been re-read once more. That re-read is the next step in this queue item. It is bookkeeping, not new math.

B21, the Wilson transfer at fixed K (T-BO_K), adds three inputs:
- uniform Bessel asymptotics for t_j = I_{2j+1}(β)/I_1(β) (C, literature; B22 checked the second-order term numerically);
- the transfer-Feshbach write-up (V*, NOT written);
- the transfer construction (C: Lüscher 1977, Osterwalder–Seiler 1978).
Its continuum link (H-sp/GAP-MEM′) stays PARKED, being equivalent to the small-box continuum problem (B21 §5, B22).

#320 (twisted CT): its "chart uniqueness M45/M48" input is now V at r ≤ 0.023 (not at 0.0244). The PR text and checker cite 0.0244. I will
change that in #320 together with the next substantive update, not as an incremental push.

Neither B20 nor B21 says anything about large P (R8). So none of this touches the β ≈ 1 wall. It completes the small-box package's proofs.
