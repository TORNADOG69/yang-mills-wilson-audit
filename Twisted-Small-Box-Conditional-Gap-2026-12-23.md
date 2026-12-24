# A conditional theorem at FIXED SMALL twisted box size (SU(2), 4D lattice): what is proved, what is assumed

**Status, read first.**
- This is NOT a mass gap result and does not solve the Yang-Mills problem. Its geometry is a fixed small spatial box T³_P with 't Hooft twist
  m = (1,1,1) and infinite Euclidean time. Its target is a FIXED-a VACUUM gap: E₁ - E₀ >= c/P in the e = 0 sector, with c independent of a, for P <= P₁.
- Even fully proved, it would NOT give the ordered limit (a -> 0 first at finite period, then period -> ∞) for the filtered thermal source
  ratio. An exact positive-transfer model has a uniform vacuum gap and yet a cutoff-first filtered source ratio -> 1 (Dot's audit, item 12 of our
  review). It also says nothing about large P (section 7).
- Companion file (Dec 24): Untwisted-Small-Box-BO-Fixed-K-2026-12-24.md proves the UNTWISTED fixed-K Kogut–Susskind BO gap (K = 4, 8, e = 0) given
  two cited inputs. Both files are fixed small boxes; (H-local) and the Wilson-transfer item stay OPEN; neither is the continuum gap.
- PROVED here (elementary, explicit constants):
  - (Dec 24) uniqueness of the chart representative at the twisted vacua (section 6c; soft, radius unevaluated);
  - the two classical vacua A₀^± and the center-flip structure;
  - the exact twisted quadratic spectrum, with the finite-a transfer energy 2 asinh(√λ/2) accounted for (quadratic gap >= 3.95/P);
  - per-scale block coercivity of the scalar adjoint covariant Laplacian (per color at the flat twisted background);
  - Lemma P for the scalar adjoint covariant Laplacian, including near-flat backgrounds with ε <= 1/√72 at d = 4 (off flat backgrounds the colors do not decouple; the statement is for the covariant operator);
  - the final-scale phase-label lemma (ε <= 1/(4K²)) and the Ω₁ unfolding;
  - twist-blindness of large-field bounds;
  - CT as an implication FROM the hypotheses below.
