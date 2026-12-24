# M112 DRAFT: monotonicity or comparison for the seed quantity z: what holds, what is refuted, and why none closes (B1)
Notation: f_S(t) = log Tr T_S^t on a fixed spatial torus S³ (gauge-invariant space), z_S(t) = 2f_S(t) − f_S(2t); the seed is z(n) = z_{2n}(n).
Scripts: m112/z_free_fields.py, m112/z_fixed_shape.py.

1. The one exact monotonicity: in time at fixed spatial torus (V). f_S is convex in t (Hölder / log-convexity of Tr T^t for positive T; RP gives
   T ≥ 0). So d/dt z_S(t) = 2f_S′(t) − 2f_S′(2t) ≤ 0: z_S(t) is nonincreasing in t, with limit log(multiplicity of the top eigenvalue), 0 when it
   is simple. This is equivalent to ν being decreasing (M111 §2) and is already used inside Theorem B. Free Maxwell, S = 8: z_S(t) = 301, 52.3,
   11.6, 3.27, 0.43, 0.076 at t = 1, 2, 3, 4, 6, 8.
2. No monotonicity in the spatial torus, so none in the seed shape from RP alone (V for the abstract statement; free fields as illustration).
   RP and log-convexity act on one transfer T_S; they relate nothing across different S. Abstract counterexample (V): any family of positive
   trace-class T_S is reflection-positive in time, and choosing T_S with a second eigenvalue ratio e^{−Δ_S}, Δ_S decreasing fast in S, makes
   z(n) = z_{2n}(n) increase in n. At fixed t the free-field z_S(t) grows roughly like |S| (thermal pressure at T = 1/t): Maxwell t = 2,
   z_S = 5.59, 52.3, 182, 436, 1480 at S = 4, 8, 12, 16, 24. In the seed shape the two effects compete (free Maxwell and the 4D massive scalar
   happen to give z(n) decreasing: Maxwell 5.59, 4.36, 3.27, 2.41, 2.17, 2.08, 2.04 at n = 2, 3, 4, 6, 8, 10, 12, toward 1.943 from above).
   Physical counterexample to "z(n) nonincreasing in n at fixed β" (C, not computed): deconfined 4D Z2 gauge theory just above β_c, where the 2³
   electric-flux states on the torus become degenerate with splittings ~ e^{−c(2n)²}, so z(n) → log 8 as n → ∞ from below if the small-n
   splittings are not yet small. Either way, monotonicity in n at fixed β would not help: (B1) needs the value at n = L/a(β), uniformly in β.
3. In β at fixed n₀ (V, both directions dealt with).
   Exact derivative (V): dz/dβ = 2⟨S_W⟩_{n₀×S} − ⟨S_W⟩_{2n₀×S}, S = 2n₀ (plaquette sums; Z = ∫ e^{βS_W}). RP gives it no sign. Its sign is the
   finite-size interaction measure (C: positive heuristically, trace anomaly); for free Maxwell it vanishes on nonzero modes (z is
   β-independent there).
   "z nonincreasing in β" is refuted (V): at β = 0 the transfer is the projection on constants, ν = 0 and z = 0, while for β > 0 the top
   eigenvalue is simple and ν > 0, so z ≥ log(1 + ν(n₀)) > 0 (M111 §2).
   "z nondecreasing in β" is not refuted by free fields (Maxwell: flat), is unproved, and points the wrong way: (B1) is needed at large β, where
   at fixed n₀ the seed fails anyway (C: the weak-coupling limit is three Maxwell copies plus toron sectors, z ≥ 3·1.83 for n₀ ≥ 2).
4. In a at fixed physical L (the useful direction): (A) z_{a′}(L/a′) ≤ z_a(L/a) for a′ < a along SU(2)'s line of constant physics. If true,
   (B1) would follow from one coarse instance (n = 2 at β ≲ 1.2, where D19's cluster expansion converges, a√σ ≈ 1.1 by strong-coupling σa² ≈
   −log(β/4), C). Tests:
   - Free Maxwell (no scale, so (A) is "z(n) nonincreasing in n"): consistent (numbers in §2).
   - Compact U(1) refutes every β-monotone transport that does not use the scale function, i.e. any statement "β′ > β and n′ ≥ n ⇒
     z_{β′}(n′) ≤ z_β(n)": at β < 1 (confined, mass gap; C, cluster expansion) z_β(n) → 0 as n → ∞, while at β > 1.01 (Coulomb) z ≥ 1.83 at every
     n (V for the Maxwell factor, M98 §3; compact Villain adds ≥ 0, C). This is M99's no-go in seed language, and places such a statement in
     M96 class (a).
   - So (A) must use SU(2)-specific input. RP and log-convexity act within one β; across β, Lemma BI turns (A) into a comparison between the
     exact 2-step marginal at fine β and Wilson at the matched coarse β, at equal coarse size. No correlation inequality compares z for two
     different actions (none known, C), and Dot's sup-norm robustness costs 32 n_c⁴ (M111 §4). (A) is the crossover restated (M97), not a tool.
5. Verdict (C). No monotonicity or comparison for z closes (B1). The only exact one (in t at fixed S, §1) is already used. Fixed-n₀ β-monotone
   statements are refuted (decreasing) or point the wrong way (increasing). In-a monotonicity along the line of constant physics would close it
   from one strong-coupling instance, but every version that is blind to the scale function is refuted by compact U(1), and the scale-aware
   version is the crossover. Nothing to attempt as a proof.
