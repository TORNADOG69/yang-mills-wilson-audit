# Review: X51 Corollary X51.2 and its (H4) refinement (adversarial, 24 Dec 2026)
Inputs read: x51/X51-ZERO-FREE-BOUND-WHAT-IT-IS-STILL-FOR, X51-DRAFT-LEMMA, solver/REPORT.md + x51core.py + run1-4 and outputs;
x50/X50 §1-6; theorem-b/CONDITIONAL-THEOREM-B.md (§2, §3, §3′, §4(a),(d)); x53/X53 + its REVIEW.md.
Own check (not saved): 3000 random positive-transfer models: ratio − e^{−bm} ≤ sqrt(Ccl·ν)/F ≤ sqrt(Λ₄ Z_P ν), F ≥ V_s, and
Ccl(r = η) ≤ Ccl(r). 0 violations, worst ratio of actual error to bound 0.048.

## Overall: HOLD WITH FIXES
The claim survives. Under (B1) + (H4) + V_s > 0 (positive transfer, HΩ = 0, §1's identification), for each fixed aligned u:
limsup_P sup_{a≤a₀} F(u+b)/F(u) ≤ e^{−bm}. No (EB_δ), no Lean convergence premise. Nothing refuted. (H4) is a real independent
source input: X50's X + λY model with λ = e^{mP/2} breaks it with B1 intact. It is not gap-strength: free Maxwell is gapless and (H4)
still holds. It does not restate the gap.

## Per claim
(1) Algebra: OK. X50's error term is sqrt(Creg ν)/(sqrt(Z_P) Freg) = sqrt(Ccl·ν)/F exactly, with Ccl := Tr(P_{2η−r} A P_r A)
    (unnormalized, no κ⁴). κ⁴ and κ² cancel. Then Ccl ≤ Λ₄ Z_P V_s² and F ≥ V_s give ≤ sqrt(Λ₄ Z_P ν). F ≥ V_s is the i = 0 row of
    Σ e^{−lE_i−sE_j}|D_ij|² and needs HΩ = 0. Λ₄ is invariant under X → cX and under the normalization of T. The draft's constant 8
    (from Z_P ≤ 2) is valid but loose. X51 §0.3's 4·sqrt(Z_P) ≤ 4·sqrt(1.832) is right. Λ₄ must use the same X in Ccl and V_s.
(2) Uniformity in a: OK. §4(d) gives ν(⌈N/2⌉a) < 0.832 for every a ≤ a₀ when P ≥ 4(L+a₀). With the gap m from (i), and
    P − ⌈N/2⌉a ≥ P/2 − a/2, this gives ν(P) ≤ 0.832 e^{−m(P/2−a)} ≤ 0.832 e^{−m(P/2−a₀)}, uniform in a. The other inputs are
    Z_P ≤ 1.832, the step V_{s+b} ≤ e^{−bm}V_s (P_bΩ = Ω plus the gap) and m. All are uniform from B1. Everything else enters only
    through Λ₄. FIX (b) below: V_s > 0 used to sit inside (EB_δ) and must now be stated.
(3) Geometry: FIX. The gaps are {2η−r, s′, r, s′} + {0, b, 2b}, with η = P/2 − s′ − 2d. So Λ₄ = Λ₄(u, b, τ, r-rule): it depends on
    u through s′ = u and on the choice of r. The long arm grows with P, and the sup over P ≥ P₀ absorbs that. r must be a lattice
    multiple (r = a⌊r₀/a⌋) so that 2η − r is whole mesh steps, so the placements move by at most a with a. That is fine for a sup, but
    the rule must be fixed before the sup is taken. Since Ccl(r) decreases on (0, η], r = η is the weakest admissible choice, and it
    needs no convexity step.
(4) Lemma X51.1 and (SRC-K′) ⇒ (H4): OK, with one wording fix. The identity is stronger than stated. For ANY analytic slab family with
    K′(0) = X_s, centred or not, ∂_k log W(0) = 0 automatically (ζ_k′(0) = ⟨X⟩_P by cyclicity), and the mixed derivatives depend
    only on K′(0). So ∂⁴W(0) = Σ_S M_S(−μ)^{4−|S|} = the centred four-point. "W is exactly centring-invariant" is true only for tilt
    families, where a shift multiplies K by e^{−cλ}. It is false for the linear family, and it is not needed. Cauchy gives
    e^{4K}/r⁴ (n = 2). Λ₄ ≤ 16e^{4K}/κ_s² needs K and r_{a,P}(K) at the same radius, and κ_s as an inf over a AND P (X51 says so).
    "Strictly stronger" holds for the exponential tilt only (C, UV-contact model). For the linear family, four-insertion SRC-K′ is
    (H4) in disguise (run3).
(5) X53 Wick: OK as labelled. A 4-cycle has no self-loops, and Wick ordering removes the G_kk traces (the overlap inside one Y_k is
    harmless, since B_k is one matrix). So Ccl/Z_P = +⟨Y₁Y₂Y₃Y₄⟩_P is a polynomial in the off-diagonal G_ij only. The Fourier O(P^{−4})
    claim is consistent with Lyness-type midpoint error for a degree-0 singularity. "Λ₄ < ∞ for smeared free Maxwell" is V only given
    kernel facts; the joint sup over (a, P) is C. FIX: it also needs inf_{a,P} V_s(a,P) > 0 on the P³ spatial torus, not just
    V_s^cont > 0 (the numerics are on a 4×1³ box). Free Maxwell tests (H4) only, not the corollary (B1 fails there).
(6) (H4) versus (EB_δ): FIX the wording. No implication either way is shown. (EB_δ) allows C_δ(P) to grow at a rate < m(1−θ); bounded
    Λ₄ forbids growth. X50's λ = e^{mP/4} model appears to satisfy (H4) while violating (EB_δ)'s rate (GUESS, not run here). Call (H4)
    an alternative source input, "weaker than SRC-K′(exp) + Σ1′_B", never "weaker than (EB_δ)". (H4) is also stronger than needed in
    P: (H4′) sup_{a≤a₀} Ccl/(Z_P V_s²) = o(e^{m(P/2−a₀)}) suffices.

## Fixes
a. Define Ccluster = Tr(P_{2η−r}AP_rA) (no κ), with V_s from the same X. State (H4) for each aligned u, with an explicit lattice rule
   for r (r ∈ [δ_min, η]). P ranges over registered periods, P/a ∈ ℕ, P ≥ P₀ ≥ max(4(L+a₀), 2(s′+2d+r)).
b. Add V_s(a,P) > 0 for all a ≤ a₀, P ≥ P₀ to (H4). It gives F(u) > 0, and Λ₄ is undefined without it.
c. In the no-Lean form, B1 is Theorem B's B1 on the registered family (β depends on a only). The (N, p)-trajectory caveat belongs to
   B′ only; X51 §0.3 mixes the two.
d. Lemma X51.1: replace the centring-invariance sentence with the family-free cumulant argument in (4).
e. Do not call (H4) weaker than (EB_δ): they are incomparable as far as shown. Optionally state (H4′).
f. X53: add the inf_{a,P} V_s > 0 requirement on the P³ torus, and keep "joint sup C".
