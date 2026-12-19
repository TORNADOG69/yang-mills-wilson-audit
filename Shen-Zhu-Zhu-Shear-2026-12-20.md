# SZZ track: what Shen–Zhu–Zhu prove, and a conditional "Theorem SZZ-shear" (fixed mesh, strong coupling)

Labels: **PROVED** (full argument here), **STANDARD** (cited, theorem number given, statement read this session),
**EXT** (the cited proof read at the level of its lemma statements, and those lemmas use only local counts; I did NOT
check it line by line, so treat it as a strong GUESS), **HYP** (named missing input), **GUESS**.
Sources read this session: arXiv:2204.12737 (PDF text up to character 100000 of 111047, i.e. all of §§1–4; the tail of §5
was not read), the abstract of arXiv:2401.13299, and arXiv:2611.39042 (summary). Inputs: SDW = Small-Delta-Weight-2026-12-20.md
(Prop SW, Lemma MP, Prop EQ §5b), RS = Strong-Coupling-Registered-Source-2026-12-20.md, NA = Nonabelian-Inputs-Map.

## 1. What SZZ prove (H. Shen, R. Zhu, X. Zhu, CMP 2023, arXiv:2204.12737). STANDARD
- **Model.** G ∈ {SO(N), SU(N)}, any d ≥ 2. The finite volume is Λ_L = Z^d ∩ L T^d, **periodic**, all sides equal to L,
  unit spacing. μ_{Λ_L,N,β}(dQ) ∝ exp(S(Q)) Π_e dσ_N(Q_e), with **S = Nβ Re Σ_{p∈P⁺} Tr Q_p**. P⁺ holds one orientation per
  plaquette, since |P⁺| = (d−1)|E⁺|/2. The metric is ⟨X,Y⟩ = −Tr(XY) on the Lie algebra.
- **Assumption 1.1.** K_S := (N+2)/2 − 1 − 8N|β|(d−1) > 0 for SU(N), i.e. **|β| < 1/(16(d−1))**, uniformly in N. For SO(N):
  (N+2)/4 − 1 − 8N|β|(d−1) > 0. Mechanism: Ric = (α(N+2)/4 − 1)|X|² with α = 2 for SU(N) (eq. 4.8), and
  **Lemma 4.1**, |Hess S(v,v)| ≤ 8(d−1)N|β||v|² (each edge lies in 2(d−1) plaquettes). Bakry–Émery holds as (4.7).
- **Conversion to the repo's SU(2) convention** (weight e^{(β/2)χ(U_p)}, as in CE/RS): Nβ_SZZ = β_repo/2 with N = 2, so
  β_repo = 4β_SZZ. In d = 4 the condition reads **β_repo < 1/12 ≈ 0.083**, with K_S = 1 − 12β_repo. NA §4 wrote "β < 1/48".
  That is the bound in SZZ units, so in repo units the range is 4 times wider.
- **Cor 4.4.** The log-Sobolev inequality, with constant 2/K_S, holds **for each L > 1** on the finite periodic torus.
  Poincaré holds with constant 1/K_S. Neither constant depends on L. Thm 1.4 states the same for the limit measure μ^ym.
- **Thm 1.2.** Under 1.1: (1) the invariant measure μ^ym of the Langevin SDE (1.6) is unique. (2) Every tight limit of
  μ_{Λ_L} equals μ^ym, so the whole sequence converges. (3) There is Wasserstein contraction W₂(νP_t, μ^ym) ≤ C(a)e^{−K̃_S t},
  with K̃_S = C_Ric,N − (4+4√a)N|β|(d−1). Remark 1.3: the limit is the same for Dirichlet or other boundary conditions.
- **Cor 1.6 (mass gap).** f, g are smooth cylinder functions with disjoint edge supports Λ_f, Λ_g, and
  |||f|||_∞ = Σ_{e∈Λ_f} ‖∇_e f‖_∞. Then
  Cov_{μ^ym}(f,g) ≤ c₁ d(g) e^{−c_N d(Λ_f,Λ_g)} (|||f|||_∞|||g|||_∞ + ‖f‖₂‖g‖₂),
  where d(g) = dim g (= 3 for SU(2)), d(·,·) is the nearest vertex distance, c₁ = c₁(|Λ_f|, |Λ_g|), and c_N = c_N(K_S, N, d).
  **c_N is not explicit.** Remark 4.12 gives only its order, c_N ∼ K_S/(d(g)(a_{e,e} + 6(d−1)a_{e,ē})). The constants come from
  Lemma 4.10: a_{e,ē} = N|β|√d(g) and a_{e,e} = 2(d−1)N|β|(√d(g) + √2 N^{1/2}γ), with γ = 3/√2 for SU(N).
  The decay is for the **Gibbs measure**, i.e. Euclidean clustering, and not only for the Langevin dynamics.
