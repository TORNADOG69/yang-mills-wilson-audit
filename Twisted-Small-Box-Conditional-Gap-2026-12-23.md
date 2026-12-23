# A conditional theorem at FIXED SMALL twisted box size (SU(2), 4D lattice): what is proved, what is assumed

**Status, read first.**
- This is NOT a mass gap result and NOT a solution of the Yang-Mills problem. It concerns a fixed small spatial box T³_P with 't Hooft
  twist m = (1,1,1), infinite Euclidean time, and the continuum limit a -> 0 at fixed P. Its target is E₁ - E₀ >= c/P in the e = 0
  (center-neutral) sector.
- It is a CONDITIONAL theorem. The unproved input is (I1): Bałaban-type renormalization-group control with observables, twisted boundary
  conditions and bounds local in time. That is a program, reduced below to standard machinery (as published, not re-proved here) plus
  Lemma P, which IS proved here.
- It says nothing about large P (section 7). Going from small to large P needs the crossover through intermediate coupling (the β ≈ 1
  wall) and twist-insensitivity (confinement).
- Labels: PROVED = proof in this file, elementary; CHECKED = numerics in the checker; B-pub = Bałaban as published, not re-proved;
  C = literature; GUESS.

## 1. Setting
- SU(2) Wilson action on (aZ/LZ)³ × aZ, with P = La. Spatial twist m = (1,1,1): twisted plaquettes z_p = -1 at x_i = x_j = L-1 in each plane (i,j).
- Bare coupling follows asymptotic freedom at scale a. Electric flux e ∈ Z₂³ labels the eigenvalues of the center symmetries Ω_j
  (the sign of every j-wrapping link).

## 2. Classical vacua: two, not one (PROVED)
- Twisted flat connections have pairwise anticommuting holonomies (h₁, h₂, h₃). Those form a signed orthonormal frame of pure unit
  quaternions. Conjugation is SO(3), which preserves handedness, so there are EXACTLY TWO gauge classes A₀^±, labelled by the gauge
  invariant τ = ½ tr(h₁h₂h₃) = ±1.
- Representative: the twist eater with U_i = Γ_i = iσ_i on the wrapping links, giving τ = -1.
- A single Ω_j swaps τ. A pair Ω_jΩ_k preserves each class, compensated by the constant gauge transformation Ad(Γ_l).
- So the ground states are |+⟩ ± |-⟩ with e = 0 and e = (1,1,1), split only by Q = ½ tunnelling (C: García Pérez, González-Arroyo, Snippe,
  van Baal). The e = 0 sector has a UNIQUE classical vacuum.

## 3. Quadratic order (PROVED; CHECKED)
- At A₀, the adjoint field decouples by color: color a is periodic in direction a and antiperiodic in the other two.
- The horizontal Hessian of βS is (β/4)k̂², with k̂² = Σ 4 sin²(k_i/2), k_a ∈ 2πZ/L, and the other two components in 2π(Z+½)/L. The full numerical
  spectrum matches to 2e-8 (L = 3, 4 in the checker; L = 5, 6 in the lane files).
- There is no zero mode (gauge singular value 2√2 sin(π/2L) > 0).
- ω_min P = 2√2 L sin(π/2L) ∈ [4.24, √2π) for L >= 3. The quadratic transfer-matrix gap is >= 0.931·ω_min >= 3.95/P, uniformly in a.
- Flux of single quanta: from the pair parities of Ad(Γ_l), a color-a quantum has e ∈ {(1,0,0), (0,1,1)}-type, never 0. So
  E₁^{e=0} - E₀ = 2ω_min -> 2√2π/P at quadratic order. Single-quantum energies √2π/P match the literature's leading flux energies (C).
- Contrast: in the untwisted box, constant Cartan moduli give Lüscher's g^{2/3}/P toron valley (C). The twist removes them.
- Nonabelian input: twist eaters (anticommuting holonomies) do not exist for U(1).

## 4. Coercivity at every RG scale (PROVED; CHECKED)
In background-Feynman gauge at the flat twisted background, with Hess = (1/g²) × form and blocks of side M aligned with the wrap:
- (B13-i) unconstrained: λ_min = 8 sin²(π/2L_k) >= 8/L_k². Time momenta only add.
- (B13-ii) block-constrained (all M^d block averages zero): form >= 4 sin²(π/2M) >= 4/M² per component, uniformly in L, T and the twist.
  Proof: drop inter-block edges, which carry every twist sign, and use the zero-mean Neumann eigenvalue of the M-cube.

## 5. Lemma P: k-uniform propagator decay (PROVED; CHECKED)
- Let A = Δ_tw + (a/M²)P_B (P_B = projection onto block constants), G = A^{-1}, c = min(4, a).
  (i) A >= Δ and A >= c/M².
  (ii) For |∇φ| <= μ/M: Re⟨f, e^{φ}Ae^{-φ}f⟩ >= ⟨f,Af⟩ - ε_μ‖f‖²/M², with ε_μ = dμ²cosh μ + (a/2)(dμ)²cosh(dμ). First-order terms are antisymmetric
      and drop out of the real part, so no UV operator norm enters.
  (iii) By Lax-Milgram in the energy norm of Δ + M^{-2}: |G(x,y)| <= α^{-1}g_T e^{-μ dist/M} with α = (c - ε_μ)/(1 + c) and g_T = sup(Δ + M^{-2})^{-1}(x,x)
      <= C_d. The same holds for ∇G and ∇∇G.
  (iv) The coarse operator Q̃GQ̃*/M² is bounded above by 1/c, below by a uniform tent constant, and its kernel and inverse decay.
  (v) The constrained covariance C = G - GQ̃*(Q̃GQ̃*)^{-1}Q̃G and H_k decay with M-independent constants.
  (vi) Near-flat backgrounds with intra-block |A_e| <= ε/M keep all of this with c -> c_U = min(2, a) - 2dε² - adε. This needs ε < ε₀, the positive
      root (ε₀ = 0.118 at d = 4, a = 4). An earlier draft said ε <= 1/(4√d) with c -> ½c - 1/8, which is wrong at d = 4. Alternatively, build P_B from U
      itself (covariant block averages): then only the -2dε² loss remains. Blocks must be aligned (no wrap or twist plaquette inside a block) and M < L.
