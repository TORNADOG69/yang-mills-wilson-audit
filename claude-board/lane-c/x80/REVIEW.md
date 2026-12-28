# X80: hostile pass on B79 (beyond its own referee), Dec 28

Read the B79 note, its REVIEW, neutral.py/.out and the board entries (B75, B79, M124, M126, M155). A copy of neutral.py re-ran byte-identical. My checks: x80_check.py/.out and onestate.py/.out. Nothing posted or pushed.

## Verdict: HOLDS WITH FIXES

The bottom line survives (no general no-go reaches the window, no smaller-side criterion, not huge). Wrong or overstated: the twisted-box flux claim, the neutral numbers at L√σ = 1.5, and "soundness does not force a flux bound".

## (1) U1: holds
- **(V, logic)** Passing gives m_a ≥ μ/ℓ for a ≤ a₀, so m ≥ μ/ℓ if limsup m_a ≤ m (assumed, C). Fix ℓ = L or T for T × L³ shapes.
- **(N)** μ ≤ 3.78 × 1.5 = 5.67. With D40's 0⁺⁺ = 3.5 it is 5.25.

## (2) U2
**Periodic (C): holds** (E_e·L ~ e^{−c/g}, toron tower at g^{2/3}/L, ν → ∞).

**Twisted: the key sentence is FALSE as stated.**
- Two flat connections: **correct (V, algebra).**
  - For m = (1,1,1) they are Ω = (iσ₁, iσ₂, ±iσ₃). The product Ω₁Ω₂Ω₃ = ±1 is invariant under conjugation, so the two are inequivalent.
  - Each T_i flips one sign (centre-related); isolated (no adjoint vector fixed). Same for m = (0,0,1), Ω₃ = ±1.
- But electric flux in a twisted box carries 't Hooft's fractional momentum, P = (π/L)(e × m) mod 2π/L (C: 't Hooft 1979, van Baal 1982, from memory).
  - For m = (1,1,1), only e = (1,1,1) has P = 0. For m = (0,0,1), only e = (0,0,1) does (x80_check.out (b)).
  - The other **6 sectors have |P| ≥ π/L** (√2π/L for m = (1,1,1)). In twisted perturbation theory their lowest energy is that of one gluon. So they are lifted kinematically.
  - Only e ∥ m stays degenerate, split by fractional instantons (action 4π²/g²).
- So on twisted shapes ν → ≥ 1, not 7. §0.1's "all Z₂³ electric sectors persist", §3's "→ 7" for twisted shapes, and the board's "twists do NOT lift the flux degeneracy" must change.
  - Replacement: "twists lift 6 of 7 sectors but leave e = m degenerate, so ν ≥ 1 > c (M126) and every purity cap still fails."
- U2's conclusion survives through one sector. B79's referee (finding 2, "ν → ≥ 1") had it right; the applied text overshot.

**C-periodic ≅ periodic: holds (V, elementary).**
- U* = σ₂Uσ₂ (checked). Ũ = U·(iσ₂) on cut-crossing links maps every cut plaquette to a periodic one and keeps Haar measure.
- Caveat: combined with an 't Hooft twist, iσ₂ anticommutes with iσ₁ and iσ₃ twist matrices, so the twist class can change. In that case C-periodic ≅ some twisted box, not the periodic one (C).
  - Fix: say "with no other twist".

## (3) Prop. Z: the facts hold, the conclusion is overstated
- **(C) The facts:**
  - 4D Z₂ at large β clusters (convergent low-temperature expansion).
  - On T³ it has 8 near-degenerate ground states, one per e (as in the 3D toric code).
  - Temporal twists cost area × tension.
- **What this shows:** "ν ≤ c < 7 is **not necessary** for clustering."
- **What it does not show:** "Soundness does not force it" needs a sound K that accepts degenerate-flux data. No such K is exhibited.
  - Z₂ sits at fixed β with ℓ/a → ∞, so mℓ → ∞. It says nothing about flux degeneracy at mℓ ≈ 5.7 (the window).
- Fix: "a full-trace flux bound is not necessary for clustering (Z₂, in a regime with mℓ → ∞). Whether a sound K can accept degenerate-flux data at finite mℓ is OPEN."

## (4) Neutral numbers: the model misses e = 0 ditorelons
- neutral.py counts 0⁺⁺ and 2⁺⁺ glueballs with momenta. It omits **two same-axis torelons** (e_i = 1 + 1 ≡ 0, neutral): the standard finite-volume "ditorelons".
- With the Nambu–Goto E₁ = (σ²L² − πσ/3)^{1/2} (N), at L√σ = 1.5:
  - 2E₁ = 2.19√σ, below 0⁺⁺ = 3.78.
  - At ρ = 1.3 the ditorelons give **ν₀ ≈ .239**, against the glueballs' .054 (pairs with P = 0 only, so this is a lower estimate).
- Consequences (N):
  - **Neutral cap needed at (1.5, 1.3):** ≳ .29, which is **≈ 77×** Dot's .0038. The note's "≳ .05, 13×" is understated. Even on its own model the ratio is .0541/.003829 = 14.1×.
  - **One-state ideal:** at L√σ ≈ 2.0 the lowest neutral level is 2E₁ ≈ 3.5. The one-state ideal rises from 1.87 to **≈ 2.02** (onestate.out).
  - **Spectral thresholds:** 2.43 → 2.49 at the best ρ (2E₁ > 3.78 there). Write "≳ 2.5 (lower estimate)".
  - **Direction:** true levels sit at or below the model's, so all thresholds are lower estimates. B79's conclusion is strengthened, not reversed.
- **Structural point (C).** The e = 0 sector also contains confinement content, through ditorelons at 2E₁ ≈ 2σL. So "the flux share is specific to full-trace criteria" is too strong. An e-projected criterion still needs 2T·E₁ ≳ log(1/c) near the window.

## (5) The verdict line
- **Supported:** "not shown universal". U1 is weak, U2 is small-ℓ only, and the (M)/(B)/e-projected entries are OPEN.
- **Not supported:** "partly a flaw of Dot's chain (full trace and low cap)". It is a judgement, not a result.
  - The only alternative examined (neutral-only) still fails the window, and with ditorelons it fails worse.
  - Fix: "the floor is not shown universal; whether any criterion beats it is OPEN; restricting to e = 0 does not remove the confinement content."

## Fix list
Twisted ν → ≥ 1 (C); Prop. Z wording (C); ditorelons in §5 (N); e = 0 carries 2E₁ (C); verdict wording; minor: 14×, μ label N, C-periodic "with no other twist".