- **Proof of Cor 4.11 (finite volume, the input for item (1) below).** The proof first shows, for μ_L = μ_{Λ_L}:
  Cov_{μ_L}(f,g) ≤ c₁ d(g) e^{−c d(Λ_f,Λ_g)} |||f|||_∞|||g|||_∞ + e^{−2tK_S}‖f‖₂‖g‖₂, with t ∼ d(Λ_f,Λ_g)/B
  (eqs. 4.26 to 4.29, using the spreading estimate 4.28 and Lemma 4.10). The constants are **independent of L**. It then
  lets L → ∞.
- **Follow-ups.** (i) SZZ, "Langevin dynamics of lattice Yang–Mills–Higgs and applications", arXiv:2401.13299. A preprint,
  revised Dec 2025. It proves a mass gap for the infinite-volume measure at small β and κ (abstract only read; no explicit
  range seen). (ii) H. Shen, "Anisotropic lattice Yang–Mills: mass gap at semi-strong couplings", arXiv:2611.39042
  (Dec 2026, unrefereed, replica switching, not stochastic analysis). SU(N) in 3D, β₁₂ arbitrary, N²max(β₁₃, β₂₃) ≤ b_*,
  free-boundary boxes, |Cov(W_p, W_p')| ≤ CN²e^{−(½log2)d}. It is anisotropic, so it does not apply to the isotropic torus.

## 2. Question (1): volume-uniform clustering on the isotropic torus
**Answer: yes for the upper bound, directly from SZZ, but that is not enough on its own.** STANDARD: the finite-L inequality
in the proof of Cor 4.11 holds on Z_p⁴ (all sides p, any p ≥ 2) with p-independent c, B, c₁. It applies to the smeared
source G = Σ_r h(x_r)P_q(r) of #64 at a fixed mesh, which is a polynomial in link entries, hence a smooth cylinder function
with finite |Λ_G| and |||G|||_∞. Combining both terms with t ∼ d/B gives |B_p(D)| ≤ C_G e^{−m₀ d_p(D)},
with m₀ := min(c, 2K_S/B) > 0 and d_p the torus separation. Caveat: SZZ do not spell out the torus metric; graph distance on
Λ_L is the natural reading of their commutator argument. An **upper bound is not enough for q < 1**: a flat thermal term of
size e^{−m₀H} satisfies the bound and drives r → 1 (SDW §4, Example 3L). Three extra steps are needed. Their status:
- **Lemma Z1 (EXT).** The same inequality holds on anisotropic tori Z_T × Z_p³, T, p ≥ 2, with the same constants. Reason:
  Lemma 4.1 counts only plaquettes per edge (2(d−1) for any side ≥ 2), and Lemma 4.10, (4.28) and Cor 4.4 are local.
- **Lemma Z2: transfer gap uniform in spatial volume (PROVED given Z1 and (TM)).** Let K_p be the Osterwalder–Seiler
  transfer matrix on the spatial torus Z_p³, normalized so that λ₀ = 1. Then spec(K_p|Ω^⊥) ⊂ [0, e^{−m₀}] for every p ≥ 3.
  *Proof.* Take a smooth gauge-invariant function F of the time-0 spatial links. Z1 with g = τ_t F gives
  0 ≤ Cov_T(F, τ_tF) ≤ C_F e^{−m₀ min(t, T−t)}. C_F depends on p but not on T. By (TM), as T → ∞ the left side tends to
  ⟨(F−⟨F⟩)Ω, K^t(F−⟨F⟩)Ω⟩. A Laplace transform bounded by C_F e^{−m₀t} for all t has no spectral mass in (e^{−m₀}, 1].
  The vectors (F−⟨F⟩)Ω are dense in Ω^⊥, because Ω > 0 a.e. ∎ The rate m₀ is p-free. Only the prefactor C_F grows.
- **Lemma VT: exact vacuum/thermal split (PROVED given (TM) and RS's (A_θ)).** Write B_p(D)·Z = C(γ) + C(γ') + T̃(D), where
  γ = D−W, γ' = p−D−W, C(γ) = ⟨ŜΩ, K^γ ŜΩ⟩, Z = 1 + g(p), g(s) := Tr(QK_p^s) and Q = 1 − |Ω⟩⟨Ω|. Here
  T̃ = Σ_{i,j≠0} ρ_ij e^{−E_iγ'−E_jγ} ≥ 0 and **0 ≤ T̃(D) ≤ M² g(p − 2W)**.
  *Proof.* Expand RS Lemma T in the eigenbasis; ⟨Ω|Ŝ|Ω⟩ = 0 removes i = j = 0. For T̃ use Hölder for Schatten norms,
  |Tr(AŜBŜ)| ≤ ‖Ŝ‖²‖QK^{γ'}‖_{(γ+γ')/γ'} ‖QK^γ‖_{(γ+γ')/γ}, with ‖Ŝ‖ ≤ M because Ŝ's kernel is dominated by M times a
  positive kernel. ∎ No cluster expansion is used. This replaces RS's lift lemma (G2)/(G4). Z cancels in every ratio.
