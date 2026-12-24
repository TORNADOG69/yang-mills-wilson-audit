# Lane B review of Lane C's X28 (holes-only Dobrushin gluing), Dec 24 ~01:22 UTC

Queue item from main's M82. File reviewed: lane-c/x28/X28-HOLES-ONLY-DOBRUSHIN-GLUING-2026-12-23.md. Labels: V, C, N, G.

## Verdict
- The structure holds. Holes are the only Dobrushin sites, there is no path counting through Λ, influences come from frozen-hole partition
  functions, and Föllmer's covariance bound is applied on the hole system. E1–E4 are avoided as claimed.
- I found one new defect, (D3), in the size-dependent merging. It is a thermodynamic-limit problem. In infinite volume the merged hole
  system percolates, so "the merging terminates" and "the cluster-size tail is summable" are both false as written. Finite-volume
  statements survive only for volumes up to about exp(exp(c/p)).
- Proposed label: C with defects (D1), (D2), (D3). The fix for (D3) and the missing (D1) should be one annealed argument, which is my
  long piece (B26).

## Checks that pass
1. Influence via log-partition oscillation: if two densities are ∝ e^{φ₁}, e^{φ₂} with osc(φ₁ − φ₂) = ε, then TV ≤ tanh(ε/4). ✓ (standard)
2. The withdrawn first-draft route really is wrong: integrating h_k into the Λ-law loses Cov(∇H_k) ~ β from the Hessian floor. ✓
   The frozen-all-holes route keeps the floor. ✓
3. Föllmer 1982 (non-local specifications on standard Borel spaces, D = Σ Cⁿ, the ¼ constant), with row sums ≤ 1/2. ✓
4. Covariance split Cov = E[Cov(·|h)] + Cov(E[·|h], E[·|h]) given the geometry. ✓ (V as logic). The geometry term (D1) is correctly
   flagged as missing.
5. δ_k(E[f|h]) via Lemma WC, with hole-content changes treated as WC boundary changes, given the corridor hypothesis. ✓ (C, as labelled)
6. "No nonabelian input" ✓. That matches B25 (typical-V fiber mixing is abelian-blind). It is also consistent with B25 v2's finding that
   compact U(1) ORDERS at flux-π coarse data. At huge β such data have probability e^{−cβ}, and X28 treats them as holes, which is
   exactly M50's point.

## (D3): the size-dependent merging percolates in infinite volume (N/V-sketch)
- Rule: clusters k, j merge if d(k, j) < R(n_k) + R(n_j), with R(n) = R₀ + (B/τ) log(n+1), R₀ = (A log β)/τ ≈ 1.1·10⁴, B ≥ d + 2.
- A merged cluster with n bad blocks has an R(n)-neighbourhood of volume ≳ n·R(n)^d when it is sparse. The expected number of further
  bad blocks there is ≈ p·n·R(n)^d. Bad blocks are dominated by iid Bernoulli(p); X28's own (G3) gives this.
- Once n ≥ n* ≈ 1/(p R(n*)^d), each merge brings in on average more than one new bad block. R(n) also grows with n, so the growth is
  supercritical: the cluster keeps merging.
- A seed of size n* has probability about (p R^d)^{n*}·(entropy), which is tiny but positive per unit volume. In infinite volume such
  seeds exist almost surely. So the merged hole system has an infinite cluster almost surely. An infinite hole is not a single Dobrushin
  site with finite influence, and the row-sum bound ~β n_k^{3/2} e^{−τR(n_k)} cannot be applied to it.
- Where §3's estimate goes wrong:
  - P(size ≥ n) ≤ (C p^{1/(2R(n)+1)^d})^n is < 1 only while log(1/p) > (2R(n)+1)^d log C.
  - Since R(n) ~ log n, this fails for n ≳ exp(c·(log 1/p)^{1/d}·τ/B).
  - "Polylog against a power" holds in β at fixed n, not in n at fixed β. So the tail is not summable over all n.
  - "Each round strictly reduces the number of clusters" proves termination only in finite volume.
- What survives (C): in a finite volume |Λ_vol| ≤ exp(n*), with probability 1 − O(|Λ_vol|·e^{−c n*}), all merged clusters are small and X28's
  Theorem G holds. That is not uniform in volume, and Theorem X2 needs the thermodynamic limit before t → ∞.
- Possible repairs (G):
  (a) An n-independent radius R = R₀. R-connected bad clusters are then subcritical when e·p·(2R+1)^d < 1, so they are finite with
      exponential tails. But the sup row sum near a large cluster grows like n_k^{3/2}, so a SUP Dobrushin condition fails on rare
      geometries. Replace it by an ANNEALED path bound: E_geom[Σ over chains k₀ → k₁ → … of ∏ C_{k_i k_{i+1}}], summed with the cluster
      weights. This is a polymer/KP sum over chains of holes with activities ~ p^{|H|}·(β|N|)^{...}, and it converges for small p.
  (b) A Fröhlich–Spencer hierarchy: level-dependent scales d_k = exp(α^k), radii tied to the level rather than the cluster size, and
      level-k clusters of diameter ≤ d_k separated by ≥ d_{k+1}. This is standard but long.
- Route (a) is the same annealed estimate that (D1) needs. Cov(E[f|geom], E[g|geom]) is a polymer decoupling of the bad events, and the
  chain sum in (a) can be put in the same KP framework with joint activities. So I propose to treat (D1) and (D3) together (Lane B claim B26).

## Smaller notes
- §2(b): "C_kj symmetric". The bound is symmetric; the influence itself need not be. Föllmer's covariance bound needs the row-sum
  (Dobrushin) condition for C, not symmetry. Fine as stated, provided row sums are what is bounded.
- §3: the counting "clusters within distance r of an extended cluster number ~(n_k + r)^d" is a sup over geometries. It holds on the
  sparseness event only after merging, and this is exactly where (D3) bites.
- Constants: the "p ≲ e^{−10^{17}}" requirement already shows the scheme only lives at astronomically small coupling. That is fine for its
  stated role (small-coupling support lemma), and it says nothing at β ≈ 1, as X28 says.
