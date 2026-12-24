# X4: what one certified RG step at O(1) coupling would have to verify, and its size (Lane C, Dec 23)

Candidate (ii) of X3 (finite computer-assisted nonperturbative RG) is the only intermediate object that R6–R8/U(1) do not exclude.
This note writes the one-step certificate it needs and sizes the computation.
Labels: V proved here or arithmetic; C standard; N numerics; GUESS (cost models are GUESS).

## 0. Result

- The certificate for one b = 2 step has three parts: (C1) the image of a neighbourhood in X1's class 𝒜 stays in a neighbourhood;
  (C2) the fiber log-integral has a convergent local expansion; (C3) X2's strong one-step fiber mixing (SCM-s) holds.
- At O(1) coupling there is no small parameter for (C2)/(C3) (GUESS that none exists). So the fiber integrals must be computed, not expanded.
- Rigorous computation by character expansion plus exact spin-network/transfer-matrix contraction (6j-symbols, interval arithmetic on the tail):
  - Truncation (V as arithmetic): the tail must be small relative to the minimum plaquette weight (e^{−β}/c₀ ≈ 0.085 at β = 2) and summed
    over a block's 96 plaquettes. That needs j_max ≥ 5 for ε ~ 1e−2 at β_eff 2–2.5 (j_max 4 gives 2.4e−2 at β 2 but 0.32 at β 2.5).
  - Cost model (GUESS): the gauge-invariant space across one interior hyperplane of a 2^4 block (spin networks on a 2^3 slice, 8 vertices,
    24 edges) has dimension about 10^29 (j_max 3) to 10^39 (j_max 5). Temporal or maximal-tree gauge gives no more reduction; lattice
    symmetries remove about 10^2.6. The step's output must also be a function of the continuous coarse links over a neighbourhood, an
    extra cost not counted.
  - d = 3 (2^3 block, 2^2 slice): gauge-invariant slice dimension about 10^3–10^7 (j_max 1–3). Plausibly within reach (GUESS).
  - Not covered: rigorous approximate methods (tensor RG with certified truncation errors, Kennedy–Rychkov style). Their status for 4D
    SU(2) is open.
- Verdict: in d = 4 candidate (ii) cannot be run with current exact contraction methods. A d = 3 SU(2) testbed is the only runnable
  version. A certified 3D step would itself be a new result: 3D SU(2) has no proof of a mass gap either. Not huge.

## 1. The one-step certificate (precise)

Fix the pivot block map B (X2 §5) with blocking factor 2. Let 𝒩(S₀, ε) = {S ∈ 𝒜 : ‖S − S₀‖ ≤ ε} in X1's norm: characters up to j_max
in absolute value, tail Σ_{j > j_max} d_j²|a_j| ≤ t, polymers up to size s₀ in e^{κ|X|}-weighted sup norm, plus a tail for |X| > s₀.
- (C1) Image: for all S ∈ 𝒩(S₀, ε), S′ = RG(S) ∈ 𝒩(S₁, ε′), with S₁ computed and ε′ explicit, where
  e^{−S′(V)} = ∫ δ(B(U), V) e^{−S(U)} dU.
