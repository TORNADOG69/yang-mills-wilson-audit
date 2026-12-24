# M101 DRAFT: Conditional Theorem B (one coherent statement, full proof given its two hypotheses)

Labels: V proved here; DOT Dot's theorem (core steps V in M60; rational majorants rechecked in floating point, N); C argued.

## Setting (as X9 identifies the registered object; V there)
Lattice SU(2) Wilson action on hypercubic tori Λ_{a,P} of physical side P (N = P/a sites per side, time period N), registered mesh sequence
a → 0 with β(a) on the asymptotic-freedom tuning. T = T_{a,P} is the (positive, self-adjoint, trace class) transfer matrix on the spatial
cubic torus of side N, normalized so that H = −log T ≥ 0 with H Ω = 0 for the top eigenvector Ω (full Hilbert space, all electric sectors).
The registered source A is the Hermitian clover T₁₂ slab (zero momentum, center neutral), b the filter step (fixed physical b·a = b_ph),
D = [T^b, A]. #210's filtered reading is the positive trace form
    F_{a,P}(t) = U_{N−t−b}(t − b),   U_l(s) = Tr(e^{−lH} D e^{−sH} D*)        (X9 §0, V).
For u in physical units write F_{a,P}(u) for t = u/a. Target (Theorem G for this object): there is q < 1 such that for every fixed physical u
with u > b_ph,
    limsup_{P→∞} limsup_{a→0} F_{a,P}(u + b_ph)/F_{a,P}(u) ≤ q
(mesh first at fixed period, then period → ∞; volume = period since the torus is hypercubic). Because the statement bounds ratios at every
finite (a, P), it holds for every subsequential limit of any normalization of F (no extraction and no existence of limits is needed); its
NONTRIVIALITY (a nonzero limit of a normalized F) is a separate question (Σ1′), not needed for its truth.

## Hypotheses
(B1) Seed uniform in the mesh (M97 Σ2′). There are L > 0 and a₀ > 0 such that for every registered a ≤ a₀, with n₀ = ⌈L/a⌉ ≥ 2,
     z_a(n₀) = max_i [2 log Z_a(axis i = n₀, others 2n₀) − log Z_a(all sides 2n₀)] ≤ 0.022.
(B2) Period-uniform (RTC). There is θ ∈ (0, 1) such that for every fixed physical s > 0,
     C(s) := sup over registered a ≤ a₀ and P ≥ P₀ of R_{θP}(s)/V_s < ∞,
     where V_s = ⟨Ω, D e^{−sH} D* Ω⟩ and R_l(s) = Σ_{n, j ≥ 1} e^{−lE_n − sE_j}|⟨n|D|j⟩|² (excited-to-excited terms on the full space). X9's (RTC)
     is the fixed-P form (l₀ fixed); at fixed l₀ the ratio grows like the spatial volume P³ (thermal states), so the P → ∞ limit needs the
     arm l₀ = θP to grow with the period. Physically R_{θP}/V_s ~ P³e^{−mθP} → 0; for the bare clover source it is OPEN (M100).

## Theorem B (V given (B1), (B2) and DOT)
Under (B1) and (B2), the target holds with q = exp(−b_ph·m), m = log(500/473)/(L + a₀) ≥ 0.0555/(L + a₀). Moreover, for every registered
a ≤ a₀ and every cubic spatial side ≥ 2L, the transfer matrix has a simple top eigenvalue and spec(H) ∖ {0} ⊂ [m, ∞).

