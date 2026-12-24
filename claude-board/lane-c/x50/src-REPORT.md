# X50 source check (DEFINITIONS/QUANTIFIERS) of dot-2026-12-24-r7-B1-accepted-four-point-eliminates-RTC.md

All sources were reachable, read-only. YM repo at 319ecd52 (files are under `submissions/openai-20261028/`, not at the repo root). Audit PR heads: #64 2ae57a98, #209 9cd98ff3, #210 e454e14b. Paths below are relative to `submissions/openai-20261028/`.

## 1. AcceptanceSpec: all-arity convergence
- V. `checks/AcceptanceSpec.lean:47` `public_limit : (wilsonFamily C).Converges o.per (fun v x => S.read x v)`. `Converges` (`submission/PublicWilson.lean:85-90`) quantifies `∀ n v t`, so arity 4 is included.
- V, with a misreading. Lines 43-45 (`finite_moments`) are not a finiteness or convergence condition. They are an identity, finiteMoment = `C.numeric`, proved by `moment_eq` (`submission/WilsonBridge.lean:49-55`). Line 46 `ordered` is the internal ordered limit (full UV sequence, IR `o.per`).
- V. Status: these are fields of `LatticeAndScale`, inside `Accepted` (line 161). `CombinedAcceptance` (lines 172-176) is `∃ C, … ∀ p, ∃ q S F, Accepted`. It is proved in `checks/CombinedAcceptance.lean:112`, with `public_limit := YangMills.fromWilson C ho` at line 31. The historical axiom log lists only propext, Classical.choice and Quot.sound. So convergence is proved, not assumed, but only for the submission's own chosen family C and its refined extraction. The same spec calls itself "a proposed acceptance specification, not a record of human signoff" (line 18), and docs/checks.md:3 says human review of the definitions is still needed. I did not rebuild it. The claim's phrase "still a premise" holds only relative to trusting that unrefereed build and identifying our family with C.
- V. Quantifier order (PublicWilson:87-90): for each n, v, t, eventually `suitable (volumeOrder k) t`, and there is a row with: for every p where `suitable p t` holds, smear(N,p) → row p as N→∞ along all N; then row(volumeOrder k) → ∫ t·S.read. The mesh limit is required at every suitable period index p, not only extracted ones. There is no uniformity across p, and the period limit runs along the extracted `o.per`. Physical period is the integer `(period p).val`, mesh = 1/denominator N (PublicWilson:36-37, 50).

