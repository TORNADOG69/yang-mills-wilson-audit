# RS: Theorem SC for the registered #64 source (localized smeared P_q, isotropic torus), fixed mesh

Labels: **PROVED** (full argument here), **PROVED|TM** (given the standard transfer-matrix facts), **STANDARD** (cited),
**HYP** (the one named missing estimate), **GUESS**. Numbers: `OMP_NUM_THREADS=1 python3 -I strong_coupling_registered_source_20261220.py`
(output in `rs_constants_output.txt`, about 1 min). Inputs used exactly as stated in Strong-Coupling-CE (CE),
Strong-Coupling-N (N), Strong-Coupling-Sharp-Rate (SCQ), Small-Delta-Weight (SDW) and #64 (digest §1).

## 0. Result

**Theorem RS (PROVED|TM, given HYP (N_q), the self-adjointness assumption (A_θ) of §2, and the #64 facts cited from the digest: P_q odd under x_1-reflection, isotropic torus).** Fix the mesh. Let G be the registered smeared source of #64 at that mesh,
with link support Λ (ℓ = |Λ| links), spanning W time slabs and W_s slabs in each spatial direction, and M = sup|G|.
Suppose (N_q): for some gap γ_1 ≥ 1 the normalized cylinder covariance C̃(γ_1) = C(γ_1)/M² has leading Taylor term
c̃ β^{k_1}, with k_1 < 8γ_1. Then there is an explicit β_* > 0 (formula in §7) such that for every β ∈ (0, β_*) there is
an explicit P_0 = P_0(β, b) with this property. Fix an integer step b ≥ 1. Then for every even isotropic period
P ≥ P_0 (all four sides equal to P) and every watchpoint D on the b-grid with W + b ≤ D ≤ P/2 − b,

    F(D+b)/F(D) ≤ q_* := sech(2τb) + (3/2)(cosh 2τb − 1)/(cosh 4τb − 2) < 1,     τ = log(ζ/γ(β)) − a ≈ log(1/β) − 4.10.

This is uniform in P and in the watchpoint. Neither the signal nor the wrap-around error carries a volume factor.
This is a **fixed-mesh strong-coupling statement**. The registered family has β_N → ∞ as N → ∞, so nothing here bears on
the ordered limit (5) of #64, on β ~ 1, or on a continuum gap. The strong-coupling gap itself has been known since 1978.
What this adds: SDW Follow-up 7 guessed that Theorem SC transfers to the localized source with no volume factor and the
same kind of rate condition. That guess is now proved, modulo (N_q) and (TM). The missing piece is one finite
Haar-integral computation with the explicit polynomial P_q, which is not available here (§5).
Sample constants (§7; the values of k_1 and c̃ are GUESSES): with ℓ = 8, W = 1, b = 1, γ_1 = 1, k_1 = 6 the result is
β_* = 7.5e−25, P_0 = 6 and q_* ≤ 1.5e−45. The binding constraint is always the crude signal bound β_N, not the rate.

## 1. The registered setting at a fixed mesh

Lattice units, mesh fixed, Wilson SU(2) action on the torus Z_P^4 (isotropic: time period = spatial side = P; P ≥ 4, even).
From #64 (cited, not re-checked against the Lean source):
- P_q(o,U) is a fixed real, gauge-invariant polynomial in link entries and conjugates at finitely many offsets
  (stencil of ℓ_q links, time width w_q). It is odd under the coordinate-1 reflection and even under time reflection.
- h ≥ 0 is a radial bump. At mesh a, the site weights h(x_r) are supported on a finite set Ω of sites
  (|Ω| ≈ (π²/2)(1/4a)^4). Put G := Σ_{r∈Ω} h(x_r) P_q(r,U). Then ℓ ≤ |Ω| ℓ_q, M ≤ Σ_r h(x_r) ||P_q||_∞, and the time
  width W is that of Ω plus w_q. All of these are finite and independent of P.
- B_P(D) := E_P[θG · τ_D G] (= B_{N,p}(n) with D = (n+4)/a the centre separation). The smear Σ_o h(θx_o)P_q(o) equals θG
  by time-evenness of P_q.
- F(D) = B(D−b) + B(D+b) − 2B(D) at the same period. b is the fixed physical step in lattice units.
Assumption (A_θ), read from #64's "time reflection makes it even" together with the radial h: G is invariant under the
time reflection through its own centre plane. **GUESS-level only in that the anchor convention is not checked in the Lean source.**

## 2. Transfer form. STANDARD (TM) + PROVED

(TM) STANDARD (Osterwalder–Seiler, Ann. Phys. 110 (1978) 440; Lüscher, CMP 54 (1977) 283): the Wilson transfer matrix K_P
on the spatial 3-torus of side P is positive, self-adjoint and trace class, with a simple top eigenvalue. It is also
injective, because the temporal kernel has strictly positive character coefficients c_0 d_j a_j > 0.
**Lemma T (PROVED|TM).** Integrating the window's interior gives a kernel Ŝ between the window's boundary slices. It is
real (real action, real G) and symmetric (A_θ), so Ŝ is self-adjoint and Hilbert–Schmidt. For gaps γ = D − W ≥ 0 and
γ' = P − D − W ≥ 0:

    B_P(D) = Tr(K^{γ'} Ŝ K^{γ} Ŝ)/Tr K^P = Σ_ij ρ_ij e^{−(E_i+E_j)(P−2W)/2} cosh(Δ_ij (D − P/2)),   ρ_ij = |Ŝ_ij|² ≥ 0.

This is #227's slab setting with midpoint H = P/2 and x = H − D. So #209, #210, SDW Prop SW and SDW Lemma MP apply
verbatim, at every even P. Also <0|Ŝ|0> = 0, because G is odd under a lattice reflection that preserves the measure.
Cylinder quantities: C(γ) := <Ŝ0, K^γ Ŝ0> on the spatial torus of side P. It is log-convex in γ ≥ 0, with 0 ≤ C(0) ≤ M²
(Cauchy–Schwarz, |G| ≤ M). σ denotes the spectral measure of Ŝ|0>.

## 3. Cluster expansion with an extended polynomial source. PROVED

Write G̃ = G/M with |G̃| ≤ 1, put Z(λ) = ∫ Π_p e^{(β/2)χ(U_p)} (1+λ_A G̃_A)(1+λ_B G̃_B), and let A, B be the two windows.
Expand each plaquette in characters (CE Lemma 1). Polymers are the link-connected components of (Q ∪ chosen sources),
where a source counts as an object carrying its link set Λ_A or Λ_B. There are three types: source-free (CE's Γ-sets,
|Y| ≥ 6), A-polymers (A, Q) or B-polymers, and AB-polymers. Compatibility means link-disjointness.
- **Vanishing (CE Lemma 4, same proof).** A link of Q outside Λ_A ∪ Λ_B that lies in only one plaquette of the polymer
  integrates to 0. Source links need no cover.
- **Activity.** |w(X)| ≤ R^{#sources} Π_{p∈Q} γ for |λ| ≤ R (|χ_j| ≤ d_j, Haar is a probability measure, |G̃| ≤ 1).
- **Links.** |L(X)| ≤ 2|Q_X| + ℓ·#sources (non-source links of Q are doubly covered).
- **Decorations.** At most 6ℓ plaquettes touch Λ_A. Every component of Q_X has a root among them, and the roots are
  distinct. So Σ_{Q_X} ζ^{|Q_X|} ≤ (1+T(ζ))^{6ℓ}, with T = ζ(1+T)^{20} (CE Lemma 7). For AB-polymers the exponent is 12ℓ.
**Lemma KPs.** Take CE's ζ = 0.017972, so T(ζ) = 0.03760 and Φ_0 = 0.0061325. Put a = 12.5 Φ_0, σ := 1.5 Φ_0,
a_s := 6ℓΦ_0 + 2σ, d(X) = τ|Q_X| with τ = log(ζ/γ) − a, and a(X) = a|Q_X| + a_s·#sources. Choose R by
R e^{a_s}(1+T)^{6ℓ} + R² e^{2a_s}(1+T)^{12ℓ} = σ. Then (KP) holds for every polymer, and for the ghost G_A with a(G_A) = K_s' := a_s.
*Proof.* As CE Lemma 8: the source-free neighbours contribute ≤ 6|L(X)|Φ_0 ≤ 12|Q_X|Φ_0 + 6ℓ·#src·Φ_0. All source polymers
together contribute ≤ 2σ. For a source-free X, |Q_X| ≥ 6 gives 12Φ_0 + σ/3 ≤ a. For a source polymer, 6ℓΦ_0 + 2σ ≤ a_s. ∎
**Corollary.** The λ_Aλ_B coefficient is homogeneous of degree 2 in R. So, with K_2 := K_s'/R², every sub-sum selected by
support with N(C) ≥ n (N = number of plaquettes) satisfies |cov contribution| ≤ M² K_2 e^{−τn}. There is no Cauchy loss
beyond R^{−2}, no sum over a second source position and no L³: G is **one** object. K_2 = 2.4e5 (ℓ = 8), 2.7e9 (ℓ = 24),
6.8e18 (ℓ = 64), 3.2e62 (ℓ = 256). K_2 grows like e^{0.52ℓ} (review fix; R like e^{−0.26ℓ}), so finer meshes cost more.

## 4. Geometry: what a connection costs. PROVED

Free slab: a time slab containing no temporal link of Λ_A ∪ Λ_B. In a free slab every temporal link of a cluster support
is doubly covered by plaquettes. The cross-section graph is simple, because the sides are ≥ 3, and its girth is 4,
because every side is P ≥ 4. So each occupied free slab holds ≥ 4 time-like plaquettes (CE Lemma 10(a), unchanged). Then:
- (G1) A cluster connecting the windows at gap γ has N ≥ 4γ.
- (G2) A torus cluster meeting every time slab, and each cylinder remainder R_0, R_{−1} of CE Lemma 12, has N ≥ 4(P − 2W).
  The window slabs are excluded, because source links can carry the connection there.
- (G3) Spatial wrap-around: a cluster winding in spatial direction i occupies every i-slab outside the source's
  ≤ W_s i-slabs. Each (i,ν)-plaquette lies in one i-slab, and each occupied slab holds ≥ 4 of them (same girth argument).
  So N ≥ 4(P − W_s). On the isotropic torus this is the same order as the time wrap.
- (G4) Lift (CE Lemma 12, same proof; the support includes Λ). A torus cluster missing a free slab lifts injectively.
  Only B_0 and B_{−1} occur, because 0 < D < P and the window width satisfies W < P.

## 5. Signal non-degeneracy for P_q

**Lemma W_q (PROVED|TM).** (a) B_P(D) = C(D−W) + C(P−D−W) + E_P(D), with |E_P| ≤ η_P := 3M²K_2 e^{−4τ(P−2W)}.
(b) |C(γ)| ≤ M²K_2 e^{−4τγ}. (c) supp σ ⊂ [4τ, ∞). *Proof.* (a) follows from (G2), (G4) and §3. (b) follows from (G1).
For (c): if σ([0, 4τ − ε]) > 0 then C(γ) ≥ c e^{−(4τ−ε)γ}, contradicting (b). ∎ No shell sum and no polynomial prefactor appear.

**What is PROVED about the signal.**
(S1) Each cluster weight is O(β^N), since every nontrivial plaquette coefficient d_j a_j is O(β^{2j}). So by (G1) the
order k_1(γ) of C̃(γ) as a power series in β satisfies **k_1(γ) ≥ 4γ**.
(S2) C̃(γ_1) is analytic in |β| < β̂, uniformly in P. For complex β, |a_j(β)| ≤ κ(|β|) a_j(|β|) with
κ = (1+ε)/(1−ε) and ε = (|β|²/8)e^{|β|²/4}, so Lemma KPs holds with γ replaced by κγ(|β|). The bound on the circle
|β| = β̂ is K_2 e^{−4τ̂γ_1}, with τ̂ = log(ζ/(κγ(β̂))) − a.
(S3) The coefficients of order ≤ k_1 do not depend on P once 4(P − W_s) > k_1. By (G3), winding clusters are O(β^{4(P−W_s)}),
and the non-winding ones embed in Z³×Z.
(S4) If Ŝ|0> ≠ 0 at some small β > 0, then C(γ_1) > 0 there (K is injective). So the series is not identically zero,
k_1 < ∞, and the leading coefficient c̃ is **> 0**: C ≥ 0 for real β by reflection positivity.
(S5) (Schwarz) f = C̃/β^{k_1} satisfies |f(β) − c̃| ≤ 2 M_f |β|/β̂, with M_f = K_2 e^{−4τ̂γ_1}/β̂^{k_1}. Hence
C̃(γ_1) ≥ c̃β^{k_1}/2 for β ≤ β_N := max_{β̂} min(β̂/2, β̂ c̃/(4M_f)).

**HYP (N_q), the one named missing estimate.** Compute the leading term (k_1, c̃) of the infinite-volume cylinder covariance
of the explicit section P_q, smeared by h at the given mesh, at one gap γ_1, and verify **k_1 < 8γ_1**. This is a finite
β-independent Haar computation over the clusters with N ≤ k_1. The explicit polynomial is in YM/Source/Local.lean,
which was not read here. (N_q) can fail in only two ways:
- Ŝ|0> = 0, i.e. the source is null at strong coupling;
- every tube to which the source couples costs ≥ 8 plaquettes per slab, for example only spin-1 plaquette tubes
  (a_1 ~ β² gives 8 per slab) or fundamental loops of length ≥ 8.
In both cases the rate condition below fails. By Prop OB of SCQ, which applies verbatim (the inputs have the same shape),
no argument built only on these inputs could then succeed.
**GUESS (lowest character content).** q(B) = B_10·B_20 + B_13·B_23, with B ~ F/2. The colour dot product of two lattice
field strengths obeys the SU(2) Fierz identity Σ_a tr(σ^a X) tr(σ^a Y) = 2 tr(XY) − tr X tr Y. So P_q is a sum of traces of
fundamental two-plaquette loops (chairs of length 6 or 8) and of products of two plaquette traces. One cap plaquette on
one leaf of a spatial chair (the F_13·F_23 term) reduces it to a single fundamental plaquette. The leading tube would then
be the 1×1 fundamental tube, giving k_1(γ) = 4γ + κ_q with κ_q ≈ 2 + 4·(the time offset of the source slices inside
the windows). The η character (odd in x_1 and x_2) makes the cap amplitude c(p) odd on plaquettes but does not force
c ≡ 0. If so, k_1 < 8γ_1 holds for γ_1 > κ_q/4. Not checked.

## 6. Proof of Theorem RS (PROVED|TM, given (N_q))

**Lemma S_q.** For γ ≥ γ_1, C(γ) ≥ C(γ_1)^{γ/γ_1} C(0)^{1−γ/γ_1} ≥ M² e^{−m*γ}, with m* := log(2/(c̃β^{k_1}))/γ_1.
This uses log-convexity, C(0) ≤ M² (the exponent 1 − γ/γ_1 is ≤ 0) and (S5).
**Assembly.** Let H = P/2 and γ_H = H − W ≥ γ_1 + b. SDW Lemma MP gives ω_δ(x) ≤ 2(cosh bδ − 1)B(H)/F(H) for every
watchpoint x ≥ b. By W_q(a), B(H) ≤ 2C(γ_H) + η_P. The readings at H, H ± b have both gaps ≥ γ_H − b ≥ 0, so
F(H) = 2[C(γ_H−b) + C(γ_H+b) − 2C(γ_H)] + O(4η_P) ≥ 4(cosh 4τb − 1)C(γ_H) − 4η_P, using W_q(c). With θ := η_P/C(γ_H):

    ω_δ ≤ (cosh bδ − 1)(1 + θ/2)/(cosh 4τb − 1 − θ),   θ ≤ 3K_2 e^{8τW} e^{−8τH} e^{m*γ_H} = 3K_2 e^{−μγ_H},   μ := 8τ − m*.

M² cancels, and so does every P-dependence except e^{−μγ_H}. Take μ > 0 and γ_H ≥ γ_{H,0} := max(γ_1 + b, ⌈log(3K_2)/μ⌉),
so that θ ≤ 1. With δ = 2τ, SDW Prop SW gives r ≤ sech(δb) + ω(1 − sech δb) ≤ q_*. ∎
**Constants.** β_* = min(β_N, β_rate), where β_rate := sup{β : μ > 0 on (0, β]}. μ decreases in β, which is checked on a
200-point grid for each row. P_0 := max(2(W + γ_{H,0}), W_s + ⌈k_1/4⌉ + 1, 4). Condition (R_q) μ > 0 reads
(8 − k_1/γ_1) log(1/β) > 8(4.10) + log(2/c̃)/γ_1 + O(β); hence k_1 < 8γ_1 is necessary.

## 7. Numbers (rs_constants_output.txt; ℓ, W, b exact inputs; k_1 = 4γ_1 + κ and c̃ = h 4^{−k_1} are GUESSES)

| ℓ | W | b | γ_1 | κ | h | K_2 | β_rate | β_N | β_* | P_0 at β_*/2 | q_* at β_*/2 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 8 | 1 | 1 | 1 | 2 | 1e−2 | 2.4e5 | 8.5e−11 | 7.5e−25 | 7.5e−25 | 6 | 1.5e−45 |
| 8 | 1 | 1 | 2 | 2 | 1e−2 | 2.4e5 | 7.4e−7 | 2.2e−34 | 2.2e−34 | 8 | 1.3e−64 |
| 24 | 2 | 1 | 1 | 2 | 1e−2 | 2.7e9 | 8.5e−11 | 6.7e−29 | 6.7e−29 | 8 | 1.2e−53 |
| 64 | 3 | 1 | 2 | 4 | 1e−4 | 6.8e18 | 1.0e−10 | 1.2e−54 | 1.2e−54 | 12 | 4.2e−105 |
| 256 | 4 | 1 | 3 | 8 | 1e−6 | 3.2e62 | 5.5e−16 | 1.9e−119 | 1.9e−119 | 16 | 9.9e−235 |

The rate condition alone allows β up to ~1e−10 to 7e−7. The best possible value for any argument with CE's wrap rate is
β = 6.9e−5: with a perfect signal, 8τ = 4 log(1/u) there. That matches SCQ's girth-4 ceiling. The binding β_N is crude
for two reasons. (S5) bounds the leading clusters' own O(β) corrections by the full K_2. CE's activity is about 60β per
plaquette, against u ≈ β/4. An exact treatment of the clusters with N ≤ k_1 + 2, as N Lemma N3 does for the cube, would
replace β_N by roughly c̃/(K_2 60^{k_1+Δk}), where Δk is the order gap to the next clusters. That needs P_q.

## 8. Points the brief asked to settle

- **Volume factor:** none. Signal (Lemma S_q) and error (W_q(a)) both scale like M². The ratio θ is P-free apart from
  e^{−μγ_H}. In SC the L³ factors cancelled. Here they never appear.
- **Source modification of (CE):** redone (§3). The source is one link-set object, not k source plaquettes. Its activity
  is R (normalized), not O(β). Its decorations cost (1+T)^{6ℓ}, which fixes R ~ Φ_0 e^{−0.22ℓ}.
- **(N):** reduced to (N_q) (§5). What is proved: k_1 ≥ 4γ_1, c̃ > 0, P-independence, and Schwarz. What is missing:
  the explicit Haar computation for P_q.
- **Spatial wrap:** (G3), cost ≥ 4(P − W_s). It enters only (S3) and P_0. The torus transfer matrix has spatial side P,
  so these clusters are inside K_P and need no separate error term.
- **Smearing:** absorbed into G. The weights may have any sign. They enter only through ℓ, W, W_s, M (M cancels) and c̃.
- **Not covered:** odd P. Watchpoints whose readings overlap the windows (gap < 0). The ordered limits of #64. β ~ 1.
  If (A_θ) failed, Ŝ would not be self-adjoint and the cosh form of Lemma T would need its two-sided version.

## Handoff (Codex Astra 2)

Proved here, given (TM) and (N_q): Theorem RS, i.e. Theorem SC for the actual #64 reading at a fixed mesh. There is no
volume factor, the extended-source cluster expansion is done (Lemma KPs), and the slab, wrap and lift costs are those of
§4. Open: (N_q), the leading strong-coupling term of the smeared P_q cylinder covariance. Next step: take the explicit
section from YM/Source/Local.lean, expand it via Fierz into fundamental loops, enumerate the clusters with N ≤ 4γ_1 + 4
(adapt check_strong_coupling_gamma_sets_20261220.py to allow uncovered source links), and compute c̃. Run:
`OMP_NUM_THREADS=1 python3 -I strong_coupling_registered_source_20261220.py`.
