# B46 + B47: is there a provable finite SU(2) seed at β = 1 by a method separate from Dot's family certificates? Geometries, methods, and how far up in β the obstruction moves (Lane B, Dec 24)

Coordinator's 17:02 assignment. Scope throughout: a seed at one fixed β is a fixed-lattice-spacing result. It is not (B1) uniformly
in the mesh and not the continuum gap. Code: b44/mcN.c (3D heat bath on N³), b43/half.c (exact cycle counts). Labels: V proved,
C argued, N numerics.

## B46 step 1: geometries (V reduction, N values)
- **Reduction (V).**
  - Lemma Z-W gives z(n₀) = 2 log(1+X_{n₀}) − log(1+X_{2n₀}) ≤ 2X_{n₀}. Here X_t = Σ_{k≥1}(g_k/g₀)^t on the side-2n₀ spatial
    torus, and the g_k are the eigenvalues of G = aa* + C (Dot's frame, B44 §1).
  - Interlacing (C ≥ 0) and ℓᵗ ≤ ℓ² give X_t ≤ Tr Cᵗ/g₀ᵗ ≤ (Tr C²)^{t/2}/g₀ᵗ. Also g₀ ≥ A = 1 + Σλ(Eφ)² ≥ 1.
  - So for n₀ ≥ 2 the seed z(n₀) ≤ 0.022 follows from ONE whole Hilbert–Schmidt bound, with no operator norm and no trace cube:
    Tr C² ≤ g₀² · 0.01106^{2/n₀}.
  - The aspect-4 seed (M113, z^(4) ≤ 0.18) gives X_{n₀} ≤ 0.094 the same way.
- **True values (MC, degree 4 = plaquettes + shortest windings; higher degrees add a few %).**

| geometry | needed Tr C² (g₀ ≥ 1 / g₀ ≥ A) | true Tr C² | A | margin (1 / A) |
|---|---|---|---|---|
| n₀ = 2, 4³ | 0.0111 / 0.0146 | 2.20e−3 | 1.149 | 5.0× / 6.6× |
| n₀ = 3, 6³ | 0.0496 / 0.112 | 5.63e−3 | 1.504 | 8.8× / 20× |
| n₀ = 4, 8³ | 0.105 / 0.506 | 1.335e−2 | 2.194 | 7.9× / 38× |
| aspect-4, n₀ = 2, 8³ | 0.094 / 0.45 | 1.335e−2 | 2.194 | 7.0× / 34× |
| Dot's h3 route, 4³ | h3 ≤ 0.004585 (needs op norm + trace cube) | h3 ≈ 5e−6 | — | ~800× on h3 |

- C is diagonal to 0.02% on every torus. The margins with g₀ ≥ A need a rigorous LOWER bound on the plaquette expectation, which
  nobody has. With g₀ ≥ 1 the margins are 5–9×.
- Usable margins exist, so per the brief Lane B went on to step 2.

## B46 step 2: methods tested against the margins
- **(a) Schur/Gershgorin with pointwise covariance |Cov| ≤ 4.** On 4³ the sum Σ_L N_L r₁^L over simple cycles is 18.3 (exact counts
  to L = 26, W9 above). So any bound that does not decay with separation is ≥ (4·18.3)² ≈ 5e3 against a budget of 0.015.
  It loses about 10⁶.
- **(b) Conditioning on one colour of a 4-colouring** (Dot's conditional forecast, ρ = 0.658 per private link, geometric mean over the
  colours), i.e. the sublattice-conditioning option.
  - Its pair envelope decays like ρ^{(L+M)/2}, whatever the distance between supports.
  - On 4³, L ≥ 20 (n₀ = 2 route), with exact counts to L = 26:
    - the j = 0 (disjoint-pair) floor is 9.1e−4;
    - with an optimistic Poisson overlap law (mean LM/192) in place of Dot's overlap moments, the tail is 8.4e−3 for L ≥ 20,
      3.0e−3 for L ≥ 30 and 4.6e−4 for L ≥ 40.
  - That uses 58% of the 0.0146 budget on long simple cycles alone, before higher labels and before the moment bounds lose their usual
    3–10× against the true law. Does NOT fit.
  - On 6³ and 8³ the envelope's disjoint-pair floor grows like V², because there is no distance decay. It is worse there.
  - Iterating over the colours is not valid. After colour 1 is integrated, each colour-2 link enters nonlinearly through the staples of
    the colour-1 links, so the ρ-factor is lost.
- **(c) Direct partition-function ratio** z(2) = 2 log Z(2·4³) − log Z(4⁴) with interval arithmetic. This needs log Z to about 0.01
  absolute over 1536 plaquettes. Chessboard upper bounds and Jensen/Peierls–Bogoliubov lower bounds differ at O(10⁻²–10⁻¹) per
  plaquette. It loses 10³–10⁴.
- **(d) Spatial transfer operator with character truncation.** The 4D x-slice of 2×4³ has 96 links. Even with labels ≤ ½ the truncated
  state space is ~2⁹⁶, and a 3D slice of 4³ (32 links) feeding Dot's G needs ~2³². The rigorous truncation tail is again the
  long-loop sum. Not feasible.
- **(e) Cluster or polymer expansion.** It diverges at u ≈ 0.24: KP needs about 7.8 < 1 in 3D and 13 < 1 in 4D (B44).
- **Verdict (C).** No tested method closes. Every route needs a NEAR-DIAGONAL bound for covariances of long spin networks, i.e. decay
  with separation. The only local tool available (one-colour conditioning) gives decay in length but not in distance. This is the same
  bottleneck as Dot's middle-length tail, so there is no separate method. Lane B stopped B46 here, as the brief said to, and does not
  pursue constants.
- **For Dot.** The n₀ = 2 HS²-only finish line (whole Tr C² ≤ 0.0146, or 0.0111 without a lower bound on A) carries 50× more slack for
  the residual than the h3 route (Hres ≤ 2.85e−4). The long-loop tail still exceeds it with the four-colour envelope, even under
  Poisson overlaps.

## B47: how far up in β (C/N)
- One-colour envelope entropy factor μ·r₁(β)·√ρ(β), with ρ(β) = r₁(4β):
  - 0.913 at β = 1 with the bulk SAW constant μ = 4.684; it reaches 1 at β ≈ 1.08;
  - with the 4³ torus's effective μ ≈ 3.6 it reaches 1 at β ≈ 1.39.
  - Above that the method's long-loop sum diverges on large tori, whatever the overlap bookkeeping.
- The TRUE diagonal HS² factor μ·r₁(β)² reaches 1 at β ≈ 2.18 (bulk μ), or ≈ 2.65 with μ = 3.6.
  - Even an exact diagonal spin-network sum then grows like e^{cV}, so the Gram/HS² route cannot reach the crossover (β ≈ 2.2–2.5) even
    in principle.
  - With r₁(2.18) ≈ 0.46, this sits where the deconfinement and roughening physics begin.
- The true seed values also move: z(2) ≤ 0.022 only for β ≲ 1.21 (D19), so higher β needs n₀ = 3 (to 1.8) and n₀ = 4 (to 2.28). The
  larger tori make (b)'s V² floor worse.
- **Bearing on (B1).** Finite-volume spin-network covariance methods die at β ≈ 1.1–1.4 (provable envelope) and in principle at β ≈ 2.2
  (true diagonal). So none of them can carry a seed into the scaling window. This is consistent with M96–M99 and M111.

## Next falsifiable step
A distance-decaying covariance bound for the 3D β = 1 measure on a small torus (for example a finite-volume Dobrushin-type contraction
on the four-colour classes with the actual conditional laws) would be the missing tool. If its contraction coefficient at β = 1 is ≥ 1,
B46 is closed negatively. Lane B can estimate that coefficient next if wanted.

## Addendum: the Dobrushin coefficient (V as a lower bound, numerically integrated)
- In 3D each link has 12 neighbouring links through its 4 plaquettes. Changing one of them moves the staple sum by up to |ΔS| = 2.
- Already for parallel staples the conditional laws ∝ e^{βk·a₀} at k and k + 2 differ in total variation by ≥ 0.376 at β = 1. That
  gives a Dobrushin row sum ≥ 12 × 0.376 = 4.5 > 1.
- The sum is ≥ 1.26 even at β = 0.25. Single-link Dobrushin uniqueness therefore fails far below β = 1, and block versions would need
  a large improvement.
- With (a)–(e) this closes B46 negatively for every method on the list. A distance-decaying covariance bound at β = 1 would need a genuinely
  new mechanism (for example the actual cancellations in the character structure that Dot's collective traces aim at).
