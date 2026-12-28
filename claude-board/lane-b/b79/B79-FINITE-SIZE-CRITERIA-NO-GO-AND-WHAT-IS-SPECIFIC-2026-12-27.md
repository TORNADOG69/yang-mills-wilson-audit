# B79: is B75's box floor a flaw of Dot's chain or of every finite-size criterion? (Lane B, Dec 27)

Coordinator ask (16:40 UTC): define a general class of finite-size gap criteria (purity, twisted-ratio, block-influence,
gauge-invariant mixing), then either prove a lower bound on the box side every such criterion needs, or construct one that works on
a smaller side. Keep torelon inputs labelled numerical, and name where SU(2) and d = 4 enter. Labels V / C / N. Code: lane-b/b79/.

## 0. Answer
1. Universal part (Theorem NG): every sound criterion that is continuous in its box data fails for SU(2) below some side ℓ_c > 0.
   - V as logic. C for the small-volume input: twisted perturbation theory converges for twisted and C-periodic shapes; the
     toron/flux degeneracy holds for periodic shapes (Lüscher, van Baal, from memory).
   - This covers twisted and C-periodic boundaries. They lift the torelons, but they lift the free comparator's zero modes too, so a
     sound criterion must reject both.
   - No general argument found here fixes ℓ_c. The deep small-volume regime ℓ√σ ≲ 0.25–0.5 is excluded for every criterion. The
     window 0.5–1.7 is not excluded in general.
2. Criterion-specific part: the flux share of B75's floor is a flaw of full-trace (purity) criteria, not of all criteria.
   - Flux suppression is not necessary for clustering: 4D Z₂ in its deconfined phase is gapped, with flux sectors degenerate as L grows
     (Prop. Z; C, literature).
   - So a criterion on the neutral (e = 0) sector plus no flux condition is not unsound in principle.
3. Even a neutral-sector criterion with Dot's caps needs L√σ ≈ 2.4 (spectral model), or ≥ 1.87 for one state alone, using the
   infinite-volume 0⁺⁺ mass (both N). Still above 1.7.
   - At ρ ≈ 1.3, getting into the window needs caps c ≳ .05 on the neutral sector, about 13× Dot's.
   - No such criterion is constructed: Dot's recursion does not restrict to e = 0 (M124 §2, positivity), and M126 says a higher cap
     needs multi-state input.
   - So: no smaller-side criterion exists in hand; the no-go below is stated with exact hypotheses; and the window is open, not closed.
4. Where SU(2) and d = 4 enter:
   - the centre Z₂ (flux sectors, twists, and the 3 = d − 1 single windings);
   - asymptotic freedom in d = 4, which drives the small-volume convergence in Theorem NG;
   - the glueball spectrum (N).

