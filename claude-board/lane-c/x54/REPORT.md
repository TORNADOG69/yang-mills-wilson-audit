# X54 detail check: definitions and quantifiers behind #64/#55/#210 (24 Dec 2026)

Read-only. YM at 319ecd52, paths relative to `submissions/openai-20261028/`. Audit heads: #55 25277d9, #64 2ae57a9, #209 9cd98ff, #210 e454e14. Labels: V verbatim, C inferred, GUESS, UNREACHABLE.

## 1. Identification
- V. #55:15 "Fix one family and witnesses as in the pinned acceptance specification. This is an implication from the following interfaces". #64:57 "Fix the same accepted family and extraction as in #55." So the family is arbitrary, subject to `Accepted hg F` (AcceptanceSpec:160). It is not tied to the `∃ C` of CombinedAcceptance (line 174).
- V. Convergence is part of the spec: `public_limit : (wilsonFamily C).Converges o.per …` (AcceptanceSpec:47), a field of `LatticeAndScale`, which is a field of `Accepted` (line 161). It is also derivable for any C that has an `Ordered` witness: `fromWilson` (WilsonBridge:62-66) and CombinedAcceptance:31. So all-arity separated convergence holds for any accepted family, along its own `o.per` with o = p.refine q, where q is existential.
- V. The lattice law is literally Wilson at C.beta N p on C.side N p (AcceptanceSpec:38-42; WilsonBridge:25). The insertion P_q uses the same C's `localSection 4` and `factory 4 N p` (Construction.lean:42). Nothing is left to identify on the source side.
- V/C, the real residue. In the proved witness, C = `(constructionRun …).choose.family` (ConstructionRun.lean:30-31). Its section is `localSection G := (learns G).builds.choose` (Next/FOUNDATIONS/Primary.lean:101), and it is not explicit. The trajectory is `Issue.trail T` (FullVolume/Cross.lean:53). P_q is therefore a fixed polynomial whose coefficients are unknown. Only `Sound` gives its properties: invariance, reality and signed covariance (Source/Local.lean:140-157). Source/Local.lean defines the `SectionData` type, not the section itself. C: B1, and any estimate on P_q, has to be proved for every family allowed by `Accepted`/`Makes`, because the chosen witness cannot be computed with. The remaining "identification" is a uniformity requirement on B1, not a missing lemma.

## 2. Trajectory
- V. `beta N p := C.path.β N p N` (Construction.lean:38) = `(rep N p N).beta` (RG/History.lean:211). The constraints come from `Makes.wilson : Selected` (History:233-239):
  - `reaches`: β N p 0 = bar > 0, the same for every p. Accepted's common_coupling (AcceptanceSpec:51) repeats this.
  - `band`: β N p m ∈ [hatBeta m/2, 2 hatBeta m].
  - `steps`: |Δβ − slopeConstant·log block_m| ≤ drift, where drift is only required to be ≥ 0 (History:60, 225-226).
  - `running`: for every ε, eventually in m, for all N ≥ m and all p, |β N p m − hatBeta m| ≤ ε·scale m.
  - Definitions: hatBeta m = bar + slopeConstant·log(1/a_m) (History:79; Lattice/Scale.lean:115), slopeConstant = 11C/(24π²) > 0 (Gauge/Colors:184), blocks are odd and ≥ 3 (Scale:30-31).
  - Accepted's calibrated_reset (AcceptanceSpec:58-59) allows each step's increment to differ from a p-independent alpha N m by up to 1.
- V. History:30-33: "do not infer any usual beta-function claim beyond `Running`". Construction.lean:13-14: "no claim such a trajectory exists yet". AcceptanceSpec:19: "intrinsic scale setting … not clauses".
- C. So β(N,p) = slopeConstant·log(1/a_N)·(1+o(1)), uniformly in p. That is one-loop asymptotic freedom at leading order only. Monotonicity in N is not stated. Dependence on p is allowed, up to o(log 1/a_N), and that error may be unbounded. The trajectory is existential, chosen by Classical.choose.
- GUESS, and it matters for B1. An o(log) error in β allows the dynamical scale ratio Λ·a_N to drift by a_N^{o(1)}. Nothing in the clauses pins a gap m measured in the schedule's units, so B1 must be proved on this unpinned sequence.

