# X51: what the zero-free source bound is still needed for, and its order-g² test (Lane C, 24 Dec 2026)
Coordinator form (11:41 UTC): after X50, say exactly what the zero-free bound is still needed for, then test it. Tracks: identity
solver/breaker (solver/), perturbation + compact-toy specialist (pert/; its run was cut by the usage limit at 17:22 UTC, outputs kept,
no report). Labels: V proved, C computed and re-checked, N numerics/toy only, GUESS.

## 0. Result
1. (V) On the #210 route the zero-free bound is needed for nothing (X50 §6). Its one real use: it gives Theorem B (ii) in its
   STRONGER form, sup over all a ≤ a₀ at each late period, without (EB_δ) and without the accepted-family convergence premise.
2. (V) Lemma X51.1: for four centred separated insertions, ⟨X₁X₂X₃X₄⟩_P = ∂₁∂₂∂₃∂₄W(0) exactly, so |·| ≤ e^{4K}/r⁴
   (two-point: e^{2K}/r²). Leibniz: ζ_k depends only on λ_k, each variable is hit once, ζ_k′(0) = ⟨X_k⟩_P = 0, so only the term with
   all four derivatives on W survives. Cauchy on the polydisc. (Corrected per main's review REVIEW-X51-H4.md: the identity holds for ANY analytic slab family with K′(0) = X_s, centred or not:
   ∂_k log W(0) = 0 automatically since ζ_k′(0) = ⟨X⟩_P by cyclicity, and ∂⁴W(0) = Σ_S M_S(−μ)^{4−|S|} is the centred four-point.
   'Centring invariance of W' holds only for tilt families and is not needed.) The exponential tilt is not needed: any analytic slab family with K(0) = untilted slab and
   K′(0) = X_s gives the same identity. The 16 X50 terms equal Σ±∂⁴W(0) to 1e−11 (C).
3. (V) Corollary X51.2: in X50's exact inequality,
     sup_{a≤a₀} [F(u+b)/F(u) − e^{−bm}] ≤ 4·sqrt(Z_P)·e^{2K}·sqrt(ν(P))/(r²V_s) ≤ 4√2·e^{2K}·sqrt(0.832)·e^{−m(P/2−a₀)/2}/κ_s,
   using Ccluster/Z_P ≤ 16e^{4K}/r⁴ (triangle inequality over the 16 terms), F ≥ V_s (vacuum row, HΩ = 0), Z_P ≤ 1.832 and B1's
   ν(P) ≤ 0.832e^{−m(P/2−a)} (P ≥ 4(L + a₀)). So Theorem B (ii) as written holds under B1 + (SRC-K′) + (Σ1′_B), no (EB_δ).
   Uniformity used: one K for all a ≤ a₀, P ≥ P₁ and the 16 placements (with lattice rounding of s′, r_arm, 2δ − r);
   δ_min ≤ min(s′, r_arm); κ_s = inf over a AND P (X49 wrote the inf over a only; the P part is an added assumption); positive
   transfer; Hermitian X_s. r alone need not be uniform, only r²V_s.
4. (V) What the corollary really uses is one number:
     (H4)  Λ₄ := sup_{a≤a₀, P≥P₀} |Ccluster|/(Z_P V_s²) < ∞,   giving  ratio ≤ e^{−bm} + sqrt(Λ₄ Z_P ν(P)).
   (SRC-K′) + (Σ1′_B) ⇒ (H4) with Λ₄ ≤ 16e^{4K}/κ_s². The converse fails (C, UV-contact model: X = X_IR + Λ·Y with Y coupling Ω to one
   state at energy Λ² + 4; exp-tilt zero radius ≈ 1.6/Λ, r²V_s = 2e−3 at Λ = 30, corollary bound 3.6 (useless), while
   Ccluster/(Z_P V_s²) = 0.019 and the true error is 1.8e−6). So (SRC-K′) + (Σ1′_B) is strictly stronger than needed: a contact term
   that separated correlators never see can kill the zero-free radius. (H4) is the right source input for the uniform form.
   Numerics (C): 160 random finite models, four tilt families: 0 violations; slack 30–3600 per term, 1.7e3–1.7e5 on the cluster.
