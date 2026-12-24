# X55: the actual slab dictionary for Theorem B′ (Lane C detail detective, 24 Dec 2026)

Read-only. YM paths are relative to submissions/openai-20261028/ at 319ecd52. Audit branches pr64, pr209, pr210 (and pr55) were read with `git show`.
Labels: V = read verbatim, C = checked by my own derivation, GUESS, UNREACHABLE.

## 1. Placement and symmetry of P_q
- (V) Local.lean:112: `places c o U := C.evaluate c (expandAt o U)`. Path.lean:224-225: `expandAt b U e = U (wrap n e.1 + b, e.2)`. So the anchor is the site o, and the offsets are the fixed finite `stencil : Finset Cover` (Local:104). The stencil does not depend on N or p (Local:10-11, "Fix one stencil and section per d, independent of the tori"; it is a field of Family, Construction:28).
- (V) Sound.stable (Local:142): `C.stencil.image s.act = C.stencil`, with `Signed.act` linear and fixing 0 (Space/Index.lean:62-63). placed_signed (Local:154-157) and Family.rotated (Construction:88-89) say `O (F.act s.ortho x) (affine s b o) U = O x o (pull s b U)` for every b, where affine s b x = s.act x + b (Path:145).
- (C) The time mirror fixes the anchor only when b₀ = 2o₀, which is a reflection through o's own site plane. When b₀ is odd you get a link-plane reflection, and it moves the anchor to b − o. So the "even about its anchor" in #64:57 means the site plane. #64 states time-evenness and coordinate-1 oddness (§3, markdown). They follow from (3), q = B₁₀·B₂₀ + B₁₃·B₂₃, under the O(4) label action (C), but they are not a Lean statement.
- (V) The mesh is 1/D_N with D_N odd (Scale:55, 99). Physical site coordinates are a·valMinAbs (PublicWilson:51-52). So an integer physical time c lies on the site plane c·D_N. Half-integers lie on link planes.
- (C) Write X_c = κ Σ_o h(x_o − c) P_q(o). Here h is the smooth radial bump of mass one supported in radius 1/4 (#55:108, V). Reflect in c's plane, with b₀ = 2c/a ∈ ℤ, using rotated, h radial and F.act(θ)q = q. This gives X_c∘pull = X_c exactly, provided the bump stays inside the cell. **Offset: zero.** Exact evenness only needs 2c/a ∈ ℤ.
- (C) Hermiticity. P_q is real: Sound.ordinary_real (Local:146), Family.reality (Construction:74), and c_{N,p} real by realForm (Insertion:113) with star q = q. The Wilson weight is real and reflection-invariant (law_pull, Wilson/Symmetry:93, V for the global law; the slab-local invariance is C). Haar is inversion-invariant. So the slab kernel K_X(U′,U) is real and symmetric under swapping the endpoints, which gives X* = X. As X50 found, this only matters for writing the 16 terms as q insertions.

## 2. Time extent
(C) Let R₀ = max over x in the stencil of |x₀|. It is a fixed integer, but not explicit, because the section is chosen existentially (X54). LocalOn needs both endpoints of a link in the footprint (Path "Agrees", Local:114, 128). So X_c depends only on links whose sites have times in [c − 1/4 − R₀a, c + 1/4 + R₀a]. This lies strictly inside (c − 1, c + 1) once R₀a < 3/4 and N ≥ ref 4. Then the insertion uses no spatial link on either boundary plane. The boundaries c ± 1 are integers, hence site planes (V). Makes.places (Construction:50-51) rules out wrapping. The threshold depends only on N, which is compatible with #210's per-period mesh quantifier.

## 3. Transfer, trace formula, and #209
- UNREACHABLE in Lean: the repo has no lattice Wilson transfer matrix. Cells/Chess.lean:8 is "conditional … on seam reflection positive", and the RP in Euclid/Words.lean:123 is for the continuum.
- Literature (standard; I am confident of these): Lüscher, CMP 54 (1977) 283, gives a self-adjoint, strictly positive transfer matrix for the Wilson action. Osterwalder–Seiler, Ann. Phys. 110 (1978) 440, gives reflection positivity. Both hold for β ≥ 0. Here the action is exp(−β Σ(1 − Re tr/N_c)) with β = C.beta N p (PublicWilson:25-33; AcceptanceSpec:38-42, V). β > 0 comes from X54 (History band), which I did not re-read.
- (C) The dictionary. T_raw(U′,U) = e^{−S_sp(U′)/2} ∫ temporal-links e^{−S_tm} e^{−S_sp(U)/2}. The marked slab kernel is built the same way: it has τ/a steps, the interior planes carry full weight, it uses the raw mark, and it is gauge-invariant at both ends (insertion invariance is V, Construction:104). Fubini then gives E[∏X_k] = Tr(T_raw^{n₁}X₁^raw…)/Tr T_raw^{L}, with L = P/a (AcceptanceSpec:50, V). The half-weights pair up to full weights at each glued plane. Dividing by λ₀^{L} turns this into normalized T and X_k = X_k^raw/λ₀^{τ/a}, as long as Σn_k + Σ(τ/a) = L. This is exact. Since T = P_G T P_G, the trace over the full L² equals the trace over the gauge-invariant subspace.
- (V) #209 assumes the identity and does not prove it. pr209:5: "Let S be a positive self-adjoint transfer normalized to norm one, A a self-adjoint insertion, B_T(t) = Tr(S^t A S^(T-t) A) … D_b(t) = B_T(t-b) + B_T(t+b) - 2 B_T(t) … D_b(t) = Tr(S^(t-b) X S^(T-t-b) X*), X = [S^b,A]" (for b ≤ t ≤ T − b, "whenever the traces exist"). pr209:9: "A lattice realization must use the same smeared insertion and avoid time-support overlap". pr210:5 likewise assumes "the same Hermitian slab insertion and valid buffers".
- (C) The arithmetic checks. Centres −2 and n+2 give slabs [−3,−1] and [n+1,n+3], with arms n+2 and P−n−6. Then l + s + 2d = P with d = b + 2. The cluster total is 2δ + 2s′ + 4d = P, and every arm is an integer physical length. In all 16 terms the four marks sit in disjoint slabs with centres more than 2 apart, so the product of bumps is a valid SeparatedTest and is suitable for large P.

## 4. One κ per insertion
(V) WilsonBridge:30 sets the insertion to C.seen. LatticeFamily:26 has seen = C.O N p t.2 y. Construction:42 has O = cylinder. Insertion:77-79, 87 has cylinder = a^{-d}·places(F.scaled t_N^{-1}(terminal.symm v)) o. All of these are independent of arity and placement (translation, Construction:71). finiteMoment (PublicWilson:54-57) is ∫∏ insertion, and smear has weight a^{4n} (:79-81). (C) The form κ = t_N^{-2}c_{N,p} rests on markdown in #64:59: q is a terminal eigenvector and has grade (4,2). scaled is diagonal t^{grade.2} (Labels/Reference:58-59, V). So an arity-r smear equals κ^r times the bare smear, with a^{4r} cancelling a^{-4r}.

Normalization caution: the task's X = Σa⁴hO(q) already contains κ, but Dot's Creg = κ⁴Ccluster/Z_P treats X as bare. Each convention is consistent on its own. Don't count κ twice.

## 5. Lemma (X55)
Hypotheses:
- (H1) C.Makes, N ≥ ref 4, β = C.beta N p > 0.
- (H2) P = period p, integer, 4 | P. a = 1/D_N.
- (H3) Centres c_k are integer physical times, with 1/4 + R₀a < 3/4 margin as in §2. The slabs [c_k − 1, c_k + 1] are pairwise disjoint and contained in one cell window of length < P.
- (H4) F.act(θ₀)q = q, terminal.symm q = c_{N,p}q with c_{N,p} real, and q has grade (4,2). These are the markdown steps from #64.

Statement: E_{N,p}[∏_k X_{c_k}] = Tr(T^{n₁}X₁T^{n₂}X₂…T^{n_r}X_r)/Tr T^{P/a}, where n_k a are the gaps between consecutive slabs (the last one wraps around). T is Lüscher's normalized transfer matrix, and X_k = κ·(marked slab kernel)/λ₀^{2/a}. Each X_k is Hermitian. The left side equals the registered arity-r smear of q with test ∏h(x_k − c_k).

Status: proved by derivation (C). The Lean-sourced pieces are V. The transfer matrix and its positivity are standard but not formalized (UNREACHABLE in the repo). (H4) is markdown checked against formula (3) only. Still unchecked: an explicit R₀, the label-action sign conventions in Labels/Action.lean, and slab-local reflection invariance beyond law_pull. B1 and accepted all-arity convergence stay premises. Not huge.
