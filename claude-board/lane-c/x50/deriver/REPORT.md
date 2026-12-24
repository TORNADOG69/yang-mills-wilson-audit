# DERIVER report: X50 "four-point bridge" (Dot R7, 2026-12-24)

Verdict: the algebra holds. Every identity is exact and every inequality is valid in the abstract transfer setting. I found no mistake in the chain. What is conditional is the inputs: B1 (gap plus trace bound, uniform in a), positivity of the Wilson transfer matrix, the slab dictionary, accepted arity-4 convergence, and Freg > 0 from #210. I derived everything myself before reading the companion audit. My conclusions match it, and items 2, 4c and 4d below add to it.

Labels: V = proved, C = also checked numerically, N = numerics only, GUESS.

## 1. Line-by-line derivation (eigenbasis of H, E_0 = 0, E_i ≥ m for i ≥ 1)

(a) U_l(s) = Σ_ij e^{−lE_i − sE_j} |D_ij|² ≥ 0. Also V_s = ⟨Ω, D P_s D* Ω⟩ = Σ_j e^{−sE_j} |D_0j|², which is exactly the i = 0 row. And ||P_{s'/2} D* P_{l'/2} Q||²_HS = Σ_{i≥1} e^{−l'E_i} (D P_{s'} D*)_ii = Σ_{i≥1, all j}. So U_{l'}(s') − V_{s'} equals the whole i ≥ 1 block: the (i≥1, j=0) column plus Σ_{i,j≥1}. Nothing is dropped. **V, C.**

(b) D_00 = ⟨Ω|P_b X − X P_b|Ω⟩ = X_00 − X_00 = 0. This needs only P_bΩ = Ω, not Hermiticity of X. So D*Ω ⊥ Ω, and V_{s+b} = Σ_{j≥1} e^{−(s+b)E_j}|D_0j|² ≤ e^{−bm} V_s. V_s ≤ U_l(s) because V_s is one nonnegative row of U. **V, C.**

(c) l' = l − b = P − s' − 2d, δ = P/2 − s' − 2d, so l' − δ = P/2 exactly. With Q commuting with P_t, Z W = P_{s'/2} D* P_{δ/2} P_{P/4} Q = the HS operator in (a). Hölder (1/2 = 1/4 + 1/4) gives ||ZW||_2 ≤ ||Z||_4 ||W||_4. W*W = P_{P/2}Q, so Tr(W*W)² = Tr(P_P Q) = ν(P). Z*Z = P_{δ/2} A P_{δ/2}, so Tr(Z*Z)² = Tr(P_δ A P_δ A) = Cbal. A = (P_{s'/2}D*)*(P_{s'/2}D*) is Hermitian and ≥ 0. Requires δ ≥ 0. **V, C.**

(d) f(t) = Σ_ij e^{−2δE_i} e^{t(E_i − E_j)} |A_ij|². Each term is a nonnegative exponential in t, so f is convex. Swapping i and j uses |A_ij| = |A_ji| (A Hermitian) and gives f(2δ − t) = f(t). So the minimum is at δ, and f(δ) ≤ f(r) for every r in [0, 2δ]. Equality holds at r = δ. **V, C.**

(e) Time of Tr(P_{2δ−r} D P_{s'} D* P_r D P_{s'} D*) = (2δ − r) + r + 2s' + 4d = P exactly. (Tr(Z*Z)² also has time P.) The long arm 2δ − r = P − 2s' − 4d − r is an integer number of mesh steps when P, s, b, τ, r are aligned. Only the spectral factors P_{δ/2}, P_{s'/2}, P_{P/4} are fractional. **V, C.**

(f) D = P_bX − XP_b and D* = XP_b − P_bX. The four D factors are each "X late" or "X early", which gives 16 terms with signs ±1 and an overall even sign. Place slots of length d with X occupying the first or last τ. The edge gap between consecutive X slabs across an arm of length L is L, L+b or L+2b. The arms are s', r, s', 2δ−r. So the minimal edge gap is min(s', r, 2δ−r) = min(s', r) for r ≤ δ. Center gaps add τ: at least τ + s' and τ + r, which is 2 + s' and 2 + r for τ = 2, matching the claim. The edge gaps around the circle sum to P − 4τ. **V, C** (16-term sum = Ccluster to 8e-16 relative to Σ|terms|).

(g) sqrt(Ccluster ν)/F = sqrt(Creg Z_P ν/κ⁴)/(Freg Z_P/κ²) = sqrt(Creg ν)/(sqrt(Z_P) Freg). This needs κ real and nonzero. Z_P = 1 + Σ_{i≥1} e^{−PE_i} ≥ 1, so dropping sqrt(Z_P) is a valid weakening. Combined with (a) and (b): U_{l'}(s')/U_l(s) ≤ e^{−bm} + sqrt(Creg ν)/Freg. **V, C.**

## 2. Numerics (check.py, lattice_check.py, out_*.txt)

Setup: 3000 random models, dimension 6–40, random gap m, b, τ, s, real P (fractional δ). r values: 1e-6·δ, 0.01·δ, random, δ, above δ, 2δ. Plus a lattice run: a = 1/N, integer steps, P/a sometimes odd (half-step δ), Hermitian and non-Hermitian X.

Results in the eigenbasis: largest identity error 2e-14 relative; largest "should be ≤ 0" quantity 0 (f(δ) − f(r) at r = δ). The ratio bound holds in all runs, with worst (ratio − bound)/bound = −0.015 (spectral) and −0.038 (lattice). In a random basis, ZW = M is off by 1e-7 relative, because entries near 1e-15 are lost to roundoff. That is conditioning, not a failure. **C.**

Finding: the 16 signed terms cancel heavily. Σ|terms|/Ccluster reached 1.6e11 in the toy models, because the raw ⟨XX⟩⟨XX⟩-type pieces are O(1) while D removes them. This is logically harmless: each term only has to converge, and the limit of the sum is the sum of the limits. But only exact per-term limits work. Any estimate of the terms one by one, or a per-term error budget, would lose to the cancellation. **N** (scale); **V** (harmlessness).

## 3. Quantifiers

Assume:
- for each late P: F(P,a) → F(P), Ccluster(P,a)/Z_P → C(P) < ∞ (through the term limits);
- F_reg(P) → c > 0 and C_reg(P) → C_∞ < ∞;
- for all P ≥ P_B and all a ≤ a_B(P): gap ≥ m and ν(P,a) ≤ C e^{−mP/2}.

Then for every ε > 0 there is P₀ such that for every extracted P ≥ P₀ there is a₀(P) with U_{l'}(s')/U_l(s) ≤ e^{−bm} + ε for all mesh a ≤ a₀(P). To get it, pick P₀ with Freg(P) ≥ c/2, Creg(P) ≤ 2C_∞ + 1, δ ≥ r, and 2 sqrt((2C_∞+1) C) e^{−mP/4}/c < ε/2. Then pick a₀(P) from the fixed-P mesh limits. This is equivalent to limsup_P limsup_a ratio ≤ e^{−bm}. **V.**

Extra needs:
- (i) Freg(P,a) > 0 at each late P for fine a. This follows from the ordered limit c > 0 but is needed explicitly.
- (ii) The gap m must hold at each (P,a) used, not only in the limit. With a gap m(P,a) you get e^{−b·liminf m}.
- (iii) The ν bound must be uniform in a at each fixed P. Only a mesh threshold that depends on P is needed.
- (iv) δ ≥ r and the cluster length 2s' + r + 4d must fit in the cell. Both hold eventually.

It does not give a mesh threshold uniform in P. The claim says the same.

## 4. Steps that are not exact or need more

a. **Positive transfer matrix.** Fractional powers (δ/2, s'/2, P/4) and the convexity step need T = e^{−aH} ≥ 0. Hermitian alone is not enough: with negative eigenvalues ν can be negative and the sqrt fails. The Wilson action does have a strictly positive transfer matrix (standard; Lüscher, Osterwalder–Seiler), so this is fine for the Wilson case but should be stated. **V** (the need) / GUESS (that the accepted convention is exactly the standard Wilson T).

b. **Hermiticity.** A is Hermitian for any X. X* = X is used only to write D* with X rather than X*. For non-Hermitian X the inequality still holds (lattice check), and the terms just contain reflected insertions X*. **V, C.**

c. **ν(P) → 0 needs more than a gap.** The spatial volume P³ grows with P. ν(P) ≤ e^{−mP/2}(Tr P_{P/2} − 1) is exact, but you then need Tr P_{P/2} − 1 bounded on growing volume, uniformly in a. That is a density-of-states or free-energy bound. A gap with multiplicity growing like e^{cP³} would break it. The claim folds this into the B1 seed, so it must really be part of B1. **V** (gap alone is not enough); GUESS (free-field estimate ν ~ P^{3/2}e^{−mP}, so fine for a massive theory).

d. **Vacuum and gap per (P,a).** The vacuum must be simple and the gap ≥ m at each late P on the growing torus, with H, Ω and X all depending on P.

e. **Not checkable here.** Freg → A(0)G(u) > 0 (#210/#64), the exact slab dictionary with a single κ per insertion across arities, and PublicWilson accepted arity-4 convergence for these 16 tests. These are premises, not derived.

f. **r small.** The inequality holds down to r = 0, but r = 0 is a coincident four-point function, which is not an accepted test. r > 0 is required for the acceptance invocation only, not for the algebra.

No error found in the algebra. The weak points are the inputs in 4a, 4c and 4e.
