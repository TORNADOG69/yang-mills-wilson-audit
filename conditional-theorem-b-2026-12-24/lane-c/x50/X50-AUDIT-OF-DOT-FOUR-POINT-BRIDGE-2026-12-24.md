# X50: adversarial audit of Dot's four-point bridge (commit 5deb0da, R7 09:02 UTC entry)
Lane C, 24 Dec 2026. Tracks: re-derivation + finite-matrix numerics (deriver/), explicit breaker models (breaker/), source and
quantifier check against YM@319ecd52 and PRs #64 (2ae57a98), #209 (9cd98ff3), #210 (e454e14b) (src/). Then a blind review (review/).
Labels: V proved, C computed and re-checked, N numerics only / attack failed, GUESS.

## Verdict
HOLDS as a conditional reduction, in #210's quantifier order. The inequality chain is exact (V). No counterexample satisfies the
hypotheses (N, ~7000 random models + lattice + free massive scalar + rare sectors + X46 family). It removes (EB_δ) and any
zero-free source bound from the route to #210's sufficient hypothesis. It does NOT give Theorem B's (ii) as written
(sup over all a ≤ a₀ at a late period); it gives limsup_P limsup_a, which is exactly what #210:15 asks for.

## 1. The exact finite inequality (V, C)
At every (P, a) with simple vacuum, excited spectrum ≥ m on Q, positive transfer P_t = e^{-tH}, D = [P_b, X], s' = s + b,
l' = l − b, δ = P/2 − s' − 2d ≥ r > 0, A = D P_{s'} D* ≥ 0, F = U_l(s), Z_P = Tr P_P = 1 + ν(P):

  U_{l'}(s')/F ≤ e^{−bm} + sqrt(Creg·ν(P)) / (sqrt(Z_P)·Freg),  Creg = κ⁴ Tr(P_{2δ−r} A P_r A)/Z_P,  Freg = κ² F/Z_P.

Steps re-derived independently (all V; numerics max identity error 2e−14, no inequality violated):
- U_{l'}(s') − V_{s'} is the whole left-excited block ‖P_{s'/2}D*P_{l'/2}Q‖²_HS (the (n≥1, j=0) column plus R); nothing dropped.
- D_00 = 0 needs only P_bΩ = Ω; so V_{s+b} ≤ e^{−bm}V_s ≤ e^{−bm}F.
- Schatten 4/4 Hölder with l' − δ = P/2 exactly, second factor Tr(P_P Q) = ν(P); first factor Tr(P_δ A P_δ A).
- f(t) = Tr(P_{2δ−t} A P_t A) = Σ e^{−(2δ−t)E_i − tE_j}|A_ij|² is convex and symmetric about δ (|A_ij| = |A_ji|): f(δ) ≤ f(r), any r ∈ [0, 2δ].
- Total time 2δ + 2s' + 4d = P exactly; long arm 2δ − r is a whole number of mesh steps; half-step δ only in spectral calculus.
- 16 terms: edge gaps across each arm L, L+b, L+2b (L = s' or r); minimum min(s', r) > 0; centre gaps + τ (Dot's 2 + s', 2 + r).
- κ and Z_P bookkeeping exact; Z_P ≥ 1.
Extra hypotheses the algebra uses that Dot leaves implicit: a POSITIVE transfer matrix (fractional powers, ν ≥ 0; true for the
Wilson action, convention match with the accepted family not re-checked: GUESS→C); X* = X is not needed for the inequality, only
to write all 16 terms as q insertions rather than reflected ones (checked with non-Hermitian X on the lattice, C).

## 2. What the conclusion actually needs (V): three ordered conditions
  (a) limsup_P limsup_a ν(P, a) = 0;  (b) limsup_P limsup_a Creg < ∞;  (c) liminf_P liminf_a Freg > 0.
Then ∀ε ∃P₀ ∀ extracted P ≥ P₀ ∃a₀(P) ∀a ≤ a₀(P): ratio ≤ e^{−bm} + ε, i.e. limsup_P limsup_a ratio ≤ e^{−bm}. Only bounds are
used, not convergence; the gap m must hold at each (P, a) used.

## 3. Where each condition comes from
(a) is NOT implied by a mesh-uniform gap alone. Counterexample S1 (C; breaker/t3_swamp.py, reproduced by the blind reviewer; swamped values from the block code plus the analytic limit e^{−b·0.3}, the dense N = 300 check is outside the swamped regime): a⁻³ copies of a two-level sector {1, 1.3}, gap
exactly 1 at every a, normalized two- and four-point functions converge in the stated order (Freg → 0.0498, Creg → 0.00136), yet
ratio → e^{−0.3} = 0.741 > e^{−bm} = 0.368; only limsup_a ν = ∞ fails. A fixed-physical-time trace bound in volume P³ grows like
e^{cP³} (free field, C). What is needed is the box-aspect bound. Main's B1 supplies exactly that: Theorem B §4(a),(d) (M106 Step 8–9,
M107) give ν(⌈N/2⌉a) < 0.832 on the cube of side N = P/a, uniformly in a ≤ a₀, for P ≥ 4(L + a₀), and the gap then gives
ν(P) ≤ 0.832 e^{−m(P/2 − a)} (V given B1). So Dot's "ν(P) ≤ Ce^{−mP/2} by B1" is right, but only through the box-aspect form; Dot's
one-line hypothesis list should say so.
(b) Each of the 16 terms is a fixed separated arity-4 test of the single token ⟨4, q⟩ (YM/Euclid/Register.lean:88; Ref d is a vector
space, so q is one token and no coincident tokens arise; separated = injective tuples, tests vanish near diagonals). The signed sum is
one test by linearity. PublicWilson.Converges (submission/PublicWilson.lean:85–90) quantifies ∀ n v t: eventually suitable along the
extracted periods, full mesh limit at every suitable period, then extracted-period limit (V, read). Convergence of each term gives (b). Suitability (V): the cluster sits in a fixed time window, so its coordinates lie in (−P/2, P/2) for all late P; each term is a product of disjoint bumps on the separated set and only the empty wrap grows.
NOTE (C): the 16 terms cancel heavily (Σ|terms|/Ccluster up to 1.6e11 in toys), so any term-by-term numeric budget would fail; only
term-wise limits are used, which is legitimate.
Status of the premise: public_limit (checks/AcceptanceSpec.lean:47) is PROVED for the submission's own existential family C
(checks/CombinedAcceptance.lean:111, public_limit := fromWilson C ho at line 31; axiom log standard; not rebuilt by us). Line 18 calls
the spec "proposed… not a record of human signoff". So (b) is extra unless the identification holds; it inherits (i) trust in an unrefereed
Lean build and (ii) identification of the registered #64 family with that C. Dot's text misreads lines 43–45 (a moment identity
proved by moment_eq, not a finiteness condition). For our family all-arity convergence is still a premise through the identification, so
Dot's caution there is right. CAVEAT (V, Source/Construction.lean:38): in the Lean family the coupling is β(N, p) = C.path.β N p N, so it
depends on the period as well as the mesh; B1 must hold on C's own trajectory, uniformly over every (N, p) with mesh ≤ a₀ (cf. Dot's
09:11 same-row/cofinal B1, audited by Lane D as D34). #210 itself uses only arity-2 moments.
(c) A(0) > 0 is argued in #64:91 (markdown, on #55's hypotheses; #55 not re-read). #210 proves G(b) > 0 (#210:11, G(n) =
∫ λ^{n−b}(1−λ^b)² dν); G(u) > 0 at each fixed u follows by the same compact-positive-support argument (C, inference, not stated in #210).
κ = t_N^{−2}c_{N,p} depends on (N, p) (Insertion.lean:79–81, 87; #64:59–62), not on placement; same κ per insertion at arity 2 and 4,
real, so it cancels in sqrt(Creg)/Freg (V). Dot omits the p-dependence; harmless.

## 4. Quantifier order (V)
#210:15 verbatim: "for every integer k>=1, on all sufficiently late extracted periods (depending on k) and all sufficiently fine meshes
at each such period, find one valid aligned watchpoint u>=b+kb … F(u+b)/F(u)<=q with the same q<1." u = (k+1)b fits. §2's ε–P₀–a₀(P)
statement is exactly this. Theorem B (ii)'s "limsup_P sup_{a≤a₀}" is stronger and is NOT delivered: accepted convergence gives no
mesh rate, and model S4 (N = a·e^{(m+1)P}, C) has the ordered limit e^{−bm} but 0.741 at any fixed a as P → ∞ (that model breaks
B1's uniform trace bound, so it is only a warning that the sup form needs uniform-in-a control of Creg/Freg, which nothing supplies).
RECOMMENDATION to main: keep Theorem B (it stays valid and is stronger under (EB_δ)) and ADD a Theorem B′ in #210's order
(limsup_P limsup_a) with hypotheses B1 on the family's own (N, p) trajectory (box-aspect ν bound + gap) + accepted arity-4 convergence
(via the identification) + #64/#210 positivity, and no (EB_δ). B′ is enough for #210's sufficient hypothesis.

## 5. Attacks (all fail; each killed by one named hypothesis)
- X46 family X + λY, YΩ = 0 (my X46 remark). λ = 1/a at fixed P: fixed-P two-point diverges unless [H,Y] = 0 (then invisible to D).
  λ(P) = e^{mP/2}, mesh independent: Freg → 0.155 > 0, ν → 0, but Creg → ∞ and ratio → 0.396 > e^{−bm} (C). So the arity-4 hypothesis
  is genuinely load-bearing and not implied by two-point data. λ = e^{mP/4}: everything holds, ratio → e^{−bm} (N).
- Rare sectors (Dot's six-state model, a four-state variant, ε to 1e−4, P to 80): chain holds, Creg → vacuum value (N).
- Volume growth: P³ copies of a level, and a free massive scalar on a side-P torus (up to 7e5 modes, exact Wick sums): Creg(P) →
  κ⁴⟨Ω, A P_r A Ω⟩ (4.18431e−7, matches independent calculation), ratio 0.1745 < e^{−bm} (C).
- Freg → 0 trap (XΩ ~ e^{−P/4}, excited ~ e^{P/4}): ratio → 0.396, violates (c) only.

## 6. Answer to the queue question: arity-4 convergence versus (SRC-K′)
They are different kinds of statement and neither implies the other formally: (SRC-K′) is a mesh-uniform analytic bound (zero-free
disc of radius r_a, W ≤ e^{2nK}) with no limits; accepted convergence is a limit statement with no rates. The bridge needs only the
bound (b), i.e. a limsup. So for #210:
- Given the YM submission's proved all-arity convergence and the identification of our family with its C, the zero-free bound is
  needed for NOTHING on the #210 route (V as a dependency statement; conditional on B1, the identification including the β(N, p)
  point, the slab dictionary (C) and #55 (unread)). The Lean construction's analyticity in β (YM/Extension/UV/Bare.lean:59) is
  finite-volume (entire finite integral) and harmless.
- It is still useful for two things only: (1) an independent route to (b) that does not rely on the unrefereed Lean build or the
  family identification (GUESS that (SRC-K′) with κ_s(K) = inf_a r_a²V_s > 0 bounds Creg/Freg²; to be proved in X51); (2) the
  stronger uniform-in-a form of Theorem B (ii), which #210 does not need. It is not needed for existence or nontriviality of the
  limit: (c) comes from #64/#210 positivity, not from analyticity.
So X51 is done in that form: does (SRC-K′) imply (b), and is r_a²V_s bounded below at order g²?

## 7. Fixes for Dot's text (none change the conclusion)
1. Hypothesis summary must include the box-aspect trace bound (B1's ν(⌈N/2⌉a) < 0.832 form), not just "gap"; S1 shows why.
2. AcceptanceSpec 43–45 is moment_eq, not finite moments; all-arity convergence is proved for the existential C, not assumed.
3. κ depends on (N, p); cancels.
4. "G(u) > 0 at every u" is an inference from #210's G(b) argument plus #64 §1–2 on #55's hypotheses.
5. State positivity of the transfer matrix; X* = X only needed for the 16-term rewrite (GUESS that #64's time-even P_q gives X* = X
   with the slab midpoint convention; unverified which plane/anchor #64:57 means).
6. The slab dictionary (τ = 2 padding, slab positions, lattice expectation = Tr(…)/Z_P) is Dot's own construction; #209/#210 only ask
   for the same smeared insertion with buffers.

## Review
Blind adversarial reviewer (review/REVIEW.md, own 3000-model script, S1 and S4 rerun, Lean citations read): ACCEPT WITH FIXES, no
mathematical error; all eight fixes applied above.
