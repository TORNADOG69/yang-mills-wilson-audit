# M137: adversarial review of Dot's "full isotropic β = 1/2 seed" (2026-12-25)

Target: `2026-12-25-r7-full-isotropic-beta-half-seed.md` on `origin/research/dot-ir-r7-20261223` (commit 2720205), plus the inputs it cites:
`2026-12-25-r7-two-cube-normalized-Z3-upper.md` (z3 on 2³), `2026-12-24-r7-archive-free-3D-short-thermal-trace.md` (G, K_G, c0, r_n conventions),
`2026-12-24-r7-mixed-aspect-three-to-four-purity-bootstrap.md`, `-binary-escort-direct-first-aspect.md`, `-binary-escort-first-cross-cancellation.md`,
`2026-12-25-r7-odd-three-cube-conditional-seed-and-staple-moment.md`, `2026-12-25-r7-finite-seeds-and-beta1-refinement-audit.md`, and the board's
M106 / M123 dyadic theorem. Read only. Their code was not run. Two small sanity scripts of my own (mpmath, floats at 30-40 digits, not
certificates) sit next to this file: `m137_sanity_constants.py`, `m137_sanity_chain.py`.

**Verdict: HOLDS WITH GAPS.** I tried to break every step on the list and could not. No step is FATAL. The gaps are about
reproducibility, write-up and scope, not logic. What is proved (if the 2³ input note stands): SU(2) Wilson, β = 1/2 fixed
(weight e^{(β/2) tr U_p}), spatial 3³: h₂ ≤ 0.004402. Through the 2,3,4,8 chain and the M106/M123 dyadic theorem, this gives a uniform
lattice-unit transfer gap ≥ 0.205 on a family of finite periodic boxes. It is a strong-coupling result. It says nothing about β = 1,
the crossover, or the continuum.

## (1) G vs the transfer matrix; what h₂ is. OK
- T = √M K_G √M on L²(SU(2)^81), with M = ∏ over the 81 spatial plaquettes of κ_β, κ_β = e^{βχ₁/2}/c0(β), c0 = 2I₁(β)/β. The temporal heat kernel is
  normalized per link, k/c0 = Σ d_n r_n χ_n, r_n = I_{n+1}/I₁ > 0. So K = ⊗ convolutions with eigenvalue ∏_e r_{n_e} on the label-n isotypic
  block, K_G = K P_G, and T ≥ 0. Z(t, 3³) = Tr(T P_G)^t for every t ≥ 1, t = 2 included: a period-2 time direction just has two distinct temporal
  links per site. P_G keeps every electric-flux (center) sector. G = T/z_s exactly (z_s = ∫M), so G has the same nonzero spectrum up to the factor z_s.
- h₂ = Tr(T/λ₀)² − 1 = Σ_{j≥1}(λ_j/λ₀)² is scale-free. It is exactly the quantity the chain's first step uses, at time length 2 on the slice 3³:
  z(2,3) = (3/2)log(1+h₂) − log(1+h₃) and a₀ = d_{4/3}(3⁴) = (4/3)log(1+h₃) − log(1+h₄) are on the same T. In the cancelled first argument,
  s·z + a₀ = 2log(1+h₂) − log(1+h₄) ≤ 2h₂, and λ₀ drops out. I re-derived the cross identity and this cancellation by hand, and both are right.
  The per-face normalization c0 does not affect any d_r: the plaquette count is linear in volume.

## (2) λ₀(G) ≥ 1 and h₂ ≤ E. OK
- G = |u⟩⟨u| + R, u = √μ, R = √μ K′ √μ ≥ 0 (K′ = the nonconstant labels). Then λ₀ ≥ ⟨u,Gu⟩ = 1 + ⟨u,Ru⟩ ≥ 1.
- PGP = PRP on u⊥ (P the projection onto u⊥). Cauchy interlacing for a codimension-1 compression of a compact positive operator gives
  λ_{j+1}(G) ≤ μ_j(PGP), so Σ_{j≥1} λ_j(G)² ≤ ‖PGP‖²_HS = E. Hence h₂ ≤ E/λ₀² ≤ E.
- ‖PRP‖²_HS = Σ_{s,t} λ_sλ_t Cov_μ(φ_s,φ_t)², because P√μφ = √μ(φ − μφ). G is trace class: r_n decays super-exponentially on a finite graph.

## (3) Completeness of the label decomposition and the loop-gas overcount. OK (write-up GAP, see G2)
- L²(SU(2)^E)^G = ⊕_n Inv(n), orthogonal by Peter–Weyl, with Inv(n) = ⊗_x Inv_x. That covers every mode and every center sector, with no double count.
  K_G = Σ_n λ_n Π_n. Degrees 1 and 2 are empty: no 1- or 2-cycles, and a lone label-2 edge has no vertex invariant. Degree 3 is exactly the
  27 straight winding triangles. Degrees 4 and 5 are exactly the 81 plaquettes and 324 simple 5-cycles. I brute-forced the counts of
  3-, 4- and 5-cycles: 27, 81 and 324. I also checked by hand that no admissible label with a 2 or a 3 appears at degree ≤ 5.
