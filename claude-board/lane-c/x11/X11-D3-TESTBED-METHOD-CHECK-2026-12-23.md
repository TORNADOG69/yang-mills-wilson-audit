# X11: the d = 3 one-step certified-RG testbed (M61), as a METHOD CHECK at β₃ ≈ 3 only (Lane C, Dec 23)

Scope (stated first, as the coordinator asked): per X4's addendum, a sup-relative character truncation in d = 3 is runnable only near
β₃ ≈ 3, the strong end of the 3D crossover (a√σ ≈ 0.45, C). So this is a check of the method at β₃ = 3. It is not a probe of the window.
Labels: V; C; N; GUESS. Script: `pf_check.py` (2005 exact checks plus quadratures).

## 0. Result

- Certificate for one b = 2 step (§1): (C1) truncation in X7's norm (characters up to n_max plus an absolute tail envelope, no uniform
  relative tolerance); (C2) a convergent local expansion of the fiber log-integral; (C3) X2's strong one-step fiber mixing.
- (V, new, reusable) Lemma PF. With the pivot block map, the fiber's single-link conditional law is exactly a Wilson heat-bath law.
  - Its effective field is the sum of eight SU(2) staples: four of the first path link, and four transported from the pivot.
  - Its partition function is 2I₁(βk)/(βk), with k = |M|.
  - So the fiber's Gibbs specification is as explicit as Wilson's. Any finite-box mixing check (Dobrushin–Shlosman) can be run with standard
    heat-bath kernels.
- (C1) closes at β₃ = 3. The sup-relative tail summed over a block's 24 plaquettes is 1.7e−2 at j_max = 5 and 2.8e−4 at j_max = 6 (X4 addendum,
  V as arithmetic).
- (C3) fails first, and badly (V/N):
  - For one neighbouring link, the single-site Dobrushin influence is at least 0.859 at β₃ = 3 (exact quadrature; the upper bound is
    tanh β = 0.995).
  - The free link has 20 distinct neighbouring slots. Four of them (in the −ν plaquettes) are pivots, whose free variable is their path's
    first link at distance 2; flipping that link by −1 flips the pivot by −1, so the count of 20 free neighbours and the bound stand. So the
    Dobrushin row sum is ≥ 17.2, where < 1 is needed. It is ≥ 4.2 even at β₃ = 0.5. Every link's row sum is at least about 4·TV (> 1 at
    β₃ = 3), so weighted Dobrushin fails too.
  - Single-site Dobrushin on the fiber needs β₃ ≲ 0.12 (per-neighbour TV below 0.05); necessary only, sufficiency not shown. This failure is
    generic for Wilson link variables at β = O(1); gauge-fixed or gauge-invariant variables could behave differently.
- (C2): no small parameter for the same reason (N/GUESS; a Dobrushin failure does not by itself rule out a cluster expansion).
- So both (C2) and (C3) need a BLOCK-level criterion (Dobrushin–Shlosman on boxes of several blocks under all boundary data). Certifying such a
  criterion needs certified box marginals, and those cost the same spin-network contractions as X4: at the j_max ≥ 5–6 that (C1) needs, they
  are far beyond the 10^3–10^7 of the j_max ≤ 3 count.
- Verdict:
  - The method check is NEGATIVE at the first nontrivial step. Truncation is fine. Locality and mixing cannot be certified without a block
    criterion whose certification is as costly as the step itself.
  - Recommendation to main: close candidate (ii) for the crossover, on a GUESS cost estimate. Keep Lemma PF: Lane B's SCM-s piece (β ≈ 1.5–2.5) can use the explicit
    fiber specification.
- Not huge.

## 1. The certificate for one step (d = 3)

- Map: pivot block map, b = 2. A coarse link from block corner 2x along μ is V = U(2x, μ)·U(2x+μ, μ). The pivot U(2x+μ, μ) is fixed by V and the
  first link.
- Norm (X1's class with X7's fix): single-plaquette part with character coefficients a_n for n ≤ n_max, with |δa_n| ≤ ε_n, and an absolute tail
  envelope Σ_{n>n_max} d_n²|a_n| ≤ t. Polymers on connected block-sets X with |X| ≤ s₀, sup|ψ_X| e^{κ|X|} ≤ ε_ψ, plus a tail for |X| > s₀.
- (C1) Truncation: each fine plaquette weight is replaced by its n ≤ n_max part. The error is bounded relative to the minimum weight, summed
  over the plaquettes touched. At β₃ = 3 that is 1.7e−2 per block at n_max = 2j_max = 10 and 2.8e−4 at 12.
- (C2) Locality: −log ∫ δ(B(U), V) e^{−S(U)} dU = Σ_X Φ′_X(V), with polymer bounds in the norm above. That needs a convergent expansion of the
  fiber measure given V.
- (C3) SCM-s: X2's strong fiber mixing, uniform over boundary data.
- Matching: top at an explicit small-coupling RG (none at β₃ = 3 in 3D on the board); bottom in a Dobrushin region (§3).