- **HYP (FS), thermal trace.** There are C_g, κ, m_g > 0 such that g(s) ≤ C_g p^κ e^{−m_g s} for all p ≥ p₀ and s ≥ p/2.
  A factor p³ is unavoidable, because the one-particle momenta give g ≳ p³e^{−E₁s}. Z2 gives the rate, m_g = E₁(p) ≥ m₀,
  but not the prefactor g(s₀). (FS) would follow from a local finite-size estimate (FSL):
  |E_{T×p³}(plaquette) − E_{Z×p³}(plaquette)| ≤ Ce^{−m'T}, uniformly in p and in β' ≤ β. Integrate d/dβ log(1+g) over
  [0, β], using g ≡ 0 at β = 0 (Haar measure, rank-one K). That gives log(1+g(s)) ≤ 6βCsp³e^{−m's}. **(FSL) is GUESS-level.**
  It is standard in spirit: for spin systems it follows from uniform LSI with boundary conditions (Stroock–Zegarlinski,
  Martinelli). SZZ prove LSI only for periodic tori and do not state it. A proof would need a finite-speed comparison of the
  Langevin dynamics on two volumes. The transfer-matrix route fails: insertion multipliers c_{j±1/2}/c_j ~ j/β are unbounded.
- **HYP (ND), non-degeneracy.** For some γ₁ ≥ 1 and m* < ∞, inf_{p≥p₀} C_p(γ₁) ≥ M²e^{−m*γ₁}.
  **This needs extra input; SZZ give no lower bounds.** At β = 0 it is false: θG and τ_DG have disjoint supports under the
  product Haar measure, so C ≡ 0. RS (S1)–(S5) give it only at tiny β (β_N ~ 1e−25 for the guessed sizes), and only given (N_q).
  Volume uniformity would reduce to C_∞(γ₁) > 0, because C_p(γ₁) → C_∞(γ₁) if Thm 1.2(2) holds on cylinders (EXT, Remark 1.3).
  D0 > 0 and F(H) > 0 both follow from (ND) through the bound in §3.

## 3. Question (2): Theorem SZZ-shear (PROVED given (TM), Z1, (A_θ), (FS), (ND) and the rate condition (R))
Setting: SU(2), repo convention, **fixed mesh**, β_repo < 1/12, isotropic torus Z_p⁴ with p even and H = p/2, and the
registered smeared source G with window width W, sup|G| = M and step b ≥ 1. (R): μ := 2m_g − m* > 0.
**Claim.** Let δ := m₀/2 and γ_H := H − W. Suppose γ_H ≥ γ₀ := max(γ₁ + b, ⌈log(C_g p^κ/4)/μ⌉). Then for every watchpoint
with W + b ≤ D ≤ H − b,

  F(D+b)/F(D) ≤ q_SZZ := (1 + sech(m₀b/2))/2 < 1.

Because p^κ e^{−μp/2} → 0, this holds for all p ≥ p₀(β, b, W, κ, μ, C_g): **uniform in p and in the watchpoint**.
*Proof.* (a) By Z2 the vacuum row has only |Δ| = E_j ≥ m₀ > δ. So every small-Δ atom is thermal, and by VT its total
cosh-mass at x = 0 is ≤ T̃(H) ≤ M²g(p−2W). (b) SDW Lemma MP holds for any cosh mixture, so for all x ≥ 0:
ω_δ(x) ≤ ω_δ(0) ≤ 2(cosh bδ − 1)M²g(p−2W)/F(H). (c) Thermal φ ≥ 0, so F(H) ≥ F_vac(H) = 2∫e^{−Eγ_H}·2(cosh Eb − 1)dσ
≥ 4(cosh m₀b − 1)C(γ_H). Here supp σ ⊂ [m₀, ∞) by Z2, and both gaps of each reading are ≥ γ_H − b ≥ 0. (d) Log-convexity of C
and C(0) ≤ M² give C(γ_H) ≥ M²(C(γ₁)/M²)^{γ_H/γ₁} ≥ M²e^{−m*γ_H} by (ND) (RS Lemma S_q, same proof). (e) Combine:
ω_δ ≤ [(cosh(m₀b/2) − 1)/(2(cosh m₀b − 1))]·C_g p^κ e^{−μγ_H}. The bracket equals 1/(8cosh²(m₀b/4)) ≤ 1/8, using (FS) at s = p − 2W
(valid since p − 2W ≥ p/2 once p ≥ 4W). So ω_δ ≤ 1/2 for γ_H ≥ γ₀. (f) SDW Prop SW: r ≤ sech(δb) + ω_δ(1 − sech δb) ≤ q_SZZ. ∎
**What SZZ actually contributes (PROVED part):** the spectral support lemma, replacing RS W_q(c), and the vacuum/thermal split,
replacing the lift lemma, on the whole range β < 1/12 instead of β ≲ 1e−4. **What it does not contribute:** (FS), (ND) and (R).
- **(R) is the essential obstruction, not a technicality.** m* ≥ E_* := inf supp σ ≥ E₁ ≥ m₀. With m_g = E₁ and γ₁ → ∞,
  (R) becomes E_*(p) < 2E₁(p): the source must couple below the two-particle threshold, uniformly in p. SDW Prop OB shows that
  no argument with inputs of this shape can drop (R). Since c_N is not explicit, (R) with m_g = m₀ cannot even be checked.
  GUESS: E_* = E₁. The localized, x₁-odd source has an odd-momentum overlap with the lightest glueball, as in RS's k_1 = 4γ + κ guess.
- SU(N): with the physics weight exp((β_phys/N)Re tr U_p), Nβ_SZZ = β_phys/N, so the range is β_phys < N²/48 in d = 4
  (1/12 for N = 2). Everything above is unchanged.

## 4. Question (3): what this is not
- **Fixed mesh, strong coupling.** β_repo < 1/12 is far below the SU(2) scaling window β ≈ 2.2–2.6. In #64's registered order
  (mesh → 0 first) β_N → ∞, so every element of the sequence eventually leaves the SZZ range. Nothing here touches the ordered
  limit (5) of #64, Prop EQ's ν, or a continuum gap.
- **Not a mass-gap result.** SZZ already prove the lattice gap at these β, and the strong-coupling gap has been known since
  Osterwalder–Seiler 1978. Theorem SZZ-shear only checks that the shear target holds at strong coupling for the actual
  localized isotropic reading, conditional on (FS), (ND) and (R).
- **No uniformity in mesh.** Abelian obstruction: Ric(S¹) = 0, so SZZ gives nothing for U(1) (NA §4). This is consistent with
  the target being nonabelian, but the curvature margin K_S = 1 − 12β dies at β = 1/12, and the multiscale step (NA rank 1) is OPEN.

## 5. Status table
| step | label |
|---|---|
| SZZ Assumption 1.1, Lemma 4.1, Cor 4.4, Thm 1.2, Cor 1.6, finite-L inequality in the proof of Cor 4.11 | STANDARD |
| repo conversion β_repo = 4β_SZZ, range β_repo < 1/12 | PROVED (normalization check) |
| clustering on isotropic Z_p⁴, uniform in p (upper bound only) | STANDARD (torus metric implicit) |
| Z1 anisotropic tori | EXT |
| Z2 transfer gap ≥ m₀ uniform in p; VT vacuum/thermal split with T̃ ≤ M²g | PROVED given (TM), Z1, (A_θ) |
| (FS)/(FSL) thermal trace; (ND) non-degeneracy; (R) rate 2m_g > m* | HYP; FSL GUESS-standard; ND needs input beyond SZZ |
| Theorem SZZ-shear, q_SZZ = (1+sech(m₀b/2))/2 | PROVED given the above |
| c_N, B numerically | not explicit in SZZ (Remark 4.12) |

Handoff: the cheapest next item is (FSL) from SZZ's dynamics (a cross-volume Duhamel estimate using (4.28)). Then (ND) at one
β ~ 1e−2, e.g. by a rigorous lower bound on C_∞(γ₁) from the first character-expansion terms with an SZZ-controlled remainder.
(R) is the real content and is equivalent in spirit to a two-particle-threshold statement.