- Per-label pin: the diagonal of Π_n's kernel is gauge invariant, and gauge fixing the support's spanning forest to 1 is an L² isometry from
  Inv(n) into ⊗_{chords} H_{n_c}. So Π_n(U,U) ≤ ∏_c (n_c+1)² for every U. Multiplicities are included automatically, since this is the whole
  reproducing-kernel diagonal.
- Forest: a max-label spanning forest has weight Σ_k rank(E_k), and |E_k| ≤ (81/26) rank(E_k). The reason: the edge connectivity of H(3,3) is 6
  (my random check agrees: minimum boundary 6), so induced edges ≤ 3V − 3 for V < 27, and 81 = (81/26)·26 for V = 27. With (n+1)² ≤ 4^n and
  r_n² ≤ r₁^{2n}/n!, every admissible label scores ≤ w^D, w = r₁²4^{55/81}. The bound r_n² ≤ r₁^{2n}/n! holds: the termwise Bessel ratio
  gives I_{n+1}/I_n ≤ β/(2(n+1)) ≤ r₁/√n for n ≥ 2, since r₁(1/2)/(1/2) = 0.2474 > 0.24.
- Overcount, correctly stated: Inv_x ≠ 0 ⟺ strand ends at x can be perfectly matched with no same-edge pair (SU(2) Clebsch–Gordan:
  even total and max ≤ rest). A global matching gives closed strand circuits. Each circuit is nonbacktracking at every vertex, including the
  closing one, so it is cyclically reduced; split powers into copies of the primitive cycle. This maps each admissible n injectively to a
  multiset of unoriented primitive NB cycles, because the multiset's edge-multiplicity array is n itself. That is the precise content of
  "different labels have different projected edge multiplicity arrays". No cyclic NB word equals its reversal (a fixed position or fixed gap
  would need e = ē or a backtrack). So Σ_{multisets} w^{len} = ∏_{unoriented}(1−w^{|C|})^{-1} = ζ_Ihara(w)^{1/2} = det(I−wB)^{-1/2}.
  Ihara–Bass: (1−w²)^{54}∏(1−λw+5w²)^{m}, spectrum 6,3,0,−3 with multiplicities 1,6,12,8. Coefficients by my Taylor series:
  1,0,0,27,81,324,1512,… The degree ≥ 6 tail is 6.8782e−6. The 1/n_e! factors are never needed, since they are ≤ 1.
- SU(2)-specific worry: multiplicities > 1 do not break the argument. The overcount counts labels, not basis vectors, and the per-label
  factor already bounds the whole Inv(n) diagonal.

## (4) HS bound and Gram assembly. OK
- ‖√μK√μ‖²_HS = ∫∫ μ(U)μ(V)|K(U,V)|² ≤ ∫ μ(U)² K²(U,U) dU (AM–GM, |K(U,V)| = |K(V,U)|, ∫|K(U,V)|²dV = K²(U,U)).
  For K = K_{≥4}, K² = Σ λ_n² Π_n. That is a sum of nonnegative diagonals, so cross-label and cross-degree blocks inside degree ≥ 4 are all
  covered. Compression by P does not raise the HS norm.
- Degrees 4 and 5: E_{μ²/D}χ₁(loop)² = 1 + E χ₂ ≤ 1 + 3r₂(4), by contracting one link under the β = 1 conditional (staple sum = kV with k ≤ 4).
  Degree ≥ 6: the sup pin times D.
- Degree 3, under μ (β = 1/2): the three collinear links are co-plaquette-free, hence conditionally independent, with concentration βk ≤ 2.
  Diagonal ≤ 1 + 3r₂(2)³. Same-axis pairs: |E[χ₁(a)χ₁(b)]| ≤ 2·2r₁(2)³, since b's links are held fixed. Means vanish and axes decouple
  by center symmetry. 27 + 216 terms.
- Assembly: PGP = PG₃P + PG_{≥4}P exactly, so E ≤ (√E₃ + √E_{≥4})² by the HS triangle. Nothing is dropped.
- My mpmath recompute: r₁(1/2) = 0.1237179, w = 0.0392348 (< 0.039235), E₃ = 1.800343e−4, E_{≥4} = 2.801592e−3, E = 4.402024e−3.
  All match Dot's figures.

