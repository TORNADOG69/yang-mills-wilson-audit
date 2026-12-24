# X14: testing X13's one intermediate candidate, single smeared loops (Lane C, Dec 23)

Follow-up to X13. Question: is (F3-single) (each single smeared loop of size ≤ ℓ has mean energy ≥ min(σ_*ℓ, m_*) − C/ℓ) a lemma that is weaker
than the gap but still useful? Labels: V; C; N; GUESS. Script x14_check.py (SU(2) trace identity 2000/2000; effective-mass toy). Adversarial review applied: the spanning
step needed winding loops and a stated sector; (F3-E) is relabelled (F1-loop); the headline was softened.

## 0. Result

- Two statements, and they come apart.
  - (F1-loop): the spectral form of X13's (F1), restricted to single loops. Euclidean insertions e^{−tH}WΩ are not in any bounded-diameter
    time-zero span (no Reeh–Schlieder on the lattice), so this is not a reading of X13's (F3); it is (F1) for loops. (F1-loop) ⇔ gap in the
    zero-flux sector of an untwisted box, using loops of even total winding (V in finite volume; C in infinite volume). Close to a tautology.
  - (F3-0): X13's (F3-single) as stated (time-zero, spatial smearing). It bounds each loop correlator only at Euclidean time 0, and log-convexity
    carries nothing from t = 0 to t > 0 (V). So per-loop spectral reasoning gives no implication (F3-0) ⇒ gap. With extra input it is open (N).
- It correctly rejects 4D U(1) and the R10 product (C). Whether every-loop (F3-0) forces a gap in an actual theory is UNKNOWN, as in X13; the toy
  shows only that one measure can pass at t = 0 with a tiny gap.
- Closing queue item 3: the closed-flux lemma has no form found that is both weaker than the gap and usable by per-loop reasoning. Not huge.

## 1. (F1-loop) ⇔ gap in the zero-flux sector (V in finite volume)
- For a single loop W, let C_W(t) = ⟨(W − ⟨W⟩)Ω, e^{−tH}(W − ⟨W⟩)Ω⟩ = ∫e^{−tE}dμ_W(E). The state e^{−tH}(W − ⟨W⟩)Ω is the Euclidean insertion of W at
  time −t; its spacetime extent is max(d_W, t).
- Its mean energy is m_eff(2t) := −C_W′(2t)/C_W(2t) (spectral theorem; V). On the lattice t ∈ aℕ; interpolate C(s) = ⟨v, T^{s/a}v⟩ (Wilson T is
  positive and compact, so H = −a⁻¹log T has discrete spectrum; for a non-positive T use T²).
- m_eff is nonincreasing (log-convexity of C_W; Lemma LC's mechanism) and tends to inf supp μ_W as t → ∞ (V, standard; toy: meff(100) equals the
  lightest energy present, whatever its weight).
- (F1-loop) for all ℓ ≥ ℓ₀ with t = ℓ gives inf supp μ_W ≥ m_* for every single loop W.
- Spectral supports pass to sums: if 1_{[0,m)}(H)v₁ = 0 and 1_{[0,m)}(H)v₂ = 0 then 1_{[0,m)}(H)(v₁ + v₂) = 0 (V). So the bound holds on the closed
  span of {(W − ⟨W⟩)Ω}.
- Single loops span (V for SU(2), finite periodic untwisted box): trA·trB = tr(AB) + tr(AB⁻¹) (checked 2000/2000), and loops at different base
  points are joined by a path and its reverse, so tr U₁·tr(pU₂p⁻¹) is a combination of γ₁pγ₂^{±1}p⁻¹. Fundamental traces generate the SU(2) spin
  networks, dense in the gauge-invariant L² (Peter–Weyl/Giles), and Ω is bounded and positive, with the empty loop giving constants.
  - Winding loops are required: contractible loops are constant on flat connections and miss Polyakov-loop functions such as (tr P)².
  - Odd-winding loops have ⟨W⟩ = 0 and leave the zero-flux sector. So the zero-flux sector is spanned by loops of even total winding.
  - In small boxes electric-flux and torelon states sit far below m_*, so (F1-loop) over ALL loops fails there, consistently.
  - 't Hooft-twisted boxes are a different Hamiltonian and are not covered (relevant to #320).
- Hence (F1-loop) ⇒ zero-flux gap ≥ m_*; and gap ⇒ (F1-loop) since m_eff ≥ inf supp (V).

## 2. (F3-0) gives no leverage (V as logic)
- (F3-0) bounds m_eff(0) = −C_W′(0)/C_W(0) only.
- Log-convexity makes m_eff DECREASING, so a lower bound at t = 0 is the weakest point of the curve and propagates to no t > 0.
- Toy (script): a spectral measure with weight ≤ 10⁻² on a light state at energy ≤ 0.05m and the rest in [m, 5m] has m_eff(0) ≈ 3m (passes any
  (F3-0) bound with m_* ≤ 3m) while m_eff(∞) is the light energy. So (F3-0) is compatible with an arbitrarily small (or zero) gap whenever the
  light weight is small. It distinguishes a gapped theory from a gapless one only through the light-state weight fraction, which it does not
  bound.
- (F3-0) correctly rejects 4D U(1) and the R10 product, because there the photon weight of a smeared loop is O(1) (C).
- The toy is one measure, not a theory where every loop passes (F3-0) with a small gap. So "(F3-0) ⇒ gap" for actual theories stays UNKNOWN.
- Getting from (F3-0) to the gap would need control of the light-weight fraction, i.e. of C_W at large t. That is the gap again.

## 3. For the board
- (F1-loop), the spectral form on single loops, ⇔ zero-flux gap (V in a finite untwisted box with even-winding loops; trA trB = tr AB + tr AB⁻¹).
- X13's (F3-single) at time zero bounds only m_eff(0); log-convexity makes m_eff decrease, so per-loop reasoning gives nothing. "(F3-0) ⇒ gap" for
  actual theories is unknown.
- Queue item 3 closed as a precise obstruction for per-loop reasoning.