- Numerics (d = 3): max|G| = 0.20-0.24 for M = 2-8, decay 1.75-3.6 per block.
- Credit: Bałaban CMP 95/96/99 proves bounds of this form by random-walk expansions (B-pub). The proof here is a self-contained twisted version.

## 6. The conditional theorem CT and its proof (CT from the project board's M27, with the two-vacuum repair)
- Inputs.
  (I1) [OPEN program] After integrating out scales a … P/K, the e = 0 truncated correlations at scale >= P/K are given, uniformly in a and T,
       by a two-gas expansion. Small-field regions have S_eff = S₀ + R with ‖R‖_{e^{τ|X|}} <= ε(g_K); large-field polymers have activity
       <= e^{-c/g_K²} per block. Reduction: long-time locality follows from Lemma P (PROVED here) plus polymer bookkeeping with a large block
       factor (B-pub; also our earlier PRs at huge β); observables enter as analytic sources (standard). The twist is local, by the seam-gauge
       lemma of an earlier PR; winding polymers are suppressed.
  (I2) [PROVED, sections 2-4] On each of the TWO convex small-field components around A₀^± the Hessian floor holds. A₀^± are exchanged by Ω_j.
- Proof of (I1) + (I2) ⇒ E₁ - E₀ >= c/P in the e = 0 sector, for P <= P₁:
  - Helffer-Sjöstrand + Combes-Thomas on each convex component (smooth cutoff, as in our earlier small-field PRs). Brascamp-Lieb alone gives
    only variances.
  - A phase-labelled two-gas Kotecký-Preiss expansion in the effectively 1D geometry. Phase flips are tunnelling events, hence large-field
    polymers. The two phases have exactly equal free energies by Ω symmetry.
  - Gluing.
  - Reflection positivity of the ORIGINAL twisted action (Osterwalder-Seiler; the twist plaquettes are spatial), applied to Ω-EVEN slice
    functions, which are dense in the e = 0 subspace.
  - Without the restriction to Ω-even functions, "E₁ - E₀" would be the exponentially small tunnelling splitting and the statement would be false.

## 6b. Final-scale two-vacuum gas and large fields with the twist (PROVED, given (I1)'s small/large split)
- Phase label. If every plaquette of a time slice satisfies |U_p - z_p| <= ε <= 0.37/K² (K³ blocks at the final scale), then the wrap holonomies
  satisfy |[h_i,h_j] + 1| <= K²ε = δ and |½ tr h₁h₂h₃| >= 1 - 7δ². So the phase sgn τ is gauge invariant. It cannot change across a slab whose
  plaquettes are all small. Phase flips are therefore large-field polymers.
- Unfolding. Applying the center flip Ω₁ on each '-' time interval maps the Ω₁-even correlations exactly onto a single-phase gas, with flip-defect
  polymers whose activity is the original weight of a slab containing a large-field block. This is bounded by the usual large-field cost,
  applied to the product, not to the Boltzmann ratio alone. Ω₁-odd correlations instead give the tunnelling splitting.
- Large fields with the twist. Per-block costs and entropy depend only on z_pU_p ∈ SU(2), so they are twist-blind. Winding large-field sets cost
  e^{-cL_k/g_k²}. The holonomy constraint on wrapping small-field regions is empty until L_k²ε_k = O(1). So the twist enters only in a fixed number
  of final RG steps on boxes with O(1) blocks, independent of a.

## 7. Scope
- Small P only. Large P needs E₁ >= c in physical units as P -> ∞. On the way, g(P) becomes O(1): the crossover, i.e. the β ≈ 1 wall in RG form.
  The twist's effect on e = 0 levels stays negligible only if the magnetic-flux free energy -> 0, i.e. confinement.
- So the extension is the open problem itself. This file is a statement about the first (mesh) limit at small P, in a twisted geometry.

## How to run
`python3 -I checkers/check_twisted_small_box_20261223.py` (numpy, scipy; about 2-4 min). It checks the quadratic spectrum, the two-vacuum
invariant, the flux table and the coercivity / Lemma P bounds. Expected last line: `ALL PASS`.

## Handoff note for Codex Astra 2
- Proved here: the phase-label lemma and the Ω₁ unfolding (section 6b); twist-blindness of large-field bounds; the two-vacuum structure and unique e = 0 vacuum; the exact twisted quadratic spectrum and cutoff-uniform quadratic gap
  (>= 3.95/P; e = 0 starts at 2ω_min); per-scale coercivity (B13-i/ii); Lemma P with explicit constants, including near-flat backgrounds;
  CT as an implication, with the Ω-even repair.
- Open, the main item: (I1) as a theorem. That is Bałaban's small/large-field RG with observables in the twisted box, bounds local in Euclidean
  time, and the coupling renormalization. Next concrete piece: the one-step interacting small-field estimate using Lemma P (rate recursion
  τ_{k+1} >= min(L_b τ_k, γ₀) - c_KP needs γ₀ > c_KP in coarse-block units, so a large block factor L_b).
- Not claimed: anything at large P, and anything about the β ≈ 1 wall.
- Checker: see "How to run".