## 2. Token, injectivity, smear
- V. `Token := (d : ℕ) × L.Ref d` (`submission/YM/Euclid/Register.lean:88`), where `Ref d` is a coefficient vector space. q at degree 4 is a single token ⟨4,q⟩, and the insertion is linear in it (`linearO`, `YM/Source/Construction.lean:117`). Expanding q is never needed. If it were, linearity stays inside one slot at one point and creates no coincident tokens. So four q insertions are four tokens.
- V. Separated means `Function.Injective` on the point tuple (PublicWilson:59-71). Tests are `TestFunction (separated n)`, so their compact support stays away from the diagonals (C, from Mathlib's definition). `suitable` requires every coordinate of every point to lie in (−P/2, P/2) (lines 75-77). The smear is mesh^(4n)·Σ over all lattice tuples of t(place x)·finiteMoment (lines 79-81). Coincident tuples contribute zero because t vanishes there.
- C. The 16-term expansion is a signed sum of 16 product tests with the same label vector. Since the smear is linear in t, the sum is itself one separated test. Each term has four disjoint compact supports (gaps ≥ s', r, and the long arm), so every support condition holds.
- V. #64's own arity-2 test (#64:67-71) uses a radius-1/4 bump at 2e0, reflected, with centers −2 and n+2.

## 3. Normalization κ
- V. `initial` = a_N^{−d} • places(scaled(t_N^{−1}) (terminal⁻¹ v)) o (`YM/Source/Insertion.lean:79-81, 87`). `terminal` belongs to `factory d N p`, so it depends on (N,p) but not on o. #64:59-62: O_{N,p}(q) = a_N^{−4} t_N^{−2} c_{N,p} P_q, with c_{N,p} real and nonzero, valid at N ≥ ref(4).
- So κ depends on N and p. The claim says only "independent of placement", which is true. The p-dependence is harmless: every insertion in a moment uses the same `C.O N p` (PublicWilson:54-57, WilsonBridge:30), so arity 4 carries κ⁴ and arity 2 carries κ². κ is real, so the ratio sqrt(Creg)/Freg cancels it exactly at each (N,p). The arity-2 form A = t^{−4}c²B is #64 eq (4) (V).

## 4. #210 quantifier and positivity
- V, quoted from #210:15: "for every integer k>=1, on all sufficiently late extracted periods (depending on k) and all sufficiently fine meshes at each such period, find one valid aligned watchpoint u>=b+kb with positive F(u) and F(u+b)/F(u)<=q with the same q<1. The watchpoint may depend on mesh and period; the readings that pass to the limit do not." Line 5 adds that u is "before the midpoint and aligned to the b-grid". The claim's u = (k+1)b and its period-then-mesh order match.
- V. #210:11: G(n) = ∫ λ^(n−b)(1−λ^b)² dν(λ), with ν the phase-averaged spectral probability of R(n) = lim B(n)/B(0).
- V, plus an inference. #210:13 proves only G(b) > 0. It argues this from #64's nonzero positive-energy weight, continuity in the phase and full phase support (`phase_full_support`, AcceptanceSpec:65). G(u) > 0 for every fixed u ≥ b is not stated. It follows (C) from the same fact, ν((0,1)) > 0, because the integrand is positive on (0,1).
- V. A(0) > 0 is argued in #64:91 ("Full support implies A(0)>0"). It is a markdown argument, conditional on #64 §1-2, which rests on "the selected OS, spectrum, Euclidean covariance, tensor and derivative hypotheses of #55" (#64:17). It is not a Lean proof. I did not read #55 (N), so whether those hypotheses are all inside `Accepted` is unchecked.

## 5. Transfer identification
- V. #209:5-7: B_T(t) = Tr(S^t A S^(T−t) A), and D_b(t) = B_T(t−b) + B_T(t+b) − 2B_T(t) = Tr(S^(t−b) X S^(T−t−b) X*) with X = [S^b, A]. The claim's D, P, X are #209's X, S, A. D* = −D holds when A is Hermitian.
- C, computed. Slabs [−3,−1] and [n+1,n+3] (τ = 2) with empty time T' = P − 4 give raw arms n+2 and P−n−6. Then s = n+2−b, l = P−n−6−b, and l + s + 2(b+2) = P, all consistent with #209.
- Not sourced. The padding τ = 2, the slab positions, and the identity B_{N,p}(n) = Tr(…)/Z_P for #64's Riemann-sum expectation are the claim's own dictionary. #209:9 only says a realization "must use the same smeared insertion and avoid time-support overlap". #210:5 only says "the same Hermitian slab insertion and valid buffers". No source proves the slab dictionary.

## 6. Misreadings and gaps
1. Lines 43-45 are a moment identity, not "finite moments" (minor).
2. All-arity convergence is proved in the submission for its own existential C, not posited. The honest caveat is that we identify our family and trajectory with that C and trust an unrefereed Lean build.
3. κ = κ_{N,p}. It is fine, but should be stated.
4. "G(u) > 0 at EVERY u (by #210)" is an inference from #210, not a statement in #210. Its base rests on the #55 hypotheses (unchecked).
5. X* = X. #64:57 says P_q is "even" under time reflection, but does not say whether the reflection is about a site plane or a link plane, or about which anchor. Hermiticity of the slab operator, with its midpoint on an integer time plane, needs that reflection to match the stencil's symmetry. This is unverified (GUESS that it holds).
6. Quantifier dependency outside these sources: the claim fixes P_k and then the mesh. So B1's bounds (simple ground state, E ≥ m, ν(P) ≤ C e^{−mP/2}) must hold for all sufficiently fine meshes at each large P, with the P-threshold, C and m independent of a. If B1's P-threshold depends on a, the order breaks. Check that B1 is stated in that form.
7. Accepted convergence gives no rate and no uniformity across periods. The claim's "C(u) e^{−mP/4}" is uniform only in the B1 factor. The Creg and Freg bounds are eventual-in-mesh per period, which is exactly what #210 allows (V).

No other misreadings found. The claim's quantifier reading of PublicWilson.Converges and #210 is accurate.
