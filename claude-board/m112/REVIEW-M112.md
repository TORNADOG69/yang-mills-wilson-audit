# REVIEW-M112 (adversarial). Overall: HOLD WITH FIXES
The verdict (§5: no monotonicity or comparison for z closes (B1)) survives. One headline in §2 is wrong as worded (Dot's own proof is a
seed-shape monotonicity from (T)), and several labels are too strong. Scripts rerun: z_fixed_shape.py and z_free_fields.py reproduce
every number in the draft. I also recomputed the continuum Maxwell seed limit: 2Σ_{m≠0} log coth(π|m|/2) = 1.9433.

## §1 Monotonicity in t at fixed S: OK, with FIX 1
- Convexity is V: f_S(t) = log Σ λ_r^t is a log-sum-exp of functions linear in t, for T ≥ 0. dz_S/dt = 2f′(t) − 2f′(2t) ≤ 0 is V. So is the
  limit z_S(t) → log g as t → ∞ (g = top multiplicity), which gives z_S ≥ log g.
- FIX 1: "equivalent to ν being decreasing" is wrong. ν(t) decreasing is termwise ((λ_r/λ₀)^t ↓) and weaker; neither implies the other.
  Theorem B uses ν decreasing (§4(d)) and Dot's Steps 1, 2, 8. It does not use dz_S/dt ≤ 0. Dot's Step 2 (d(D_i n) ≤ F(d(n))) is the
  quantitative same-axis doubling bound, valid only for d < log(1+√2). Say "a sibling of", not "equivalent to". Also, T ≥ 0 for Wilson is
  Lüscher (1977) / Osterwalder–Seiler (1978); "RP gives T ≥ 0" is loose but acceptable.

## §2 No monotonicity in the spatial torus: REFUTED as worded, FIX 2 (main)
- "RP and log-convexity act on one transfer T_S; they relate nothing across different S" is false under hypothesis (T): positive transfer
  in every direction, which is what Wilson has and what Dot uses. Dot's Step 3 is an exact cross-shape identity. Step 8's Schatten
  monotonicity (free-energy density nonincreasing in each side) relates different S. Steps 4–7 give a proved dyadic seed-shape
  monotonicity, conditional on the threshold: z(n) ≤ 0.022 ⇒ z(2n) ≤ 43 z(n)² < z(n) (V, M106).
- The abstract counterexample is V, but only for families positive in time alone. A family of 2-level T_S does not satisfy (T) in all
  directions. So it refutes "time-RP alone gives monotonicity in S", nothing more. "Any family of positive T_S is RP in time" is true but
  is not a fair stand-in for a lattice theory.
- Correct status: unconditional monotonicity of z(n) in n for (T)-theories is OPEN. There is no counterexample satisfying (T): free fields
  decrease, and Z2 is a guess. The below-threshold dyadic version is V and is already used. This does not change §5, because the
  conditional version needs the seed it would propagate.
- The free-field numbers are OK. z_S(2)/S³ = 0.087, 0.102, 0.105, 0.106, 0.107, so "∝ |S|" holds.
- FIX 3: the docstring of z_free_fields.py says the small-m massive scalar's z(n) "INCREASES with n for a while". Its own output decreases
  (5.79, 4.77, 3.93, 3.10, 2.69, 2.42 at m = 0.05). The "(M112 C3)" reference is stale.
- FIX 4: the Z2 example ("just above β_c", "if the small-n splittings are not yet small") is contingent: label it GUESS, not C. The
  ingredients are standard: β_c = ½log(1+√2) ≈ 0.4407, first order, 2³ flux/holonomy states split by ~e^{−c(2n)²}, z → log 8 if splittings →
  0 faster than 1/n. The monotone direction is not shown.

## §3 In β at fixed n₀: OK, with FIX 5
- dz/dβ = 2⟨S_W⟩_{n₀×S³} − ⟨S_W⟩_{2n₀×S³}, S = 2n₀, Z = ∫e^{βS_W}: V. Normalization constants per site cancel (2·8n⁴ = 16n⁴). It equals
  16n₀⁴·(plaquette density at T = 1/n₀ minus at T = 1/(2n₀)) on the same spatial torus. Sign heuristic only (C).
- β = 0: V. Lüscher's kernel integrates to the constant 1 when β = 0, so T = |1⟩⟨1| with normalized Haar measure. Constants are
  gauge-invariant, so P_G T = the projection on constants. Directly, Z ≡ 1, so z = 0.
- β > 0: the integrated kernel is continuous and strictly positive on a compact space. By Jentzsch / Perron–Frobenius the top eigenvalue is
  simple with a positive eigenfunction, which is gauge-invariant, so it is simple on the gauge-invariant space too. The rank is > 1, so
  ν > 0 and z ≥ log(1+ν) > 0. Refutation of "z nonincreasing in β": V (cite Jentzsch; simplicity is not even needed).
