# X43: X9's (ρ) and thermal tail for the actual registered clover source: what is uniform in a, and two exact obstructions in P and in s (Lane C, Dec 24)

Main's M99/M100 queue item for Lane C (main named it X40; renamed X43 because Lane C's X40 is the d = 4 hole count). M100 narrowed it to: (ρ) for the actual clover source on
low states plus the thermal tail, uniformly in a, with V_s ≥ cP³ tracked as P grows, or an exact obstruction. Scripts x43_freefield.py, x43_lnZ.py. Labels V; C; N; GUESS.

## 0. Result (v2, after adversarial review)
- Headline: NO obstruction to #210's normalized ratio was found. What X43 finds is that X9's UNNORMALIZED residual (RTC) is the wrong object as the box grows, and the right residual is
  the Z-normalized one. The open inputs for the actual clover source are (ρ_P) uniformly in P, the normalized retention bound U ≥ c Z V_s, (UV-Z) and Σ1′. (ρ) itself is not proved.
- Exact form (V): R_{l₀}(s) = U_{l₀}(s) − V_s − V_{l₀} (D₀₀ = 0, |D₀ₙ| = |Dₙ₀|). Erratum for X9: X9 §3's R has P_{≥1}, but X9's ρ_E* (§0, §3) omits it; with j = 0 included the vacuum
  terms are counted twice and ρ grows like e^{sE_V} for trivial reasons. The right ratio is with P_{≥1}, as below.
- Free-field lemma (V): for a free bosonic field and a zero-momentum ":φ²:"-type composite (pair creation/annihilation; the number-conserving part commutes with H), for every n,
      ‖P_{≥1}e^{−sH/2}D*|n⟩‖² ≥ e^{−(s+2b)E_n}V_s.
  (Creation components of different pairs land in different occupation states; creation and annihilation change N by ±2 so they are orthogonal; V_s comes from creation only; zero
  mode and self-paired modes: √((n+1)(n+2)) ≥ √2.) Summed: R_{l₀}(s) ≥ V_s(Z(l₀+s+2b) − 1), and including n = 0, U_l(s) ≥ Z(N)V_s with N = l + s + 2b the period.
- What this says about box size (V for the free field): ln Z grows like P³ (x43_lnZ.py: ln Z(4) = 0.19, 0.72, 5.5, 44 at P = 4, 8, 16, 32, m = 0.5), so X9's unnormalized
  R_{l₀}(s)/V_s ≥ e^{cP³e^{−m′(l₀+s+2b)}} − 1 blows up with P at fixed l₀. BUT the blow-up sits entirely in the disconnected factor Z(N), common to numerator and denominator of #210's
  ratio F(u+b)/F(u); X9's Lemma S1 discards it by bounding the denominator below by V_s alone. Referee check (free lattice, m = 0.5, b = 1, s = 2, l = 3): ln Z(N) = 0.03, 0.31, 1.03, 2.44 at
  P = 4, 16, 24, 32 while U/(Z(N)V_s) = 1.435, 1.193, 1.192, 1.192, flat. So this is an obstruction to the UNNORMALIZED S1/S3 bound only.
- Corrected residual (C): replace X9's (RTC) by K̃ := U_{l₀}(s)/(Z(N)V_s) bounded uniformly in a (and in P for the ordered limit), and replace S1's denominator bound U ≥ V_s by the
  normalized retention U_l(s) ≥ c·Z(N)·V_s. The latter is V for the free field (the lemma above) and a NEW input for interacting theories (GUESS: it is a cluster property of the
  thermal state, ⟨D e^{−sH}D*⟩_thermal ≥ c⟨D e^{−sH}D*⟩_vac). With it, X9's l₀ ≥ (3/m′)ln P condition is not needed.
- Arm length (V free; GUESS for SU(2)): (ρ) is not s-uniform: de-excitation below the vacuum response's threshold gives ρ_n(s) ≳ e^{s(E_V − E_j)} (free check: rate 0.71 ≈ m for
  E_V = 2m, E_j = m; x43_freefield.py). Harmless and not new: X9 fixes s before l, and if s ∝ P it is X23/X27's Δ_sel < 2m condition already on the board. The clover analogue
  e^{s(m₂ − m₀)} is GUESS.
- a-uniformity (V free, partial): at fixed physical box and arm ln Z converges (0.0262, 0.0235, 0.0230, 0.0228 for P = 8, 16, 32, 64 lattice sites at physical P·m = 4, x·m = 4). Units: P,
  s, l and b must be physical (with b fixed in lattice units the filter factor 1 − e^{−2bω} ≈ 2bωa sends V_s → 0); V_s ∝ (physical volume)·c(s) is expected, not checked here.
- Order of limits (C): #64 takes a → 0 at fixed P, then P = N → ∞. So C(s, P, E*), the count of states below E* and the tail need control uniform in P as well; (ρ_P) is per P and
  does not give that. With the normalized residual, the needed P-uniformity is that of thermal cluster properties, not of Z.
- For the actual clover source: nothing proved; the open inputs are listed in the first bullet. Not huge.

## 1. Details
- Free field setting: H = Σ_k ω_k a_k†a_k; A = Σ_k c_k(a_k a_{−k} + a_k†a_{−k}† + 2a_k†a_k) (zero momentum; the k = 0 mode with a_0² + a_0†²). [T^b, a†a] = 0, so D only sees pair
  creation and annihilation. D*|n⟩'s creation component on the pair (k, −k): amplitude c_k√((n_k+1)(n_{−k}+1)) ≥ c_k (k = 0: √((n+1)(n+2)) ≥ √2, the vacuum's), filter factor
  e^{−bE_n}(1 − e^{−2bω_k}) in absolute value, arm weight e^{−s(E_n + 2ω_k)}. Summing over k gives ≥ e^{−(s+2b)E_n}V_s. All these components have j ≥ 1. Sum over n ≥ 1 with e^{−l₀E_n}.
- ln Z ≥ Σ_k e^{−xω_k} ≥ #{k: ω_k ≤ Ω}·e^{−xΩ}, and #{k: ω_k ≤ Ω} ~ (P/2π)³·vol{ω ≤ Ω}: ∝ P³.
- De-excitation: n = (n₀ = 1, n_k = n_{−k} = 1), A's annihilation of (k, −k) gives j = (n₀ = 1) at energy m, weight e^{−sm}, against V_s ≲ e^{−2s·min(m, ω_k)}: ratio ∝ e^{s(2min − m)}.
