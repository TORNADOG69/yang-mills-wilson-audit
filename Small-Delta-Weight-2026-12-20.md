# Small-Δ weight: sharp form of the shear target, strong coupling, and what #229/#230 leave open

Labels: **PROVED** (full argument here), **PROVED|CE** (full argument given the cluster bound (CE) in §3),
**CHECKED** (reproducible script, output quoted), **GUESS**.
Setting as in Three-Reading-Audit-2026-12-20.md: one fixed period P (even), H = P/2, reversible PSD transfer K
with E_0 = 0, real Hermitian slab source S with <0|S|0> = 0, B(t) = Tr(K^{P−t} S K^t S)/Tr K^P,
F(t) = B(t−b)+B(t+b)−2B(t). With x = H − t,

  F = Σ_{ij} φ_ij cosh(Δ_ij x),  Δ_ij = E_i − E_j,  φ_ij = 2(cosh(bΔ_ij) − 1) ρ_ij,  ρ_ij = e^{−H(E_i+E_j)}|S_ij|²/Tr K^P ≥ 0.

The shear ratio at watchpoint u = H − x is r(x) = F(x−b)/F(x). Small-Δ fraction: ω_δ(x) = Σ_{|Δ|<δ} φ cosh(Δx) / F(x).
Everything here is at fixed cutoff and period, before the ordered limits of #64/#210.

## 1. Proposition SW (two-sided form of the target). PROVED
For x ≥ b and every δ > 0:

  e^{−δb} ω_δ(x)  ≤  r(x)  ≤  1 − (1 − sech(δb)) (1 − ω_δ(x)).

Proof. Per mode g(Δ,x) = cosh(Δ(x−b))/cosh(Δx) is decreasing in |Δ| and in x, so for x ≥ b,
e^{−|Δ|b} ≤ g ≤ g(Δ,b) = sech(|Δ|b) ≤ 1. Split F into |Δ| < δ and |Δ| ≥ δ and average. ∎
Corollary. A uniform q < 1 over a family of (mesh, period, watchpoint) holds **iff** for some δ > 0 the fraction ω_δ
stays ≤ 1 − c uniformly. (⇐ from the upper bound with q = 1 − c(1 − sech δb); ⇒ take δ with q e^{δb} < 1.)
The route is lossy in one direction only: ω_δ ≤ 1 − c gives q ≈ 1 − c(δb)²/2 and #210's gap ≥ −log(q)/(2b) ≈ cδ²b/4.

## 2. Lemma MP (the midpoint is the worst place). PROVED
For every x ≥ 0: ω_δ(x) ≤ ω_δ(0) ≤ 2(cosh(bδ) − 1) B(H)/F(H).
Proof. The small part is ≤ cosh(δx)·F_small(0) and the large part is ≥ cosh(δx)·F_large(0); N/(N+D) is increasing in N
and decreasing in D. Then F_small(0) ≤ 2(cosh bδ − 1) Σρ = 2(cosh bδ − 1) B(H). ∎
So the whole target reduces to a **lower bound on one same-period ratio** F(H)/B(H) = 2(B(H−b)/B(H) − 1), uniform in
the ordered quantifiers. (Found by the strong-coupling track; independently re-derived.)

