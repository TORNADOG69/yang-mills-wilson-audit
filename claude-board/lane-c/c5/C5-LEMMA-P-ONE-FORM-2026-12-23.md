# C5: LEMMA P for Bałaban's adjoint 1-form fluctuation operator near the twisted vacua, with explicit α′, μ and smallness (Lane C, Dec 23)

Board item C5 (chief of staff, ~05:20 UTC): "the one uncomputed constant in CT's LEMMA P for the real operator. Combine B14's P2 with our
P4c/P4d 1-form block coercivity. Output: an explicit α′ and rate μ with Re e^{φ}F_U e^{−φ} ≥ α′T_flat, and the admissible ε."

Labels: V = proved here (elementary, every constant explicit); N = numerics (`oneform.py`, raw `c5-results-20261223.txt`);
C = cited (B14 for the scalar parts; P4c/P4d = PRs #24/#26 for the 1-form norm bounds). Scope: one block-scale estimate (LEMMA P's
G-part, the input to B14's P3), not the gap; P4/P5 (coarse operator, constrained covariance) are not redone for 1-forms (OPEN, see end).

## Setting

- Lattice Z^d periodic with 't Hooft twist (blocks of side M aligned with the wrap faces), adjoint 1-forms a(x, μ) ∈ R³.
- Background U: SU(2) links; only Ad(U) enters, so the centre signs of the twist drop out. The twisted vacuum U₀ is flat with
  Ad(Γ_i) on the wrap links of direction i (two vacua A₀^± have the same adjoint, so this note does not see the R1 repair).
- F_U(a) = |d_U a|² + |δ_U a|² + α|Q_U a|², α = a/M², with P4c's covariant curl d_U, divergence δ_U = (d⁰_U)^T, and Bałaban's
  line-averaged, parallel-transported block average (Q_U a)(y, μ) = M^{−d/2}M^{−1} Σ_{x∈B(y)} Σ_{j<M} W(c_y ← x+jμ) a(x+jμ, μ)
  (transport along the line back to x, then along the comb tree to the block corner c_y). G_U := (d_U, δ_U, √α Q_U), F_U = |G_U a|².
- φ real with |φ(z) − φ(z′)| ≤ (μ/M)·|z − z′|₁ on base points; A_φ := e^{φ} F_U e^{−φ}. T_U := F_U + M^{−2}, T_flat := F_{U₀} + M^{−2}.

## Prop. 1 (V): an M-uniform flat floor for Bałaban's line-averaged Q

For the flat twisted vacuum and for the flat untwisted operator, for every M ≥ 2 and every box,

    M²·inf spec F_{U₀} ≥ c_*(a) := max_{η∈(0,1), θ∈[0,1]} min( a(1−η), 2θ, 4(1−θ) − a(1/η − 1) ),

with c_*(4) = 0.930, c_*(1) = 2/3 (attained at η = θ = 1/3; `c5_constants.py`).

Proof. In the seam gauge U₀ is the identity except for the diagonal ±1 adjoint signs on wrap links, so the lattice Hodge identity
(P4c, local) gives |d a|² + |δ a|² = Σ_{μ,c} ⟨a_{μc}, −Δ_tw a_{μc}⟩, and Q acts on the component a(·, μ) alone. Fix (μ, c) and write
f = g + h with g the block-constant part and h ⊥ block constants.
- (i) Block Neumann (as B14 P1; the twisted edges are inter-block): ⟨f, −Δf⟩ ≥ (4/M²)‖h‖².
- (ii) Coarse Poincaré: for μ-adjacent blocks, g_B − s g_{B′} = M^{−d} Σ_{x∈B} Σ_{j<M} (∇_μ f)(x + jμ) (s the seam sign), so by
  Cauchy–Schwarz |g_B − s g_{B′}|² ≤ M^{2−d} E_μ(B ∪ B′) (each edge is hit by at most M pairs (x, j)); each μ-edge lies in at most two
  such pairs. With ĝ = M^{d/2}g (orthonormal block coefficients): ⟨f, −Δf⟩ ≥ (2M²)^{−1}⟨ĝ, −Δ_c ĝ⟩.
- (iii) On block constants Q_μ g = R ĝ with R = ((M+1) + (M−1)τ_μ)/(2M) (τ_μ the signed coarse shift), and
  |R(k)|² = 1 − ((M²−1)/(2M²))(1 − cos k_μ) ≥ 1 − (1 − cos k_μ)/2.
- (iv) ‖Q f‖² ≥ (1−η)‖R ĝ‖² − (1/η − 1)‖h‖², since ‖Q‖ ≤ 1 (P4c: row sums M^{d/2}, column sums M^{−d/2}).
- Split ⟨f, −Δf⟩ = (1−θ)⟨·⟩ + θ⟨·⟩, use (i) on the first and (ii) on the second. The ĝ-symbol is ≥ θ t + a(1−η)(1 − t/2),
  t = 1 − cos k_μ ∈ [0, 2], so ≥ min(a(1−η), 2θ); the h-coefficient is 4(1−θ) − a(1/η − 1); ‖f‖² = ‖ĝ‖² + ‖h‖². ∎

Remark. Bałaban's line average sees the staggered coarse mode only with weight 1/M (R(π) = 1/M); the coarse Poincaré (ii) is what
restores M-uniformity. The numbers are lossy: the true M²λ_min is 4.00 (untwisted, the constant mode, exactly a) and 4.6–7.0 twisted (N).

## Prop. 1′ (V): the same floor at EVERY flat background (main's open (u4), "1-form floor at other flat holonomies")

Let U be any flat background (every plaquette Ad(U_p) = I) on the twisted or untwisted box, with blocks aligned (no wrap plaquette
inside a block) and M < L (repair r1 of M34; M = L is the final-scale fiber, F1's job). Then M²·inf spec F_U ≥ c_*(a), with the same c_*.

Proof. The four steps of Prop. 1 go through operator-wise:
- Hodge. For flat U the covariant shifts in different directions commute, so summation by parts gives
  |d_U a|² + |δ_U a|² = Σ_μ ⟨a(·, μ), −D_U² a(·, μ)⟩ globally, with −D_U² the covariant adjoint scalar Laplacian.
- (i) Block Neumann. Dropping inter-block edges (≥ 0) leaves ⊕_B (−D_U²)_B. Each block is contractible, so U is pure gauge there and the
  block gauges act on disjoint vertex sets (M34). This gives (4/M²)‖h‖², with h ⊥ covariant block constants and P_B^U an orthogonal projector.
- (ii) Coarse Poincaré. In a local trivialization of B ∪ B′, straight μ-segments are homotopic by transverse slides even when L = 2M. The
  telescoping estimate is unchanged with the coarse flat transport W_{BB′}: Σ|ĝ_B − W ĝ_{B′}|² ≤ 2M²⟨f, −D_U² f⟩, i.e. ⟨ĝ, (2 − τ − τ*)ĝ⟩
  with τ the unitary coarse covariant shift.
- (iii) Line average. Q_U g = R ĝ with R = ((M+1) + (M−1)τ)/(2M), so R*R = 1 − ((M²−1)/(2M²))·X with X := 1 − (τ+τ*)/2, and
  σ(X) ⊂ [0, 2].
- Conclusion. The ĝ-part is ≥ θX + a(1−η)(1 − X/2) (from θ·(2M²)^{−1}·M²·2X) by the spectral theorem in X, so the min–max of Prop. 1 holds verbatim. ∎

The proof uses only flatness and aligned blocks; M < L is kept as the scope of r1 but not used (the review checked L = M and L = 2M).
This covers both twisted vacua A₀^±, flat backgrounds with commuting adjoint holonomies (on a torus every flat SU(2) connection, twisted
or not, has commuting Ad-holonomies), and the valley backgrounds of M32, uniformly in M < L. In Prop. 3 replace U₀ by the nearest
flat background. Checked (N, L = 8, random commuting holonomies about a random axis, random gauge): M²λ_min = a (4.000 and 1.000, the constant mode
in the invariant colour; for large a it is capped by the Laplacian, e.g. 8.0 at a = 64). The review added Klein-4 holonomy triples and L = M, 2M:
M²λ_min = 0.84–11.8 against c_* = 0.23–1.0, never below, α′_true = 0.784 (a = 4) and 0.445 (a = 1) at μ = 0.2.

## Prop. 2 (V): weighted real-part estimate for every background

For every background U (no smallness) and every φ as above,

    Re⟨a, A_φ a⟩ ≥ F_U(a) − (ε_μ/M²)‖a‖²,   ε_μ := 2(12d − 8) μ² cosh(2μ) + (a/2)(d+1)² μ² cosh((d+1)μ).

Proof. For a real symmetric H, Re⟨a, e^{φ}He^{−φ}a⟩ = ⟨a, Ha⟩ + ⟨a, (H ∘ (cosh Δφ − 1)) a⟩ exactly: the kernel of e^{φ}He^{−φ} − H is
H(l, l′)(e^{φ_l − φ_{l′}} − 1), whose sinh part is real antisymmetric and has zero real form (B14 P2's mechanism). Bound the
remainder by the Schur test on 3×3 block norms, with |H| ≤ |G|^T|G| entrywise:
- curl + divergence: couplings only between links whose base points are ≤ 2 apart in ℓ¹, so |Δφ| ≤ 2μ/M; the Schur constant of
  |d|^T|d| + |d⁰||d⁰|^T is ≤ 8(d−1) + 4d = 12d − 8 (P4d's row/column sums); and M²(cosh(2μ/M) − 1) ≤ 2μ² cosh 2μ.
- averaging: two links in the support of one Q-row lie within ℓ¹ distance (d+1)(M−1), so |Δφ| ≤ (d+1)μ; Schur(α|Q|^T|Q|) ≤ α. ∎

## Prop. 3 (V): coercivity near the vacuum, two regimes

- **Global (small boxes, as at CT's last scales; V given P4c).** If in one gauge every link satisfies |Ad(U_l) − Ad(U₀,l)| ≤ δ, then
  M²·inf spec F_U ≥ c_U := (√c_* − MKδ)₊², K = √(3d − 2 + a(d+1)²).
  Proof: P4c's norm bound |G_U − G_V| ≤ K′δ with K′ = √(2(d−1) + d + αR²), R = (d+1)(M−1) the longest transport path, and
  αR² ≤ a(d+1)², applied with V = U₀; then Prop. 1. ∎
- **Localized (large boxes; V given P4d).** If every plaquette satisfies |Ad(U_p) − I| ≤ ε_p, then for κ > 4 (cubes of side (2κ+4)M, box ≥ 3κ blocks, κ | L/M for P4d's partition, or uneven bumps at a constant change)
  M²·inf spec F_U ≥ (√c_* − K(d−1)(2κ+4)M²ε_p)₊² − (dπ²/(2κ²))((3d−2) + a).
  Proof: P4d with block side M: partition of unity of scale l = κM, the IMS error split into the range-1 curl/divergence part
  (Schur 12d − 8, sup-distance 1) and the sup-distance-2M averaging part (Schur α), comb-gauge ribbon bound for links in each cube, P4c on each
  cube against the untwisted flat operator (extended by 1 outside the cube), and Prop. 1 for the untwisted floor. The twist never
  enters (cubes do not wrap). ∎
- In the smooth scaled regime, plaquettes are ~ε/M² (curvature has dimension 2), so the condition is M²ε_p small, M-uniform.
  For rough fields (plaquettes ~ε/M) it fails at large M: the condition is Bałaban's, on curvature, not on links.

## Theorem C5 (V given P4c/P4d): LEMMA P's input for Bałaban's background-gauge 1-form operator, with constants

Under Prop. 3's hypotheses, with c_U from Prop. 3 and ε_μ from Prop. 2,

    Re A_φ ≥ α′ T_U,   α′ = (c_U − ε_μ)/(1 + c_U),

(the max–min over λ in Re A_φ ≥ λF_U + ((1−λ)c_U − ε_μ)M^{−2}, as in B14). In the global regime with MKδ ≤ 1/√2, also
T_U ≥ ½ T_flat, so Re A_φ ≥ (α′/2) T_flat (the board's form).

Pointwise decay (B14 P3 transferred). The energy-space diagonal obeys g_T := sup_l ‖T_U^{−1}(l, l)‖ ≤ 2C_d with C_d := sup over boxes L ≥ 2M of the periodic massive (m = 1/M) Green function at 0. Measured by the review (N):
C_3 = 0.253, C_4 ≈ 0.157; at L = M it is larger (0.644 in d = 3, 0.379 in d = 4 at M = 2), so 'uniformly in the box' means L ≥ 2M,
or use the L = M value:
- global: F_U ≥ ½F_{U₀} − K²δ²|·|², and F_{U₀}(a) ≥ Σ_μ⟨u_μ, −Δ u_μ⟩ for u_μ(x) = |a(x, μ)| (Kato for the orthogonal transports,
  including the seam signs), so T_U ≥ ½Σ_μ⟨u_μ, (−Δ + M^{−2})u_μ⟩ when MKδ ≤ 1/√2;
- localized: the same with IMS on u ≥ 0, whose correction term is ≥ 0, provided the localization error ≤ 1/4 and
  K(d−1)(2κ+4)M²ε_p ≤ 1/2 (with only ≤ 1/2 for the first, the mass is ½M^{−2} and C_d is evaluated there).
Hence, by Lax–Milgram in T_U, |F_U^{−1}(l, l′)| ≤ (2C_d/α′)·e^{−μ·dist(l,l′)/M}, uniformly in M, the box, the twist and the phase ±.

Explicit values (`c5_constants.py`; global regime at MKδ = 0.05√c_*):

| d | a | c_* | μ | ε_μ | Mδ used (MKδ = 0.05√c_*; the condition is MKδ < √c_* − √ε_μ) | c_U | α′ (T_U) | α′ (T_flat) | prefactor 2C_d/α′ |
|---|---|---|---|---|---|---|---|---|---|
| 3 | 4 | 0.930 | 0.02 | 0.035 | 0.0057 | 0.839 | 0.437 | 0.219 | 1.16 |
| 3 | 4 | 0.930 | 0.05 | 0.222 | 0.0057 | 0.839 | 0.335 | 0.168 | 1.51 |
| 4 | 4 | 0.930 | 0.02 | 0.052 | 0.0046 | 0.839 | 0.428 | 0.214 | 0.72 |
| 4 | 4 | 0.930 | 0.05 | 0.330 | 0.0046 | 0.839 | 0.277 | 0.138 | 1.12 |
| 4 | 1 | 0.667 | 0.02 | 0.037 | 0.0069 | 0.602 | 0.353 | 0.176 | 0.88 |

Localized regime (c_U ≥ c_*/2, μ = 0.02): d = 4, a = 4 needs κ = 35 (box ≥ 105 blocks) and M²ε_p ≤ 5.7e−5, giving α′ = 0.28;
d = 3, a = 4: κ = 27, M²ε_p ≤ 1.4e−4, α′ = 0.29.

So the rate is μ ≈ 0.02–0.05 per block (proved), against B14's scalar 0.2 and the measured 2–3.5 per block. Crude but M-uniform:
this is the "one uncomputed constant", now computed.

## Numerics (N; d = 3, twist m = (1,1,1), Bałaban's transported line averages, `oneform.py`)

| background | L | M | a | eps | λ_min·M² | max\|G(x,x)\| | G decay / block | α′_true (μ = 0.2) | α′_true (μ = 0.5) |
|---|---|---|---|---|---|---|---|---|---|
| twisted vacuum | 8 | 2 | 4 | 0 | 4.73 | 0.204 | 2.30 | 0.811 | |
| twisted, random A, \|A_e\| ≤ eps/M | 8 | 2 | 4 | 0.3 | 4.63 | 0.206 | 2.30 | 0.808 | 0.728 |
| twisted vacuum | 8 | 4 | 4 | 0 | 7.03 | 0.230 | 3.06 | 0.863 | |
| twisted, random A | 8 | 4 | 4 | 0.3 | 6.89 | 0.231 | 3.05 | 0.861 | 0.794 |
| twisted, random A | 8 | 4 | 1 | 0.3 | 5.31 | 0.236 | 2.42 | 0.824 | |
| twisted vacuum | 16 | 8 | 4 | 0 | 7.03 | 0.242 | 3.56 | | |
| untwisted flat | 8 | 2 | 4 | 0 | 4.00 | 0.204 | 2.30 | 0.784 | |
| untwisted flat | 8 | 4 | 4 | 0 | 4.00 | 0.231 | 2.92 | 0.784 | |
| untwisted flat | 16 | 8 | 4 | 0 | 4.00 | 0.242 | 3.43 | | |
| flat, random commuting holonomies + gauge | 8 | 2 | 4 | 0 | 4.00 | 0.204 | 2.30 | 0.784 | |
| flat, random commuting holonomies + gauge | 8 | 4 | 4 | 0 | 4.00 | 0.231 | 2.92 | 0.784 | |
| flat, random commuting holonomies | 8 | 4 | 1 | 0 | 1.00 | 0.256 | 1.41 | 0.445 | |

The L = 16 runs with random backgrounds at M = 2, 4 ran out of memory or were stopped when the environment restarted (sparse LU of a
36 864-dim operator); they are not reported.

- Gauge covariance: spectra and |G| identical after a random large gauge transformation (checked, L = 4).
- M-uniformity: λ_min M², max|G(x,x)| and the decay per block are bounded below uniformly from M = 2 to 8 (the twisted λ_min M² rises 4.73 → 7.03) (L = 8; M = 8 at L = 16 only for the flat backgrounds), with |G| ≈ 0.20–0.24.
- Weighted accretivity relative to T_U, measured directly (dense, L = 8): α′_true ≈ 0.81–0.86 at μ = 0.2 and 0.73–0.79 at μ = 0.5,
  so the proved α′ is lossy by a factor ~2–3 and the proved μ by ~10.

## What is left (OPEN)

- P4/P5 for 1-forms: K̃ = Q G Q*/M² lower bound (B14's tent argument needs tents adapted to the line averages; QQ* has symbol
  2/3 + (1/3)cos k ≥ 1/3 at U = 1, M-uniform) and the constrained covariance. Same structure as B14, constants not computed.
- Curvature terms of the Wilson Hessian (P4b's R(a), |R| ≤ (d−1)ε_p|a|²) are not in F_U (Bałaban's background-gauge form); they shift
  c_U by 8(d−1)M²ε_p. This is absorbed in the localized regime; in the global regime add the hypothesis M²ε_p ≤ c (ε_p ≤ 4δ alone does
  not bound M²ε_p uniformly in M).
- Rough small fields: the hypotheses are on curvature (M²ε_p), as in Bałaban; nothing here helps beyond that.

## Handoff note for Codex Astra 2 / Lane B

- Proved: Props 1–3 and Theorem C5 (α′, μ, admissible δ or ε_p; pointwise decay with prefactor 2C_d/α′), for the real adjoint
  1-form operator with Bałaban's transported line averages, near either twisted vacuum, M-uniform.
- Checked: d = 3 numerics of λ_min, |G|, decay and α′_true, M = 2–8.
- Open: 1-form versions of B14 P4/P5; inclusion of the Hessian curvature remainder with constants.
- Run: `python3 -I c5_constants.py` (seconds); `python3 -I oneform.py L M a eps mu seed [dense] [--gauge] [--untwisted]`
  (L = 8 dense about 10 s; L = 16 sparse needs ~4 GB, run one at a time).

**Adversarial review (Dec 23).** No refutation. Props 1, 1′, 2 and the global half of Prop 3 / Theorem C5 re-derived and tested (floors at L ∈ {2,…,8}, M ∈ {2,3,4}, a ∈ {0.25,…,64}, twisted, U(1)-holonomy and Klein-4 backgrounds with gauge; Prop 2 always holds, about 10–15× lossy). Fixes applied above: c_*(1) = 2/3 (search range), the localized g_T condition (loc ≤ 1/4), C_d defined for L ≥ 2M, the curvature-remainder hypothesis in the global regime, κ | L/M, and labels (V given P4c/P4d; Bałaban's background-gauge form, not the full Wilson Hessian). Review scripts: /tmp copies, not kept.
