# M112: monotonicity or comparison for the seed quantity z: what holds, what is refuted, why none closes (B1)
(after adversarial review REVIEW-M112.md: HOLD WITH FIXES, verdict unchanged; all fixes applied)
Notation: f_S(t) = log Tr T_S^t on a fixed spatial torus S³ (gauge-invariant space), z_S(t) = 2f_S(t) − f_S(2t); the seed is z(n) = z_{2n}(n).
(T) = positive trace-class transfer in every direction (Wilson: yes). Scripts: m112/z_free_fields.py, m112/z_fixed_shape.py.

1. In time at fixed spatial torus (V). f_S is convex in t (log-sum-exp), so dz_S/dt = 2f_S′(t) − 2f_S′(2t) ≤ 0; limit log g (g = top multiplicity),
   so z_S ≥ log g. This is a different fact from "ν decreasing" (termwise; neither implies the other). Theorem B uses ν decreasing and Dot's Steps
   1, 2, 8, not this. Free Maxwell, S = 8: z_S(t) = 301, 52.3, 11.6, 3.27, 0.43, 0.076 at t = 1, 2, 3, 4, 6, 8.
2. In the seed shape (status: OPEN for (T)-theories; V for time-only families; conditional dyadic version V, Dot).
   Under (T) RP does relate different shapes: Dot's Step 3 is an exact identity across shapes, Step 8 (free-energy density nonincreasing in each
   side) compares different S, and Steps 4–7 give z(n) ≤ 0.022 ⇒ z(2n) ≤ 43z(n)² < z(n) (V, M106). Unconditional monotonicity of z(n) in n for
   (T)-theories is OPEN, with no counterexample. A family positive in time only (arbitrary T_S with second ratio e^{−Δ_S}) can make z(n) increase
   (V, but such a family need not satisfy (T)). At fixed t, z_S grows roughly like |S| (Maxwell t = 2: 5.59, 52.3, 182, 436, 1480 at S = 4, 8, 12,
   16, 24); in the seed shape free Maxwell gives 5.59, 4.36, 3.27, 2.41, 2.17, 2.08, 2.04 at n = 2…12 (limit 1.9433), the 4D massive scalar also
   decreases. GUESS: deconfined 4D Z2 gauge theory just above β_c could make z(n) increase toward log 8 if small-n flux splittings are not small.
   Either way, monotonicity in n at fixed β would not help: (B1) needs the value at n = L/a(β), uniformly in β.
3. In β at fixed n₀ (V). dz/dβ = 2⟨S_W⟩_{n₀×S} − ⟨S_W⟩_{2n₀×S} (per-site constants cancel); RP gives no sign; its sign is the finite-size interaction
   measure (C: heuristically positive). At β = 0 the transfer is the projection on constants, Z ≡ 1, z = 0; for β > 0 the kernel is strictly
   positive, so the top eigenvalue is simple (Jentzsch) and ν > 0, z ≥ log(1 + ν) > 0. So "z nonincreasing in β" is refuted. "z nondecreasing in β"
   is unproved and points the wrong way: at fixed n₀ the zero-mode quantum mechanics has level spacing → 0 as β → ∞, so ν(n₀) → ∞ and z → ∞ (C).
4. In a at fixed physical L: (A) z_{a′}(L/a′) ≤ z_a(L/a) for a′ < a along a line of constant physics (at β ≤ 1.2 that line is a scale-setting
   convention). If true, (B1) would follow from one coarse instance: a√σ ≈ 1.1 at β 1.2 (C; u = I₂/I₁ gives 1.12, −log(β/4) gives 1.10), so n = 2.
   But that anchor has zero margin: D19's frontier β ≤ 1.21 is leading wrapping surfaces (optimistic); a convergent expansion needs β ≲ 0.08.
   Tests:
   - Free Maxwell (no scale; (A) = z(n) nonincreasing in n): consistent (§2).
   - Scale-blind transports ("β′ > β, n′ ≥ n ⇒ z_{β′}(n′) ≤ z_β(n)"): with no slack already refuted on SU(2) by §3 (n′ = n, β = 0). Versions with
     slack ε are refuted by compact U(1) (C overall): at the rigorous small end β ≤ 1.6·10⁻³ the seed is proved (M99 (i)) and z → 0 along dyadic n
     (V, Dot), while in the Coulomb phase (rigorous only at large β, β ≥ β_FS; Guth, Fröhlich–Spencer) z ≥ 1.83 at every n (V for the Maxwell
     factor, M98 §3; compact Villain adds ≥ 0, C; the Wilson U(1) transition ≈ 1.011 and Villain's ≈ 0.64 are numerical). This is M99's no-go in
     seed language (M96 class (a)).
   - Scale-aware (A) is a sufficient condition that CONTAINS the crossover: strictly stronger than (B1), with mesh ratios 2^k for Lemma BI; as an
     exact monotonicity through scaling violations it has no reason to hold (GUESS: leading strong coupling m₀₊₊ ≈ 4.5√σ at β 1.2 vs ≈ 3.7√σ in the
     continuum). Its natural weakening, threshold preservation, is (B1) by induction. Across β, Lemma BI turns (A) into a comparison of the exact
     2-step marginal with Wilson at the matched coarse β; no inequality compares z for two different actions (C), and the sup-norm route costs
     32 n_c⁴ (M111 §4).
5. Other standard tools (C, one line each; none gives anything new).
   - Free-energy density monotone in volume: Dot's Step 8. With z = 16n⁴[f_short − f_long] it gives z ≥ 0 only; an upper bound needs an
     exponentially small finite-size pressure excess, which is gap strength.
   - Chessboard / multi-direction RP: gives only Dot's conditional propagation (bounds log Z of doubled tori from above only).
   - GKS / Ginibre (U(1), Z2): monotone in couplings on one torus, but re-gluing the period is not a coupling change, so no sign; for SU(2)
     GKS-II fails (M8).
   - Convexity of log Z in β: z is a difference of convex functions, so no sign.
6. Verdict (C). No monotonicity or comparison closes (B1). The exact ones (§1, and Dot's conditional dyadic step) are already in Theorem B.
   Fixed-n₀ β-monotonicity is refuted (decreasing) or points the wrong way (increasing). Scale-blind a-monotonicity is refuted (§3, compact U(1));
   the scale-aware version contains the crossover. Nothing to attempt as a proof.
