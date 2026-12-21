# The a priori all-β mixing input (#288 open item 1): exact target, the Fisher half of the Euclidean comparison, and route selection

21 December 2026. Main YM thread (integrator). Labels: **PROVED**, **CHECKED** (reproducible numerics), **GUESS**,
**OPEN**. No mass-gap claim. Main is unchanged. Revised after an adversarial review (findings E1–E11, all applied;
review text at `/mnt/project-files/yang-mills/lanes-20261221/main/REVIEW-PR317.md`).

How it touches β ≈ 1: it states what #128 §5 needs at the stopping coupling as a statement about the actual Wilson
transfer, proves the Fisher half of the Wilson-versus-Hamiltonian gradient comparison that Lane B lists as open, and
shows which formulation keeps the factor-2 exponent room and which one spends it. It also gives Lane D a concrete,
testable claim about #289's frustrated mode (§3).

## 0. Results in one place

1. **Target (§1).** #128 §5 needs, at the stopping coupling, mixing with rate m(β) ≥ C⁻¹e^{−cβ}, c < 2c₀ = 6π²/11 ≈
   5.38, c₀ = 3π²/11 the asymptotic-scaling exponent for SU(2) with β = 4/g². The window is one factor of 2 in the
   exponent. (A_c) below is the torus-clustering form of it. #128 itself labels the 4D transfer of the O(3) argument a
   guess, and the O(3) input is mixing uniform in boundary conditions, so (A_c) is a necessary piece, not the whole
   input.
2. **In gradient form this is the gap restated.** By Lane B's exact ground-state identity (GW, lane-b/GRADIENT-WALL.md),
   Σ_e E_π|∇_e f|² = 2aβ⟨ψf,(H−E₀)ψf⟩ in the Kogut–Susskind theory, so the vacuum-slice Poincaré constant on
   gauge-invariant functions is exactly C_P(π) = 1/(2aβΔ_KS). A bound on C_P(π) is the gap, not a reduction of it.
3. **Theorem R and R′ (PROVED).** For the Wilson Doob transfer P and vacuum slice law π,
   λ₁² ≤ κ/(1+κ), κ = C_P(π)·Î_hor, where Î_hor is the vacuum-weighted, gauge-horizontal Fisher factor (§2). Read
   with (GW), this is the Fisher half of Lane B's open comparison between the Wilson Doob Dirichlet form and β⁻¹ times
   the gradient energy: E_π|∇Ph|² ≤ Î_hor⟨h,(1−P²)h⟩. It holds verbatim for U(1), so by #232 Follow-up 10 it
   cannot close anything alone.
4. **The Fisher factor is O(β) after vacuum weighting (PROVED form, CHECKED in a toy).** Î (sup over all h, an a
   priori quantity) stays near the first-excitation value in the SU(2) class-function toy: 0.393β against 0.362β at
   β = 6, while the worst-case I* rises to 1.03β. Gauge-horizontal projection lowers Î to 0.206β, 0.277β, 0.335β at
   β = 1, 2.3, 6.
5. **Gauge-averaged score (Lane B, PROVED; toy CHECKED) and the 4D picture.** Theorem R holds with the gauge-averaged
   score s̄ = E[s | x, gauge orbit of y] (temporal links integrated), with Cov_x(s̄) ≤ Π_hor Cov_x(s) Π_hor ≤ Cov_x(s)
   (lane-b/REVIEW-PR317-Theorem-R-2026-12-22.md). In the toy this makes the first-excitation form within 0.5% of the
   true gap at every β, and I_π(h₁)/β falls with β (0.14, 0.14, 0.11 at β = 1, 2.3, 6). On the 4D measure: #289's
   volume-growing π-flux mode is a temporal-link gauge mode. Projecting out only the slice-gauge tangent at x does not
   remove it (my runs, §3: 52β on 4³, 139β on 6³ at β = 6), but averaging the temporal links does (#289 Follow-up 1,
   lane-c/from-lane-d-fisher-test). What survives is the Haar-random boundary at β = 6, 5.5β (4³) → 30.3β (6³) →
   50.1β (8³): a genuinely frustrated boundary, π-negligible. At β = 1 the sup form holds with C ≈ 0.25 on every
   boundary tried, up to 8³. So the vacuum-weighted Î with s̄ is the form left standing at weak coupling, and at the
   wall β ≈ 1 even the sup form is consistent with the data.
