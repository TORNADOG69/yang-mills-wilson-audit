# X47: the source input left after X46, as one Euclidean inequality; free-field tests; UV vs gap-strength (Lane C, Dec 24)

Coordinator's 06:58 queue, item 2. Input from X46: M101's (B2) follows (given (B1′) + DOT) from (EB_δ): sup_a ‖A_δ‖²/V_s ≤ C_δ(P) with A_δ = e^{−sH/2}D*e^{−δH/2}P_{≥1} and
limsup (1/P)log C_δ(P) < m(1 − θ). Scripts x47_free.py. Labels V; C; N; GUESS. Adversarial review applied (HOLD WITH FIXES: (SRC-K) retracted and replaced by (SRC-K′); toy reinterpreted).

## 0. Result
- Lemma TILE (V). Put M_δ := e^{−δH/2}D e^{−sH}D* e^{−δH/2} ≥ 0 (trace class at each finite (a, P)). Then
      ‖M_δ‖ = lim_{n→∞} (Tr M_δⁿ)^{1/n},  Tr M_δⁿ = Tr[(e^{−δH}De^{−sH}D*)ⁿ],
  and ‖A_δ‖² ≤ ‖M_δ‖ ≤ 2(V_s + ‖A_δ‖²). So (EB_δ) is equivalent, up to a factor 2, to the Euclidean statement
      (TILE_δ)  lim_n (Tr[(e^{−δH}De^{−sH}D*)ⁿ])^{1/n} ≤ C_δ(P)·V_s,  uniformly in a,
  (with D* = −D), i.e. n filtered source pairs repeated periodically in time with gaps δ and s, on the torus of period n(δ + s + 2b) and spatial side P: the PER-TILE value of the periodically tiled source
  correlator is at most C_δ times the single pair's vacuum value. (Proof: M ≥ 0 trace class, so Tr Mⁿ is between ‖M‖ⁿ and ‖M‖^{n−1}Tr M; for the second claim split A = AP₀ + AP_{≥1}.)
  Numerical check of the limit (x47_free.py): (Tr Mⁿ)^{1/n}/‖M‖ = 1.0008–1.017 at n = 80.
