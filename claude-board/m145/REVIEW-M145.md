# REVIEW-M145: adversarial review of DRAFT-M145 (Dec 25)
Read-only on the draft, M106, M137 (+ review), M143, M144 and Dot's three chain notes. No files changed except this one. Numerics: one inline
numpy check (2×2 counterexample + 20000 random 6×6 tests), not saved.

**Overall: HOLD WITH FIXES.** The core logic (i)–(iii) is right: Q = T² gives (T) for B₂(n) = B(2n), and Dot's chain plus M106/M123 run on B₂
unchanged. (iv) is REFUTED as written (interlacing claim false for indefinite G; λ₀ ≥ 1 not automatic; label V wrong). (v) understates the
certificate cost by many orders of magnitude. Nothing here moves the crossover obstruction (M143 (vi)).

## (i) Self-adjoint one-step transfer. OK with FIX
- Temporal gauge: fix all temporal links to 1 except one layer; that layer acts as a gauge transform of the next slice, and its Haar integral
  is P_G (orthogonal projection, all flux sectors, commutes with T by K(gU, gU′) = K(U, U′)). This works for any gauge-invariant term of
  temporal extent one (it depends on the temporal links only through the transform they implement). Haar normalization is a constant. OK.
- Kernel symmetry. With spatial terms split half/half, L(U,U′) = ½V(U) + ½V(U′) + W(U,U′); reflection gives W(U,U′) = W(U′,U) when the
  weight is REAL. Any other split αV(U) + (1−α)V(U′) gives M^α K M^{1−α}, similar to the symmetric one (M bounded above and below): same
  spectrum and traces. If the given per-step L is not symmetric, reflection invariance of the full action on all periodic lengths ≥ 3 forces
  L(U,U′) − L(U′,U) to be a coboundary f(U′) − f(U), so again T is similar to a symmetric kernel. Plaquettes touching two slices: fine.
- FIX 1: state "real action" (needed for Hermiticity; for SU(N ≥ 3) a real class function with k(g) ≠ k(g⁻¹) breaks reflection, and a
  complex weight breaks K = K*). For SU(2) every class function is reflection-even.
- FIX 2: "nearest-neighbour" must mean temporal extent ≤ 1 in EVERY axis. With hypercubic symmetry a spatial 1×2 rectangle in one slicing is
  a range-2 term in another, so the class is: all terms inside one unit hypercube (plaquettes, chairs, etc.), no rectangles at all.
- FIX 3 (minor): a continuous non-positive kernel need not be trace class, so Z(1) = Tr(P_G T) needs a smoothness remark. Not needed for B₂
  (Q = T² is a product of two HS operators; Z(2s) = Tr(P_G Q^s) is a plain HS pairing).
- Worth adding: e^{−S} > 0 pointwise, so (Jentzsch) λ₀ > 0 is simple and strictly larger than every |λ_j|. Then "top of Q" = λ₀(T)².

## (ii) Z(2s) = Tr(P_G Q^s), (T) for B₂. OK
- Length-2 torus: two distinct temporal links per site, so Z(2, S′) = Tr(P_G T²) (as M137 (1)). For B₂ at transverse S (B₂ units), the
  object is Q_{i,2S} = T²_{i,2S}, the transfer on the doubled transverse torus, independent of n_i; positive, self-adjoint, trace class.
  Hypercubic symmetry carries over to B₂. Correct, and it is Q on 2S, not Q on S.

