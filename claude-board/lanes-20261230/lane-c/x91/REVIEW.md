# Referee report on X91 (Theorem 1 + sizing), Dec 30

Labels: V verified, C conditional/leading-order, N numerical, G guess. Scripts in rev/ (python3 -I): gauge_rev.py, ising_toy.py, nearfield.py.

## Verdict

- **Theorem 1 HOLDS WITH (minor) FIXES (V).** I could not break the proof. Its counting is right, and "≤ 1" is enough.
- **§3 sizing FAILS at its first step (V/C).** M214's internal-plaquette RMS amplitudes are not per-link coupling influences. At β = 1 a lower bound from a single boundary plaquette, 0.24, already exceeds the report's whole "literal" κ of 0.195.
- **"L = 2 at β = 1" is unsupported (G at best).** It should be withdrawn.

## 1. Proof, step by step

- **Steps 2–5 (V).** I checked these directly:
  - Covariance gives g⁻¹Z_r ~ γ_X(·|U'_∂) given the past; bi-invariance gives the telescoped triangle inequality with h = h₁⋯h_r; h touches only E'_t.
- **Counting (V).** A link of orientation μ is in E'_{X+t} for exactly L³(L+1) translates t, which is the union of two shifted cubes. That equals the number of μ-links in E'. So the generator row is −n_o ρ + Σ_{t∋x}Σ_y k ρ(y), and P's row sum is exactly α_0 at orientation μ.
  - With cube symmetry, α_0 = κ̄·|∂X|/|E'| = 6κ̄/L. So κ̄ < L/6 is the plain Dobrushin–Shlosman form Σ_y κ(y) < |V|, with no off-by-L error.
  - The count that enters is blocks *containing* x (row form), not blocks whose boundary holds y.
- **Toy check (N, ising_toy.py).** Same normalisation on 2D Ising (monotone coupling, sup over τ): L = 1, 2, 3 certify β < .2747 (= single-site Dobrushin), .2948, .3187, all below β_c = .4407.
  - No overshoot, not trivially weak; block gains are slow (16% in β, L = 1 → 3).
- **"≤ 1" (V).** Every pair (z, y) has |z − y|_∞ ≥ 1/2, so α_0 ≤ e^{−λ/2}α_λ < 1. ψ is a supersolution, and the max-principle and Gronwall give u⁺ ≤ π e^{−n_o(1−α_0)s}. **Fix:** state this one line in place of "(then α₀ < 1)".
- **Step 6 (V).** diam_∞ E' = L, so the claim and d(x, S) ≥ d(x, Λᶜ) − L hold.
- **Steps 9–10 (V).**
  - Lip_e = raw-link Lipschitz seminorm; fine for gauge-invariant f. Covariance follows by conditioning on F_{B ∪ Λ_nᶜ}.
  - **Fix/strengthen:** by Elitzur, every Gibbs measure is invariant under local gauge transforms, so μ(f) = μ(P_gauge f). Theorem 1 then gives a unique Gibbs measure, not only a unique gauge-invariant state.
- **Measurability.** This is a hypothesis: one measurable family c is assumed. For a certificate, a measurable optimal plan for the weighted cost inf_h Σ_z w_z d(Z_z, (hZ')_z) exists (Villani, OT, Cor. 5.22, plus measurable selection of h over a compact group).

## 2. Gauge claim

- **The conclusion is right, but the stated argument is incomplete (V by gauge_rev.py).** "Two links per vertex per plaquette" alone allows the second link at v to be in E'. A rotation at v would then be a pure-gauge move of the block data, the M207/D42 term.
- What actually excludes it, for L = 1, 2, 3:
  - every outside vertex carrying a ∂X link carries at least 2 ∂X links;
  - the ∂X graph is connected and has no bridges.
- So no gauge transform supported at outside vertices changes exactly one ∂X link, even for flat τ, which has the largest stabiliser.
- **Fix:** replace the sentence with the degree and bridge statement.
- This affects only certifiability of k, not Theorem 1.

## 3. Scope and credit

- The conclusion (uniqueness plus exponential weak mixing, uniform in η, no analyticity) is correctly scoped. DS 1985 "constructive criterion" gives no analyticity, and "Completely analytical" (DS2) needs all-volume mixing.
- **Credit (fix).** At λ = 0 this is DS 1985's constructive criterion in Weitz's covering-family form (Weitz RSA 2005; Dyer–Sinclair–Vigoda–Weitz 2004; Bubley–Dyer path coupling; FROM-MEMORY). New: the gauge-covariant coupling (h plus tracked g), i.e. DS with the quotient pseudometric. A correct adaptation, not a new criterion.

## 4. Sizing (the failure)

- **Near-field lower bound (V for counting, C for value).** Every y ∈ ∂X lies in exactly one plaquette p_y touching E', for L = 1, 2, 3.
  - Let f = ½tr(Q·W), where W is the ordered product of p_y's other links. f is h-invariant (its ends are outside X) and 1-Lipschitz in each link, and d(W, W') ≤ Σ_z d(Z_z, (hZ')_z).
  - So Σ_{z∈p_y} k(z, y) ≥ |∂_ε E f|. To leading order this is β/4 (Haar: E⟨a,W⟩⟨b,W⟩ = ⟨a,b⟩/4). The single-plaquette toy gives I₂/I₁(β).

| β | near-field r | report κ_lit | report κ_lb | L forced by r alone |
|---|---|---|---|---|
| 1.0 | .240 | .195 | .026 | ≥ 2 |
| 1.2 | .283 | .331 | .044 | ≥ 2 |
| 1.5 | .344 | .614 | .083 | ≥ 3 |
| 2.0 | .433 | 1.853 | .301 | ≥ 3 |

- **Why too low.** κ_lb drops the boundary-touching plaquette and divides by 6.
  - So the literal reading of M214 is not legitimate. M214 measures a second-order, Haar-averaged response of *internal* plaquettes, while k is a first-order coupling quantity over all Lipschitz block observables (Wilson lines closed through τ included), sup over τ.
  - The "4×" column is not a bound.
- **L = 2 at β = 1 (G, likely false).** It needs κ̄ < 1/3. That leaves under 0.09 for all spreading beyond p_y, for sup over τ (ordered and centre boundaries, M214's caveat), and for line observables.
  - Single-site Dobrushin stops at β ≈ .13 (M189). The Ising toy shows block gains of tens of percent, not 8×.
  - M207 found that gauge-aligned synchronous coupling at β = 1 decorrelates like independent copies. No coupling with small, decaying k at β ≥ 1 is known.
  - kappa91's Model N with c ≈ .08–.1 (matching r), rate 3–3.4, gives L ≈ 6–9 at β = 1, assuming an unmeasured decay rate.
- **Fix:** replace §3 and the box's "Needed side" with:
  - "L ≥ 2 (β ≤ 1.2), ≥ 3 (β ≥ 1.5) forced by the near field (C); L ≈ 6–9 at β = 1 if coupling influence decays at rate ~3 (G); no coupling with α < 1 known at β ≥ 1."
  - §1's decomposition of X87's 150 is fine (N arithmetic, C classification).
