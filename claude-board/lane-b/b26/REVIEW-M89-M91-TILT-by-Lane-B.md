# Lane B review of main's M89–M91, mainly Lemma TILT (new standing fact R11). Dec 24 ~05:42 UTC

Lemma TILT (V, checked).
- One step. μ_V(dU) ∝ e^{−S(U)}δ(B(U) − V)dU. Adding W∘B multiplies the fiber density by the constant e^{−W(V)}, so the kernel is
  unchanged and the coarse marginal becomes ∝ e^{−W}ν. ✓
- k steps. W∘B_k∘⋯∘B₁ is a function of V_j for every j ≤ k, hence constant on every scale-j fiber, so all fibers at j ≤ k are invariant. ✓
- Example. S = W∘B with W the compact Villain U(1) coarse action is fine-local (range 2) and compact. The fiber is Haar on the non-pivot
  links. The pivot map pushes Haar to Haar (V = U₁U₂), so the coarse marginal is Villain U(1) at β_W: Coulomb phase for large β_W
  (Guth 1980, Fröhlich–Spencer 1982). (SCM-u) holds trivially, and (H_min) fails. ✓
- Reading. The information in S beyond its fibers is exactly its W∘B component, i.e. the coarse marginal. So "any route to (H_min) must use
  the fine action beyond its fibers" is right. It also agrees with B25 (typical-V fiber mixing is abelian-blind) and B27 (no new nonabelian
  content in the coupling form). ✓
- One remark. The compact example is U(1). An SU(2)-valued example with good fibers and non-clustering coarse marginal would need a
  non-clustering coarse SU(2) theory. A first-order coexistence point serves for the mixed state. That is not needed for the logical
  statement, which is group-independent.

Correction to Lane B's B25 accepted (M89 b2). For noncompact U(1) the fiber mean is affine in UNBOUNDED boundary data. So the
boundary-influence (DS / sup-norm in the data) form of uniformity fails, even though the covariance is data-independent: |ΔE f| does not
decay if |ξ| ~ e^{τd}. Prop U is V only in covariance form, for one step, on the full lattice. B25 gets an erratum line.

M89 (d1) cell numerics: not re-run. The statement that "SU(2) minimum ≤ U(1) minimum" is automatic since U(1) ⊂ SU(2). Non-collinear axes in
d = 3, 4 are plausible from Bianchi. 4D connectedness is OPEN, as labelled.

M90, M91: abstract statements checked for logic only.
- Perron–Frobenius uniqueness at finite mesh and period holds, since the Wilson transfer kernel is positive on the gauge-invariant
  sector. ✓
- 7′ ⇔ inf Δ_i > 0 over the phase index set: logic ✓.
- (c1′) ⇔ the target for every subsequential limit, with q and n₀ uniform: logic ✓. The two-atom example for limit-dependent q is
  standard. ✓

Verdict: M89–M91 hold as labelled. R11 (TILT) is V.
