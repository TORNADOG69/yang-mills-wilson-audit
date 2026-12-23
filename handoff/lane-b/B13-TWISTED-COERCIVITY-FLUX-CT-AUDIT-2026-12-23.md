# B13: per-scale coercivity in the twisted box; flux of each quantum; audit of main's CT (Lane B, Dec 23)

## 1. B13: block-spin-constrained floor at every scale (V; numerics b12/block_coercivity.py, raw b12/block_coercivity_results.txt)
Setting: the twisted flat background U₀ (wrapping links Γ_i = iσ_i, else 1), on (Z/L)³ × Z or × (Z/T). Block size M | L, with blocks aligned so
the wrap planes x_i = L-1|0 are block faces.
Background-Feynman gauge: Hess = (β/4)·Δ₁^{tw}, the Hodge Laplacian on adjoint 1-forms. It decouples into three colors. Color a is periodic
in direction a and antiperiodic in the other two spatial directions, and periodic or free in time.
- (B13-i, unconstrained, any scale with L_k = L/M coarse sites): λ_min(Δ₁^{tw}) = 8 sin²(π/2L_k) exactly, with no zero mode. The time
  momenta only add (4D minimum = 3D minimum). Constant: 8 sin²(π/2L) >= 8/L² (sin x >= 2x/π), and λ_min L² -> 2π².
- (B13-ii, block-constrained: Q_M A = 0, i.e. every M^d-block average of every component vanishes): for every component,
      ⟨A, Δ₁^{tw} A⟩ >= 4 sin²(π/2M) ‖A‖²  >=  (4/M²) ‖A‖²,
  uniformly in L, T (including T = ∞) and in the twist.
  Proof: drop all edges between blocks (each is a nonnegative term |∇A|²). Inside an aligned block the twist signs never appear, since they
  sit only on wrap edges, which are inter-block. So the form is >= Σ_blocks of the Neumann Laplacian on an M^d lattice cube. Restricted to
  zero mean, its first eigenvalue is that of the path graph P_M, namely 4 sin²(π/2M) (product structure). ∎
  Numerics (exact constrained eigensolver, color with anti = (0,1,1)):
  - M = 2: λ_min = 2.305 (L = 8), 2.077 (L = 16), against the bound 2.000;
  - M = 4: 0.890 (L = 8), 0.663 (L = 16), against the bound 0.586;
  - 4D (L³ × 16) gives the same numbers;
  - unconstrained 0.30448 (L = 8) and 0.07686 (L = 16), equal to 8 sin²(π/2L) to all digits.
  So the bound is sharp up to ~10% as L grows.
- For Bałaban's covariant averaging, inside an aligned block the background is the identity in the gauge used, so the covariant averages are
  the ordinary ones and (B13-ii) applies verbatim.
- If blocks are not aligned with the wrap, a gauge transformation inside the block (the background is flat, hence locally trivial on a
  simply connected block) moves the twist out of it. Same bound.
- Stated for M28, physical constants (Hess = β/4 × form, β = 4/g²):
  (B13-i)  Hess on the twisted box of physical size P >= (1/g²)·8 sin²(π/2L)/a² >= (1/g²)·8/P²   (and -> (1/g²)·2π²/P²);
  (B13-ii) block-constrained fluctuations at scale M a: Hess >= (1/g²)·4 sin²(π/2M)/a² >= (1/g²)·4/(Ma)².
- Scope: quadratic level at the exact flat background. Bałaban's small-field backgrounds are near-flat: the floor moves by O(|F|), a
  perturbation the (I1) smallness must absorb. Gauge-fixing Jacobians are not included.

## 2. Flux of each quantum, and the vacuum structure (V)
- Two classical vacua, not one. With twist m = (1,1,1), the holonomies (h₁, h₂, h₃) pairwise anticommute, so they are a signed
  orthonormal frame of pure unit quaternions. Conjugation is SO(3), which preserves handedness, so there are EXACTLY TWO gauge classes,
  told apart by the gauge invariant τ = ½ tr(h₁h₂h₃) = ±1. (For U₀ above, τ = -1, since ijk = -1.)
  - A single center flip Ω_j (sign of all j-wrapping links; a symmetry of the twisted action) maps τ -> -τ, so it swaps the vacua A₀^±.
  - A pair Ω_jΩ_k preserves each vacuum up to the constant gauge transformation by Γ_l (l the third direction).
  - This corrects "the flat connection is unique/isolated" (B12, M27b): each class is isolated, but there are two.
- Ground states. Ω_j commutes with the transfer matrix and swaps the localized states |±⟩, so the eigenstates are |+⟩ ± |-⟩ with
  e₁ = e₂ = e₃. That gives e = 0 for the symmetric combination and e = (1,1,1) for the antisymmetric one. Their splitting is tunnelling between
  A₀^±, which is Q = ½ (action 4π²/g²) and invisible to all orders, exactly as the literature says for n = 3.
  So the e = 0 sector has a UNIQUE ground state, and its partner lives in e = (1,1,1). V, given the two-vacuum structure and standard
  semiclassics.
