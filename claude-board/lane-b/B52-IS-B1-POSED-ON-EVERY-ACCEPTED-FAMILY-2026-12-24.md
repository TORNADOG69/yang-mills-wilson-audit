# B52: is (B1) posed correctly on every family that `Accepted` allows? The ordered limit pins the scale (C); the uniform form is UNDECIDED, and the missing fact is named (Lane B, Dec 24)

Coordinator's 21:49 assignment, which grew out of Lane C's X54. Lane B re-read the Lean itself at yang-mills-group/YM commit 319ecd52,
submissions/openai-20261028/:
- checks/AcceptanceSpec.lean (LatticeAndScale, Accepted)
- checks/TwoPointPhysicalObservable.lean (MassLimit)
- submission/YM/RG/History.lean (Conv, Transfer, Running, Selected)
Labels: V read verbatim, C argued, and (SC) for the standard asymptotic-scaling assumption below.

## 1. What the clauses say (V)
- `Running` (History l.~220): ∀ε > 0, eventually in m, ∀ N p with m ≤ N, |β N p m − hatBeta m| ≤ ε·scale m, where
  hatBeta m = bar + slopeConstant·scale m and scale m = log(1/a_m).
- `band`: β ∈ [hatBeta/2, 2·hatBeta].
- `Transfer`: |β(m+1) − β(m) − slopeConstant·log block_m| ≤ drift_{m+1}, and each step is an EXACT push of the effective weight.
  [corrected after review] drift = (clock.params (m+1)).drift is a calendar parameter, independent of N and p, and capped by
  Fits.driftSmall: drift_{m+1} ≤ log(block_m)/J(m+1)², with J → ∞. Telescoping from `reaches` then gives, for every N and p,
  |β N p m − hatBeta m| ≤ D(m) := Σ_{k<m} drift_{k+1}. This is uniform in N and p, is o(log 1/a_m), and already implies Running.
- `reaches` and `common_coupling`: β N p 0 = bar for all N, p.
- `calibrated_reset`: ∃ α(N, m), p-independent, with |β N p m − β N p (m+1) − α N m| ≤ 1.
- The coupling actually used is β(N, p) := β N p N (Family.beta). It may depend on the period p.
- Physical units are fixed by the schedule: a₀ = 1 and a_N·side = period (`reference_spacing`, `physical_side`).
- Nontriviality clauses that involve a unit:
  - `LeadingTrace`: K₂(x)·‖x‖⁸·uvLog(1, x)² → 3·dim/π⁴ as x → 0. The log is taken at the FIXED unit 1.
  - `MassLimit` (field positive_lattice_probe): there are a test function t and M > 0 such that the smeared trace two-point
    "massMagnitude 8" converges to M along Order(full, o.per), i.e. N → ∞, then p along the extraction.
- AcceptanceSpec's header says "intrinsic scale setting … not clauses".

## 2. The drift that Running permits (C, under (SC))
- (SC) is the assumption that at fixed physical separation x the lattice correlators at (N, p) are, up to o(1), those of one continuum
  theory at x·Λ(N, p), with the two-loop law Λ(N, p)·a_N = (b₀g²)^{−b₁/(2b₀²)}·e^{−1/(2b₀g²)}(1 + O(g²)) and 1/g² ∝ β(N, p).
- For SU(2), b₁/(2b₀²) = 0.4215.
- Write β = hatBeta + δ. Then Λ(N, p) = c·exp(−δ(N, p)/slopeConstant)·(log 1/a_N)^{0.4215}·(1 + o(1)), in registered units.
- So even the exact one-loop schedule (δ = 0) drifts: Λ → ∞ like (log 1/a)^{0.42}.
- Running allows any δ = o(log 1/a_N) uniformly in p. For example δ = ±K√log(1/a_N) gives Λ → 0 or ∞ like e^{∓K√log/slope}.
- The scale-fixed trajectory is δ = (0.4215·slopeConstant)·log log(1/a_N) + const. It is one of many.

## 3. Which fields pin the scale (C, under (SC))
- **`LeadingTrace` pins Λ in the ordered limit; so does `MassLimit` with public_limit.**
  - If Λ(N, p) → 0 along the ordered limit, then at fixed x the theory is probed ever deeper in the UV, and the trace two-point
    (normalized with the coupling, as the log² in LeadingTrace shows) goes to 0 like log⁻²(1/(xΛ)). Then K₂ ≡ 0 in the limit and
    LeadingTrace fails.
  - The insertion's normalization is fixed at the reference level C.ref d for every N and p (`reference_insertion`). In any case a
    rescaling would give K₂ ~ c/x⁸ and kill the uvLog(1, x)² law. K₂ is the selected F's kernel. MassLimit is a theorem (`mass_limit`)
    from Ordered plus a nonzero limit two-point, so it is not an independent pin.
  - If Λ → ∞, correlators at fixed x decay exponentially to 0, and both clauses fail.
  - Hence Λ*(p) := lim_N Λ(N, p) ∈ (0, ∞) eventually along o.per (Order.limits gives row limits at every p, but the convergence is
    only along the extraction), and Λ*(p) → Λ** ∈ (0, ∞). Under CombinedAcceptance, which holds for every requested order, Λ*(p) stays
    in a compact subset of (0, ∞) for all late p.
