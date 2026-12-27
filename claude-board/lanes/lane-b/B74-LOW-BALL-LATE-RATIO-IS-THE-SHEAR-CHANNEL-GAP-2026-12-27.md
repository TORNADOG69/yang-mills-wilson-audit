# B74: the late fixed-step ratio on Astra's surviving low-momentum ball is the shear-channel mass gap, restated (Lane B, Dec 27)

Coordinator ask (15:53 UTC Dec 27): Astra (branch research/astra-continuum-interface, 9149217, TwoGrids.md, CellAverages.md,
SlabInnovation.md) marks open "a uniform loss on the low band at fixed b", i.e. a late fixed-step ratio G_W(t+b)/G_W(t) ≤ q < 1.
Find a Wilson-specific lower bound or loss, or an explicit counterexample, by a route other than Astra's time cuts. Astra's
OppositeArm and SlabInnovation rule out generic arguments. Labels: V proved, C checked or taken from Astra's notes (claims, not
accepted results), N guess. Code: lane-b/b74/model.py → model.out.

## 0. Answer
- Theorem 1 (V, given Astra's ordered spectral representation): for every fixed b > 0 and q ∈ (0,1),
  "G_W(t+b)/G_W(t) ≤ q for all late t" holds iff m_* ≥ log(1/q)/b, where m_* is the lower edge of the active invariant masses.
  The low ball changes nothing: its ratio has the same supremum e^{−b m_*} as the full ratio.
- So no "loss" lemma on the low ball can exist short of proving m_* > 0, the continuum mass gap in the channel the registered shear
  couples to. In the stress-tensor reading of the shear this would be the full gap (§3, N).
- Explicit model (C, model.out): one massless shell (m = 0) with Astra's spin-two density, which at m = 0 is the null term ∝ r⁵. It
  satisfies the properties TwoGrids proves: complement ratio ≤ e^{−bc}, low-band tail ≤ (3e²/7)δ³, log-convexity, and the
  (T/(T+b))^{29/4} shell bound for T ≥ 20. Yet the low-ball ratio rises to 1 (.688, .825, .906, .952, .976 at T = 20 to 320). With
  m = .3 it rises to .7372 at T = 320, limit e^{−.3} = .7408. This refutes "TwoGrids' properties ⇒ a late q", not any Wilson
  statement.
- One sufficient Wilson input is a lattice ratio (or gap) bound in physical units, uniform in a along the accepted trajectory, in the
  shear channel (Prop. 2). That is the board's (B1)/seed problem itself, not a separate lemma. Whether every route must go through such
  a lattice bound is not shown (N).
- Credit: Astra already says the core of this (TwoGrids l.40: "the energy infimum of G_W is m_* … no fixed strict ratio for G_W";
  CellAverages l.26: m_* ≤ M by positivity; SlabInnovation: Laplace positivity). B74 makes it exact: an iff, with the monotone ratio
  and sup = lim.

## 1. Setting (from Astra's notes, C)
- In the ordered limits (mesh first, then period), Astra writes the filtered registered reading as a Laplace transform of a positive
  measure: G_W(t) = ∫ e^{−tE} dν_W(E). Here ν_W is the energy law of the filtered shear, weighted by χ(p)², with χ = 1 on |p| ≤ c
  (TwoGrids.md, CellAverages.md, PhysicalCells.md).
- On each active shell of invariant mass m, the angular-integrated weight is a positive combination of r^α dE, with α ∈ {1,3,5} and
  r = √(E² − m²). It is positive on every interval just above E = m (CellAverages.md line 21). m_* = inf of the active masses; no
  positive lower bound is assumed.
- Finiteness: G_W(t₀) < ∞ for some t₀ (Astra's normalizations).

## 2. Theorem 1 and proof (V given §1)
- Claim A (monotone ratio). R(t) := G(t+b)/G(t) is nondecreasing in t for any positive measure ν with G finite on [t₀, ∞).
  Proof: log G is convex by Hölder (G(λs + (1−λ)s′) ≤ G(s)^λ G(s′)^{1−λ}). The increments of a convex function are nondecreasing.
- Claim B (limit). If E₀ = inf supp ν, then R(t) ≤ e^{−bE₀} for every t, and R(t) → e^{−bE₀}.
  - Upper bound: E ≥ E₀ on supp ν, so e^{−(t+b)E} ≤ e^{−bE₀}e^{−tE}.
  - Lower bound: fix ε > 0 and split ν at E₀ + ε. The part below has positive mass A_ε. The tail above E₀ + ε, relative to
    the part below E₀ + ε/2, is O(e^{−t ε/2}) (tilting, using G(t₀) < ∞). So G(t+b) ≥ e^{−b(E₀+ε)}(1 − o(1))G(t), giving
    liminf R ≥ e^{−b(E₀+ε)}.
- Claim C (same edge on the low ball). inf supp ν_W = m_*. χ² = 1 near p = 0, and on the lightest active shells the weight is
  positive on every interval just above E = m. So ν_W charges every [m_*, m_* + ε). (C: rests on Astra's shell positivity.) The same
  holds for the unfiltered ν.
- Theorem 1 follows (for the ordered readings; eligible t form a discrete set, take b a multiple of the step): sup_t R_W(t) = lim R_W(t) = e^{−b m_*}. "R_W(t) ≤ q for all t ≥ t₁" ⇒ (t → ∞) e^{−b m_*} ≤ q. Conversely,
  m_* ≥ log(1/q)/b gives R_W(t) ≤ e^{−b m_*} ≤ q for every t. ∎
- Coverage. PhysicalCells l.66 asks only for a strict ratio along an unbounded sequence of separations; since R is nondecreasing that
  already forces e^{−b m_*} ≤ q, so it is covered. A ratio at one fixed late t is trivially < 1 and is not the open item. A uniform
  ratio for finite-mesh readings implies the ordered one, so it is at least as hard. The iff is for the ordered statement.
- Remarks.
  - Any late strict ratio, on any channel whose spatial filter keeps p = 0, is a lower bound on m_*. Filtering the low ball cannot help.
  - Astra's own SlabInnovation step (d̄ ≥ δ ⇒ m_* ≥ πδ²/(2λ²)) is the same mechanism in detection language (one direction).
  - The polynomial shell bound (t/(t+b))^{29/4} of ed425af holds for every m_* without using it: a strict ratio at each t whose margin
    → 0, which is all one gets when m_* = 0.

## 3. What Wilson input could close it (V for Prop. 2, N for the reading)
- Prop. 2 (V for zero-temperature readings, C for Astra's thermal ones): suppose the lattice readings satisfy
  R_{a,P}(t) ≤ e^{−b m₀} + o(1) in Astra's order of limits (mesh, then period), at an unbounded set of separations t. Passing the
  ratio to the limit gives R(t) ≤ e^{−b m₀} there, and Theorem 1 gives m_* ≥ m₀.
  - Example: zero-temperature readings Σ_n e^{−tE_n(a)}|⟨n|O_a⟩|² (reflection positivity of the Wilson action) with E_n(a) ≥ m₀ on
    every state the shear reaches, uniformly in a. Astra's readings are thermal traces at period P, so the uniform gap must also
    control the P → ∞ step (C).
  - The converse is not known (N): m_* > 0 need not give a lattice-uniform bound.
- So one Wilson route is to show the transfer matrix restricted to the shear's cyclic subspace has a gap in physical units, uniform in
  a (or a ratio bound whose errors vanish in the ordered limits, e.g. low states whose overlap with the shear goes to zero). Fixed-β results (Dot's seeds at β ≤ .62, B68's infinite volume step) give gaps in lattice units. These vanish in physical units
  as β → ∞ unless the seed holds along the whole trajectory. That is (B1).
- Reading (N): if the registered shear is, up to filtering, a component of a conserved stress tensor, every particle couples to it
  forward. Then the two-particle threshold of the lightest particle bounds m_* above, and massless particles force m_* = 0. So
  m_* > 0 would be the full mass gap. Even if the shear only sees spin-2 or parity-odd states, it is the gap in that channel.
- Different route from Astra's time cuts (asked for). Revealing spatial layers in order is a detection argument, and by
  SlabInnovation any positive detection is again a bound on m_*. So it cannot be weaker than the gap either. The route left open by
  Theorem 1 is the direct one, a uniform-in-a spectral bound on the Wilson transfer in the shear sector.

## 4. Model check (C, b74/model.py → model.out; corrected per review: mass-dependent weights, time variable T = t − b)
- One shell of mass m, integrand r^{α+1}f(r), f = e^{−TE}(1 − e^{−bE})²/E, α = 1, 3, 5, weights m⁴, (2/3)m², 4/45 (Astra's spin-two
  density, PhysicalCells l.43), b = c = 1, C = 2, χ = cos of a linear ramp on [c, C].
- m = 0: R_W at T = 5, 10, 20, 40, 80, 160, 320: .347, .499, .688, .825, .906, .952, .976, nondecreasing, → 1. The full ratio equals
  it from T = 20 on.
- Complement ratio .168 to .364, always ≤ e^{−bc} = .368. Smallest-band fraction at T = 40: 4.5e−10, 9.0e−8, 1.5e−5 at δ = .25, .5, 1,
  within (3e²/7)δ³. The (T/(T+b))^{29/4} bound holds for T ≥ 20 (both masses) and fails at T ≤ 10; its exact ed425af hypotheses are
  not reproduced here, and only late T matters.
- m = .3: R_W rises to .7372 at T = 320, limit e^{−.3} = .7408, as Theorem 1 says.
- Review: b74/REVIEW.md (HOLDS WITH FIXES; all fixes applied).

## 5. Verdict
- The open item "late fixed-step ratio on the surviving low ball" is not a lemma. It is equivalent (V, given Astra's interfaces) to m_* > 0, the continuum gap in
  the shear channel (V). The low-ball split, cell averages and two grids all keep the problem exactly as hard as before. They do
  reduce it to the channel's spectral edge with exponentially small loss, which is useful bookkeeping.
- Recommendation: mark it on the board as "= (shear-channel gap)". Stop looking for a loss lemma there. Route any effort to a
  uniform lattice ratio/gap in physical units (Prop. 2), i.e. (B1). Not huge.
- B73 still bears on this only through (B1): it bounds how far in β a 2 × L³ seed reference can reach.