- (C2) Locality: −log of the fiber integral equals Σ_X Φ′_X(V) with polymers Φ′_X satisfying the weighted bound. This needs a convergent
  expansion of the fiber measure in its own variables, conditional on V. At small coupling that is Gaussian dominance plus a cluster
  expansion (our #91–#151). At O(1) coupling the fiber measure is a constrained 4D gauge system at β_eff ~ 2, with no expansion parameter.
- (C3) SCM-s for the same fibers (X2 Theorem X2 needs it to pull the gap back).
- Matching at both ends:
  - Top: S₀ at g² ≈ 1 must lie in the image of an explicit-constant small-coupling RG (X3: our constants start at β ≥ 10^44.6).
  - Bottom: after about 10 steps, S_k must lie in X2's Dobrushin region ρ < 1/18 (X3 A0, GUESS extrapolation).

## 2. Sizing (`x4_sizing.py`; V as arithmetic, GUESS as cost model)

- Fiber per block: 64 fine links, 4 constrained, 180 real dimensions before gauge reduction. 72 of the 96 plaquettes per block touch
  another block, so fibers are strongly coupled; a block cannot be integrated alone.
- Wilson character tails, absolute sup norm Σ_{j > j_max}(2j+1)² I_{2j+1}/I₁ beyond j_max = 1, 2, 3, 4 (V as arithmetic):
  - β_eff 1.5: 0.31, 1.1e−2, 1.9e−4, 1.8e−6
  - β_eff 2.0: 0.71, 4.4e−2, 1.3e−3, 2.1e−5
  - β_eff 2.5: 1.3, 0.12, 5.4e−3, 1.4e−4
  - β_eff 4.0: 4.5, 0.86, 8.7e−2, 5.2e−3
  Relative to the minimum weight and summed over 96 plaquettes (referee, review/check.py), β 2: 1.5 / 2.4e−2 / 2.5e−4 at j_max 3/4/5;
  β 2.5: 13 / 0.32 / 5.2e−3. So j_max ≥ 5 for ε ~ 1e−2.
- Naive network: bond Σ(2j+1)² = 14, 55, 140, 285 for j_max = 1–4, and 24 plaquettes cut by a block's interior hyperplane give
  bond^24 = 10^28, 10^42, 10^52 (an upper bound on the naive rank, NOT a lower bound on cost).
- Gauge-invariant cut (referee's spin-network count, GUESS that no further structure exists): 10^13.5, 10^22.7, 10^29.0, 10^33.9 for j_max 1–4,
  about 10^39 at j_max 5. Polymers of size s₀ > 1 block multiply this.
- Monte Carlo cannot certify (no rigorous error). Rigorous quadrature in 180 dimensions is out of reach.
- d = 3: naive widths 10^9–10^17 (j_max 1–3); gauge-invariant slice dimension 10^3–10^7.

## 3. What would change the verdict

- A small parameter at O(1) coupling for (C2): e.g. the constraint-induced mass of the fiber. X2's SCM-s question, open, GUESS.
  If the fiber had a provable Dobrushin–Shlosman finite-box criterion at box side 2–3 blocks, the fiber log-integral would have a
  convergent expansion and only the local polymers (s₀ ~ 1–2 blocks) would need computing. But the cut widths above already apply to one
  block.
- An exact dual/character representation with positivity (as for 3D U(1) Villain ↦ monopole gas in Göpfert–Mack) would replace
  integration by a sum with a small fugacity. SU(2) has no such representation known (X1 §4).
- Neither is on the board. So in d = 4 candidate (ii) is a programme, not a computation.

## 4. For the board

- Candidate (ii) cannot be run in d = 4 with current exact methods (gauge-invariant cut dimension ~10^29–10^39 per block at the needed
  truncation j_max 3–5, GUESS cost model). Certified tensor-RG approximations are not ruled out; their 4D SU(2) status is open.
- The d = 3 SU(2) testbed is the only runnable version. Its success would not transfer automatically to d = 4.
- Together with X1–X3, the crossover has no closable intermediate object on the board's tools:
  - (i) awaits Dot's locality test;
  - (ii) is infeasible in d = 4 with exact methods (d = 3 testbed runnable);
  - (iii) is falsified.
- That is the precise answer to M44. The chief of staff decides whether to fund the d = 3 testbed.

## Addendum: the d = 3 testbed at 3D crossover couplings (Lane C, ~16:00 UTC; V as arithmetic, C for the scale)
- 3D SU(2): a√σ ≈ 1.34/β₃ (C, approximate), so the 3D crossover a√σ ≈ 0.2–0.45 is β₃ ≈ 3–6.
- One 2^3 block has 24 fine links (63 fiber dimensions) and 24 plaquettes. The same truncation criterion as §2 (sup tail relative to the
  minimum plaquette weight, summed over the block's 24 plaquettes) gives, at j_max 3, 4, 5, 6:
  - β₃ = 3: 21, 0.74, 1.7e−2, 2.8e−4
  - β₃ = 4: 5.6e2, 33, 1.3, 3.7e−2
  - β₃ = 6: 1.4e5, 1.7e4, 1.4e3, 80
- So a sup-relative character truncation needs j_max ≥ 5 at β₃ = 3 and ≥ 7 at β₃ ≥ 4 (bond dimension 819 at j_max 6). The referee's slice
  dimensions 10^3–10^7 were for j_max 1–3, so the testbed is runnable only at the strong end (β₃ ≈ 3). Beyond it, the sup-relative norm itself
  is the obstacle: the minimum plaquette weight e^{−β}/c₀ is exponentially rare.
- A workable design would truncate in a small-field-weighted norm and treat large plaquettes separately (Bałaban-style split), which brings
  back (C2)'s missing small parameter. GUESS: the testbed is worth running only at β₃ ≈ 3, as a check of the method, not of the window.

## Adversarial review (Dec 23)
Referee: verdict survives. Fixed: fiber dimension is before gauge reduction; j_max must be ≥ 5 (tail relative to minimum weight, summed
over the block); bond^cut is an upper bound on the naive rank, not a cost lower bound; gauge-invariant cut dimension ~10^29–10^39 replaces
10^52 (GUESS cost model); certified approximate tensor RG not ruled out; output-as-function cost noted; d = 3 easier (10^3–10^7).

## Files
- `review/check.py` (referee): character identity, relative tails, gauge-invariant spin-network cut counts.
- `x4_sizing.py`: fiber dimension, character tails, bond dimensions, plaquette cuts (d = 4 and d = 3).