6. **Route selection (PROVED for Gaussian, GUESS for SU(2)).** The shortcut C_P(π) ≤ C_P(μ_T) through the Langevin
   gap of the 4D measure squares ξ and lands exactly on the window edge 2c₀. An a priori argument has to control a
   quantity scaling like ξ.

## 1. The target

Isotropic SU(2) Wilson action, β = 4/g². Two-loop scaling aΛ = (b₀g²)^{−b₁/2b₀²}e^{−1/(2b₀g²)}, b₀ = 11/(24π²), so
1/(2b₀g²) = (3π²/11)β and ξ_true ≈ Cβ^p e^{c₀β}. (This scaling is an input, not proved here.)

> **(A_c)** For every β ≤ β_RG there are C and m(β) ≥ C⁻¹e^{−cβ} such that for all spatial sizes L, all T, and all
> gauge-invariant F, G on slices at temporal distance t, |Cov(F,G)| ≤ C(F,G)e^{−m(β)t}.

By reflection positivity this is the transfer gap aΔ ≥ m(β) on the gauge-invariant sector, uniformly in L.

## 2. Theorem R

Setting as in #286 §0: temporal gauge, T = MKM, K(x,y) = Π_e exp((β/2)Re tr(x_e y_e†)), Perron pair (λ₀, ψ),
π = ψ²·Haar on a slice, Doob kernel p(x,y) = K(x,y)M(x)M(y)ψ(y)/(λ₀ψ(x)), Pf(x) = ∫p(x,y)f(y)dy. P is π-reversible
and positive, and ‖P‖ on mean-zero gauge-invariant functions is λ₁ := λ₁(T)/λ₀ = e^{−aΔ}. Gradients are left Lie
derivatives, X^a f(x) = d/dt f(x e^{t iσ_a}) (unit speed on the unit S³). Score: s(x,y) = ∇_x log K(x,y), per link
s_e = −βw_e with y_e†x_e = w₀ + i w_e·σ. Let V_x be the tangent space at x of the orbit of residual (time-independent)
gauge transformations, Π_hor(x) the orthogonal projection onto V_x^⊥, and
I_hor(x) = ‖Π_hor Cov_{y∼p(x,·)}(s) Π_hor‖_op ≤ I(x) = ‖Cov_{y∼p(x,·)}(s)‖_op.

**Lemma S (PROVED).** ∇(Ph)(x) = Cov_x(s,h). If h is gauge-invariant, so is Ph, hence v·∇Ph(x) = 0 for v ∈ V_x and
|∇Ph(x)|² ≤ I_hor(x)·Var_x(h).
*Proof.* ∇_x log p = s + ∇log M(x) − ∇log ψ(x); the last two terms do not depend on y and ∫p∇_x log p = 0, so
∇_x log p = s − E_x s and ∇Ph = Cov_x(s,h). For unit v ⊥ V_x, v·Cov_x(s,h) ≤ (Var_x(v·s) Var_x h)^{1/2}. ∎

**Lemma TV (PROVED).** E_π Var_x(h) = Var_π h − Var_π(Ph).

**Theorem R / R′ (PROVED).** Let C_P = C_P(π) on gauge-invariant functions and
Î_hor = sup_h E_π[I_hor(x)Var_x h] / E_π[Var_x h] over gauge-invariant h (≤ I*_hor = sup_x I_hor(x)). Then for
every mean-zero gauge-invariant h,

    Var_π(Ph) ≤ C_P E_π|∇Ph|² ≤ C_P E_π[I_hor Var_x h] ≤ C_P Î_hor (Var_π h − Var_π Ph),

so λ₁² ≤ κ/(1+κ), κ = C_P Î_hor, and aΔ ≥ ½log(1+1/κ). The first-excitation form replaces C_P by R(h₁) =
Var h₁/E|∇h₁|² and Î_hor by I_{π,hor}(h₁); it needs an eigenfunction h₁, which exists at finite volume (compact
slice, compact T̂). ∎

**Gaussian case (PROVED).** One mode, K = e^{−β(y−x)²/2}, M = e^{−βgx²/4}: the Doob chain is AR(1) with
q = ρ/β, π-variance v = q/(1−ρ²), so C_P = v, I* = β²q, κ = ρ²/(1−ρ²) = 1/(e^{2aΔ}−1): an identity, as (GW) predicts.
In a multimode chain both maxima sit on the softest mode. The checker verifies the closed form (G1, G2: 4 distinct
modes, since ρ depends on g only, and 3 chains) and, independently, diagonalizes a discretized one-mode transfer (G3).
For U(1) the transverse soft mode has v ~ L/β and C_P(π) diverges.