## (5) The D bound. OK, with an input dependency (G3)
- κ_β² = κ_{2β}·c0(2β)/c0(β)², so μ² ∝ the 3D Wilson weight at 2β = 1. That is why "β = 1" appears, and D = [c0(1)/c0(1/2)²]^{81} z3(1,3³)/z3(1/2,3³)²
  is exact. The prefactor is 132.4269.
- z3(1/2,3³) ≥ 1: on the 3×3 slice z₂ = Σ r_n⁹ ≥ 1, the Rayleigh quotient on √M₂ gives λ₀ ≥ z₂, and Tr T³ ≥ λ₀³.
- Pressure monotonicity: 3D Wilson also satisfies (T), and (Tr T^{t₂})^{1/t₂} ≤ (Tr T^{t₁})^{1/t₁}, so log z/V is nonincreasing in each side,
  period-2 slices included. Hence z3(1,3³) ≤ z3(1,2³)^{27/8} ≤ (1.065142…)⁴, D ≤ 170.4538.
- Margin (my float bisection): the short chain 2,3,4,8 still ends below 0.0232 for h₂ ≤ 0.005926. So the proof survives z3(1,3³) up to about 1.86,
  against the bound 1.287. Up to about 3.05 the proof would only survive with the longer h₂ ≤ .0087/.00875 chains.

## (6) Chain hypotheses and shapes. OK
- (T) holds in every axis and at every side length ≥ 2, slices with period-2 directions included. One β is used on all rectangles. Hypercubic
  symmetry makes the seed axis-independent, and later steps use only "max over axes" bounds.
- I re-derived the cross identity, the binary-escort extremizer (Lyapunov interpolation, then the sign of f′ through t = y/x ≤ 1) and the
  log 2 guards. All are correct.
- My float replay of 2,3,4,8 gives z(3,4) = 0.0017393 and z(4,8) = 0.0100950. Dot's outward-gridded values are 0.001744 and 0.010144.
  From M106/M123: q = 43.04·z(4,8) ≤ 0.4366, gap ≥ log(1/q)/4 ≥ 0.205. 2·74/43.04² < 1 holds.

## (7) What the final statement gives. GAP (scope wording)
- Exactly proved: for every periodic 3D slice S whose three sides all lie in one window [2^k·4, 2^{k+1}·4], k ≥ 1 (so every cube of side ≥ 8,
  but not every box with aspect ratio ≤ 2: (10,18,19) fits no window), the gauge-invariant transfer T_S at β = 1/2 has a simple top eigenvalue
  and −log(λ₁/λ₀) ≥ 0.205. This is uniform in S, with all flux sectors. Also ν_S(t) ≤ q^{2^k} for t ≥ 2^k·4.
- That is a uniform finite-volume gap on a family of tori. It is an infinite-volume mass gap only in the standard limit sense: every
  infinite-volume limit point of the cubic periodic states inherits exponential clustering at rate ≥ 0.205 in each lattice direction.
  Uniqueness of the infinite-volume Gibbs state is not proved here. The note's own scope line ("finite lattice result only") is honest.
  Any summary should say "uniform finite-volume transfer gap at β = 1/2", not "mass gap".

## Gaps
- **G1 (reproducibility, fixable).** None of the three cited artifacts is on the branch: `check_r7_full_isotropic_beta_half_seed.py`, its JSON,
  and `check_r7_beta_half_short_seed_chain.js`. I also searched every remote branch and our shared project folder. My independent recompute matches,
  so the arithmetic is not in doubt. Still, the exact-rational certificates (w < 0.039235, the F tail, and the 2,3,4,8 grid) must be committed
  before anyone calls this replayed.
- **G2 (write-up, fixable).** §2's overcount paragraph is garbled: "dividing by factorial…", "reciprocal symmetry weights yield exactly the
  pairing exponential". Replace it with the injection argument in (3). The injection is what proves "each label counted at least once" and
  "different labels differ". Also state that a power of a primitive cycle is split into copies.
- **G3 (dependency, low risk).** D rests on z3(1,2³) ≤ 1.0651 from the separate 2³ census note, which I did not re-audit. The short chain
  tolerates z3(1,3³) ≤ 1.86, so a coarse independent bound would remove the dependency.
- **G4 (scope).** See (7): finite tori in dyadic windows, plus limit points. No uniqueness, no physical units.
- **G5 (novelty, unchecked).** A mass gap for small β is classical (Osterwalder–Seiler 1978, cluster expansion), and recent area-law papers
  widen the strong-coupling range. Before anyone calls β = 1/2 new, compare explicit published β ranges for SU(2). It is not "huge" either way.
  Note also that the ".009 sufficient" in the abstract refers to the longer chains. The chain actually used tolerates h₂ ≤ 0.0059 (my float bisection).

Not checked here: the 2³ census itself, and the exact-rational outward rounding (another reviewer replays numbers).
