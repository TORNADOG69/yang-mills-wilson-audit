# B55: the seed strategy tested in the 2D lattice O(N) sigma model, a TEST OF METHOD and not progress on the gap (Lane B, Dec 24)

Coordinator's 22:07 assignment. Code is in b55/:
- certify2d.py: interval certificate;
- ninf.py: N = ∞ saddle;
- n1.py: 1/N determinant;
- ren.py: mesh-dependence and renormalization.
A literature-scout subagent did §1. A separate reviewer attacks §2–§3 (appended at the end). Labels: V proved, C argued, N numerics,
READ/RECALLED for literature.

## 1. What is proved about the test model (scout, READ unless marked)
- **Kupiainen, CMP 73 (1980) 273.** On the lattice, the 1/N expansion is asymptotic, and there is a mass gap for N ≥ N₀(β), for every β
  in d = 2. Nothing is uniform in β; N₀(β) grows with β.
- **Kopper, CMP 202 (1999) 89 (continuum ℝ², UV cutoff kept).** Mass generation for N^{−1/6} < c·e^{−4π/λ}, so N must grow like a power of the
  correlation length in cutoff units.
- **Ito–Tamura, CMP 202 (1999) 127.** Analyticity of the free energy for N ≥ e^{400πβ}.
- **Delgadino–Smith (arXiv 2601.19630).** The N → ∞ limit is a massive Gaussian free field. They state that the finite-N gap is open.
- **A mass gap at fixed N ≥ 3 for all β** is a classical open problem (Patrascioiu–Seiler, on Aizenman's list). Ding–Huang–Yang (arXiv
  2611.04908, unrefereed) claims exponential decay at fixed N for every β. Their constant c_β is not explicit, the boundary conditions are
  restricted, and there is no continuum limit.
- **O(2):** Fröhlich–Spencer prove the Kosterlitz–Thouless phase, i.e. power-law decay at large β (RECALLED).
- **Exact finite-volume spectra:** Hasenfratz–Niedermayer and Balog–Hegedűs, via the Bethe ansatz, TBA and NLIE. These are integrability
  results, not constructive ones.
- **Lesson already here:** every proved gap in the asymptotically free regime spends N against the cutoff. N₀(β) is at least exponential
  in β, i.e. a power of the correlation length. Nothing is mesh-uniform at fixed N.

## 2. The seed theorem in 2D (V)
- **(T) holds.** The transfer kernel exp(Nβσ·σ′) on S^{N−1} is positive definite (Funk–Hecke: its coefficients are ∝ I_{ℓ+N/2−1}(Nβ) > 0).
  On a slice (a circle of s sites), T = D^{1/2}K^{⊗s}D^{1/2}, where D = exp(Nβ Σ intra-slice σ·σ) > 0 is a multiplication operator. So
  T ≥ 0 is self-adjoint and trace class (Mercer: a continuous positive semi-definite kernel on a compact space; strict positivity needs
  β > 0), and Z(t, s) = Tr T^t. The square lattice treats both directions alike. Circles of side 2 carry a double bond, which is harmless
  because B is defined as log Tr T^t.
- **Dot's Steps 1–9 (M106) carry over with a chain of length 2.**
  - Step 4: a₁ ≤ F(x), a₂ ≤ F(2x + a₁). Then z(2n) ≤ D₂(x) := b₂ and Δ(2n) = 4B((2n)²) − B((4n)²) = 2a₁ + a₂ ≤ H₂(x).
  - Step 8 (interpolation): with the 1D slice side in [m, 2m], d_time(m, S) ≤ 4m²[f(m²) − f((2m)²)] = Δ(m).
  - The homogeneity step (Step 5) is unchanged.
- **Constants (certify2d.py, mpmath iv, 40 digits).** At e = 0.2: D₂ ≤ 3.78x², H₂ ≤ 5.02x², q = 0.756 < 1, 2·5.02/3.78² = 0.70 < 1, and every
  F argument ≤ 0.425 < log(1 + √2).
- **Theorem (2D seed).** For any 2D model satisfying (T): if z(n₀) ≤ 0.2 with n₀ ≥ 2, then every slice of side in [2^k n₀, 2^{k+1} n₀]
  (k ≥ 1) has a simple top eigenvalue and a lattice gap ≥ 0.2797/n₀.
  - The sup of e for this chain's contraction condition (q < 1) is 0.2308. The gap constant goes to 0 there, and Step 9's condition
    (2c_H/c² = 0.6 at that point) is not the one that binds.
  - The 2D threshold is about 10× the 4D one (0.022), because the chain has 2 cross steps, not 4.