## 2. Lemma PF (V; `pf_check.py`)

- Setting: the first path link U₁ = U(2x, μ) is free and the pivot U₂ = U₁⁻¹V. The links U₁ and U₂ are collinear, so no plaquette contains
  both.
- For a plaquette through U₂, written tr(U₂C) with C the product of its other three links: tr(U₂C) = tr(U₁⁻¹VC) = tr(U₁C⁻¹V⁻¹), using
  tr X = tr X⁻¹ in SU(2).
- Reversed orientations: tr(U₁⁻¹X) = tr(X⁻¹U₁) gives staple X⁻¹; for U₂, tr(U₂⁻¹X) = tr(V⁻¹U₁X) = tr(U₁XV⁻¹). (Equivalently, rotate cyclically
  and invert so every plaquette reads tr(U₁C) or tr(U₂C).)
- So the conditional density of U₁ is ∝ exp((β/2) tr(U₁M)), with M = Σ_{4 plaquettes of U₁} staple + Σ_{4 plaquettes of U₂} C⁻¹V⁻¹. M is a sum
  of 8 SU(2) elements, i.e. M = kW with W ∈ SU(2) and k = |M| the quaternion norm.
- Hence the partition function is ∫ e^{(β/2)tr(U₁M)} dU₁ = 2I₁(βk)/(βk), and the law is the standard heat-bath law. ∎
- Checks: the trace identity on 2000 random SU(2) triples, and the partition function by quadrature against the Bessel form on 5 random M
  (relative error < 1e−8).

## 3. Single-site Dobrushin influences (V for the counting, N for the quadrature)

- Neighbours of U₁ in the fiber: the other links of the 8 plaquettes. There are 20 distinct ones, since the 4 transverse links at the middle
  site each lie in one U₁ plaquette and one U₂ plaquette.
  - Pivots among them (review correction): the −ν plaquette of U₁ contains (2x−ν̂, ν) = the pivot of the coarse link from x−ν̂ along ν, and the
    −ν plaquette of U₂ contains (2x+2μ̂−ν̂, ν), the pivot from x+μ̂−ν̂ (four such slots in 3D). Their free variable is that path's first link
    (e.g. (2x−2ν̂, ν)), which is not among the other neighbours. Flipping it by −1 flips the pivot by −1. So there are still 20 free
    neighbour variables, each moving one staple of U₁ (two for the 4 shared middle-site links).
- Influence lower bound: take a configuration where the other seven staple terms sum to zero (possible, as 7 unit quaternions can sum to 0),
  and flip one neighbour link by the center element −1. Its staple goes s ↦ −s. The heat-bath laws ∝ e^{±β cos θ} (Haar density
  (2/π)sin²θ) then have
  TV = 0.209, 0.401, 0.693, 0.859 at β₃ = 0.5, 1, 2, 3.
  Upper bound: tanh β (a log-density oscillation ≤ 4β gives TV ≤ tanh(osc/4)).
- For a shared link (two staples) use s₁ = s₂ with the other 6 summing to 0, giving TV(2β) ≥ TV(β).
- Dobrushin row sum ≥ 20·TV = 4.2, 8.0, 13.9, 17.2. The criterion needs < 1, i.e. TV < 0.05, i.e. β₃ ≲ 0.12 (necessary).

## 4. What fails first, and what a block criterion would cost

- Truncation (C1) is fine at j_max ≥ 5.
- Mixing (C3) fails at the single-site level by a factor ≥ 17. A Dobrushin–Shlosman box criterion needs, for a box of side ℓ blocks, the
  boundary-condition sensitivity of certified box marginals. Its cost model is X4's: a gauge-invariant slice space of size 10^3–10^7 at
  j_max ≤ 3 in d = 3 (referee count), growing fast with j_max, and at β₃ = 3 j_max must be ≥ 5. That is beyond any certified contraction on
  the board (GUESS on the exact count, not computed past j_max 3).
- (C2): same reason (N/GUESS).
- So the testbed would certify truncation and nothing else. The method's bottleneck is the same as the window's: a mixing estimate
  without a small parameter.

## 5. For the board
- M61 testbed: done as a method check at β₃ = 3, NEGATIVE. Lemma PF (exact heat-bath fiber specification) is the reusable output. Single-site
  Dobrushin constant ≥ 17.2; a block criterion costs as much as the step.
- Recommendation: close candidate (ii), on a GUESS cost estimate. Lemma PF is offered to Lane B's SCM-s piece.

## Adversarial review (Dec 23)
Referee: nothing refutes the conclusions. Fixed: reversed-orientation plaquettes written out in Lemma PF; "none is a pivot" was false (four
−ν slots are pivots; their first links are the free variables and the count of 20 stands); shared-link configuration; minimum row sum
≥ 4·TV so weighted Dobrushin fails too; "β₃ ≲ 0.12" is necessary only; (C2) and the block-criterion cost relabelled N/GUESS; the closing
recommendation is on a GUESS cost estimate. (Script docstring: the partition-function check is quadrature, not Monte Carlo.)