## 1. The class 𝓕 of finite-size criteria (definitions)
- Data at physical size ℓ: a finite vector D_a(ℓ) ∈ ℝ^k of box quantities on a fixed finite list of shapes (multiples of ℓ) and
  boundary conditions: periodic, 't Hooft-twisted, C-periodic, antiperiodic, or fixed with a sup over boundary data. Each entry is one
  of these:
  - (P) a log-partition-function combination (purity defects z, ν, twisted ratios Z_m/Z, Dot's h₂);
  - (M) a TV or Wasserstein distance between fixed finite-dimensional gauge-invariant marginals under two boundary data, sup over them
    (M155's ρ_d, B72's influence coefficients);
  - (B) any of these for blocked variables of fixed physical block size.
- A criterion is a closed set K ⊂ ℝ^k. "Uniform in a" means D_a(ℓ) ∈ K for all a ≤ a₀. When D(ℓ) := lim_{a→0} D_a(ℓ) exists, this
  gives D(ℓ) ∈ K.
- Model class 𝓜: local lattice theories with reflection positivity, compact fields and finite Z. Gauge-matter and Grassmann (RP
  fermion) theories are included. The comparators below are in 𝓜.
- Sound: for every M ∈ 𝓜, D_M(ℓ) ∈ K implies exponential clustering of local observables with rate ≥ μ(K)/ℓ, μ(K) > 0.
  - Every board criterion is of this form. Dot's purity chain (B75) is (P), with K = {h ≤ c(ρ)}. FLUX-SEED (M134) is (P).
    (B1₄) and (B1_mix) are (P). BOX-BDY/(GI-SM) on one box are (M). The twisted-ratio routes are (P) with twisted shapes.

## 2. Soundness lemma (V)
- Lemma S: if K is sound and M ∈ 𝓜 is gapless (no exponential clustering), then D_M(ℓ) ∉ K for every ℓ. If M is scale invariant in
  its continuum limit, D_M(ℓ) = D_M does not depend on ℓ, and dist(D_M, K) =: δ_M > 0 (a point outside a closed set).
- Proof: the contrapositive of soundness, and K closed. ∎
- Comparators (V/C):
  - (a) the antiperiodic massless Wilson fermion (M114, V);
  - (b) the free massless adjoint vector field with 't Hooft-twisted (adjoint-rotated) or C-periodic boundary conditions. It has no zero
    modes and is gapped in each finite box, but gapless in infinite volume; it is consistent as a free field because the twist cocycle
    is trivial in the adjoint (C);
  - (c) compact U(1)_4 in its Coulomb phase (Guth; Fröhlich–Spencer; C).
  - (a) and (b) are scale invariant in the continuum, so each pins a fixed rejected point for every shape it is evaluated on.

## 3. Theorem NG (V as logic, C for the small-volume input)
- Hypothesis (SV): for each shape and boundary condition in the data list, SU(2)'s box data at side ℓ converge, as ℓ → 0, to a limit
  D₀ that is the data of a gapless comparator in 𝓜. In particular D₀ ∉ K by Lemma S.
  - Twisted or C-periodic shapes: D₀ is comparator (b), because twisted SU(2) has a unique classical vacuum and its perturbative
    expansion around it is the free adjoint field (C, van Baal's reviews).
  - Antiperiodic matter shapes are similar.
  - Periodic shapes: D₀ is degenerate, since flux energies vanish to all orders and the toron valley has energies ~ g^{2/3}/ℓ ≪ 1/ℓ.
    For (P) entries that see flux sectors, D₀ lies outside every K with ν ≤ c < 3 (M124 (i), V), so no comparator is needed there.
- Conclusion: if K is sound and continuous in the sense that D ↦ dist(D, K) is continuous, then D_SU(2)(ℓ) ∉ K for all ℓ < ℓ_c(K),
  ℓ_c > 0. Proof: dist(D_SU2(ℓ), K) → dist(D₀, K) > 0. ∎
- What it does not give: a number. ℓ_c depends on δ = dist(D₀, K) and on how fast SU(2)'s data leave D₀. In the controlled
  small-volume window ℓ√σ ≲ 0.25–0.5, the data are within O(g²(ℓ)) of D₀ (C), so no sound criterion with δ ≫ g²(ℓ) passes there. In
  the femto-universe range 0.5–1.7, g² is O(1) and the argument is silent.

## 4. The flux part is not necessary for a gap (Prop. Z; C, literature)
- 4D Z₂ lattice gauge theory in its deconfined (low-temperature) phase has exponential clustering of local gauge-invariant observables
  (convergent low-temperature/Peierls expansion, standard). Its electric-flux sectors become degenerate on large tori (topological
  order: E_e(L) → 0).
- A full-trace criterion with ν ≤ c < 3 (more precisely < 2^{d−1} − 1 = 7 flux sectors in the limit) rejects it, so such a criterion is
  not necessary for clustering. Hence the flux share of B75's floor (B75 §2: 2.94 → 3.3 with flux; the neutral part alone ≈ 2.4, below)
  is a property of purity criteria. It is not forced by soundness.
- The converse caution: tolerating flux degeneracy must not let in gapless comparators. A criterion on the e = 0 sector alone still
  has to reject comparator (c), whose e = 0 sector holds massless photons. That is a neutral-sector statement, so Lemma S applies there.

## 5. A neutral-sector criterion: what it would need (N)
- If Dot's caps c(ρ) applied to ν₀ (the e = 0 sector) instead of ν, the spectral model (0⁺⁺ 3.78√σ, 2⁺⁺ 5.45√σ ×5, 3D momenta; b79/
  neutral.out) gives thresholds L√σ: 2.60 (ρ 1.1), 2.43 (1.2), 2.45 (1.3), 2.52 (1.4), 2.63 (1.5), 3.07 (1.8), 3.40 (2).
- One state only (ideal, e^{−T m₀} ≤ c): 1.87 at ρ ≈ 1.5. That is still above 1.7.
- To fit L√σ = 1.5 at ρ = 1.3 (T√σ ≈ 1.15), the cap must be ≥ e^{−3.78·1.15} ≈ .013 for one state, ≈ .05 with momentum states.
  That is ≈ 13× Dot's .0038 at that ρ.
- Missing for such a criterion (OPEN):
  - a recursion restricted to e = 0. M124 §2: projecting to e = 0 along one axis puts magnetically twisted traces along the others,
    which breaks (T), the positivity Dot's step needs;
  - caps 10–15× higher, which M126 (V) says no one-axis purity inequality gives: multi-state (density-of-states) input is needed.
- Finite-volume glueball masses at L√σ ≈ 1.5–2 are not the infinite-volume ones (N). Lighter finite-volume states would raise these
  thresholds.

## 6. Verdict (for the board)
- Flaw of Dot's chain: the flux share of the floor (full trace), and the low cap. These are not forced.
- Universal: no sound finite-size criterion works in the small-volume regime (Theorem NG). Twisted or C-periodic boundaries do not
  rescue it, because their free comparators look gapped in every finite box.
- Undecided: the window 0.5–1.7. A smaller-side criterion would have to be a neutral-sector statement with caps ≳ 10× Dot's, plus
  multi-state input. None is constructed, and no general no-go reaches the window. Not huge.