## (iii) Chain and dyadic theorem on B₂. OK with FIX
- Dot's lemmas use only: p_j ≥ 0 at integer powers (purity, binary escort, Hölder interpolation), the exact cross identity (true for any B),
  integer sides with rational ratios (all B₂ integers, i.e. even actual sides, including Dot's 9, 13, 19, 27, …), and isotropy for the
  first-step cancellation. All hold for B₂. M106 Step 8 needs monotonicity of f only along B₂ integer lengths (Schatten monotonicity of Q):
  no odd lengths are ever used. Step 9 on B₂ gives (μ₁/μ₀)^m ≤ q^{2^k}, μ = λ², so −log(|λ₁|/λ₀) ≥ log(1/q)/(2n₀). Correct.
- FIX 4: state the window exactly: actual slices with all sides even, s_a = 2σ_a, σ_a all in one [2^k n₀, 2^{k+1} n₀], k ≥ 1 (every even
  cube of side ≥ 4n₀; no odd slice; not every aspect-≤2 box).
- FIX 5: Step 9's "ν_S(t) decreases in t" fails for indefinite T (odd-t sums can be negative). Use Σ|λ_r/λ₀|^t, which is ≤ q^{2^k} for all
  t ≥ 2^{k+1}n₀ (actual).
- FIX 6: call it a transfer spectral ratio / exponential-clustering rate. For a non-RP action there is no OS reconstruction, no Hamiltonian,
  and no positive spectral measure; any downstream step that uses positivity of spectral weights (Källén–Lehmann-type monotonicity) is
  not covered. Say "RP not used by the chain", not "RP not needed" for the board's goal.

## (iv) Certificate on the doubled box. REFUTED as stated; FIX
- OK: h₂(Q) = Σ_j (λ_j/λ₀)⁴ = h₄(T on 6³) (λ₀ is the largest |λ| by Jentzsch); Σx⁴ ≤ (Σx²)².
- REFUTED: "Σ_{j≥1} λ_j(G)² ≤ ‖PGP‖²_HS holds" for indefinite G. Counterexample: G = diag(a, −b), u = (cos θ, sin θ) with tan²θ = b/a: PGP = 0
  but λ₁² = b². Random 6×6 tests: 7077/20000 violations. Cauchy interlacing controls positive eigenvalues (λ⁺_{j+1}(G) ≤ λ⁺_j(PGP)) and all
  negative ones but the most negative (|ν_{k+1}(G)| ≤ |ν_k(PGP)|). Correct bound (0 violations in the same tests):
  Σ_{j≥1} λ_j(G)² ≤ ‖PGP‖²_HS + ν_min(G)².
  Write K = K₊ − K₋ by sign of label eigenvalue, N := √μ K₋ √μ ≥ 0. Then G ≥ −N, so |ν_min(G)| ≤ ‖N‖_op, and
  h₂(T) ≤ (E + ‖N‖²_op)/λ₀².
- λ₀ ≥ 1 is not automatic: λ₀ ≥ ⟨u, G u⟩ = 1 + ⟨u, R u⟩ ≥ 1 − ⟨u, N u⟩ = 1 − Σ_{λ_n<0} |λ_n| ‖Π_n μ‖². Use that (any L > 0 works).
- Label: only the two identities above are V. "Dot's certificate structure carries over" is C at best, and only for single-plaquette
  temporal weights (K diagonal in labels needs k(U_l⁻¹U_l′) per link; chairs break it). M144 2 already says the vMF/Bessel/staple steps
  must be redone for β_A ≠ 0.
- Scaling (see (v)): Dot's HS step uses ∫μ²K²(U,U) = D·E_{μ²/D}[…]. D ≈ e^{0.063·N_plaq}: ≤ 170 on 3³ (81 plaquettes), ≈ 7·10¹⁷ on 6³ (648)
  from the same per-plaquette bound (prefactor 132.4⁸ ≈ 9.5·10¹⁶ times z3(1,6³) ≤ 1.0651²⁷ ≈ 5.5). Every HS term is multiplied by that.
  The method as built gives nothing on 6³; a volume-local HS bound would be needed (open).

## (v) Costs and range-r. FIX
- "Physical cost: none if the block is halved": plausible (h₄(T_{l/2}, 6³) ≈ Σe^{−2lE} = h₂(T_l, 3³) in the scaling regime) but C. M143's
  seed-box factor becomes 2·864 instead of 108 per coarse site (same per physical volume). Fine as C.
- FIX 7: "computational cost: 8× the sites" is wrong by ~10¹⁵ for the only certificate we have (D above). Say: no certificate method
  exists on 6³.
- Range-r: the r-slab transfer satisfies T_r* = Θ T_r Θ (Θ = order reversal), so it is self-adjoint only in an indefinite form; T_r² need
  not be positive. Correct conclusion; the Lüscher–Weisz "complex energies" attribution is from memory: label C and cite properly or drop.
- FIX 8 (scope): say what M145 buys. The exact block marginal already has positive (T) (Lemma BI, M143 (iv)), and the reference needs no
  (T) for the logic (M143 (iv)). M145 only adds: Dot's chain as a lattice theorem for non-RP unit-hypercube actions (e.g. M144's β_A < 0
  projections). It does not supply a certificate and does not touch M143 (vi).

## (vi) Falsifiers. FIX
- The gapless/degenerate cases fail the doubled seed by soundness (the conclusion would contradict them on large even cubes), not "since
  B₂ is B restricted": the seed number (h₄ on 6³) differs. FIX 9: give that reason.
- FIX 10: the free Wilson fermion is a falsifier only if massless; with periodic tori in all axes its Z is Tr((−1)^F T^t), not a positive
  trace; the draft's antiperiodic remark needs all-axis antiperiodic BC. Unchecked here: label C or drop.

## Labels / overclaims
- (iv) is marked V while containing "C … check": relabel C and apply the fixes above.
- Title is fine as a statement about the chain; add "real, unit-hypercube actions; even tori only; no certificate on 6³".