- **Multiplicity.** By Lemma Z-W, z ≈ 2X_{n₀}, and the lightest excitation is an N-vector. So X ≈ N·(one-particle sum) and z ∝ N: the
  threshold gets harder linearly in N.

## 3. N = ∞ seed and the 1/N corrections
- **Leading order.** log Z = N·F₀ + F₁ + O(1/N), with F₀ = −½ Σ_k log(p̂² + μ²) + (β/2)Vμ² at the geometry's own saddle μ, from the
  finite-size gap equation β = V⁻¹Σ_k (p̂² + μ²)⁻¹. Volume constants cancel in z because 2V(n × 2n) = V(2n × 2n). So z = N·z₀ + z₁ + O(1/N).
- **z₀ at fixed Lm** (m the infinite-volume lattice mass; β set by the infinite-volume gap equation) has a continuum limit with O(a²)
  approach (N). For example at Lm = 4: n = 8, 16, 32, 64, 128 give 0.06441, 0.06210, 0.06153, 0.06139, 0.06135.

| Lm | 1 | 2 | 3 | 4 | 5 | 6 | 8 | 10 |
|---|---|---|---|---|---|---|---|---|
| z₀ (continuum) | 0.5728 | 0.3019 | 0.1417 | 0.06134 | 0.02535 | 0.01020 | 0.0015809 | 2.3740e−4 |

- **z₀ is the free massive boson value (N; corrected after review).** z₀ = 2X₁·(1 − O(Lm·e^{−Lm})), where X₁ = Σ_j e^{−L√(m² + (πj/L)²)}
  is one free particle on the side-2L circle. Continuum image-sum ratios: 0.99313, 0.99890, 0.99983 at Lm = 6, 8, 10. The deficit is
  4% at Lm = 4 and 1.7% at Lm = 5, i.e. in the seed box. The exact free-boson value Σ 2artanh(x_j) differs from 2X₁ only at O(x³).
- **Seed box** (Nz₀(Lm) = 0.2, m = the TRUE mass): Lm* = 3.90 (N = 3), 4.24 (N = 4), 5.26 (N = 10), 7.75 (N = 100), i.e.
  Lm* ≈ log N + ½ log Lm + const (2.49 from N = 10 to 100). At the 4D-style threshold 0.022, N = 3 would need Lm = 6.36.
  - These are leading-order values. The O(1/N²) terms are unknown, so the N = 3 and N = 4 numbers are an extrapolation.
- **1/N term, raw (N).** z₁ = −½[2 log det Π_A − log det Π_{2A}], with Π the bubble. It is NOT mesh-uniform at fixed bare-defined Lm: it
  grows like log(1/a). At Lm = 2 it is 0.77, 1.26, 1.78, 2.32, 2.85 for n = 8 … 128.