## 3. Strong coupling (Theorem SC). PROVED given the standard (TM); first drafted given (CE), see Follow-ups 2 and 3
SU(2) Wilson action, spatial torus with every side L_i ≥ 3, girth g = min(4, min L_i), plaquette shear source
S = Σ_x f(x) ½tr U_{p(x)}, f(x) = sin(2π(x_1+s)/L_1). Characters a_j = I_{2j+1}(β)/I_1(β), u = a_{1/2}, γ = Σ d_j² a_j.
(CE) [first draft, WRONG at the source plaquettes; superseded by the corrected (CE) of Follow-up 2 below]: clusters through a source plaquette with ≥ n plaquettes have
total weight ≤ K_s e^{−τ_1 n}, with e^{−τ} = 213γ, τ_1 = τ − 1 (arithmetic in strong_coupling_constants_20261220.py).
Steps: (B) PROVED|CE: S|0> has spectral support in [g τ_1, ∞), because a time-slab cluster contains a spatial cycle
(≥ g plaquettes per slab). (C) PROVED: log-convexity gives C_∞(H) ≥ (L³/16) e^{−m_up H}, m_up = 4 log(1/u) + log 16.
(Lift) PROVED|CE: |B_P(t) − C_∞(t) − C_∞(P−t)| ≤ 3K_s L³ e^{−g τ_1 P}. Assembly: the volume L³ cancels between
signal and wrap-around error, so if 2 g τ_1 > m_up then for every L_i ≥ 3, every even P ≥ 2b+2 and every x,

  ω_δ(x) ≤ (cosh bδ − 1)(1 + ε/2)/(cosh(g τ_1 b) − 1 − ε),  ε ≤ 48 K_s.

