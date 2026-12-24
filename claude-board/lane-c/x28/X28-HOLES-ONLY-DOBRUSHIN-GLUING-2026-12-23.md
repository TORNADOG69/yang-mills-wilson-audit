# X28: M75's repaired route for (SCMsf), holes as the only Dobrushin sites (Lane C, Dec 23)

Coordinator queue item 2. M74's hole gluing was withdrawn by M75 (errors E1–E5). M75 gave a repaired route (reviewer's sketch): make only the holes
(large-field clusters) Dobrushin sites in the TV metric, integrate the small-field region Λ out, bound hole–hole influences by #118 Prop D-type
estimates and Lemma WC, merge holes with a size-dependent radius, and get the covariance from Helffer–Sjöstrand (HS) with holes frozen plus a
Dobrushin estimate on the hole system. Main has not claimed it. Labels: V; C; N; GUESS.
Adversarial review applied (checked against M74, M75 and m74/review/REVIEW-M74.md). Status after review: C WITH TWO NAMED DEFECTS, not a closed C.

## 0. Result
- Theorem G (C with defects (D1) and (D2) below; sketch; small-coupling side, β ≥ β₀ huge, the same regime as Lemma WC and #118). Under:
  (G1) Lemma WC on product small-field domains with block-constant weights (M74/M75, V abstract; V-sketch on the fiber);
  (G2) the influence bound C_kj ≲ β|N_k|^{1/2}|N_j|^{1/2}e^{−τ d(k, j)}/λ′ (symmetric; derived via frozen-hole partition functions, §2(b), C);
  (G3) a uniform conditional bad-block probability p per block with finite-range dependence (#93/#123; this is B-pub-COND, itself open per M75),
  the fiber measure satisfies (SCMsf) CONDITIONALLY ON THE HOLE GEOMETRY: |Cov(f, g | geom)| ≤ C ‖f‖ ‖g‖ e^{−τ′ d(f, g)} on the sparseness event, any τ′ < τ,
  with a random prefactor (large holes on the geodesic are crossed for free); f's direct dependence on hole variables enters through osc norms.
  - (D1) The unconditional statement needs a third covariance term, Cov(E[f | geom], E[g | geom]) (the geometry is a function of the fine fields),
    i.e. a polymer decoupling of the bad events. OPEN here. The annealed rate would be min(τ′, c g^{−2η}/(CR)^d) as M75 says.
  - (D2) (G3) is B-pub-COND.
- How E1–E5 are avoided (V as logic):
  - E1 (hole ↔ adjacent-Λ influence ≫ 1): Λ is never a Dobrushin site. Its effect on a hole is integrated into that hole's conditional law and
    drops out as part of the single-site specification.
  - E2 (a percolating Λ component as one site): same reason; decay through Λ comes from HS/WC weights, not from a site graph.
  - E3 (path sum needs τ > ln 8): no path counting through Λ. Off-diagonal hole–hole influences decay as e^{−τd} directly, and their row sums are made
    small by SPARSENESS of the holes, not by beating a lattice entropy factor. Any τ > 0 suffices.
  - E4 (activity per fattened block): handled by the sparseness lemma's own estimate p^{1/(2R+1)^d} per block of a fattened cluster (§3).
  - E5 (radius depends on |∂H|_max, which grows under merging): a hierarchical, size-dependent merging (multiscale sparseness, as in Fröhlich–Spencer)
    with radius R(n) = (A log β + B log(n + 1))/τ for clusters of size n; the merging terminates because R grows only logarithmically in n while
    cluster probabilities fall like p^{n/(2R(n)+1)^d}.
- Nonabelian input: NONE (V as logic). The inputs (G1)–(G3) have compact-U(1) analogues at weak coupling (convex small-field Gaussian fiber, rare large
  fields; the SU(2) derivations #96/#118 would have to be redone, C), so (SCMsf) at huge β is U(1)-blind. This stays consistent with U(1)'s massless
  Coulomb phase: the fiber gap is not the physical gap, because the photon lives in the frozen coarse field. The statement is not falsifiable by U(1) and carries no information about β ≈ 1. CLOSED
  as a small-coupling support lemma for the pull-back (Arrow 5 (P)); it does not touch (H).
- Not huge.

## 1. Setting
- Fiber measure μ on a finite region with frozen coarse data; large-field (bad) blocks form the hole set H = ∪_k H_k after merging; Λ = complement.
  Given the hole contents h = (h_k), the conditional law μ(· | h) on Λ is the small-field measure with a convex potential on a product domain
  (#118 per-link balls), so HS and Lemma WC apply on Λ for every h.
- Covariance split (V): Cov(f, g) = E[Cov(f, g | h)] + Cov(E[f | h], E[g | h]).

## 2. The two pieces (C)
- (a) Frozen holes: Cov(f, g | h) ≤ C‖∇f‖‖∇g‖ e^{−τ d_Λ(f, g)} by weighted HS on Λ (the weighted floor λ′ is uniform in h; corridor links stay small-field
  for every hole content, M75's fix). Holes are boundary data here; removing sites only raises distances, d_Λ ≥ d, and the conditional covariance
  vanishes across Λ components (V).
- (b) The hole system: the law of h (given the geometry) is a non-local Gibbs specification on the hole sites. Single-site TV influence
  C_kj := sup ‖μ(h_k ∈ · | h_{≠k}) − μ(h_k ∈ · | h′_{≠k})‖_TV over h, h′ differing only at j.
  - First draft's derivation WITHDRAWN: writing μ(h_k | h_{≠k}) = ∫μ(h_k | Λ)μ(dΛ | h_{≠k}) uses a Λ-law with h_k integrated out, whose effective potential
    contains −log ∫e^{−H_k}; its Hessian loses Cov(∇_Λ H_k) ~ β per link, destroying the O(1) floor, so Lemma WC does not apply (E1's self-feedback again).
  - Correct route (M75's step 1, all holes frozen): μ(h_k | h_{≠k}) ∝ e^{−H_k(h_k)} Z_Λ(h_k, h_{≠k}). Then C_kj ≤ tanh(ε_kj/4), where ε_kj = osc_{h_k} [log Z_Λ(h_k, h_j′, …) −
    log Z_Λ(h_k, h_j, …)]. Bound ε_kj by interpolating h_j → h_j′ in s (the weighted floor survives a convex combination), writing the s-derivative as
    a Λ-expectation of ΔU_j (the change of the coupling to hole j), and coupling the change h_k → h_k′ by Lemma WC (a hole-content change is a
    legitimate WC boundary change, D ≲ 2√β e^{τ}|N|^{1/2}, given the corridor hypothesis), with weights centred at N_j, times the Lipschitz constant of
    ΔU_j. Result: C_kj ≲ β|N_k|^{1/2}|N_j|^{1/2}e^{−τ d(k, j)}/λ′, symmetric (C).
  - Dobrushin's theorem for non-local specifications on standard Borel single-site spaces (Föllmer 1982, with D = Σ Cⁿ and the ¼): if the (symmetric)
    C has row sums ≤ 1/2 then |Cov(F, G)| ≤ ¼ Σ_{k, j} δ_k(F) D_{kj} δ_j(G), δ the oscillations (V, standard).
  - E[f | h] has oscillation in h_k bounded by Lemma WC: δ_k(E[f|h]) ≤ ‖∇f‖ C√β|N_k|^{1/2}e^{−τ d(f, k)}/λ′.
- Combining: Cov(E[f|h], E[g|h]) ≤ C_β‖∇f‖‖∇g‖ Σ_{k, j} e^{−τ d(f, k)}[(1 − C)⁻¹]_{kj}e^{−τ d(j, g)}, which decays like e^{−τ′ d(f, g)} once (1 − C)⁻¹ decays
  (Neumann series with C_kj ≲ e^{−τ d(k, j)} and sparse sites: V given row sums ≤ 1/2).

## 3. Sparseness (C, standard multiscale)
- Need: Σ_{j ≠ k} Cβ|N_k|^{1/2}|N_j|^{1/2}e^{−τ d(k, j)}/λ′ ≤ 1/2 for every k.
- Merge iteratively: clusters k, j with d(k, j) < R(|H_k|) + R(|H_j|) are merged, R(n) = (A log β + B log(n + 1))/τ. Repeat until stable. Termination: each
  round strictly reduces the number of clusters.
- After merging, any two clusters satisfy d ≥ R(n_k) + R(n_j), so the row sum is ≤ Σ_j Cβ n_k^{1/2}n_j^{1/2}e^{−A log β − B log(n_k n_j)}·(# clusters at that distance).
  Clusters within distance r of an extended cluster number ~(n_k + r)^d, so B ≥ d + 2 is needed; the Σ_r r^d e^{−τr} sum carries τ^{−d−1} ≈ 4·10⁸ at τ ≈ 0.019,
  absorbed by A log β. Then the row sum is ≤ 1/2.
- Probability: a merged cluster's bad blocks are 2R(n)-connected, so a cluster of size n contains ≳ n/(4R(n) + 1)^d genuine bad blocks, and
  P(cluster ∋ 0 has size ≥ n) ≤ Σ_{animals} p^{n/(2R(n)+1)^d} ≤ (C p^{1/(2R(n)+1)^d})^n, summable because R(n) ~ log n and p ≤ e^{−c g^{−2η}} (E4's corrected
  form, with 4R). Numbers (GUESS on constants): with A ≈ 3, R ≈ 3·69/0.019 ≈ 1.1·10⁴, (2R + 1)^4 ≈ 2·10^17; the needed p ≲ e^{−10^{17}} holds for p = e^{−cβ^η},
  c ~ 1/576, at β ~ 10^{30} only if η ≳ 0.6; it holds as β → ∞ for any η > 0 (polylog against a power).

## 4. For the board
- M75's repaired route: C WITH DEFECTS. Holes as the only Dobrushin sites, (G2) via frozen-hole partition functions (symmetric, β|N_k|^{1/2}|N_j|^{1/2}e^{−τd}/λ′),
  hierarchical size-dependent merging (B ≥ d + 2); E1–E5 each avoided. Gives (SCMsf) conditional on the hole geometry. Open: (D1) the geometry covariance term
  (polymer decoupling of bad events), (D2) (G3) = B-pub-COND.
- No nonabelian input: holds for compact U(1) at weak coupling with the same proof. Not U(1)-falsifiable; no bearing on β ≈ 1. Closed as a support lemma for
  the small-coupling side of the pull-back.