- NOT proved, stated as hypotheses:
  - (I1) Bałaban-type multiscale RG with twist, local in time, in an ANALYTIC-TUBE norm so that Hessians are controlled (I1-H);
  - (I1-S): sources from a DENSE algebra of original fine slice functions;
  - (I2-nl): a uniform nonlinear gauge-fixed Hessian floor on a convex chart, including Faddeev-Popov and cutoff terms;
  - (B15-KP): the normalized 1D KP bound for the Ω-even gas. Its proof route is now written (section 6b): label-covariant smallness, a thin-wall insertion bound
    e^{-(2-O(ε))βK²} and 1D KP. It is a V-sketch, conditional on the single-phase small-field gas;
  - an explicit P₁;
  - the 1-form (link-averaged) version of Lemma P, beyond the floor. The floor itself at A₀^± is reduced to the untwisted floor (section 5b).
  - the bare-trajectory step: Bałaban's CMP 109/122 Theorem 1 assumes small running couplings, and the step from the bare coupling is deferred there;
  - [MOVED TO PROVED, Dec 24: global uniqueness of the chart representative, section 6c below (soft argument, radius r_K > 0 unevaluated).
    The explicit radius r <= 0.022 (M48's 0.0244 fails with the rigorous SU(2) BCH constant) is now only a quantitative remark.]
  - HS/Bakry-Émery on convex domains (C);
  - the twist reading of the published RG (C).
  Much of (I1) is Bałaban as published but CONDITIONAL on the running couplings (B-pub-COND), not re-proved here.
- Labels: PROVED = proof in this file; CHECKED = numerics in the checker; N = numerics in the project's lane files only; B-pub = published, not re-proved;
  B-pub-COND = published under a hypothesis; C = literature; GUESS.
- Independent audits: main's M29/M33/M34 and Dot's CT audit (branch research/dot-ct-bo-audit-20261223). Every point of the latter was checked, and the
  repairs are adopted (lane-b B19 on the project board).

## 1. Setting
- SU(2) Wilson action on (aZ/LZ)³ × aZ, with P = La. Spatial twist m = (1,1,1): twisted plaquettes z_p = -1 at x_i = x_j = L-1 in each plane (i,j).
- Bare coupling follows asymptotic freedom at scale a. Electric flux e ∈ Z₂³ labels the eigenvalues of the center symmetries Ω_j
  (the sign of every j-wrapping link).

## 2. Classical vacua: two, not one (PROVED)
- Twisted flat connections have pairwise anticommuting holonomies (h₁, h₂, h₃). Those form a signed orthonormal frame of pure unit
  quaternions. Conjugation is SO(3), which preserves handedness, so there are EXACTLY TWO gauge classes A₀^±, labelled by the gauge
  invariant τ = ½ tr(h₁h₂h₃) = ±1.
- Representative: the twist eater with the quaternion units (i, j, k) on the wrapping links (as matrices Γ_i = -iσ_i), giving τ = ½ tr(ijk) = -1. (With Γ_i = +iσ_i one gets τ = +1, the other class.)
- A single Ω_j swaps τ. A pair Ω_jΩ_k preserves each class, compensated by the constant gauge transformation Ad(Γ_l).
- So the ground states are |+⟩ ± |-⟩ with e = 0 and e = (1,1,1), split only by Q = ½ tunnelling (C: García Pérez, González-Arroyo, Snippe,
  van Baal). The e = 0 sector is a quantum sector: it contains exactly one of the two tunnelling-split combinations of the two classical vacua.

## 3. Quadratic order (PROVED; CHECKED)
- At A₀, the adjoint field decouples by color: color a is periodic in direction a and antiperiodic in the other two.
- The horizontal Hessian of βS is (β/4)k̂², with k̂² = Σ 4 sin²(k_i/2), k_a ∈ 2πZ/L, and the other two components in 2π(Z+½)/L. The full numerical
  spectrum matches to 2e-8 (L = 3, 4 in the checker; L = 5, 6 in the lane files).
- There is no zero mode (gauge singular value 2√2 sin(π/2L) > 0).
- ω_min P = 2√2 L sin(π/2L) ∈ [4.24, √2π) for L >= 3. The quadratic transfer-matrix gap is >= 0.931·ω_min >= 3.95/P, uniformly in a.
- Flux of single quanta: from the pair parities of Ad(Γ_l), a color-a quantum has e ∈ {(1,0,0), (0,1,1)}-type, never 0. So
  E₁^{e=0} - E₀ = 2·(2/a)asinh(aω_min/2) at quadratic order and finite a, which tends to 2√2π/P in the continuum. Single-quantum energies √2π/P match the literature's leading flux energies (C).
- Contrast: in the untwisted box, constant Cartan moduli give Lüscher's g^{2/3}/P toron valley (C). The twist removes them.
- Nonabelian input: twist eaters (anticommuting holonomies) do not exist for U(1).

## 4. Coercivity at every RG scale (PROVED; CHECKED)
In background-Feynman gauge at the flat twisted background, with Hess = (1/g²) × form and blocks of side M aligned with the wrap:
- (B13-i) unconstrained: λ_min = 8 sin²(π/2L_k) >= 8/L_k². Time momenta only add.
- (B13-ii) block-constrained (all M^d block averages zero): form >= 4 sin²(π/2M) >= 4/M² per component, uniformly in L, T and the twist.
  Proof: drop inter-block edges, which carry every twist sign, and use the zero-mean Neumann eigenvalue of the M-cube.

## 5. Lemma P: k-uniform propagator decay (PROVED; coercivity CHECKED in the checker; decay numerics N)
- Let A = Δ_tw + (a/M²)P_B (P_B = projection onto block constants), G = A^{-1}, c = min(4, a).
  (i) A >= Δ and A >= c/M².
  (ii) For |∇φ| <= μ/M: Re⟨f, e^{φ}Ae^{-φ}f⟩ >= ⟨f,Af⟩ - ε_μ‖f‖²/M², with ε_μ = dμ²cosh μ + (a/2)(dμ)²cosh(dμ). First-order terms are antisymmetric
      and drop out of the real part, so no UV operator norm enters.
  (iii) By Lax-Milgram in the energy norm of Δ + M^{-2}: |G(x,y)| <= α^{-1}g_T e^{-μ dist/M} with α = (c - ε_μ)/(1 + c) and g_T = sup(Δ + M^{-2})^{-1}(x,x)
      <= C_d. The same holds for ∇G and ∇∇G.
  (iv) The coarse operator Q̃GQ̃*/M² is bounded above by 1/c and below by max(1/(4dM + a), tent constant) (Cauchy-Schwarz with v = Q̃*u covers small M,
      where interior tents vanish). Its kernel and inverse decay.
  (v) The constrained covariance C = G - GQ̃*(Q̃GQ̃*)^{-1}Q̃G and H_k decay at rate γ₀ = ½ min(μ, μ') per block (the kernel convolution costs rate), with
      M-independent constants. Periodic sides must be >= M, and blocks aligned.
  (vi) Near-flat backgrounds with intra-block |A_e| <= ε/M keep all of this with floor [½ min(4,a) - (2d + ad²)ε²]/M² (Dot's sharper form of the correction; an
      earlier draft's ε <= 1/(4√d) was wrong at d = 4). At d = 4, a = 4 the floor is >= 1/M² for ε <= 1/√72 = 0.118. Blocks must be aligned and M < L. This is the
      SCALAR adjoint covariant Laplacian. The 1-form operator with link averages is a separate open item.
- Numerics (d = 3): max|G| = 0.20-0.24 for M = 2-8, decay 1.75-3.6 per block.
- Credit: Bałaban CMP 95/96/99 proves bounds of this form by random-walk expansions (B-pub). The proof here is a self-contained twisted version.

## 5b. 1-form floor with link averages at the twisted vacua (PROVED as a reduction; numbers N)
At A₀^± the colors decouple into Z₂-twisted real 1-forms. Lifting to the double cover in the two antiperiodic directions maps the twisted kernel of the link-average map into
the untwisted one (aligned blocks), so floor_twisted(L) >= floor_untwisted(cover). The twist costs nothing. The untwisted flat-background link-averaged floor is main's Lemma 1F (V, checked to 1e-13), also in Bałaban (B-pub).
Numerically (d = 3), floor·M² = 8.00/9.00/9.37 untwisted vs 9.22/10.23/10.60 twisted for M = 2, 3, 4.

## 6. The conditional theorem CT and its proof (CT from the project board's M27, with the two-vacuum repair)
- Inputs.
  (I1) [OPEN program] After integrating out scales a … P/K, the e = 0 truncated correlations at scale >= P/K are given, uniformly in a and T,
       by a two-gas expansion. Small-field regions have S_eff = S₀ + R with ‖R‖_{e^{τ|X|}} <= ε(g_K); large-field polymers have activity
       <= e^{-c/g_K²} per block. Reduction: long-time locality follows from Lemma P (PROVED here) plus polymer bookkeeping with a large block
       factor (B-pub-COND; also our earlier PRs at huge β); observables enter as complex local sources (main's Lemma O). The twist: NON-WRAPPING polymers are
       twist-independent by the seam-gauge lemma, and winding polymers are suppressed. That the published RG applies in the twisted box is a reading (C), not a theorem here.
  (I1-H) [OPEN] (I1) holds in a norm analytic in a complex tube of radius r uniform in a, T and the coarse field, so Hess R <= 2ε/r² PER POLYMER, together with Dot's summed weighted condition B_η < ∞ (a sup norm alone
       does not control Hessians: R = ε cos Nx).
  (I1-S) [OPEN] (I1) carries sources from a dense algebra of ORIGINAL fine slice functions (local Wilson-loop polynomials are dense at fixed a).
       Coarse observables alone could miss a slow invisible mode.
  (I2-q) [PROVED, sections 2-4] The quadratic Hessian floor at A₀^±, which are exchanged by Ω_j.
  (I2-nl) [OPEN] A uniform nonlinear gauge-fixed floor on a convex chart around each A₀^±, including Faddeev-Popov and cutoff terms.
- Proof of (I1, I1-H, I1-S) + (I2-q, I2-nl) + chart uniqueness + (B15-KP) ⇒ E₁ - E₀ >= c/P in the e = 0 sector, for P <= P₁:
  - Helffer-Sjöstrand + Combes-Thomas on each convex component (smooth cutoff, as in our earlier small-field PRs). Brascamp-Lieb alone gives
    only variances.
  - A phase-labelled two-gas Kotecký-Preiss expansion in the effectively 1D geometry. Phase flips are tunnelling events, hence large-field
    polymers. The two phases have exactly equal free energies by Ω symmetry.
  - Gluing.
  - Reflection positivity of the ORIGINAL twisted action (Osterwalder-Seiler; the twist plaquettes are spatial), applied to Ω-EVEN slice
    functions, which are dense in the e = 0 subspace.
  - Without the restriction to Ω-even functions, "E₁ - E₀" would be the exponentially small tunnelling splitting and the statement would be false.

## 6b. Final-scale two-vacuum gas and large fields with the twist (phase label, unfolding and twist-blindness PROVED given (I1)'s split; normalized gas V-sketch)
- Phase label (PROVED; uses the FIXED reference z_p). If every plaquette of a time slice satisfies |U_p - z_p| <= ε <= 1/(4K²) (K³ blocks at the final scale), then the wrap holonomies
  satisfy |[h_i,h_j] + 1| <= K²ε = δ and |½ tr h₁h₂h₃| >= 1 - 7δ². So the phase sgn τ is gauge invariant. It cannot change across a slab whose
  plaquettes are all small. Phase flips are therefore large-field polymers.
- Unfolding. Applying the center flip Ω₁ on each '-' time interval maps the Ω₁-even correlations exactly onto a single-phase gas, with flip-defect
  polymers whose activity is the original weight of a slab containing a large-field block. This is bounded by the usual large-field cost,
  applied to the product, not to the Boltzmann ratio alone. Ω₁-odd correlations instead give the tunnelling splitting.
- Normalized gas (route for (B15-KP), V-sketch; uses the LABEL-DEPENDENT reference z_p(σ) for temporal plaquettes, and the fixed z_p for spatial ones):
  - Call a temporal plaquette between slices t, t+1 small relative to the LABEL-DEPENDENT reference z_p(σ) (-1 on the flip sheet when σ_t ≠ σ_{t+1}, else +1). Under Ω₁ on an
    interval, U_p and z_p(σ) flip together on the boundary sheets, so the small/large partition is exactly Ω-covariant.
  - After unfolding, a thin wall is an insertion on K² sheet plaquettes, bounded pointwise by e^{-(2-O(ε))βK²}. Thicker transitions contain a non-small plaquette and are
    ordinary large-field polymers.
  - The final-scale system is one-dimensional in time, so KP over walls, large-field slices and (I1)'s small-field polymers converges for small g. Ω-even correlations then decay
    at rate >= c/P.
- Large fields with the twist. Per-block costs and entropy depend only on z_pU_p ∈ SU(2), so they are twist-blind. Winding large-field sets cost
  e^{-cL_k/g_k²}. The holonomy constraint on wrapping small-field regions is empty until L_k²ε_k = O(1). So the twist enters only in a fixed number
  of final RG steps on boxes with O(1) blocks, independent of a.

## 6c. Chart uniqueness at the twisted vacua (PROVED, Dec 24; lane-b B35, adversarially reviewed with the untwisted companion)
### Setting
- Twisted spatial box K³ with m = (1, 1, 1): z_p = −1 on the twisted plaquettes.
- Classical vacua A₀^± (as lattice links): two, not gauge-equivalent (section 2, PROVED). Their based holonomies form an anticommuting triple, and the sign of
  h₁h₂h₃ labels the vacuum.
- Chart around each vacuum: (a, g) ↦ g·(A₀^± (as lattice links) e^{a}), with a in the background Coulomb slice D_±* a = 0. There are no constant modes: the twist
  leaves no adjoint zero mode, and the FP operator D_±*D_± is invertible on ALL adjoint scalars (floor 8 sin²(π/2K) = 1.17 at K = 4, sections 3–4).
- The gauge group G acts. The center Z₂ (constant ±1) acts trivially, so G/Z₂ acts freely on the domain through the g factor.

### Lemma CH-tw (V)
There are r_K, ρ_K > 0 such that every U within ρ_K of G·{U^+, U^−} has a representative (±, a, g) with |a|_∞ ≤ C_K·dist(U, G·A₀^± (as lattice links)),
unique up to the center. The chart and its inverse have C_K-bounded derivatives. Every U in the near-vacuum region (all z_pU_p within 2ε of 1) satisfies
dist ≤ C_K ε.

### Proof
1. **Differential at a = 0.** It is (δa, χ) ↦ δa − D_±χ. Applying D_±* gives FP·χ = 0, so χ = 0 (FP invertible on all scalars), and then
   δa = 0. The dimensions match: (9K³ − 3K³) + 3K³. So the differential is invertible.
2. **Injectivity on K₀ = {(±, 0, g)} modulo the center.** If g·A₀^± (as lattice links) = g′·U^{±′}, the vacua are gauge-equivalent, so ± = ±′. Then h = g′⁻¹g
   stabilizes A₀^± (as lattice links). A stabilizer element at x₀ commutes with all three based holonomies, which form an anticommuting triple. That triple
   generates SU(2) as an algebra (iσ₁, iσ₂, iσ₃ up to conjugation), so h_{x₀} = ±1. Transport along links then gives h ≡ ±1, the center.
3. **Soft step and existence:** as in B32 steps 3–4. G is compact, the center is finite, and the quotient is Hausdorff.
4. **Tube to orbit at linear rate.** Coercivity is proved in this file of the classical potential at A₀^± (as lattice links) (quadratic spectrum, nondegenerate modulo
   gauge). Hence V_cl(U) ≥ c_K dist(U, G·A₀^± (as lattice links))² near the orbits. Away from the orbits V_cl ≥ c′_K > 0, by compactness and the fact that the only
   zeros of V_cl are the two orbits (section 2). On the tube V_cl ≤ C_K ε², so dist ≤ C_K ε. Unlike B32, no non-abelian Stokes step is needed,
   because the twisted vacua are isolated. ∎

## 7. Scope
- Small P only. Large P needs E₁ >= c in physical units as P -> ∞. On the way, g(P) becomes O(1): the crossover, i.e. the β ≈ 1 wall in RG form.
  The twist's effect on e = 0 levels stays negligible only if the magnetic-flux free energy -> 0, i.e. confinement.
- So the extension is the open problem itself. This file is a statement about the first (mesh) limit at small P, in a twisted geometry.

## How to run
`python3 -I checkers/check_twisted_small_box_20261223.py` (numpy, scipy; about 2-4 min). It checks the quadratic spectrum, the two-vacuum
invariant, the flux table and the coercivity / Lemma P bounds. Expected last line: `ALL PASS`.

## Handoff note for Codex Astra 2
- Proved here: the 1-form floor reduction at A₀^± (section 5b); the phase-label lemma and the Ω₁ unfolding (section 6b); twist-blindness of large-field bounds; the two-vacuum structure; the exact twisted quadratic spectrum and cutoff-uniform quadratic gap
  (>= 3.95/P; e = 0 starts at 2ω_min); per-scale coercivity (B13-i/ii); Lemma P with explicit constants, including near-flat backgrounds;
  CT as an implication, with the Ω-even repair.
- Sketched (V-sketch), not proved: the normalized phase-gas route for (B15-KP) (section 6b).
- Open: (I1) with (I1-H), (I1-S) and the bare-trajectory step; (I2-nl); (B15-KP); an explicit P₁. (Chart uniqueness is now proved, section 6c.) The main item is (I1) as a theorem. That is Bałaban's small/large-field RG with observables in the twisted box, bounds local in Euclidean
  time, and the coupling renormalization. Next concrete piece: the one-step interacting small-field estimate using Lemma P (rate recursion
  τ_{k+1} >= min(L_b τ_k, γ₀) - c_KP needs γ₀ > c_KP in coarse-block units, so a large block factor L_b).
- Not claimed: anything at large P, and anything about the β ≈ 1 wall.
- Dec 24 additions: section 6c (twisted chart uniqueness, soft argument). Companion Untwisted-Small-Box-BO-Fixed-K-2026-12-24.md:
  untwisted fixed-K Kogut–Susskind BO gap at K = 4, 8, e = 0, V given two cited inputs (normalization link to Dot's 0.128; textbook W^{2,2}).
  Still open there: (H-local) and the Wilson-transfer version (needs a transfer-Feshbach argument: the Schur lower bound has no transfer analogue
  because e^{-x} is not operator monotone). Checkers: checkers/untwisted_small_box/ (see that file's header). Neither file is the continuum gap.
- Checker: see "How to run".