## Proof
Step 1 (gap, DOT). Dot's theorem (§3 and §7 of his note) applies to the Wilson theory at each a: Z(t, S) = Tr T_S^t with T_S positive,
self-adjoint and trace class in every direction (Osterwalder–Seiler; hypercubic symmetry). With z_a(n₀) ≤ e = 0.022 it gives, on every
common-window slice, in particular every cubic slice of side M ≥ 2n₀, (λ₁/λ₀)^{n₀} ≤ q_D := 473/500 and d < log 2, so λ₀ is simple and the
lattice gap is ≥ log(500/473)/n₀. In physical units n₀a ≤ L + a, so the gap is ≥ m. A cubic spatial side P ≥ 2(L + a₀) gives N = P/a ≥ 2n₀.
Step 2 (X9's ratio bound on the full space, V). D*Ω = (1 − T^b)A*Ω (A Hermitian), so ⟨Ω, D*Ω⟩ = 0 and the spectral measure of D*Ω lives on
[m, ∞). Write l = N − t − b and s = t − b (physical: l_ph = P − u − b_ph, s_ph = u − b_ph > 0). X9's Lemma S1 (V; its proof uses only
V_{s+b} ≤ e^{−bΔ}V_s, X_n(s+b) ≤ X_n(s), e^{−(l−b)E_n} ≤ e^{−Δ(l−b−l₀)}e^{−l₀E_n} for E_n ≥ Δ, and U_l(s) ≥ V_s) gives, with Δ = m on the full
space, for every l₀ with l − b ≥ l₀:
    F(u + b_ph)/F(u) = U_{l−b}(s + b)/U_l(s) ≤ e^{−b m} + K(l₀, s) e^{−m(l − b − l₀)},   K(l₀, s) = U_{l₀}(s)/V_s.
(The numerator's n = 0 term is V_{s+b}; the remaining terms are bounded termwise as in S1.)
Step 3 (K is bounded, V given (B2)). U_{l₀}(s) = V_s + V_{l₀} + R_{l₀}(s) (X9 S3; the n = 0 and j = 0 terms overlap only at D_{00} = 0).
Since D* = −D (A, T Hermitian), |⟨n|D|Ω⟩| = |⟨Ω|D|n⟩|, so V_{l₀} = Σ_n e^{−l₀E_n}|⟨Ω|D|n⟩|² ≤ e^{−m(l₀ − s)}V_s ≤ V_s for l₀ ≥ s. Hence
K(l₀, s) ≤ 2 + R_{l₀}(s)/V_s. Take l₀ = θP (physical); for P ≥ s/θ this gives K ≤ 2 + C(s), uniformly in a ≤ a₀ and P ≥ P₀.
Step 4 (limits). Fix u > b_ph, so s = u − b_ph is fixed. For P ≥ max(P₀, 2(L + a₀), s/θ) with (1 − θ)P > u + 2b_ph, and every a ≤ a₀,
Steps 2–3 give F(u + b)/F(u) ≤ e^{−b_ph m} + (2 + C(s)) e^{−m((1−θ)P − u − 2b_ph)}. The bound is uniform in a, so it survives limsup_{a→0} at
fixed P; then limsup_{P→∞} gives ≤ e^{−b_ph m} = q. ∎
Remarks. (i) No (W), (CR-T), Lorentz restoration or OS/LSZ input is used: the theorem bounds the registered ratio; the converse arrow (target ⇒
physical neutral gap) is not needed because the gap is a hypothesis-level output of (B1). (ii) No flux-sector split (M100a), no thermal-trace
bound (Dot's ν) and no Arrow 7′ input are used: the registered object is one full positive trace form. If the target is instead a
character-selected component, X22/M85/M90 apply. (iii) REG (Δ_sel < 2m) is not needed: u is fixed while P → ∞. (iv) (B1) is gap-strength
(class (b), M97); (B2) is X9's (RTC), for which no proof route exists for the bare clover source (M100: the operator-norm route fails).
(v) The continuum transfer gap (period → ∞ at fixed a, then a → 0, C as in M97 step 2) also follows from (B1) alone, up to OS reconstruction.

## What this is and is not
It is the shortest complete, fully written conditional statement on the board: two hypotheses, one gap-strength finite-box family (B1) and
one source condition (B2), with every step proved or cited (DOT). It is NOT a proof of the mass gap: (B1) is the cutoff-uniform gap in
finite-box thermal form, certifiable today only at strong coupling, and (B2) is open for the actual registered source.