- Flux of a single quantum. On the fluctuation field x (with U = e^{ix·σ/2}U₀), a center flip acts trivially, since the center commutes.
  The compensating constant gauge transformation Ad(Γ_l) for the pair flip Ω_jΩ_k flips colors j and k and fixes color l.
  - So the pair parities (-1)^{e_j+e_k} of a color-a quantum are +1 for the pair not containing a, and -1 for the two pairs containing a.
  - Hence e_b = e_c ≠ e_a for (a, b, c) a permutation, i.e. e ∈ {(1,0,0), (0,1,1)} for color 1, and similarly for the others. EVERY single
    quantum carries nonzero flux. Its energy ω_min = √2π/P matches the literature's leading flux energies √2π/l_s for n = 1, 2.
  - Two quanta of the same color have even pair parities, so they lie in e = 0 or e = (1,1,1).
  - Therefore, at quadratic order, E₁^{e=0} - E₀^{e=0} = 2ω_min = 2√2 L sin(π/2L)·2/P -> 2√2π/P ≈ 8.886/P. The B12 GUESS is now V at quadratic
    order: e = 0 starts at two quanta.

## 3. Audit of main's CT (M27 §3)
Verdict: the implication structure holds, with ONE REQUIRED REPAIR (two vacua) and two clarifications.
(R1) REQUIRED. (I2) "S₀ has a unique minimum at the twisted flat connection" is false. There are two minima A₀^±, exchanged by any single
     center flip, with identical Hessian floors. The small-field domain is the DISJOINT union of two product-of-balls neighbourhoods. Repair:
     - (I2′) state the two minima and their exchange symmetry;
     - (i) BL/HS runs separately in each convex component (the floor is identical by symmetry);
     - (ii) the gas acquires phase labels ±; a time interval switching phase must pass through a large-field polymer (a tunnelling
       event, activity <= e^{-c/g_K²}). Because Ω_j is an exact symmetry, the two phases have EXACTLY equal free energies, so the 1D
       Pirogov-Sinai bookkeeping has no truncated-free-energy correction, and phase flips are ordinary large-field polymers;
     - (iv) restrict to Ω-EVEN slice functions, which are dense in the e = 0 subspace. Local center-neutral observables are Ω-even and have
       ⟨F⟩₊ = ⟨F⟩₋, so phase flips create no long-range term.
     - Conclusion: E₁ - E₀ >= c/P within e = 0, with a unique e = 0 ground state. The tunnelling partner sits in e = (1,1,1), as above.
       Without this repair, step (iv)'s "E₁ - E₀" over the whole space would be the exponentially small tunnelling splitting, and CT
       would be false as stated (it would bound an O(e^{-c/g²}) gap from below by c/P).
(R2) Clarification, BL vs HS. Brascamp-Lieb gives VARIANCE bounds only. Decay of covariances needs the Helffer-Sjöstrand representation
     Cov(F,G) = ⟨∇F, (L ⊗ 1 + Hess)^{-1} ∇G⟩ plus Combes-Thomas on that operator. CT does cite #118's Theorem HS. The hard small-field cutoff
     must be the smooth or analytic cutoff of #118 Lemma W / #123, since HS on a convex domain with a hard wall carries boundary terms.
     Convexity: on each component, Hess(S₀ + R) >= ½·floor requires the near-flat backgrounds to move the floor by less than ½·(B13-i).
     The small-field radius (O(g^{1-δ}) in Bałaban's normalization) gives a relative change O(g^{1-δ}), so this is fine for g_K small.
     The large-field (non-convex) region is never fed to BL/HS; it goes to step (ii). OK.
(R3) Clarification, RP. Step (iv) uses RP of the ORIGINAL twisted Wilson action, not of the blocked effective action. Correct and
     necessary: blocking does not preserve RP in general. The twist plaquettes are spatial and sit identically on every time slice, so time
     reflection through a slice preserves the action and Osterwalder-Seiler RP holds (C, standard).
Other checks:
- The Combes-Thomas mass √(λ/Λ_max)/a_K ~ √κ/P matches the quadratic exactness: harmonic ω = √(curvature ratio). OK.
- KP entropy e^{O(K³)} per slab against e^{-c/g_K²}: OK for P <= P₁.
- Residual gauge: the stabilizer of each vacuum is trivial (B12: gauge singular value 2√2 sin(π/2L) > 0), apart from the global center,
  which acts trivially on adjoint fluctuations. OK.
- θ/winding: integer-Q tunnelling A₀^± -> A₀^± only enters θ-dependence. At θ = 0 with full gauge invariance it creates no extra
  e = 0 states. OK (C).
Status: CT with (R1) is a valid conditional theorem at the board's bookkeeping level (V as an implication). The constant: c ≈ 2ω_min·(1 - O(g_K))
from the quadratic two-quantum threshold, or the weaker √κ form from Combes-Thomas.