- Lemma SRC′ (V given the hypothesis; the first draft's (SRC-K) is RETRACTED, see below). Define the source generating function through slab kernels: Z(λ₁, …, λ_{2n}) = Tr of the transfer
  product with the insertion slabs K(λ_k) (the source inside its slab, X = K′(0)); for compact lattice SU(2) Z is entire in λ (finite-dimensional compact integral); for Gaussian free fields
  with quadratic insertions it is not (det^{−1/2} has branch points), so there (SRC-K′) is read as: W analytic and bounded on the polydisc. Center the insertion, X → X − ⟨X⟩ (D is unchanged), and let ζ(λ) be the single-insertion
  vacuum generating function, so ζ(0) = 1, ζ′(0) = 0. Hypothesis:
      (SRC-K′) ζ has no zeros on |λ| ≤ r, and W(λ) := Z(λ)/(Z(0)∏_kζ(λ_k)) satisfies |W| ≤ e^{2nK} on the polydisc |λ_k| ≤ r, for 2n insertions with supports pairwise ≥ δ_min apart,
               uniformly in a ≤ a₀, P, n and positions.
  Each tile is a signed sum of 4 two-insertion terms (D = T^bX − XT^b); every λ_k is differentiated once and ζ′(0) = 0, so ∂_{λ₁…λ_{2n}}(Z/Z(0))|₀ = ∂_{λ₁…λ_{2n}}W|₀, and Cauchy gives
  |·| ≤ e^{2nK}r^{−2n}; Z(0) = Tr e^{−(period)H} → 1 (ground energy 0, gap); hence lim_n (Tr Mⁿ)^{1/n} ≤ 4e^{2K}/r², and with Σ1′ (V_s ≥ c(s) > 0 in the same normalization)
      C_δ ≤ 2(1 + 4e^{2K}/(r²c(s))),  uniform in a and P.   So M101's (B2) ⇐ (SRC-K′) + Σ1′ (+ (B1′), DOT).
- Why the undivided (SRC-K) was wrong (V, free fields): each insertion's self-term in log Z grows like λ²a^{−4}∫h² (contact divergence of a dimension-4 composite in the normalization with V_s ~ 1),
  even in free Maxwell; only cross terms between SEPARATED insertions are a-uniform. Dividing by ζ removes exactly the self-terms: it is the precise form of M52's "calibrated radius"
  (without it r ~ a², M38.2's tiny radius).
- Gaussian check of (SRC-K′) (C: sketch, not written out in full): for quadratic insertions Z/Z(0) = det(1 − ΛG)^{−1/2}, ∏ζ = ∏_k det(1 − λ_kG_kk)^{−1/2}, so W = det(1 − B)^{−1/2} with
  B = (1 − ΛG_diag)^{−1}ΛG_off, Tr B = 0, |log det(1 − B)| ≤ c‖B‖²_HS ≲ Σ_{j≠k}‖G_jk‖²_HS for ‖B‖ ≤ 1/2. Cross kernels between supports ≥ δ_min apart have finite HS norms, uniform in a, decaying
  like t^{−8} (massless; torus images included), so the sum is per-insertion bounded; the Gaussian ζ never vanishes (its singularities are branch points at 1/eigenvalues), and W is analytic on the polydisc only for r ≤ r_joint = 1/(2 sup_n‖Σ_kB_k‖) (X49 referee:
  ‖ΣB_k‖ ≈ 2.3‖B₁‖ at m = 1 and 3.9‖B₁‖ at m = 0.2 for 4 insertions); r_joint is still uniform in a and n (massive; Maxwell with ∇C∇* ≤ 1). So (SRC-K′) holds for free Maxwell and the
  massive free field with r = r_joint (C), for dimension-4 insertions such as :F²: (trace norm ~ a^{−4}, HS ~ a^{−2}).
- UV or gap-strength? Not gap-strength: it holds in free Maxwell (gapless) and never uses a gap (the gap enters only through (B1′) via ν < 1). "UV" is the wrong label for SU(2): uniformity in
  P and in the period with complex sources is an infinite-volume ANALYTICITY statement; only its local part (ζ zero-free at a fixed calibrated r) is a composite-renormalization statement.
- Toy caution (N): x47_free.py has one soft mode (ω = 2π/P) carrying the vacuum response with coefficient √ω and NO box factor P^{−3/2}, i.e. it models a zero-momentum source (the retired clover
  slab), not P_q: ‖M‖/V_s = 4.8, 2.3, 2.5, 6.3, 19 at P = 4, 8, 16, 32, 64 (40 at P = 128 in an inline rerun), by Bose enhancement of soft quanta. For the localized P_q the box factor suppresses
  this; the P-uniform free-field statement is the Gaussian check above.
- What is provable now, and what needs published RG input:
  - Proved (V): Lemma TILE (exact equivalence, C_δ ≤ C_TILE ≤ 2(1 + C_δ); P₀ rank one by Perron–Frobenius), Lemma SRC′ (given (SRC-K′)), and their assembly into M101 via X46.
  - Free fields: (SRC-K′) holds (C, Gaussian sketch above).
  - SU(2): (SRC-K′) splits into (i) ζ zero-free at a fixed calibrated r, uniformly in a (composite-operator renormalization, OPEN) and (ii) the interaction-remainder bound on W, extensive in
    insertions, uniform in a, P and the period (infinite-volume analyticity with complex sources, OPEN). Bałaban's published bounds are fixed-volume and extensive in the volume and do not
    control Z(λ)/Z(0) to O(n) (OPEN/GUESS that they extend). Σ1′ stays OPEN.
- So the single remaining source inequality is (SRC-K′) (+ Σ1′). It is abelian-true and not gap-strength; the gap-strength input of Theorem B stays (B1′). Not huge.