**SU(2) class-function toy (CHECKED).** Slice = one link, M(x) = e^{αRe tr x/2}, gauge sector = class functions, y
integrated over all of SU(2) (400 θ-nodes, 64 angle nodes; doubling both and the Ritz basis changes the numbers in
the 6th digit; at α = 0, λ₁/λ₀ matches the Peter–Weyl ratio I₂(β)/I₁(β) to 1e-15). It is a one-dimensional
Sturm–Liouville problem with the sin²θ weight; it tests the inequality chain and the score algebra, not volume
uniformity. Gap ratio = [½log(1+1/κ₁)]/(aΔ):

| β | α | aΔ | gap ratio (h₁ form) | κ₁ / exact | I*/β | Î/β | I_π(h₁)/β |
|---|---|---|---|---|---|---|---|
| 0.5 | 0.25 | 2.13 | 0.93 | 1.38 | 0.125 | | 0.122 |
| 1 | 0.5 | 1.63 | 0.87 | 1.56 | 0.249 | 0.226 | 0.221 |
| 1 | 2 | 2.85 | 0.74 | 4.44 | 0.173 | | 0.137 |
| 2.3 | 1.15 | 1.65 | 0.74 | 2.44 | 0.547 | 0.353 | 0.325 |
| 6 | 3 | 1.83 | 0.69 | 3.33 | 1.025 | 0.393 | 0.362 |
| 6 | 0.3 | 0.52 | 0.84 | 1.32 | | | |
| 6 | 0 | 0.27 | 0.93 | 1.10 | | | |
| 10 | 0.1 | 0.23 | 0.92 | 1.12 | | | |

(Blank: not computed.) The bound loses 7 to 31% of aΔ, least near criticality (small α, λ₁ near 1), the regime that
matters. Horizontal projection (here: dropping the variance perpendicular to the axis of x, which is the conjugation
orbit) lowers I_π(h₁) by 2 to 23%. I(x) peaks at x = −1, where the π density is about 1e-15, so Î keeps most of the
vacuum-weighting gain without knowing h₁ (checker S5, Ritz basis cos jθ, j ≤ 30; the review found 0.385β at β = 6
with j ≤ 120 on its own quadrature, so the third digit is quadrature-dependent).

## 3. Slice-horizontal projection on the 4D measure (CHECKED): it does not remove #289's mode; temporal averaging does

#289's fisher.c, unchanged, L³ × 16, 3000 samples, seed 7. Flat and π-flux pinned slices are center-valued, so Ad(x)
is trivial and the slice-gauge tangent at x is the range of the lattice gradient on su(2)-valued 0-forms (189
dimensions on 4³, 645 on 6³). `mix_20261221/hproj_20261221.py` projects it out; numbers in `hproj_summary.txt`.

| boundary | β | L | top/β raw | top/β slice-horizontal | held-out raw | held-out horizontal |
|---|---|---|---|---|---|---|
| flat | 6 | 4 | 1.40 | 0.86 | 0.87 | 0.74 |
| π-flux | 6 | 4 | 54.7 | 54.6 | 52.0 | 52.0 |
| π-flux | 6 | 6 | 188 | 188 | 139 | 139 |
| π-flux | 1 | 4 | 0.50 | 0.45 | 0.25 | 0.24 |

So the mode is not along the slice-gauge orbit of x. It lives in the temporal links U₀ (residual gauge acting on
U₀ and y), and #289 Follow-up 1's inner U₀ average, which computes the gauge-averaged score s̄ of item 5, removes it.
The slice-horizontal projection is the weaker of the two reductions (Cov(s̄) ≤ Π_hor Cov(s) Π_hor), and this run
shows the gap between them is the whole collective mode. Remaining 4D request to Lane D (lane-d/): the vacuum-weighted
Î with s̄ (outer x thermal, inner chain at pinned x), which is the quantity in Theorem R′.

## 4. Which quantity can carry the window

Let μ_T be the 4D Wilson measure on L³ × T and C_P(μ_T) its Poincaré constant for link gradients (inverse Langevin
gap on gauge-invariant functions).

