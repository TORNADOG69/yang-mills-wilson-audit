# X46: X43's Z-normalized residual inside M101/M102, for the registered smeared P_q insertion (Lane C, Dec 24)

Coordinator's 06:58 queue, item 1. Inputs: M101-final (Theorem B), DRAFT-M102 ((EB)+(VF)), X43, X9. Notation as in M101: X the thick Hermitian slab operator of the smeared P_q insertion
on the spatial cubic torus of side P (physical), H ≥ 0 on the full space, D = [T^b, X], X_n(s) = ‖e^{−sH/2}D*|n⟩‖², V_s = X_0(s), R_l(s) = Σ_{n,j≥1}e^{−lE_n−sE_j}|⟨j|D*|n⟩|²,
ν(t) = Tr e^{−tH} − 1, Z(t) = 1 + ν(t). All of P, s, l, b, δ physical. Labels V; C; N; GUESS. Adversarial review applied (HOLD WITH FIXES; free-field lemma re-checked numerically, min ratio 2.86 ≥ 1).

## 0. Result
- Which X43 statements survive for the smeared, spatially LOCALIZED P_q (V for the free-field parts):
  - The free-field lemma survives for any smeared Wick square, localized or not: ‖P_{≥1}e^{−sH/2}D*|n⟩‖² ≥ e^{−(s+2b)E_n}V_s. (The creation part Σ c_{kk′}a_k†a_{k′}† lands in
    distinct states for distinct unordered pairs, with Bose factors ≥ 1; the number-conserving part a_k†a_{k′} no longer commutes with H for a localized source and now enters D, but
    it keeps N fixed, so it is orthogonal to the +2 component; V_s comes from creation only.) So R_{l₀}(s) ≥ V_s(Z(l₀ + s + 2b) − 1) still.
  - What changes: for a localized source V_s does not grow like P³; it is expected to converge to an infinite-volume constant (C, not checked). The Z factor still grows like exp(cP³e^{−m(l₀+s+2b)}) at FIXED l₀, so
    the fixed-arm reading still fails; M101 already requires growing arms and already records this (its (B2) remark), so this part of X43 is absorbed.
  - The s-growth of ρ (de-excitation below the vacuum threshold) survives unchanged and stays harmless (s fixed before l).
- Normalized retention is FREE given the seed (V given (B1′) + DOT, as in M102 step 5, with its conditions θ ∈ (1/2, 1), a₀ ≤ (θ − 1/2)L₀/2, m = log(500/473)/(2L₀ + a₀)): for P ≥ 4L₀ there is a time t′ ∈ [P/2, (θ+1/2)P/2] with ν(t′) < 1, and ν is decreasing, so
  Z(N) ≤ 1 + ν(t′) < 2 for every period N ≥ t′, in particular N = l + s + 2b with l ≥ θP. Since U_l(s) ≥ V_s (the n = 0 term), U_l(s) ≥ V_s > Z(N)V_s/2. So the Z-normalized and
  unnormalized residuals differ by a factor < 2 on the arms M101 uses: X43's normalization neither weakens (B2) nor removes it. (B2)'s content is entirely the excited-to-excited block.
- The coordinator's question "does (B1) give the normalized retention U ≥ cZV_s by thermal clustering?": yes, trivially (above), but that is the easy direction. What (B2) needs is the
  UPPER bound U_{l₀}(s) ≤ C Z V_s, i.e. thermal-state source correlator ≤ C × vacuum one at a period ∝ P. That does NOT follow from (B1):
- Remark (V, abstract, trivial; Y is not local, so this is a remark, not an obstruction for the actual insertion): (B1) and DOT are statements about H only; (B2) is about X's excited-to-excited matrix elements. Fix any H satisfying (B1) and any X with V_s > 0, and
  put X_λ = X + λY with Y = |n₁⟩⟨n₂| + |n₂⟩⟨n₁| for two excited eigenstates (E₁ ≠ E₂, both ≥ m). Then YΩ = 0, so D_λ*Ω and V_s are unchanged, while
      R_{l₀}(s; X_λ) ≥ e^{−l₀E₂ − sE₁}(e^{−bE₂} − e^{−bE₁})²(λ² − 2|⟨n₁|X|n₂⟩|λ)  → ∞ as λ → ∞ at fixed (a, P, s, l₀)  (the (n, j) = (n₂, n₁) term).
  So no bound on R/V_s can follow from the seed alone (as hypotheses on H only); letting λ = λ_a grow as a → 0 defeats every a-uniform version. The missing input is a property of the
  INSERTION, not of H.
- Weakest extra hypothesis that suffices (V that it suffices given (B1′) + DOT):
      (EB_δ)  for some fixed physical δ > 0 and each P ≥ P₀:  C_δ(P) := sup_{a≤a₀} ‖e^{−sH/2} D* e^{−δH/2} P_{≥1}‖² / V_s < ∞,  and  C_δ(P) e^{−m(1−θ)P} → 0.
  Proof: R_{l₀}(s) ≤ Σ_{n≥1}e^{−l₀E_n}X_n(s) (X_n includes the j = 0 term) ≤ Σ_{n≥1}e^{−(l₀−δ)E_n}·e^{−δE_n}X_n(s) ≤ ν(l₀ − δ)·C_δ(P)V_s, and ν(l₀ − δ) < 1 once l₀ − δ ≥ t′ (l₀ = θP, δ ≤ (θ − 1/2)P/2, P large). Then M101 step 4
  needs e^{−m(l − l₀)}(2 + C_δ(P)) → 0 with l − l₀ ≥ (1 − θ)P − u − 2b: true under the growth condition. ∎
  - (EB_δ) is implied by M102's (EB) + (VF), with C_δ ≤ 4C_X²c_k(δ)/c(s), and is weaker (logically, as abstract hypotheses) in three ways: it needs no polynomial energy bound (only a heat-kernel
    regularized operator norm, which tames the bare polynomial's UV growth by e^{−δH/2} on the excited side and e^{−sH/2} on the other); it allows any growth of C_δ(P) with
    limsup (1/P)log C_δ(P) < m(1 − θ) (M102 asks P-uniformity); and it carries no nontriviality (Σ1′ stays open separately). sup_{a≤a₀} can be relaxed to limsup_{a→0}. It is M100's ρ_op(s) with the excited side regularized: ρ_op(s) itself (δ = 0) may fail for a bare polynomial (M101's correction), (EB_δ) need not.
  - It is a UV-type statement at each fixed physical box: the regularization makes it insensitive to the insertion's behaviour at energies ≫ 1/δ. X47 tests it in free Maxwell and a gapped
    free field and asks how much is provable.
- Order of limits respected: a → 0 inside each C_δ(P) (sup over a at fixed P), then P = N → ∞ through the growth condition; s, l, b, δ physical. Not huge.

## 1. Remarks
- Why not normalize by the thermal state directly: K̃ = U_{l₀}(s)/(Z(N)V_s), N = l₀ + s + 2b, is the thermal-to-vacuum ratio of the filtered source correlator. Given (B1′) + DOT it equals K up to a factor
  in [1/2, 1] on M101's arms, so the normalized and unnormalized formulations are interchangeable there; X43's distinction matters only off the hypercubic, growing-arm setting.
- The remark also shows (B2) is not implied by the vacuum TWO-point function of X alone (Y does not change ⟨Ω|X e^{−tH} X|Ω⟩). For a local X the vacuum n-point functions do fix the
  excited matrix elements, so this is no statement about the full set of correlators.
