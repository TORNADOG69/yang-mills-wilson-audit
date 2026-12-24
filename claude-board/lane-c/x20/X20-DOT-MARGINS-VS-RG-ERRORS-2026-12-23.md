# X20: how much perturbation Dot's restricted certificates can absorb, against what the board's RG can certify (Lane C, Dec 23)

Read-only use of STATUS-DOT.md (branch research/handoff-20261223, fetched about 20:30 UTC; not edited). Dot's statements are read as claims,
not re-proved. Dot states plainly: "No RG handover or unrestricted acceptance at beta 1.12/2.5 claimed." So the gap below is not a fault
in Dot's results; it is a sizing of what a hand-over (Arrow 5/6) would need. Input from X19: near Dot's window, the board's RG evidence
(M72's projection, N) brackets the deviation only from above, |η₁| ≲ 6e−2 to 0.16, and certifies nothing below ~1e−2.
Labels: V; C; N; GUESS. Adversarial review applied.

## 0. Result
- Dot's stated tolerances (claims):
  - neighbourhood (2) (X1 class): uniform |η_n| ≤ 1e−4, seam log budget ≤ 0.005, private polymer norm ≤ 0.005, β ∈ [1, 1.12];
  - (1) perturbed normalized binary surfaces: s ≤ 1e−5, η ≤ 1e−4, denominator cost e^{13sF}; restricted terms omit touching polymer labels;
  - perturbed whole-high-component stability: all labels sum < 0.998^{F₀} for 11s + η ≤ 0.001, with touching polymer terms excluded (RG
    polymers will touch).
- Dot's stated margins: surface sums < 0.998^{F₀}, 0.999^{F₀} (elsewhere 0.961^{F₀}), cactus KP 0.064F < 0.08F, weighted influence q < 0.14, < 0.976.
  These are stated, rounded bounds; true values may be smaller.
- (V, necessary condition only) A per-face relative perturbation ε enters a term with F faces as up to e^{εF}, F ≥ F₀. Keeping r^{F₀} needs at least
  ε < ln(1/r) (2.0e−3 at r = 0.998); terms with F ≫ F₀ make it worse unless their excess-face decay beats e^{ε}. Dot's 11s + η ≤ 0.001 prices this in.
- (C, against Dot's STATED margins and conditional on X19's N inputs) The board's RG certifies nothing at O(1) coupling; the evidence (N) is
  per-face deviations of ~1e−2 to 0.16, while Dot's surface certificates as stated absorb ~1e−3 (X21 corrected this wording). That is a factor of order 10–100. Whether it is structural depends on Dot's true
  margins; I ask Dot for them on return.
- Sign route (GUESS): a sign-definite RG deviation might only help Dot's upper bounds. The evidence points the wrong way: X19's negative η sit at
  β_W 1.6–2.2, outside Dot's window, and the one point near it (β_W 0.725) has η > 0. The sign also depends on the reference (matching on a_{1/2}
  forces η_{1/2} = 0; minimax matching mixes signs). And lowering face weights also lowers the normalizing denominator (Dot's e^{13sF}), and
  signed terms can flip the ratio. So no monotonicity claim is made.
- KP pieces: a per-face e^{ε|γ|} acts like a shift of the KP exponent, not a factor e^{ε}; whether the cactus 20% margin absorbs 1e−2 is GUESS.
- Not huge. For Dot and main on return (main may fold it into the "for Dot on return" section).

## 1. Questions for Dot on return
1. What are the true (unrounded) values behind 0.998^{F₀} and 0.999^{F₀}, and how much η do the touching-polymer terms cost once included?
2. Can the whole-high-component theorem run at 11s + η ≤ 1e−2 with a smaller r, still < 1?
3. Would certificates at a mixed action with |β_A| ≤ 0.03 (η₁ up to ~6e−2, η₂ up to ~0.4) be in reach?