## 3. #55's hypotheses (#55:15-19, §5)
All are fields of `Spec.Final` or `Accepted`. They are proved in Lean only for the constructed F (unrefereed, not rebuilt by us).
- Selected phase and character: `Selection.atPoint/ensemble` (Phase/Mixture:127-135). V, field.
- Euclidean hierarchy: Certificate.states. Rotations, differentiation: sym, calculus, coordinates (Mixture:136-148; Spec/Closed:36-45). V, fields.
- Unique heat ground: Certificate.heat : UniqueHeat (Mixture:35, 148). V. This is vacuum uniqueness, not a gap (C).
- J = F.sector.energy, conserved and tensorial: Locals.conserved/spin/charges (Closed:43-45). V. I did not check "real, symmetric" or the compact shell law (Euclid/Stress.lean): UNREACHABLE in this budget.
- Translation Ward identity: AcceptanceSpec:84-108, proved at CombinedAcceptance:52-56. V.
- Dense words: OperatorContent.dense_words, proved at :64. V.
- Blank slab = e^{-sH}, bounded slab operators, composition: Spread.place/blank/concatenate (OS/Slabs:101-123). V. Unitary transverse translation: not located (C).
- Width-uniform cap bound: `AllCopy`, field `cap` in Laws (Slabs:111, 154). Supplied through Certificate.lengths/goes. V.
- Spectral calculus with E ≥ |p|: Almanac (∃ L in SourceConclusions) plus Wightman `spectral/forward/unique` (Nonperturbative/Headlines:14). V. Extending it to all word vectors is a markdown step (#55:19).
- Phase full support and phase average: AcceptanceSpec:65-67, proved at CombinedAcceptance:42-44. V.
- Markdown only, in #55: continuity of the smeared moments in the character (#55:135), the main theorem m11/2 ≤ m (§§2-4), and the radial multiplier e^{-E}∫b e^{-Es+ip·x} ≥ e^{-E} > 0 on the cone. The multiplier proof (#55:143-149) uses even moments ∝ (E²−|p|²)^k ≥ 0. I checked it and it is sound (C).
- Gap strength or circularity: none found (C). Every hypothesis is structural and also holds in massless theories. #55:11 names m11 > 0 as the missing input. #55:85 avoids clustering explicitly.

## 4. What #64/#209/#210 add for A(0) > 0 and G(u) > 0
- #64:37 uses Accepted's LeadingTrace/OS clauses: a nonzero short-distance trace correlation (AcceptanceSpec:131-136, proved at CombinedAcceptance:70-89). It combines this with UniqueHeat to get positive-energy weight. This goes beyond #55's list, but it is inside Accepted (V).
- #64 §1, the stability lemma G_M(A) ⇒ G_M(B), is markdown (#64:19-33). It uses differentiability of the separated Gram kernel.
- #64 §2, SU(2) invariant theory (eigenspace = ℂq), is markdown. It uses raw lifts and signed covariance of the quotient map (C).
- Lattice side, all V: terminal commutes with the signed group (`hb.orients`, Construction:95), reality (`realForm`, :82), `placed_signed` (Local:154).
- Evenness about the anchor matching θ: GUESS, same as X52.
- #210:13 gets G(b) > 0 from ν((0,1)) > 0 plus phase continuity. G(u) > 0 at fixed u follows the same way (C). Nothing new is used.
- #209's finite-period transfer (S positive self-adjoint, A Hermitian) is the slab dictionary. It is not in YM Lean (C). It is used only for #210's sufficient hypothesis, not for the limiting positivity.

## One line
The source side needs no identification: every accepted family converges and carries #55's interfaces, and none of those interfaces is gap-strength. What is left is that B1 must hold for an existential trajectory constrained only by leading-order `Running`, plus the markdown-only steps of #55 §§2-5 and #64 §§1-2. Not huge.