- **Whether the exact history pins Λ at every (N, p) is OPEN.**
  - [corrected after review] The band, the drift cap, Running and calibrated_reset bound δ(N, p) by D(N) = o(log), uniformly in p.
  - But `reaches` and `starts` combine with the exact `Transfer` and with Conv.good (lawful effective weights with small activities):
    level N is bare(β N p N), every step is an exact push, and level 0 carries the coupling bar.
  - If the represented β N p 0 is the dynamical effective coupling at the unit scale, up to bounded scheme shifts, then bar is a
    renormalization condition at a₀ = 1, and it pins Λ(N, p) within a constant factor for EVERY (N, p).
  - public_limit alone is satisfied by trivial limits.
  - The stress tensor, Translation Ward, OperatorContent and E ≥ |p| are scale-covariant and hold for any Λ*. (C, from the clause
    shapes. FullVolume.PositionsUV was not read: a blobless fetch timed out.)
- **Upward and downward drift break different things.**
  - Downward drift (Λ small, correlation length large in registered units) puts a fixed physical L in the UV. There z ≈ the free
    Maxwell value (1.94 or more, B41), so it breaks (B1).
  - Upward drift makes z SMALLER, so it helps (B1) and would only break the nontriviality limits.

## 4. Outcome (revised after a separate reviewer broke the first version)
- **The first version's counterexample is WITHDRAWN.** It had a sign error: lowering β raises Λ, which helps (B1). It also treated the
  drift as free. And it ignored that `reaches`, the exact `Transfer` and Conv.good tie β N p m to an exact, lawful RG history.
- **(a), ordered/eventual form (C, under (SC)).** Call it (B1_ev): there are L > 0 and P₀ such that for every extracted period
  P ≥ P₀ there is a₁(P) ∈ (0, a₀] with z_{a,P}(⌈L/a⌉) ≤ 0.022 for all registered a ≤ a₁(P). Here a₀ is fixed.
  - This is posed correctly on every accepted family. LeadingTrace (with uvLog at the fixed unit) pins Λ** ∈ (0, ∞), and the
    existential L absorbs it.
- **(c), uniform-over-(N, p) form: UNDECIDED.**
  - The missing fact: does Conv.good / Lawful at level m with coupling β N p m (small activities, allowance) determine the dynamical
    effective coupling at scale a_m up to an O(1) shift, uniformly in N and p?
    - If yes: `reaches` (β = bar at a₀ = 1) is a uniform renormalization condition, Λ(N, p) is pinned within a constant factor
      everywhere, and the uniform (B1) is posed correctly. That is (a).
    - If no: the only uniform constraint is |δ| ≤ D(N) = Σ drift = o(log). That allows Λ(N, p) to vary by factors up to
      e^{D(N)/slopeConstant}, which is unbounded when D(N) ≫ log log 1/a (a slowly growing calendar J).
  - Under the "if no" branch, the direction that breaks (B1) is RAISING β (Λ small: a fixed L in the UV, z ≈ the free value 1.94).
    Lowering β only helps (B1).
  - Deciding this needs the definitions of Lawful, allowance and loopCap (History, Calendar). It is a check of the Lean definitions,
    not a physics question. Lane B did not complete it; it is handed to Lane C, who owns X55, if they want it.
- **Safe recommendation for main, true either way.** Theorem B′ needs only (B1_ev).
  - Its proof uses ν(P) only at fixed P for a ≤ a₁(P). Keep a₀ in m = log(500/473)/(L + a₀) and in P ≥ 4(L + a₀).
  - (B1_ev) is implied by B′'s current uniform-over-(N, p) input, so stating B′ with (B1_ev) can only weaken B′'s hypotheses.
  - Proposed text for §3′ Inputs: "(B1_ev) there are L > a₀ > 0 and P₀ such that for every extracted period P ≥ P₀ there is
    a₁(P) ∈ (0, a₀] with z_{a,P}(⌈L/a⌉) ≤ 0.022 for every registered a ≤ a₁(P) (coupling β(N, p)). The uniform version over all (N, p)
    is stronger and not needed."
  - Theorems B and B″ are unchanged. Add to §6: "Accepted does not state an intrinsic scale. Its LeadingTrace clause pins the scale in
    the ordered limit (C, under standard asymptotic scaling). Whether its exact RG history (`reaches` + `Transfer` + Conv.good) pins it
    uniformly in (N, p) is not settled (B52)."
