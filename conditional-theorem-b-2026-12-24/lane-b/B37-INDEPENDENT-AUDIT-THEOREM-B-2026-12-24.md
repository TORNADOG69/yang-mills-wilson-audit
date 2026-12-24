# B37: independent audit of theorem-b/CONDITIONAL-THEOREM-B.md (post-M110 version), written before reading AUDIT-M110.md (Lane B, Dec 24)

Verdict: HOLDS WITH FIXES. Nothing is refuted. Four fixes, two of them substantive for how the source input is stated. The theorem is
honestly scoped: §6 is accurate, and (B1) is correctly the only gap-strength input. Labels V, C.

## 1. Does (B1) at one physical size plus the source input suffice? Yes (V, given M106/M107 as reviewed).
- §4(a): every cubic lattice side N ≥ 2(L + a₀)/a > 2n₀ lies in some window [2^k n₀, 2^{k+1} n₀] with k ≥ 1, because these windows cover
  [2n₀, ∞). n₀ = ⌈L/a⌉ ≥ 2 because a < L. So (i) follows from Dot's theorem with ONE seed size per a. ✓
- §4(b)–(c): re-derived.
  - D*Ω = (1 − T^b)XΩ ⊥ Ω.
  - U_l(s) = V_s + V_l + R_l(s), with overlap only at D₀₀ = 0.
  - The S1 ratio bound.
  - K ≤ 2 + R/V_s, using |D_{n0}| = |D_{0n}|. This needs D* = −D, i.e. X Hermitian (see Fix 3).
- §4(d): R_{l₀}(s) = Σ_{n,j≥1} e^{−l₀E_n − sE_j}|⟨n|D|j⟩|² ≤ Σ_{n≥1} e^{−(l₀−δ)E_n}‖e^{−sH/2}D*e^{−δH/2}|n⟩‖² ≤ ν(l₀ − δ)C_δ(P)V_s. ✓
  The placement (l₀ − δ ≥ m′a, side N ∈ [m′, 2m′], m′ ≥ 2n₀ for P ≥ 4(L + a₀)) follows the reviewed M106 Step 8 / M107 interpolation, which
  is not re-derived here.
- §4(e): the quantifiers and P₁(u) check, and the second term → 0 by (EB_δ). ✓

## 2. Does B36's centring and padding condition appear? It is AUTOMATIC in (EB_δ). It is MISSING in the (EB) route.
- In (EB_δ): D = [T^b, X] is unchanged under X → X − f(H) for any function f of H, because [T^b, f(H)] = 0. So any vacuum constant of the
  insertion, in thick-slab form c·T^{w+2ε}, drops out. Centring is automatic.
- e^{−sH/2}D*e^{−δH/2} = ±e^{−sH/2}(T^bX − XT^b)e^{−δH/2}. In each term X is damped on BOTH sides, by (s + b, δ) or (s, b + δ), all physical
  and > 0. Padding is automatic.
- In M102's (EB), ‖X′(1 + H)^{−k}‖ ≤ C_X V_{s₀}^{1/2}: padding is there (X′ = T^εXT^ε), but CENTRING IS NOT. For a composite with an
  unsubtracted vacuum value c_a, ‖X′(1 + H)^{−k}‖ ≥ |c_a| while V_{s₀} ignores c_a. For a quadratic composite c_a ~ a^{−2}, so (EB) fails for a
  reason that has nothing to do with the source (B36, free field, V).
- **Fix 1 (substantive).** State (EB) modulo the commutant of H:
  C_X := sup_{a,P} inf_f ‖(X′ − f(H))(1 + H)^{−k}‖/V_{s₀}^{1/2}.
  M102's implication (EB) ⇒ (EB_δ) is unchanged: (e^{−bE_n} − T^b)(X − f(H))|n⟩ = (e^{−bE_n} − T^b)X|n⟩.
- For #64's q = B₁₀B₂₀ + B₁₃B₂₃, the continuum vacuum value vanishes by the π/2 rotation in the (1, 2) plane (q → −q, radial bump fixed), so
  in practice f is only needed against lattice-stencil artefacts if P_q's stencil is not rotation-covariant. With Fix 1 this never matters.

## 3. Does the statement hold for the exact registered insertion? Yes, modulo the §1 identification (C). One item there must be made explicit.
- **Fix 3 (substantive, C).** Hermiticity of the discretized thick slab is load-bearing: D* = −D, U_l(s) = U_s(l) and |D_{n0}| = |D_{0n}| in
  §4(c). It holds iff the lattice stencil of h·P_q is invariant under time reflection about the slab centre. That needs:
  - the bump centre (2, resp. n + 2, in #64's units) to sit at a lattice slice or half-slice compatible with P_q's stencil;
  - P_q's stencil to be time-reflection covariant (P_q is time-even in the continuum: each term is a product of two electric or two magnetic
    components).
  §1's integrality list (P/a, b/a, u/a) should include this alignment. Otherwise a lattice-artefact anti-Hermitian part of order a appears.
  With it, a non-Hermitian X needs D and D* treated separately, and (c) fails as written.
- X is bounded (a polynomial in compact link variables, smeared), so C_δ(P) < ∞ at every (a, P), and V_s > 0 iff XΩ ∉ ℂΩ, as stated.
- Lane D's finding (D32 set-up): #64's exact bump (radius/separation = 1/16) cannot be resolved numerically in the window. That is about
  measurement only and does not affect the theorem.

## 4. Two smaller fixes
- **Fix 2.** In (EB_δ), "sup_a may be relaxed to limsup_{a→0}" is valid only for the mesh-first form of the target (a ≤ a₁(P)). (ii) and §1's
  target are stated with sup over all registered a ≤ a₀, independent of P. The finitely many registered a ∈ [a₁, a₀] have C_δ(a, P) < ∞, but
  their GROWTH in P is not controlled by a limsup in a. Either drop the remark, or restate (ii) as limsup_P limsup_{a→0} (enough for #210 if its
  order is mesh-first) and keep sup_a for the stated (ii).
- **Fix 4 (wording).** §5 says (EB_δ) "follows from (SRC-K′) ... abelian-true (C: free Maxwell and the massive free field, Gaussian sketch in
  X47, not written out)". Add: for the massive free field the stronger (EB) is now V (B36), Maxwell's (EB) is B38 (in progress). This
  confirms the source input is not gap-strength.

## 5. Gap-restatement check
- No statement in §2–§4 quietly assumes a gap. (i) is derived from (B1) alone, and (B1) is labelled gap-strength.
- §6's "On its own it already implies (i)" is correct. (B1) is equivalent to a uniform finite-volume gap only with M103's extra
  density-of-states control, as stated.

## 6. Comparison with AUDIT-M110 (read after writing §1–§5)
- Agreement: no refutation; §4(b)–(d) hold; Hermiticity is part of the C identification.
- New here:
  - Fix 1, centring of (EB) modulo the commutant of H. M110 does not mention it.
  - Fix 2: M110 itself PROPOSED the "sup_a may be relaxed to limsup_{a→0}" sentence. It is valid only for the mesh-first form, not for (ii)
    as stated.
  - Fix 3 sharpens M110's "P_q real, time-even about its anchor" into the concrete lattice conditions: the bump centre aligned with the
    stencil, and the stencil time-reflection covariant.
