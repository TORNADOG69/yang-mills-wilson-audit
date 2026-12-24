# Conditional Theorem B: the registered SU(2) shear target from two open inputs (assembled from reviewed M101, M102, M104–M107)

Status labels: V proved; C argued (an identification or a step not written in full); OPEN nobody has it. This is NOT a proof of the mass
gap. It is the shortest complete conditional statement the Claude board has, with every implication written out. Reviews: m96-98/review/
REVIEW-M101.md, REVIEW-M102.md, REVIEW-M103.md; m106/REVIEW-M106.md.

## 1. The object (C, as #64/#209/#210 state it)
Lattice SU(2) Wilson action on hypercubic tori of physical side P (time period = side), registered mesh sequence a → 0 on the
asymptotic-freedom tuning. T = the positive self-adjoint transfer matrix (Lüscher 1977) on the gauge-invariant space of the spatial cubic
torus (all electric-flux sectors), H = −log T ≥ 0 after subtracting the top level, physical units. X = #64 §3's insertion: the family's local
section P_q (q = B₁₀B₂₀ + B₁₃B₂₃) smeared by the mass-one radial bump h of radius 1/4, written as one Hermitian buffered slab operator (#209,
#210). #209: the filtered contrast is D_b(t) = Tr(S^{t−b} X_b S^{T−t−b} X_b*), X_b = [S^b, X]; in X9's notation F(u) = U_l(s) =
Tr(e^{−lH} D e^{−sH} D*), D = [T^b, X], with l, s fixed physical offsets of the watchpoint u and the period.
Target (#210's sufficient hypothesis; Theorem G for this object): a q < 1 with limsup_{P→∞} limsup_{a→0} F(u + b)/F(u) ≤ q for every fixed
physical watchpoint u (mesh first at fixed period, then period → ∞; volume = period).

## 2. Inputs
(B1) Seed, uniform in the mesh (OPEN; the only gap-strength input). There are L > a₀ > 0 with z_a(⌈L/a⌉) ≤ 0.022 for every registered
      a ≤ a₀, where z_a(n) = max_i[2 log Z_a(axis i = n, others 2n) − log Z_a(all sides 2n)]. (One physical size suffices: M107. An interval
      of L, the earlier (B1′), is not needed.) Equivalently (M103, a relabelling): (UVz) the fixed-box continuum limit z(L) = lim z_a(⌈L/a⌉)
      exists (true for free fields; at L√σ ≈ 2 it carries the crossover) and (IRz′) z(L) < 0.022 (purity of the thermal state at T = 1/L on the
      side-2L torus ≥ 0.978).
(EB_δ) Source input (OPEN; X46's weakest form). For each fixed physical s there are θ ∈ (1/2, 1) and a physical δ ≤ (θ − 1/2)P/2 with
      sup_a ‖e^{−sH/2}D*e^{−δH/2}P_{≥1}‖²/V_s ≤ C_δ(P), limsup_P (1/P) log C_δ(P) < m(1 − θ), V_s := ‖e^{−sH/2}D*Ω‖² > 0.
      Implied (M102) by (EB) ‖X(1 + H)^{−k}‖ ≤ C_X V_{s₀}^{1/2} uniformly in a and P (padded insertion) plus (VF) V_s ≥ c(s)V_{s₀}.

## 3. Theorem B (V given (B1), (EB_δ), §1's identification)
With m = log(500/473)/(L + a₀) ≈ 0.0555/(L + a₀):
(i) for every registered a ≤ a₀ and every cubic spatial side ≥ 2(L + a₀), T has a simple top eigenvalue and spec(H) ∖ {0} ⊂ [m, ∞);
(ii) the target holds with q = e^{−b m} (b the physical filter step), in #210's quantifier order.

## 4. Proof
(a) Dot's seed theorem (V, M106: every step written; constants certified by interval arithmetic and exact rationals). If z(n₀) ≤ 0.022,
    n₀ ≥ 2, then for every k ≥ 1 and every slice with all sides in [2^k n₀, 2^{k+1} n₀]: simple top eigenvalue, lattice gap ≥
    log(500/473)/n₀, and ν_S(t) := Tr e^{−tH} − 1 ≤ q_D^{2^k} (q_D = 0.946) for every t ≥ 2^k n₀, ν decreasing in t. With n₀ = ⌈L/a⌉ this gives
    (i) (n₀a ≤ L + a; every cubic side ≥ 2n₀ lies in some window).
(b) Ratio bound (V, X9's S1 on the gauge-invariant space). D* = −D, D*Ω = (1 − T^b)XΩ ⊥ Ω, so D*Ω has spectral support in [m, ∞). For
    l − b ≥ l₀: U_{l−b}(s + b)/U_l(s) ≤ e^{−bm} + K(l₀, s)e^{−m(l−b−l₀)}, K = U_{l₀}(s)/V_s.
(c) K ≤ 2 + R_{l₀}(s)/V_s (V; U = V_s + V_{l₀} + R, V_{l₀} ≤ V_s for l₀ ≥ s), R the excited-to-excited block.
(d) R_{l₀}(s) ≤ ν(l₀ − δ)·C_δ(P)·V_s by (EB_δ) (X46), with l₀ = θP rounded down and l₀ − δ = m′a, m′ = ⌈N/2⌉ (N = P/a): the cube of side
    N lies in [m′, 2m′], so M106 Step 8 and M107's interpolation give d_time(m′, S) ≤ Δ(m′) ≤ 0.605 and ν(m′) ≤ e^{0.605} − 1 ≈ 0.832 (M107;
    needs P ≥ 4(L + a₀) and (θ − 1/2)P ≥ 6a).
(e) With l = P − u − 2b: F(u + b)/F(u) ≤ e^{−bm} + [2 + C_δ(P)] e^{−m((1−θ)P − u − 2b)}, uniformly in a ≤ a₀; limsup_{a→0} at fixed P, then
    P → ∞ (the growth condition on C_δ): ≤ e^{−bm}. F(u) ≥ V_s > 0. ∎

## 5. What is not used, and what remains
Not used: Ward normalization (W), composite renormalization (CR-T), Lorentz restoration, OS/LSZ, Arrow 7′ (one full positive trace form, so
phases of the limit do not enter), REG (u fixed while P → ∞), flux-sector splitting, any small-coupling expansion.
Remains: (B1) (gap-strength; certifiable today only at strong coupling, β ≲ 1.2) and (EB_δ) (a source-regularity bound). By X47/X49 (M108)
(EB_δ) follows from (SRC-K′): the smeared insertion's single-insertion generating function ζ is zero-free on a disc of radius r_a with
r_a²V_s ≥ κ > 0 uniformly in a, plus an infinite-volume analyticity bound on the interaction remainder; abelian-true (free fields satisfy it),
not gap-strength, OPEN for SU(2). Every route on the board to (B1) at the window runs into the
crossover (M96–M99). Continuum remark (C): every continuum limit that exists has OS gap ≥ m.
