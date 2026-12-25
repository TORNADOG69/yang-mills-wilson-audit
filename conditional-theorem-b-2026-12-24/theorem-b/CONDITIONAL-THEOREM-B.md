# Conditional Theorems B, B′ and B″: the registered SU(2) shear target from open inputs (assembled from reviewed M101, M102, M104–M108; audits M110, B37, X50, B45 applied)

Status labels: V proved; C argued (an identification or a step not written in full); OPEN nobody has it. This is NOT a proof of the mass
gap (§6). It is the shortest complete conditional statement the Claude board has, with every implication written out. Reviews (on the board branch, not in this PR): [m96-98/review/](https://github.com/TORNADOG69/yang-mills-wilson-audit/tree/research/claude-board-20261223/claude-board/m96-98/review)
REVIEW-M101.md, REVIEW-M102.md, REVIEW-M103.md; m106/REVIEW-M106.md, REVIEW-M107.md; cold end-to-end audit theorem-b/AUDIT-M110.md (HOLD WITH
FIXES, nothing refuted, all fixes applied); Lane B's independent audit lane-b/B37 (4 fixes applied); Lane C's audit of Dot's four-point bridge
lane-c/x50 (ACCEPT WITH FIXES, gives §3′); Lane B's pre-PR read lane-b/B45 (13 fixes applied); Theorem B″ from Lane C's X51/X53 with review theorem-b/REVIEW-X51-H4.md. Previous versions (on the board branch, [claude-board/theorem-b/](https://github.com/TORNADOG69/yang-mills-wilson-audit/tree/research/claude-board-20261223/claude-board/theorem-b)): CONDITIONAL-THEOREM-B.pre-M110.md,
.pre-B37.md, .pre-X50.md, .pre-B45.md.

## 1. The object (C, as #64/#209/#210 state it)
Lattice SU(2) Wilson action on hypercubic tori of physical side P (time period = spatial side), registered mesh sequence a → 0 on the
asymptotic-freedom tuning. T = the positive self-adjoint trace-class transfer matrix (Lüscher 1977) on the gauge-invariant space of the
spatial cubic torus (Z = Tr(P_G T^t), all electric-flux sectors kept), H = −a⁻¹ log(T/λ₀) ≥ 0, physical units. X = #64 §3's insertion: the
family's local section P_q (q = B₁₀B₂₀ + B₁₃B₂₃) smeared by the mass-one radial bump h of radius 1/4, written as one Hermitian buffered thick
slab operator (#209, #210). #209: the filtered contrast is D_b(t) = Tr(S^{t−b} X_b S^{T−t−b} X_b*), X_b = [S^b, X]. In X9's notation
F(u) = U_l(s) = Tr(e^{−lH} D e^{−sH} D*), D = [T^b, X], with s = u − b and l = P − u − b − c₀, where c₀ ≥ 0 is the fixed physical time
thickness carried by the two thick slabs (c₀ = 0 in X9's thin convention; a padding X → T^εXT^ε only changes c₀). U_l(s) = U_s(l) because
D* = −D. Integrality (C, part of the identification): P/a, b/a, u/a ∈ ℕ along the registered sequence (P ranges over #64's "suitable" periods),
and l₀ = θP is rounded down to the lattice; the lattice stencil of h·P_q is time-reflection covariant about the slab centre,
with the bump centre aligned to it (this is what makes X Hermitian and gives D* = −D, U_l(s) = U_s(l), |D_{n0}| = |D_{0n}|) [B37 fix 3]. The torus is hypercubic: spatial side = time period = P (C; used in §4(d)).
Target, #210's hypothesis (#210 line 15): a q < 1 such that for every k ≥ 1 there is P_k and, for every extracted period P ≥ P_k, an a₁(P, k) > 0
with F(u) > 0 and F(u + b)/F(u) ≤ q at the aligned watchpoint u = (k+1)b (b > 0 physical, b/a ∈ ℕ) for every registered a ≤ a₁(P, k) with
P/a ∈ ℕ (mesh first at fixed period, then period → ∞; volume = period). The uniform form (a₁ = a₀ for all late P) is stronger; Theorem B(ii)
gives the uniform form, Theorem B′ gives #210's form. (θ ∈ (1/2, 1) is defined in §2.)

## 2. Inputs
(B1) Seed, uniform in the mesh (OPEN; the only gap-strength input). There are L > a₀ > 0 with z_a(⌈L/a⌉) ≤ 0.022 for every registered
     a ≤ a₀, where z_a(n) = max_i[2 log Z_a(axis i = n, others 2n) − log Z_a(all sides 2n)]. (One physical size suffices: M107.)
     Implied by (M103, a relabelling, not a reduction): (UVz) the fixed-box continuum limit z(L) = lim_a z_a(⌈L/a⌉) exists along the registered
     sequence (true for free fields; at L√σ ≈ 2 it carries the crossover) and (IRz′) z(L) < 0.022 (purity e^{−z} of the thermal state at T = 1/L
     on the side-2L torus > e^{−0.022} ≈ 0.978, hence vacuum weight p₀ > 0.978). Conversely, given (UVz), (B1) ⇔ (IRz′) up to strictness.
(EB_δ) Source input (OPEN; X46's form). V_s := ‖e^{−sH/2}D*Ω‖² > 0 at every (a, P), and for each fixed physical s there are θ = θ(s) ∈ (1/2, 1)
     and δ = δ(s, P) ∈ (0, (θ − 1/2)P/2] (a fixed δ is allowed) with
         C_δ(P) := sup_{a ≤ a₀} ‖e^{−sH/2}D*e^{−δH/2}P_{≥1}‖²/V_s < ∞ and C_δ(P)e^{−m(1−θ)P} → 0 as P → ∞
     (P_{≥1} = 1 − |Ω⟩⟨Ω|, defined by (i); C_δ is nonincreasing in δ; the sup over a ≤ a₀ is needed as stated, since (ii) and §1 take the sup over a ≤ a₀ independent of P and a
     limsup in a would not control the finitely many coarser meshes as P grows [B37 fix 2]). A convenient sufficient form is
     limsup_P (1/P) log C_δ(P) < m(1 − θ). Implied (M102) by (EB), stated modulo the commutant [B37 fix 1]: C_X := sup_{a,P} inf_f ‖(X′ − f(H))(1 + H)^{−k}‖/V_{s₀}^{1/2} < ∞
     (padded X′ = T^εXT^ε; f ranges over bounded functions of H). D = [T^b, X] is blind to X → X − f(H), so centring and padding are automatic
     in (EB_δ); without the inf over f, (EB) fails for an unsubtracted composite (‖X′(1 + H)^{−k}‖ ≥ |c_a| ~ a^{−2}).
     The implication also needs (VF) V_s ≥ c(s)V_{s₀}; together they give C_δ ≤ 4C_X²c_k(δ)/c(s). (EB_δ) refers to (B1)'s m and P_{≥1}, so the two are stated together; neither
     is used under another name.

## 3. Theorem B (V given (B1), (EB_δ), §1's identification)
With m = log(500/473)/(L + a₀) ≈ 0.0555/(L + a₀):
(i) for every registered a ≤ a₀ and every cubic spatial side ≥ 2(L + a₀), T has a simple top eigenvalue and spec(H) ∖ {0} ⊂ [m, ∞) on the
    whole gauge-invariant space;
(ii) for every fixed physical u ≥ 2b in bℕ: limsup_{P→∞} sup_{a ≤ a₀} F(u + b)/F(u) ≤ e^{−bm}; hence #210's sufficient hypothesis holds with
    every q ∈ (e^{−bm}, 1), in the uniform form (watchpoint u_k = (k+1)b, period late depending on k, all registered a ≤ a₀ at every late
    period), which implies #210's order. Through #210 and #64 (their hypotheses, not ours) this gives a selected gap ≥ sup_q (−log q)/(2b) = m/2.


## 3′. Theorem B′: #210's order, without (EB_δ) (V given its inputs; the bridge is Dot's, research/dot-ir-r7-20261223 commit 5deb0da; audited by Lane C X50, ACCEPT WITH FIXES; inputs sourced by X54–X56; cold read X57 and B52 applied)
Notation for §3′–§3″: P_t := e^{−tH} (t physical time; not the period P), Q := P_{≥1}, ν(P) := Tr(Q e^{−PH}) = Z_P − 1, d = b + τ (τ the
padding of each thick slab, physical), s′ = s + b = u, l′ = P − s′ − 2d (this matches §1's l − b when c₀ = 2τ), η := P/2 − s′ − 2d (not
(EB_δ)'s δ), A = D P_{s′} D* ≥ 0, Ccl(r) := Tr(P_{2η−r} A P_r A), Creg := Ccl/Z_P, Freg := F/Z_P (κ factors cancel, X50).
Preliminary bound used in B′ and B″ (V): §4(d) gives ν(m′a) < 0.832 with m′ = ⌈N/2⌉, N = P/a, for P ≥ 4(L + a₀); by (i),
ν(P) ≤ e^{−m(P − m′a)} ν(m′a) and P − m′a ≥ P/2 − a/2, so ν(P) ≤ 0.832 e^{−m(P/2 − a₀/2)} uniformly in a ≤ a₀, and Z_P ≤ 1.832.
Inputs. (B1_ev) for every late extracted period P, the seed z_a(⌈L/a⌉) ≤ 0.022 holds for all registered a ≤ a₁(P) ≤ a₀, along each (N, p)
row that Accepted allows (in the Lean spec β = β(N, p) is existential: β(N, p, 0) = β̄, band [β̂/2, 2β̂], one-loop Running with ε log(1/a)
slack; B52: the eventual form is well posed, the physical scale is pinned along the extraction (C); the form uniform over all rows is
undecided). (B1_ev) is implied by (B1) on each row, so this only weakens the hypothesis; a₀ stays in m and in P ≥ 4(L + a₀). (A4)
separated arity-four convergence at FIXED separations in the stated order: V by X54, a field of Accepted (public_limit, all arities;
AcceptanceSpec lines 47, 161), which #55/#64/#210 already assume, so it is part of the target's own hypothesis and needs no
identification with the Lean witness. (P) positivity in the ordered sense: for each fixed aligned u, liminf over late extracted P of
liminf_a Freg > 0 (not along a joint or diagonal (N, p) sequence, not uniformly in u; A(0) > 0 as defined at #64 line 91, G(u) > 0 by
#210's argument; #64 §§1–2's markdown steps re-derived in X56, which need continuous O(4) covariance, an Accepted field; C). (S3) the slab
dictionary: the registered arity-r smear equals Tr(T^{n₁}X₁⋯T^{n_r}X_r)/Tr T^{P/a} with thick slabs of padding τ, one normalization per
insertion, and X* = X since the mesh 1/D_N has D_N odd and P_q is even about its anchor's site plane (Lemma X55, C on standard
Lüscher/Osterwalder–Seiler transfer facts; #209 assumes this identity).
Choice of r: r is a FIXED aligned value independent of P (r ∈ bℕ, e.g. r = 2b), and P ≥ max(4(L + a₀), 2(u + 2d) + r + a₀) (strict margin a₀: at P = 2(u + 2d) + r the long arm is 0, the two insertions touch and (A4)
does not apply; Lane B's B64). This is load-
bearing: (A4) controls only fixed-separation limits, so Creg is bounded by (A4) for fixed r, not for r ~ η.
Conclusion: for every fixed aligned u, along each row that (B1_ev) covers, with m = log(500/473)/(L + a₀):
limsup_P limsup_a F(u + b)/F(u) ≤ e^{−bm}; hence #210's sufficient hypothesis holds in #210's own quantifier order (late extracted periods,
then sufficiently fine meshes at each) for every q ∈ (e^{−bm}, 1).
Proof (V, X50 §1–2). At each (P, a): ratio ≤ e^{−bm} + sqrt(Creg ν(P))/(sqrt(Z_P) Freg), by Cauchy–Schwarz in Hilbert–Schmidt norm
(Hölder 2/4/4) Tr(Q P_{l′} A) ≤ ν(P)^{1/2} Tr(P_η A P_η A)^{1/2}, then the convex symmetric arm bound Tr(P_η A P_η A) ≤ Ccl(r) (log-convex and
symmetric about η), total time P, positive transfer; Ccl(r) is a signed sum of 16 separated arity-four terms. The preliminary bound gives
ν(P) → 0 exponentially (a mesh-uniform gap alone does NOT give this, X50 counterexample S1); Creg stays bounded by (A4) at fixed r; Freg is
bounded below by (P). ∎
Difference from Theorem B: B′ drops (EB_δ) but gives only limsup_P limsup_a, not (ii)'s limsup_P sup_{a ≤ a₀} (X50 §4); its arity-four input
is an Accepted field (X54) rather than an estimate. The arity-four input is load-bearing (X50: X + λY with λ = e^{mP/2} keeps Freg > 0 but
Creg → ∞, ratio 0.396). A zero-free source bound is not needed on this route (X50, X51; V as a dependency statement).

## 3″. Theorem B″: the uniform form with a four-point source bound in place of (EB_δ) (V given its inputs; Lane C X51 corollary, X53; fresh review theorem-b/REVIEW-X51-H4.md and cold read X57, fixes applied)
Inputs: (B1) exactly as in §2 (on the registered family, coupling depending on a only); and (H4) for the fixed aligned u, with r chosen by
a fixed lattice rule in (0, η] (e.g. the lattice value nearest below η, the weakest admissible choice since Ccl(r) decreases on (0, η]; here
r ≈ η is fine because (H4) is a direct sup bound): V_s(a, P) > 0 for all registered a ≤ a₀ and P ≥ P₀, and
Λ₄ := sup_{a ≤ a₀, P ≥ P₀} Ccl/(Z_P V_s²) < ∞, V_s from the same X, P over registered periods with P/a ∈ ℕ and P ≥ P₀ ≥ max(4(L + a₀),
2(s′ + 2d) + 2a₀).
Conclusion: limsup_P sup_{a ≤ a₀} F(u + b)/F(u) ≤ e^{−bm}, the uniform form of (ii), with no (EB_δ), no zero-free bound and no Lean premise.
Proof (V). X50's exact inequality gives ratio ≤ e^{−bm} + sqrt(Ccl ν(P))/F; F ≥ V_s (vacuum row, HΩ = 0) and Ccl ≤ Λ₄ Z_P V_s² give
ratio ≤ e^{−bm} + sqrt(Λ₄ Z_P ν(P)); the preliminary bound of §3′ (uniform in a ≤ a₀) finishes it. ∎
Status of (H4): an alternative source input; no implication either way with (EB_δ) is known ((EB_δ) allows subexponential growth of C_δ,
(H4) does not; the weaker (H4′) sup_a Ccl/(Z_P V_s²) = o(e^{m(P/2 − a₀/2)}) also suffices). It is weaker than (SRC-K′)(exponential tilt) +
(Σ1′_B) (X51). It is contact-blind (X53: for centred quadratic insertions Ccl is a polynomial in off-diagonal covariance blocks only) and
holds for smeared free Maxwell given standard lattice kernel facts and inf_{a,P} V_s > 0 on the P³ torus (joint sup argued, C); it is not
gap-strength (Maxwell is gapless). X50's X + λY with λ = e^{mP/2} satisfies B1 and violates (H4), so (H4) is genuinely load-bearing.
OPEN for SU(2).

## 4. Proof
(a) Dot's seed theorem (V, M106: every step written; constants certified by interval arithmetic and exact rationals; D30 independent second
    proof). If z(n₀) ≤ 0.022, n₀ ≥ 2, then for every k ≥ 1 and every slice with all sides in [2^k n₀, 2^{k+1} n₀]: simple top eigenvalue,
    lattice gap ≥ log(500/473)/n₀, ν_S(t) := Tr e^{−tH} − 1 ≤ q_D^{2^k} (q_D = 0.946) for every t ≥ 2^k n₀, ν decreasing in t. With
    n₀ = ⌈L/a⌉ (n₀a < L + a ≤ L + a₀; every cubic lattice side ≥ 2(L + a₀)/a > 2n₀ lies in a window with k ≥ 1) this gives (i).
(b) Ratio bound (V, X9's S1 on the gauge-invariant space). D* = −D, D*Ω = (1 − T^b)XΩ ⊥ Ω (X Hermitian), so D*Ω has spectral support in [m, ∞).
    For the denominator arm l and any l₀ with l − b ≥ l₀: U_{l−b}(s + b)/U_l(s) ≤ e^{−bm} + K(l₀, s)e^{−m(l−b−l₀)}, K = U_{l₀}(s)/V_s
    (K − 1 also works).
(c) K ≤ 2 + R_{l₀}(s)/V_s (V; U = V_s + V_{l₀} + R with overlap only at D₀₀ = 0, |D_{n0}| = |D_{0n}|, V_{l₀} ≤ e^{−m(l₀−s)}V_s ≤ V_s for
    l₀ ≥ s), R the excited-to-excited block.
(d) R_{l₀}(s) ≤ ν(l₀ − δ)·C_δ(P)·V_s by (EB_δ) (X46: R ≤ Σ_{n≥1} e^{−(l₀−δ)E_n}‖e^{−sH/2}D*e^{−δH/2}|n⟩‖²). With l₀ = θP rounded down,
    N = P/a and m′ = ⌈N/2⌉: l₀ − δ ≥ P/2 + (θ − 1/2)P/2 − a ≥ m′a once (θ − 1/2)P ≥ 6a (3a suffices), and ν is decreasing, so
    ν(l₀ − δ) ≤ ν(m′a). The cube of side N lies in [m′, 2m′] and m′ ≥ 2n₀ (P ≥ 4(L + a₀)), so M106 Step 8 and M107's interpolation (k ≥ 1;
    bound decreasing in k) give d_time(m′, S) ≤ Δ(m′) ≤ 0.6052, and Step 9 (only p₀ ≥ purity is used) gives ν(m′) ≤ e^{0.6052} − 1 < 0.832.
(e) With s = u − b, l = P − u − b − c₀ (so l − b = P − u − 2b − c₀) and P ≥ P₁(u) := max(4(L + a₀), s/θ, (u + 2b + c₀)/(1 − θ), 6a₀/(θ − 1/2)):
    for every registered a ≤ a₀ with P/a ∈ ℕ, F(u + b)/F(u) ≤ e^{−bm} + [2 + C_δ(P)]e^{−m((1−θ)P − u − 2b − c₀)}. By (EB_δ) the second term → 0
    as P → ∞, uniformly in a. Hence limsup_P sup_{a ≤ a₀} F(u+b)/F(u) ≤ e^{−bm}, and for every q ∈ (e^{−bm}, 1) the finite inequality ≤ q holds
    for all P ≥ P_q(u) and all a ≤ a₀. F(u) ≥ V_s > 0. The watchpoint u_k = (k+1)b ≤ (1 − θ)P − 2b − c₀ lies before the midpoint. ∎
(Checks: the cold audit's 3,999 random positive transfers for D* = −D and steps (b)–(d), 0 failures; constants re-derived by hand.)

## 5. What is used and what remains
A weaker form of (B1) (M113 §3, V, reviewed): the aspect-4 seed z^(4)_a(⌈L/a⌉) ≤ 0.1835 (axis n, others 4n) also closes, gives gap ≥ 0.0743/n₀
on cubic sides ≥ 4n₀, and is implied by Dot's 0.022 seed; writing it into (i) (sides ≥ 4(L + a₀), P ≥ 8(L + a₀)) is C plumbing, not done here.
Not used in the proof of (i)–(ii): Ward normalization (W), composite renormalization (CR-T) (ratios are normalization-free), Lorentz
restoration, OS/LSZ, Arrow 7′ (one full positive trace form, so phases of the limit do not enter), REG (not needed because u stays fixed while
P → ∞), flux-sector splitting, any small-coupling expansion, any infinite-volume or continuum limit (Theorem B; Theorem B′ uses (A4) and (P)). Two of these return elsewhere: (CR-T) sits
inside the open source input (via (SRC-K′)(i)), and turning (ii) into a gap through #210 uses #64's and #55's hypotheses (existence of the
ordered mesh-then-period limits, the selected OS theory, #64's (1)), which this theorem does not supply.
Used: Lüscher's positive transfer on the gauge-invariant space and OS reflection positivity (external, standard); Hermiticity of X, the thick-
slab representation, the hypercubic torus and integrality (C, §1).
Remains: (B1) (gap-strength; z_a(n₀) ≤ 0.022 can today be certified only at individual strong couplings (β ≲ 1.2, M96–M99); (B1) needs it at
one physical size for every registered a ≤ a₀, i.e. for all β ≥ β(a₀), which no available method gives) and (EB_δ). By X47/X49 (M108) (EB_δ)
follows from (SRC-K′): the smeared insertion's single-insertion generating function ζ is zero-free on a disc of radius r_a with r_a²V_s ≥ κ > 0
uniformly in a, plus an infinite-volume analyticity bound on the interaction remainder; abelian-true (the massive free field's (EB) is V, B36; free Maxwell's
is V, B38, also at the g = 0 point of SU(2) on the colour-singlet space; the (SRC-K′) Gaussian sketch is X47) [B37 fix 4], not gap-strength, OPEN for SU(2). Every route on the board to (B1) at the window runs into the
crossover (M96–M99, M111, M112). Audited (Lane C, X50, ACCEPT WITH FIXES): Dot's four-point trace bridge (research/dot-ir-r7-20261223, 5deb0da) gives Theorem B′ (§3′), so
(EB_δ) is not needed for #210's hypothesis in #210's order; it is still needed for Theorem B's uniform form.
Continuum remark (C): any subsequential continuum limit of normalized gauge-invariant Schwinger functions that exists, taken with the time
extent sent to infinity first at fixed a and spatial side ≥ 2(L + a₀) (or with (EB_δ)-type thermal control for the observables used), has
clustering rate ≥ m in that box, uniformly in the box; existence and nontriviality of such limits are not supplied. Through #210/#64 (their
hypotheses) the registered-shear route itself gives m/2, not m.

## 6. What this theorem does not give (applies to Theorems B, B′ and B″ alike)
- Not a proof of any input: Theorem B's (B1), (EB_δ); Theorem B″'s (B1), (H4); Theorem B′'s (B1_ev) on each Accepted row, (A4) (an Accepted field, assumed by the target itself), (P), (S3). (B1) is gap-strength. On its own it already implies conclusion (i), a uniform-in-a spectral gap on every
  spatial torus of side ≥ 2(L + a₀). The reverse needs more (finite-volume spectral and density-of-states control, M103). (EB_δ) is an open
  source-regularity bound. Neither is known for SU(2)
  on any registered sequence a → 0, and every route on the board to (B1) runs into the β ≈ 1 crossover.
- Fixed-coupling seeds are not (B1) (added Dec 25). Dot's fixed-β finite-volume seeds (audited at β = 1/2 in draft PR #322, with the
  infinite-volume step) are lattice theorems at one coupling. Every known bridge from such a seed to (B1) is an F/z comparison of the exact
  block marginal with a certified reference at the block scale, and none is supplied (board M143, M149; certificate scope M144, M145).
- Not the existence of a continuum theory. Theorems B and B″ construct and assume no continuum limit of any Schwinger function (at fixed period, in
  infinite volume, or along a subsequence); (ii) is a statement about finite-(a, P) ratios only. Theorem B′ assumes the ordered mesh-then-period
  limits (A4) and the positivity (P), and constructs none.
- Not a scale setting. B′'s rows are the Accepted family's existential (N, p) trajectories; that the physical scale is pinned along the
  extraction is argued (B52, C), and whether (B1) can hold uniformly over all rows is undecided.
- Not the OS (or Wightman) axioms, OS reconstruction, a continuum Hilbert space or a continuum Hamiltonian.
- Not uniqueness. Nothing about uniqueness of the continuum limit (independence of the registered sequence, the extraction or the phase), or
  of the infinite-volume vacuum. Simplicity of the top eigenvalue is proved only at each finite (a, P).
- Not Euclidean rotation or Lorentz invariance, and not their restoration in the limit.
- Not a mass gap in the Clay sense. That requires a constructed quantum Yang–Mills theory on ℝ⁴ satisfying the axioms, with a positive gap. Even
  granting both inputs, turning (ii) into a gap goes through #210 and #64. Those use their own hypotheses (#55's accepted family; existence of
  the ordered mesh-then-period limits on extracted periods; the selected OS, spectrum, covariance, tensor and derivative hypotheses; #64's
  (1)), and they give a selected gap ≥ m/2 for that theory only.
- Not a physical value. m = log(500/473)/(L + a₀) ≈ 0.0555/(L + a₀) is a lower bound in the registered units. It is far below any expected
  glueball mass, and nothing here estimates the true gap.
- Not the converse. Neither a gap, nor the target, nor #210's hypothesis is shown to imply (B1) or (EB_δ) (X48: the converse needs more than
  (F3-single)).
- Not other sources. The conclusion is for #64's smeared P_q only: its fixed local section, the mass-one radial bump of radius 1/4, one Hermitian
  thick slab. Other insertions, polynomials, smearings, renormalized composites, the retired zero-momentum clover slab and non-Hermitian
  insertions each need their own (EB_δ).
- Not other geometries or actions. It does not cover non-hypercubic tori (spatial side ≠ period), twisted boxes, non-periodic boundary
  conditions, other gauge groups, or actions without a positive transfer matrix. It also does not cover raw (unfiltered) finite-period
  ratios: #209's counterexample shows that a good filtered ratio does not certify a raw one.
- Not a constant better than e^{−bm}. #210's hypothesis is met for every q ∈ (e^{−bm}, 1), not for q = e^{−bm} itself.