5. Order-g² / compactness test of (Σ1′_B) (pert/, N unless stated):
   - g = 0, free lattice Maxwell in d = 4 (x51_maxwell4d.py; X = smeared F10F20 + F13F23, radius-1/4 bump, Feynman gauge, gauge
     invariant F only): ||B|| = 109.7, 112.6, 114.5 and ||B||/||h||_∞ = 0.446, 0.458, 0.465 at N = 16, 20, 24 (bounded by ||h||_∞ up to
     a constant: F·C^{1/2} is a bounded map, Riesz-type; V); Var X·a⁴ ≈ 77–78 (contact divergence a^{−4}, as X49 said); V_s = 0.237,
     0.223, 0.218 (converging, nonzero); r²V_s = 4.9e−6, 4.4e−6, 4.15e−6. Bounded below with a slow drift consistent with ||B||
     saturating (C at three meshes; a → 0 limit not reached). Small in absolute size, so the constant in Corollary X51.2 is large
     (Λ₄ bound ~1e12) but finite.
   - Compact toy (U(1) pendulum chain, the 1D analogue of a kinetic composite with a^{−1} contact variance; ζ entire, zeros found by
     the argument principle). Along an asymptotically-free-like trajectory g² = 2/log₂N: first zero at 1.0002, 0.9989, 0.9993 × the
     Gaussian branch radius r_G at N = 16, 32, 64; κ = r²V_s = 3.87e−4, 3.81e−4, 3.81e−4, stable. At fixed g² = 0.5: r₁/r_G =
     1.000, 0.998, 0.998, 0.998 (N to 128), κ 3.87e−4 → 3.62e−4. At fixed g² = 1.5: r₁/r_G = 1.004, 0.991, 0.991, 0.977, 0.922
     (N to 256), κ 3.20e−4 → 2.28e−4, DRIFTING DOWN. So compactness puts the first zero at the Gaussian branch point at weak
     coupling, but at fixed strong coupling the zeros creep toward 0 as a → 0: exactly the failure mode X49 named. In 4D the
     smearing scale (radius 1/4) sits at O(1) running coupling, so the toy says (Σ1′_B) is the doubtful half there (GUESS for 4D).
   - Order g² heuristics (GUESS, not written out): multiplicative renormalization drops out of κ_s (scale invariant); identity mixing
     is removed by centring; additive mixing among dimension-4 operators has coefficients g²log(aμ), which stay O(1) along the
     trajectory. None of these sends κ_s to 0 at order g². What can is the nonperturbative zero drift seen in the strong toy.

## 1. Answer for the queue
- Needed for the #210 route: no (V given X50's hypotheses).
- Needed for existence or nontriviality of the limit: no; nontriviality is #64/#210 positivity (Freg > 0), not analyticity.
- Needed for Theorem B's sup_{a≤a₀} form: one sufficient route, and the right replacement is (H4), weaker than (SRC-K′)(exp) + (Σ1′_B) and avoiding the
  contact-term failure; (H4) and (EB_δ) are INCOMPARABLE as far as shown (EB_δ allows growth of C_δ(P) at a rate < m(1−θ),
  bounded Λ₄ forbids growth); (H4′) sup_{a≤a₀} Ccl/(Z_P V_s²) = o(e^{m(P/2−a₀)}) already suffices. (H4) also gives the uniform form without the Lean convergence premise.
- Order-g² test of (Σ1′_B): passes at g = 0 in 4D Maxwell (C, three meshes) and along a weak-coupling trajectory in the compact toy
  (N); fails to be uniform at fixed strong coupling in the toy (N). Not huge.

## 2. Next falsifiable step
Compute Λ₄(a) for smeared free Maxwell :F²: with exact Wick sums at fixed (s′, r_arm, τ) as a → 0 (reuse x51_maxwell4d.py and X50's
free-field code). If Λ₄ diverges, the uniform route fails even for the abelian theory; if it stays bounded while r_a²V_s drifts, replace
(Σ1′_B) by (H4) everywhere. For SU(2), (H4) at β ~ 2.3–2.7 is a Monte Carlo question of the D33 type (separated four-point over V_s²).