- **The growth is mass renormalization (N, closed after review).**
  - (z₁(2n) − z₁(n))/(log 2 · Lm·z₀′(Lm)) tends to one Lm-independent constant: −1.85, −1.84, −1.84, −1.83, −1.83, −1.82 at n = 128 for
    Lm = 2, 3, 4, 5, 6, 8.
  - It tends to −2 + 1/(2πβ), the one- plus two-loop O(1/N) shift of log(ma) at fixed β (b₀ ∝ N − 2 instead of N).
  - Subtracting the two-loop shift, r₂ = z₁ − Lm·z₀′·(−4πβ + log 2πβ) CONVERGES in n:
    - Lm = 2: −1.389, −1.381, −1.373 at n = 16, 64, 256;
    - Lm = 4: −0.690, −0.694, −0.688;
    - Lm = 6: −0.179, −0.186, −0.184.
    (Reviewer's run to n = 512; rechecked by Lane B to n = 256.)
  - r₂/(Lm·z₀′) = 3.25–3.27 at every Lm. That matches κ = log 8 − 1 + γ + π/2 = 3.227, the constant in the lattice mass-gap formula
    (Hasenfratz–Maggiore–Niedermayer with Parisi's Λ_L/Λ_MS̄, RECALLED).
  - So the WHOLE O(1) term is mass renormalization: z = N·z₀(L·m_true) + O(1/N). The residual is ≲ 1e−3, i.e. through this order the
    seed is mesh-uniform at a fixed box in true-mass units.
- **Rigour.** Proved only at N ≥ N₀(β) (Kupiainen), and as an asymptotic expansion. A mesh-uniform bound at fixed N and fixed physical
  box is OPEN. The proved mechanism needs N → ∞ faster than the cutoff.

## 4. Mechanism, and its Yang–Mills counterpart
- **Mechanism (V at N = ∞, C beyond).** The auxiliary field λ takes a uniform saddle value μ² > 0 in EVERY geometry (the finite-size gap
  equation always has a solution, with μ → m exponentially fast in L). So at N = ∞ the model is N free bosons of mass ≈ m. The seed is small
  because of e^{−mL} Boltzmann suppression of free massive particles, with λ's fluctuations suppressed by 1/N. The smallness is put in
  by the saddle; it is not derived scale by scale.
- **O(2) under the same mechanism.** The N = ∞ gap equation predicts a mass for every N, which is false at N = 2 (KT phase). At large β,
  O(2)'s z tends to the compact free boson's value, of order the Maxwell value, and the seed fails. So the mechanism is N = ∞-specific,
  and its failure at small N is invisible to it (C).
- **Free Maxwell under the same mechanism.** There is no constraint, so no auxiliary field and no saddle. z → 1.943 (B41), and the seed
  fails, as it should.
- **Yang–Mills counterpart.**
  - (a) A local gauge-invariant auxiliary field with a controlled large-N saddle is MISSING for 4D YM. The large-N limit is not a free
    field theory of a finite multiplet. Its master field is not a local c-number saddle (Witten). 2D YM's large-N saddles (Gross–Witten,
    Douglas–Kazakov) carry no propagating mass. Condensate pictures (⟨A²⟩, ⟨F²⟩) are not controlled saddles. So no known object plays
    λ's role.
  - (b) The multiplicity runs the other way. YM's light states are colour SINGLETS (glueballs), so z does not grow with N. In the confined
    phase z = O(N⁰). Above deconfinement, z = O(N²).
  - (c) The structural lesson. The only proved route through the O(N) model's asymptotically free crossover uses a parameter (N) that
    can be sent to infinity faster than the cutoff. YM has no such parameter at fixed gauge group. N_colour does not work: there is no
    solvable 4D saddle at any N. So this step has no YM counterpart, and the same wall reappears (C).

## 5. Falsifiable statement suggested for SU(N) (C)
- **(F-N).** Under large-N volume independence (centre symmetry unbroken on the side-2L torus, Eguchi–Kawai), SU(N)'s seed quantity
  z_N(L) is bounded uniformly in N for L > 1/T_c and grows like N² for L < 1/T_c. Here T_c/√σ = 0.5978 + 0.449/N² (Lucini–Teper,
  RECALLED), so the boundary is at L√σ ≈ 1.67.
- **Consequence.** The seed box at large N is pinned between 1/T_c (L√σ ≈ 1.67) and the glueball-gas crossing (≈ 2.1–2.3, B42), nearly
  independent of N. That makes it a sharp, N-uniform target, unlike O(N), where Lm* ~ log N.
- **Traps (B53).** Free Maxwell has no deconfinement and z = 1.94 at all L, so it fails. Banks–Zaks has no confined phase and z = O(N²),
  so it fails. M114's fermion fails. The statement does not apply to X50's level pair (not a theory).
- **Test.** Lattice p/T⁴ at T = 1/L in a side-2L box for SU(3), SU(4), SU(6): confined O(N⁰), deconfined O(N²) (Panero 2009, RECALLED).
- **Proof status.** (F-N) would itself need a proof of confinement at large N. It reformulates the seed. It does not prove it.

## Verdict
In the one asymptotically free model where the seed strategy can be followed, it works at N = ∞ through a solvable saddle that puts in
the mass. It is controlled at finite N only when N grows faster than the cutoff. YM has no counterpart of that step. Not huge. A test of
method only.

## Review (separate reviewer, steps 2–3): HOLDS WITH FIXES, applied above
Passed:
- (T): Funk–Hecke coefficients ∝ t^{1−N/2}I_{ℓ+N/2−1}(t) > 0.
- The length-2 chain, the cross identity, the telescoping 2a₁ + a₂ = 4B((2n)²) − B((4n)²), the factor 4m² in Step 8, and Step 9's
  0.2797/n₀.
- certify2d.py and sup e = 0.23083.
- F₀, the gap equation and μ² ≈ 32e^{−4πβ}. The uniform saddle is unique (the λ action is convex and the torus translation-invariant).
- Π's FFT normalization. The q = 0 mode needs no special treatment: Π is a Schur product of positive definite matrices, μ² > 0, and the
  N/(4π) per-mode factor cancels by volume.
- Every table value.
Fixes applied:
- which mass the seed box is measured in;
- the corrected z₀/2X₁ ratios;
- the continuum table values;
- the √Lm term in Lm*;
- Mercer as the trace-class reason;
- the role of sup e;
- the two-loop subtraction, which turns "consistent with" into a converging residual.
