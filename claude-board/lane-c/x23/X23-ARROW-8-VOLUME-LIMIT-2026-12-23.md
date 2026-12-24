# X23: Arrow 8 (volume → ∞) stated precisely for #210's ordered limit (Lane C, Dec 23)

Board: Arrow 8 is "C, no separate obstruction known"; #210's ordered limit is mesh then period, and the volume step is not covered by #210 (M44).
Here the period P is the hypercubic box (spatial and temporal), so the volume limit is the period limit P → ∞ taken after a → 0.
Labels: V; C; N; GUESS. Adversarial review applied (two factual fixes: the thermal weight and the Maxwell pair gap).

## 0. Result
- Lemma P∞ (V). Let G_P(n) be the ordered-limit registered filtered shear at period P (physical units, n the separation). Suppose
  (A8a) the correlator converges, C_P(n) → C_∞(n) (hence G_P(n) → G_∞(n)) for every fixed n as P → ∞, and
  (A8b) there are q < 1, n₀ and a window w(P) → ∞ such that G_P(n + b) ≤ qG_P(n) for all P ≥ P₀ and n₀ ≤ n with n + b ≤ w(P).
  Then G_∞(n + b) ≤ qG_∞(n) for all n ≥ n₀. Spectral step (V): finite-P reflection positivity (positive Hankel kernels) survives pointwise limits, so
  k ↦ G_∞(n₀ + kb) is a positive moment sequence; G_∞(n₀ + kb) ≤ q^k G_∞(n₀) puts the support of any representing measure inside [0, q^{1/b}] (the finite-P
  measures may carry λ > 1 thermal weight, so no support in [0, 1] is assumed). Hence an infinite-volume shear-channel gap ≥ −log q/b (X16/X17 then give
  the full neutral gap under their inputs, C).
  Proof: fix n ≥ n₀; for P large, n + b ≤ w(P); pass to the limit. A growing window is needed: finitely many ratio inequalities cannot exclude
  a small mass near λ = 1.
- So Arrow 8 is exactly two inputs:
  - (A8a) existence of the infinite-volume continuum shear two-point function, pointwise in n (C: standard expectation; not on the board in any
    form; Bałaban's results are finite-volume or infinite-volume UV only, B-pub-COND);
  - (A8b) period-uniform q on a window growing with P. The natural window is n + b ≤ P/2 (periodic time, cosh symmetry).
- (A8b) is where the physics sits, and it has a named finite-P obstruction (from X18): at T = P, thermal pairs (X9's R term) enter the correlator.
  - e ≠ 0 torelons have E ≈ σP, weight e^{−σP²} → 0 under confinement (C); they also drop out under the e = 0 projection.
  - e = 0 thermal terms do not: the lightest e = 0 state (the glueball, mass m) gives transport-like ΔE ≈ 0 pieces with weight ~P³e^{−mP}. At n = P/2
    they lose to the vacuum term e^{−ΔP/2} only if Δ/2 < m (Δ the shear-channel gap). So (A8b) at late n needs the gap again (C).
  - Free Maxwell: the pair k = (0, 0, 1)·2π/P with polarizations x̂, ŷ has ⟨γγ|T₁₂|0⟩ ∝ −2k² ≠ 0, so the pair gap is 4π/P → 0 (the 2√2·2π/P of a
    first draft was the scalar value, where ∂₁φ∂₂φ needs k₁k₂ ≠ 0). At T = P thermal occupations are O(1). So q_P → 1 at n ~ P/2 and (A8b) fails, as it
    must (V as kinematics).
- X9/X12's flux-sector split survives every P: it is exact at each P. Sectors e ≠ 0 drop out of the ratio as P → ∞ if PΔF_e → ∞ (sufficient; necessity would also need nonzero e ≠ 0 shear matrix elements) (their relative weight
  is e^{−(l+s+2b)ΔF_e} with l + s ~ P), which is flux confinement (C). It is not needed for Lemma P∞.
- Not huge. It names Arrow 8 as (A8a) + (A8b); (A8b) at late n ~ P/2 is the gap again in disguise (e = 0 thermal weights ~P³e^{−mP} need Δ/2 < m).

## 1. Remarks
- Uniformity in the window matters: (A8b) only at fixed n (w(P) = const) would give the inequality for n ≤ const in the limit, not a gap.
- (A8b) is weaker than a uniform finite-P gap: it allows the finite-P spectrum to have low thermal or flux structure as long as the late ratio
  stays below q.
- The order of limits (a → 0, then P → ∞) is #210's; Lemma P∞ does not commute them.

## 2. For the board
- Arrow 8 = (A8a) infinite-volume continuum shear two-point function exists pointwise, + (A8b) period-uniform q on a window w(P) → ∞ (natural: n + b ≤ P/2).
  Lemma P∞ (V): (A8a) + (A8b) ⇒ infinite-volume shear gap ≥ −log q/b. (A8b) fails for free Maxwell (pair gap 4π/P), and at late n its finite-P control needs
  e = 0 thermal weights ~P³e^{−mP} to lose to the vacuum term, i.e. Δ/2 < m: the gap again.