With δ = gτ_1/2 this gives a uniform q < 1, so the analogue of the shear target **holds at strong coupling for this plane-wave model source**, uniformly in volume and
period. The strong-coupling gap itself is known since 1978, so the value is a consistency check: the target is not
vacuous, and thermally occupied near-degenerate transitions are controlled by the wrap-around error, which is
volume-free here.
**Correction and (CE) proof (Follow-up 2, Strong-Coupling-CE-2026-12-20.md).** The rough (CE) above is wrong at the source
plaquettes: they carry activity about R (the radius of the disc used to extract correlations), not γ, so Kotecký–Preiss
fails there if they carry the decay weight. Also the sum over the second source is not absorbed by the "−1", and
extracting the correlation costs R⁻² (Cauchy). Corrected (CE), PROVED with explicit constants: clusters through a source
with ≥ n **non-source** plaquettes weigh ≤ K_s e^{−τn}, τ = log(1/γ) − 4.0946, K_s = 0.135, R = 0.0157 (β ≤ 1e−3).
The constant entering ε is K_2 = R⁻² e^δ coth(δ/2)³ K_s = 1.5e4 (δ = 1), with τ_1 = τ − δ. The rate condition
2gτ_1 > m_up holds for β < 3.6e−9 (g = 3) and β < 4.7e−6 (g = 4), and the assembly still closes (ε = 7.3e5 against
cosh(m_g) − 1 ≥ 1.4e12). [Review fix: an earlier line quoted q ≤ 0.214 at g = 4, β = 4.7e−6; that β is past where (N) and SC′ are proved, so it is struck.] The slab and lift lemmas were re-checked and are correct
(the lift remainder (iii) is empty); identifying C_∞ with the cylinder cluster sum uses the standard transfer-matrix limit.
**(N) proved (Follow-up 3, Strong-Coupling-N-2026-12-20.md).** C_∞(0) ≈ L³/8 and C_∞(1) ≈ L³u⁴/8, so (N) holds as
stated, together with C_∞(0) ≤ L³. Clusters with only 4 non-source plaquettes are repeated copies of the time-like
cube and sum exactly to log(1 + w_Q). Every other cluster has ≥ 7 non-source plaquettes (exhaustive search, 300 tori:
no Γ-set of 5 to 8 plaquettes other than the 4 cubes). The diagonal x = y term is bounded separately, Var(O_x) ≥ e^{−12β}/4.
β_N = 1.71e−7 (sides ≥ 3), 3.56e−7 (sides ≥ 4).
**Theorem SC is now PROVED** for SU(2), given only the standard transfer-matrix limit (TM) (Osterwalder–Seiler 1978,
cited, not re-derived): uniform q < 1 for all volumes with every side ≥ 3 and all even P ≥ 4, for β < 3.6e−9 (girth 3,
the rate condition binds) and β < 3.56e−7 (girth 4, (N) binds). At b = 1, sup ω ≤ 1.4e−2 throughout.
CHECKED (check_strong_coupling_z2_20261220.py, exact transfer matrix of 2+1D Z2 gauge theory):
`3 3 0.1,0.3 1,3 24 8`: every row OK, sup ω ≤ 1.8e−15 at b = 3, flat in P.
The volume condition matters: `4 2 0.5 1 40 12` (one side 2): sup ω = 1.4e−2, 8.0e−2, 3.5e−1 at P = 16, 28, 40
(→ 0.99 at larger P per the track's runs), while Lemma MP's bound is 0.53 at P = 16 and exceeds 1 from P = 28 (1.75, 3.56).
Near the toy's critical coupling (β ≈ 0.7) Lemma MP's bound is loose: B(H) is dominated by thermal near-diagonal
weight while the true ω stays tiny. So Lemma MP is not the route at β ~ 1.

**Sharper midpoint bound (Follow-up 4, Midpoint-Square-Certificate-2026-12-20.md).** Theorem SQ (PROVED): with
ν = 4sinh²(bΔ/2)μ, readings F(H−k) are the Chebyshev moments of ν in z = cosh Δ, so for any R = Σ_{k≤r} c_k T_k with
2r ≤ H−b and ℓ = min of R² on [1, cosh δ] > 0, ω_δ(0) ≤ cᵀGc/(ℓF(H)), G_jk = [F(H−j−k)+F(H−|j−k|)]/2. Lemma MP is
the degree-0 case applied to μ. On the toy near β = 0.7 SQ tracks the true ω (1.2e−21 vs 3.4e−22 at P = 60) while
MP stays at 0.53. Still no volume uniformity: Prop AT's constant grows with the number of atoms.

**Sharp rate form (Follow-up 5, Strong-Coupling-Sharp-Rate-2026-12-20.md).** Theorem SC' (PROVED given TM): same
conclusion for β <= 1.73e−7 (girth 3, 48x wider) and β <= 4.26e−7 (girth 4), with the wrap rate gτ and the sharp signal
rate −log(C(1)_low/C(0)_up), certified on 1692 intervals. Prop OB (PROVED): a 4-state model meets every input this proof
uses, yet the latest-watchpoint ratio → 1 whenever 2gτ < −log ρ. So the rate condition cannot be removed by midpoint
certificates (MP or SQ) or a better signal lower bound alone. Reaching β = 1e−3 would need a per-plaquette cluster loss
below 2.77 (girth 3), against 5.48 in (CE).

**Free massive field (Follow-up 5, Free-Field-Volume-Test-2026-12-20.md).** Prop FF1 (PROVED): for any quadratic slice
source, every thermal atom p → p+q has a vacuum → pair partner of exactly equal μ-weight at Δ >= 2m, so
ω_δ <= (cosh bδ − 1)/(cosh 2bm − 1) uniformly in L, d, P, q; FF2 extends this to polynomial sources. CHECKED on 360 exact
rows (Wick to 1e−60). The midpoint thermal share is exactly 1/2, so thermal weight is not small; it is harmless only
because of this crossing pairing. A fixed-degree SQ rule stays below 1 uniformly in L. This is a consistency check only:
Examples 3L, M1, M2 are exactly models without the pairing, so whether Wilson has an analogue of it is a real question.

**Interacting chains (Follow-up 6, Interacting-Chain-Test-2026-12-20.md).** Exact Ising-type chains, L = 6..15,
P = 4..64, about 1300 rows; the sector diagonalization matches 2^L brute force to 7e−14. CHECKED: where S|0> reaches the
lightest particle at momentum q (non-integrable paramagnet, ferromagnet in a field), ω_δ(0) <= 0.51 and r <= 0.90,
L-stable, and ω → 0 as P grows. The mechanism is one-particle dominance of the vacuum row. Where a symmetry removes the
one-particle line (Z2-even source in a Z2-symmetric chain; free fermion PROVED, non-integrable chain CHECKED), the target
fails jointly in (L, P): at fixed L and P → ∞ the thermal one-particle atom 0 → q with q = 2π/L outweighs every
vacuum → pair atom, so ω → 1 and r → sech(b(ε_{2π/L} − m)) → 1 (0.909 at L = 14). The thermal/vacuum-row ratio is
intensive only while L e^{−mP} is small. So a "thermal ≤ K × vacuum row" hypothesis is false at fixed P as L → ∞,
and a volume-free comparison must pair each thermal transition with creation atoms on the same background (GUESS).
**Correction on relevance (Follow-up 7).** In #64 the "q" of P_q is the polynomial label q(B) = B_10·B_20 + B_13·B_23,
not a momentum. The registered reading B_{N,p}(n) = Σ_{o,r} h(θx_o) h(x_r − n e_0) E[P_q(o)P_q(r)] uses a localized
radial bump h, so the source carries all spatial momenta, and the torus is isotropic: spatial side = period p, both
sent to infinity after the mesh limit. So the plane-wave sources of §§3–4 and of the chain test are models, not the
registered source. In the isotropic order the dilute window L^d e^{−mP} → 0 holds automatically whenever a gap m > 0
exists, and a localized source has no q = 2π/L line. GUESS (heuristic, not proved): there the thermal small-Δ weight
is O(e^{−mH}·poly(H)) relative to the vacuum row, so the joint (L, P) failure above cannot occur, and uniform q < 1 is
equivalent to the vacuum-row statement, i.e. to the gap itself. GUESS: Theorem SC transfers to the localized source,
with no volume factor on either the signal or the wrap-around error (one source point instead of L³), so the same rate
condition. Not checked.

**Registered source at strong coupling (Follow-up 8, Strong-Coupling-Registered-Source-2026-12-20.md).** Theorem SC
restated for the actual #64 reading (h-smeared P_q, isotropic torus, fixed mesh). PROVED modulo one named estimate (N_q):
signal and wrap-around error both scale as M² (no volume factor); (CE) redone for a source on ℓ links (K_2 ≈ e^{0.52ℓ}, R ≈ e^{−0.26ℓ});
spatial and temporal windings each cost ≥ 4 plaquettes per free slab. (N_q): the cylinder covariance has leading term
c̃β^{k_1} at some gap γ_1 with k_1 < 8γ_1. Proved: k_1 ≥ 4γ_1, c̃ > 0, P-independence. Settling k_1 needs the explicit
polynomial P_q, which lives in the outside YM/Source/Local.lean construction #64 relies on and is not in this repo.
GUESS: with guessed source sizes ℓ = 64 to 256 links the script gives β_* between 1.2e−54 and 1.9e−119, p_0 = 16; any argument of this cluster-rate type tops out at β ≈ 6.9e−5. Fixed mesh and strong coupling only.

## 4. A gap alone does not give q < 1 at a given period. CHECKED
Example 3L (check_small_delta_weight_20261220.py): E = (0, 1, 1+10⁻³), S couples 0–1 with η and 1–2 with 1.
Vacuum gap m = 1 for every η. At η = 10⁻⁵ the latest-watchpoint ratio is 0.9914 at P = 10, 0.7225 at P = 20,
and sech(1) = 0.648 from P = 40 on. A thermally occupied near-degenerate pair dominates until e^{−Hm} beats
|S_12|²/|S_01|². So any proof must use a source-calibrated comparison at large period, as the spec says.
Example PR: a product transfer with S a sum of identical site terms gives a ratio independent of the number of
sites (max deviation 1.1e−16 for 1, 2, 3 sites). In that case the thermal contamination is intensive.

## 5. What #229 and #230 leave open. Reductions (argument in project notes counterexample-REPORT.md, not reproduced here; CITED), CHECKED counterexamples
- #229 (screening the exterior, keeping wall data Y): granting its estimate and three assumptions it does not prove
  (D0 ≥ polynomial in a, sources confined to the tube, polynomial envelopes), its open hypothesis is equivalent to the
  target up to o(1) in q. M1 (check_screening_cx_m1_20261220.py, exact rationals): an 8-state reversible PSD
  (hence reflection-positive) transfer with exact screening η = 0, conditional interior contraction 1/4 uniformly in Y,
  zero defects, yet q = s^b → 1 (ε = 10⁻⁴: q = 0.9998, slow mode only 2.4e−8 of F at D0). M1b
  (check_screening_cx_m1b_20261220.py): slowness strictly outside the shell still sets q through the Y-marginal.
- #230 (sparse-pair endpoint screening): sound as a reduction, but without a relative decay bound on the forecast term
  Cov(E[F|E], E[G|E]) nothing follows. M2 (check_screening_cx_m2_20261220.py): Ising ladder in #230's Gibbs form,
  conditional contraction 0.458 per step uniformly in all histories, q → 0.99998, forecast share of Cov 1.0000 by n = 8.
- What could block such examples: an interior-only symmetry that flips S and preserves each conditional law (forcing
  E[S|Y] = 0), or a gap for the forecast. Gauge, center and reflections were checked and none works; that no other one
  exists is a GUESS. The second is circular. All these families are gapless in the limit, as they must be (#210).

## 5b. Prop EQ (the target is exactly a gap of the selected measure). PROVED given #64's limits and #210 (for (⇒), G(b) > 0 and ν charging (0,1)); thresholds read per k
Let ν be #210's phase-averaged selected spectral probability on λ = e^{−E} ∈ [0,1], so that at each fixed n >= b,
F(n)/B(0) → G(n) = ∫ λ^{n−b}(1−λ^b)² dν in #64's order (mesh, then period). Then #210's sufficient hypothesis
(some q < 1 at aligned watchpoints u = b+kb, for every k, on late periods and fine meshes) holds **iff** ν has no
mass in (e^{−m}, 1) for some m > 0.
(⇐) If ν((e^{−m},1)) = 0, then per atom λ^{n}(1−λ^b)² / λ^{n−b}(1−λ^b)² = λ^b <= e^{−mb} off λ ∈ {0,1}, where the
filter or the power vanishes; so G(n+b) <= e^{−mb}G(n) for all n >= b. G(b) > 0 (#210), and G(n) > 0 for all n since
ν charges (0,1). For each k, F(u+b)/F(u) → G(u+b)/G(u) <= e^{−mb} at u = b+kb, so on late periods and fine meshes
the finite ratio is <= q := (1+e^{−mb})/2 < 1. (⇒) is #210. ∎
So in the registered setting, where the limits exist, the thermal effects of §§3–4 cannot add or remove anything: the
shear target is equivalent to a gap of ν, with rates m and −log(q)/b related within a factor of 2 (#210's edge step).
A proof of uniform q < 1 is a proof of the gap, not a weaker statement. The finite-volume tools above (Prop SW, Lemma MP,
Theorem SQ, Theorem SC) are ways to verify it at a given cutoff and period, not shortcuts around it.

## 5c. Follow-up 10: wider proved range, abelian obstruction, review
- **Range (Intermediate-Coupling-Range-2026-12-20.md).** Fernández–Procacci (CMP 274 (2007) 123, Thm 1, STANDARD) in place
  of Kotecký–Preiss, sharper Γ-polymer counting and exact Haar bounds (PROVED). The per-plaquette loss drops from 5.48 to
  3.19. Theorem SC′ (plane-wave model source) then holds for β <= 5.59e−5 (girth 3, q <= 0.032) and β <= 1.18e−4
  (girth 4, q <= 1.4e−6), about 300x wider. This is PROVED given (TM) and CHECKED feasibility certificates (30-digit
  arithmetic, not interval arithmetic). The source-coefficient condition is gridded only down to β = 1e−12. GUESS: the
  ceiling of this method is about 0.02 to 0.1, far below the SU(2) scaling region β ≈ 2.2 to 2.6.
- **Abelian obstruction (Abelian-Gapless-Obstruction-2026-12-20.md).** For U(1), q(B) is exactly the Maxwell shear stress
  T_12, with mean zero and D0 > 0 (PROVED). In free Maxwell the ordered-limit reading is an exact series
  B(n) = Σ a_m (n+4)^{−8−2m}, a_0 = 32, with spectral density ~ E^7. So ν has no gap and G(u+b)/G(u) = 1 − 10b/(u+4) + …
  → 1 (PROVED). On the lattice the latest-watchpoint ratio climbs 0.08 → 0.915 up to N = 48 (CHECKED). Every structural
  input of the shear chain holds for U(1). So any proof of the target must spend nonabelian information exactly in the
  open quantitative estimate. Side finding: #64's multiplicity-one statement needs charge conjugation to exclude one
  C-odd linear label.
- **Review (independent break pass).** No error found in any PROVED claim. Eight small errors are fixed in this commit:
  FF1's 0.89 should be 0.915; the girth-4 q <= 0.214 line is struck; the first-draft (CE) is relabelled as wrong;
  β_* is 1.2e−54 to 1.9e−119; the K_2 and R exponents are corrected; Prop R gets a factor 1/2; Lemma FC(c) needs K >= 0;
  the toy MP line is corrected. Caveats are now written in: Prop EQ uses #210; Theorem RS lists (A_θ) and the cited #64
  facts; the free-fermion chain claim is relabelled; the #229/#230 reductions are cited, not proved here.

## 5d. Follow-up 11: nonabelian inputs and a vortex test
- **Map (Nonabelian-Inputs-Map-2026-12-20.md).** Each candidate input that fails for U(1) is judged against one landing
  lemma: clustering at rate m, then a gap of ν, then F(H)/B(H) ≥ 2(e^{mb} − 1). Ranked first is asymptotic freedom across
  scales, ending in a Bakry–Émery bound. Ric(SU(2)) > 0, while U(1) is flat. Shen–Zhu–Zhu (CMP 2023, arXiv:2204.12737)
  prove clustering for SU(N) at |β_SZZ| < 1/(16(d−1)) = 1/48 in d = 4 in their convention Nβ_SZZ Re Tr; in this repo's SU(2) convention that is β < 1/12 (corrected in Follow-up 12). That is far wider than our cluster-expansion Theorem SC′
  (β ≤ 1.2e−4). It still needs a check that their bound holds uniformly on the isotropic torus. The multiscale part
  (a Bakry–Émery bound for the block measure at a fixed physical scale, uniform in mesh) is OPEN, and is the Millennium
  problem in a specific form. Second is a small-to-large volume bootstrap from Lüscher (1983); third is center vortices.
  All-β vortex decay (Tomboulis 0707.2179) is contested (Ito–Seiler), and would give an area law, not a gap. Correlation
  inequalities, Elitzur, finite groups, 2D and large N all hold for U(1) too, so none of them can do it alone.
  Citations are marked checked [v] or from memory [m].
- **Vortex toy (Vortex-Free-Energy-Toy-2026-12-20.md).** Prop VT (PROVED, even P): vortex (temporal-twist) free energies bound
  only the flux-sector part of ω, ω^flux ≤ 2(cosh bδ − 1)‖S‖²·¼Σ_{k≠0}(1 − e^{−F_k})/F(H). CHECKED on 1334 exact Z2 rows:
  on girth-2 tori the vortex free energy looks confining while ω → 0.986 to 1, and on 3x3 above β ≈ 0.7 it looks deconfined
  while ω is tiny. The sector-0 part is invisible to F_v. GUESS: vortex free energy is not a route to the shear gap.

## 5e. Follow-up 12: Shen–Zhu–Zhu and the shear target (Shen-Zhu-Zhu-Shear-2026-12-20.md)
STANDARD (arXiv:2204.12737, Cor 1.6, Cor 4.4, proof of Cor 4.11): for SU(N), any d, periodic tori with all sides L,
|β_SZZ| < 1/(16(d−1)) (β < 1/12 here), a log-Sobolev inequality and exponential clustering of smooth cylinder functions with
L-independent constants; the rate is not explicit. Clustering is an upper bound, so it cannot by itself give q < 1.
Theorem SZZ-shear (conditional): q = (1 + sech(m₀b/2))/2, uniform in p and the watchpoint. PROVED: a transfer gap ≥ m₀
at every spatial size, assuming SZZ's proof carries over to tori with unequal sides (checked only at the level of lemma
statements), and an exact vacuum/thermal split with thermal part ≤ M²·Tr(QK^{p−2W}). STILL NEEDED: a thermal-trace bound
(FS), signal non-degeneracy (ND), which SZZ cannot give and which fails at β = 0, and a rate condition 2m_g > m*.
Fixed-mesh strong coupling only; not #64's ordered limit and not a mass gap.

## 5f. Follow-up 13: wider girth-4 range, (FS), and the multiscale lemma
- **Range (FS-ND-Range-2026-12-20.md).** For the plane-wave model source on isotropic tori with p ≥ 4 (girth 4), Theorem SC′
  now holds for β ≤ 1.488e−3, with q ≤ 0.079 at b = 1. That is 12.6x wider. It is PROVED given (TM) and CHECKED certificates
  (30-digit, not interval arithmetic). Girth 3 stays at 5.59e−5. The (ND) remainder now starts at 9 non-source plaquettes,
  after an exhaustive Γ-set search (sides 4 to 8, sizes ≤ 10: only the cube or closed 10-plaquette surfaces).
- **(FS) via Dobrushin.** PROVED for β < artanh(1/18) = 0.0556: Dobrushin's condition holds with α = 18 tanh β, and
  E_1(p) ≥ −log(18 tanh β) for every p. The rest of β < 1/12 is GUESS. The rate condition 2m_g > m* is PROVED to fail for
  these clustering rates on (0, 2e−3], since they are about log(1/β) per slab while the signal decays at ≥ 4τ_t; GUESS above.
  So SZZ-shear cannot be closed with clustering rates alone. Missing past 1.5e−3: a cluster rate with 2m_g > m*,
  C(1) > 0, and (N_q) for the registered source.
- **Multiscale Bakry–Émery lemma (Multiscale-Bakry-Emery-2026-12-20.md).** Route 1 is written as four hypotheses:
  - (MBE-1) a fiber curvature bound at each step;
  - (MBE-2) a large-field polymer gas;
  - (MBE-3) a transfer bound τ_k ≤ 4e^{ε_k};
  - (MBE-4) a Bakry–Émery bound at the infrared scale.

  Together they give a Poincaré constant ≤ C·4^{k*} (PROVED given all four; their conjunction is OPEN). The repo has
  MBE-1 at tree level at every step (floor 0.1047), and the interacting version with large fields for one step at
  β ≥ 10^44.64. That curvature comes from the action, with the group-curvature term only O(1/β), so it is abelian in quality.
  Missing: the transfer bound (none in the repo), the iteration over about 1.7e45 steps, and the intermediate range of β.
  Lemma E is PROVED: an infrared-scale curvature criterion for any Wilson-loop action, which reproduces SZZ's 1 − 12β.
  GUESS H8, checked numerically: the sharp constant is 8β, attained at π-flux, which would give β < 1/8.

## 6. Status
Proved: Prop SW, Lemma MP. Proved given the standard (TM): Theorem SC′ (strong coupling only, β <= 1.73e−7 / 4.26e−7; Follow-ups 2, 3, 5). Proved: Prop FF1/FF2 (free field). Open: a lower bound on F(H)/B(H)
(or on 1 − ω_δ) for the actual Wilson measure at β ~ 1, uniform under #64's ordered limits. That is the gap.