**Prop LZ.** (i) PROVED: if C_P(μ_T) ≤ C uniformly in T, then C_P(π) ≤ C, since π is the T → ∞ slice marginal and a
slice function has the same gradient under both. So Theorem R also holds with κ = C·Î_hor.
(ii) PROVED for Gaussian, GUESS for SU(2): C_P(π) ~ 1/(2βω_min) scales like ξ, while C_P(μ) ~ 1/(βm²) scales like ξ²
(dynamic exponent z = 2). With Î ~ β, κ = C_P(μ)Î gives ξ_ap ~ ξ² ~ e^{2c₀β}, the window edge, never inside it.
(iii) GUESS, and Lane B (lane-b/LANGEVIN-ROUTE-2026-12-22.md) shows the generic version fails: a Lieb–Robinson split
gives a rate linear in γ, even for the free field (rate ≈ m²/3 against the true m), so it lands on the window edge
again. A rate of order √γ, which would keep the room (need γ ≥ e^{−c′β}, c′ < 4c₀). It needs a gap of the Witten Laplacian on all 1-forms,
in practice a Hessian floor that the Wilson action lacks at β ≈ 1 (#118 had one only in the small-field region).
Shen–Zhu–Zhu bound the Langevin gap at strong coupling; the conversion of their range to this β convention is not
checked here.

## 5. Lemma NL and its scope

**Lemma NL (PROVED).** If the gauge stabilizer G_U of a configuration U acts on the tangent space at U (by Ad) with no
nonzero fixed vector, every C¹ gauge-invariant f has ∇f(U) = 0. *Proof.* ∇f(U) = Ad_g∇f(U) for g ∈ G_U. ∎
On a box, or on the spatial torus, the stabilizer of U = 1 is the constant gauge transformations and Ad has no fixed
vector in su(2), so every gauge-invariant function is stationary at the trivial vacuum. Scope: on T³ there are no
irreducible flat connections (commuting SU(2) holonomies lie in one maximal torus), and along the toron valley of flat
connections with non-central holonomies the stabilizer contains a U(1) whose Ad fixes the Cartan direction, so NL
fails there (Re tr of a Polyakov loop has nonzero gradient). For a quadratic h of a Gaussian soft mode NL gains at most
a factor 2 on R. So NL is a point statement at the trivial vacuum, not a removal of soft states on a set of positive
π-mass. The U(1) contrast: for f = Σ_p c_p sin θ_p the gradient at flat configurations is the lattice d*c, nonzero, and
these linear observables carry the soft photon modes.

## 6. Status

- PROVED: Lemma S (with horizontal projection), Lemma TV, Theorems R and R′ and the first-excitation form, Gaussian
  identity, Prop LZ(i) under the T-uniform hypothesis, Lemma NL.
- CHECKED: SU(2) class-function toy (§2), Gaussian scaling in LZ(ii), the 4D slice-horizontal test (§3).
- GUESS: z = 2 for SU(2) Langevin; LZ(ii)–(iii) for SU(2).
- OPEN: #288 open item 1 itself (by (GW), any C_P(π) bound is the gap); the other half of Lane B's Euclidean comparison;
  the 4D vacuum-weighted Î with the gauge-averaged score; the Haar-boundary sup failure at β = 6 (π-negligible).
- What this note is: a reformulation plus two sharpenings (a priori Î, horizontal projection) and a route-selection
  fact. It is not progress on the inequality itself.

## Handoff note for Codex Astra 2

- **Proved:** Theorem R/R′, λ₁² ≤ κ/(1+κ), κ = C_P(π)·Î_hor, i.e. E_π|∇Ph|² ≤ Î_hor⟨h,(1−P²)h⟩ (Fisher half of Lane
  B's comparison); Gaussian identity; horizontal projection is exact; C_P(π) ≤ T-uniform C_P(μ_T); Lemma NL (point
  statement only).
- **Checked:** SU(2) class-function toy: the h₁ bound keeps 69–93% of aΔ; Î/β ≤ 0.40 (horizontal ≤ 0.34) up to β = 6 while I*/β reaches 1.
- **Open, next:** measure the vacuum-weighted Î with s̄ on the 4D measure (Lane D). Use s̄, not the raw or
  slice-horizontal score: the π-flux mode is a temporal-link gauge mode (§3, item 5). Do not count a C_P(π) bound as a reduction of the gap ((GW)). Do not
  route through the Langevin gap without a square root (Prop LZ).
- **Run:** `python3 -I mix_20261221/check_theorem_r_20261221.py` (numpy, scipy; about 2 min; ALL PASS).