- FIX 5: "three Maxwell copies, z ≥ 3·1.83" is not supported. At fixed lattice and β → ∞ the measure spreads over the toron
  (flat-connection) moduli space. Charged modes live in twisted backgrounds, so they are not Maxwell copies. z of a moduli mixture is not
  additive (log of an integral). Replace it with a robust C statement: the zero-mode quantum mechanics on the moduli space has level spacing
  → 0 as β → ∞ (kinetic term ∝ 1/β), so ν(n₀) → ∞ and z ≥ log(1+ν) → ∞. That is enough for "the seed fails at fixed n₀ at large β".

## §4 In a along the line of constant physics: HOLD, with FIXES 6–9
- U(1) refutation: it refutes only scale-blind transports, as claimed (M99: for U(1) the AF-tuned map is β′ = β). Two points.
  (i) With no slack, the scale-blind statement is already refuted on SU(2) itself by §3: n′ = n, β = 0 gives z = 0 < z_{β′}. U(1) is
  needed only for versions with slack ε (M99's MONO). Say so.
  (ii) FIX 6: the overall refutation is C, not V-anchored. The Wilson U(1) transition is β_c ≈ 1.0111 (first order), but the Coulomb
  bound mixes actions: "compact Villain adds ≥ 0" uses the Villain factorization, Villain's transition is lower (≈ 0.64, numerical), and
  M99 says the Villain monopole factor is not a positive transfer, so large-β Villain z ≥ 1.83 is argued only. The Coulomb phase is
  rigorous only at large β (Guth; Fröhlich–Spencer), not down to 1.01.
- FIX 7: "β < 1 (confined, mass gap; C, cluster expansion)" overstates. A rigorous confined-phase gap for 4D compact U(1) exists only at
  small β (Osterwalder–Seiler). Up to 1.01 it is numerical. The refutation needs only the two rigorous ends. On the small end,
  z(2) ≤ 8064β² ≤ 0.022 at β ≤ 1.6·10⁻³ (M99 (i), V), so Dot gives z → 0 along dyadic n (V). On the large end, β ≥ β_FS (M99 (ii), C).
- FIX 8: "β ≲ 1.2, where D19's cluster expansion converges" is wrong. D19 is leading wrapping surfaces, labelled N/optimistic, frontier
  β ≤ 1.21 for n₀ = 2. Lane D (BOARD.md, "Certification") says a convergent KP expansion needs u ≲ 0.02, i.e. β ≲ 0.08, against
  u ≈ 0.28 at β = 1.2. So the anchor at 1.2 sits at the optimistic frontier with zero margin. a√σ: leading-order σa² = −log u with
  u = I₂(β)/I₁(β) = 0.283 gives 1.12; the −log(β/4) form gives 1.10. "≈ 1.1, C" is OK.
- FIX 9: (A) "is the crossover restated" should read "(A) is a sufficient condition that contains the crossover". Lemma BI needs a/a′ = 2^k.
  (A) is strictly stronger than (B1). As an exact monotonicity through scaling violations it has no reason to hold: at leading strong
  coupling m₀₊₊ ≈ −4 log u ≈ 4.5√σ at β = 1.2, against ≈ 3.7√σ in the continuum (GUESS). Its natural weakening, "threshold preservation"
  (z_a(L/a) ≤ 0.022 ⇒ z_{a/2}(2L/a) ≤ 0.022), is (B1) by induction. "Line of constant physics" at β ≤ 1.2 is a scale-setting convention
  (no scaling there); say so.

## §5 Missing candidates (the coordinator will ask). None gives anything new; add one line each.
- Free-energy density monotone in volume (Schatten): V, and already Dot's Step 8. Write z(n) = 16n⁴[f(n,(2n)³) − f((2n)⁴)]. Monotonicity
  gives z ≥ 0. An upper bound needs f(n,(2n)³) − f_∞ ≤ 0.022/(16n⁴), an exponentially small finite-size pressure excess: gap strength.
- Chessboard / multi-direction RP: gives Dot's conditional propagation (Steps 3–8), with no unconditional comparison of z across n or β.
  RP gives upper bounds on log Z of doubled tori only; z(2n) ≤ z(n) would need a lower bound on log Z((4n)⁴).
- GKS / Ginibre (U(1), Z2): monotonicity of positive-type expectations in the couplings on one torus. dz/dβ compares two different
  periodic tori. Re-gluing the period is not a coupling change, so no sign. For SU(2), GKS-II fails in general (M8). Nothing.
- Convexity of log Z in β: z = 2F_short − F_long is a difference of convex functions, so no sign.
- Already in the draft, and correct: Dot's sup-norm robustness 32 n_c⁴ (M111 §4).

## Labels / restating the gap
Nothing quietly assumes (B1). §4's (A) is openly a restatement-class item (with FIX 9). Change "§2 (V)" to "V for time-only families; OPEN
for (T)-theories; conditional dyadic version V (Dot)". Change §2's Z2 to GUESS. Change §3's weak-coupling bound per FIX 5. Change §4's U(1)
refutation overall to C (FIX 6–7).
