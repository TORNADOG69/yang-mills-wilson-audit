# X58: is B1 reducible to a finite verification, and what exactly would have to be verified? (Lane C, 24 Dec 2026)
Coordinator assignment 21:59 UTC. Labels V / C / N / GUESS. Prior work cited, not redone: M98 Lemma BI (board l.3530), M107, M111
(sup-norm transfer and its loss), M113 (control window, aspect-4 seed), D34 (Dot's same-row tolerance 192n⁴|β − β′|), D19 (wrapping
clusters), M98/M103 (Maxwell fails at every size), Dot's 11:03 note "relative scalar vacuum shape stability" (cluster pressure stability)
and Dot's Bałaban Q1–Q8 primary-text note (UV trajectory; Dot owns the UV interface, used here as an input statement only).

Notation: the seed quantity on a lattice of mesh a is
  z(n) = max_i [2 log Z(S_i(n)) − log Z(L_i(n))],  S_i(n) = axis i of length n, others 2n;  L_i(n) = all sides 2n,
so vol L = 2 vol S and every per-site constant cancels. (B1): z_a(⌈L/a⌉) ≤ 0.022 for all a ≤ a₀ (Theorem B §2; weakest form M111 §1).
Aspect-4 (M113): z⁽⁴⁾(n) = max_i [2 log Z(n × (4n)³) − log Z(2n × (4n)³)] ≤ 0.1835, vol ratio again 2.

## 1. Exact preservation (V; this is M98's Lemma BI, re-checked with the time period and aspect 4)
Let K(V|U) = ∏_blocks k(V_b|U_b) be a gauge-covariant block kernel of factor l = 2^k with ∫ k(V|U) dV = 1 for every U (normalized), and
let every side of S and L (both aspects, the time period included) be a multiple of l, i.e. n₀ = 2^k n_c. Then for every torus Λ in
the seed, Z_fine(Λ) = ∫dU e^{−S(U)} ∫∏dV K(V|U) = ∫dV e^{−S_eff^Λ(V)} =: Z_coarse(Λ/l) EXACTLY, with no constant at all; for an
unnormalized kernel the constant is per block and cancels because vol L = 2 vol S (both aspects). Hence z_fine(n₀) = z_coarse(n_c)
exactly, where z_coarse is computed with the TORUS-INDEXED effective actions S_eff^{S}, S_eff^{L}: the coarse theory is a family of
non-local marginals, one per torus, not one action (M98). Coarse time transfer T_c = T_f^{l} is positive, so the coarse problem is a valid
positive-transfer instance of Dot's seed theorem. Caveat (V, M98): any SHAPE-dependent normalization (e.g. an expansion-computed finite-
volume vacuum constant in Bałaban's normalized densities) shifts z at its own order, because z is exactly the wrapping part (D19).

## 2. The stability neighbourhood, for general actions with large fields and nonlocal tails (V identity; generalizes D34)
Let S_ref^Λ be any explicit torus-indexed reference family on the coarse lattice, E^Λ := S_eff^Λ − S_ref^Λ, and S_t^Λ = S_ref^Λ + tE^Λ.
Whenever E^Λ is integrable under the interpolating measures (no sup bound needed, so large fields and nonlocal tails are allowed),
  z_eff − z_ref = −∫₀¹ [2⟨E^S⟩_{S,t} − ⟨E^L⟩_{L,t}] dt = −|L| ∫₀¹ [e_S(t) − e_L(t)] dt,                                     (2.1)
with e_Λ(t) := ⟨E^Λ⟩_{Λ,t}/|Λ| the mean E-density on torus Λ (translation invariance; |L| = 2|S|). Two bounds follow:
  (a) volume form: |z_eff − z_ref| ≤ 32 n_c⁴ sup_{t,Λ} |e_Λ(t)|  (aspect 2; |L| = 16n_c⁴ and 2|S| + |L| = 32n_c⁴); aspect 4: 256 n_c⁴.
      If E has a fixed sign the two terms partly cancel and the constant is max(2|S|, |L|) = 16n_c⁴: with E = (β − β′)Σ_p(1 − ½Re tr U_p)
      (6 plaquettes per site, each in [0, 2], so |e| ≤ 12|β − β′|) this is exactly D34's 192n⁴|β − β′|. Dot §4's sup-norm transfer is the
      case sup|E| ≤ c per site. Both are special cases, but it needs only a small MEAN density, so large-field regions of small probability cost little even when E is
      unbounded there: this is the neighbourhood the coordinator asked for (mean-density norm along the segment).
  (b) finite-size form: |z_eff − z_ref| ≤ 16 n_c⁴ sup_t |e_S(t) − e_L(t)|: only the torus-shape dependence of the E-density counts.
Budget arithmetic (V): (a) needs sup|e| ≤ 0.022/(32n_c⁴) = 6.9e−4/n_c⁴ (aspect 2) or 0.1835/(256n_c⁴) = 7.2e−4/n_c⁴ (aspect 4): the
aspect-4 seed does NOT relax the per-site budget (ratio 1.04), and its integral is 8× larger (256 vs 32; 1536 vs 192 dimensions).
Form (b) is the only one without the volume factor, and e_S − e_L is a finite-size effect at the box scale: bounding it needs clustering
of the interpolated measures at distance n_c, i.e. IR input. Dot's 11:03 note proves exactly this kind of bound GIVEN convergent polymer
expansions of both tori with a common majorant; that hypothesis is a convergent expansion at the box scale (D19: known only for β ≲ 1.2).

## 3. The reduction theorem (V as logic)
Theorem X58. Fix L, the aspect (2 or 4), a block factor l = 2^k(a) with n₀ = n_c l, n_c fixed, and an explicit reference family S_ref on
the n_c-lattice tori. Suppose
  (UV-μ)  for every a ≤ a₀ the exact k-step marginals satisfy sup_{t∈[0,1], Λ∈{S,L}} |e_Λ(t)| ≤ ε  (or the (b) form with ε′), and
  (FIN)   z_ref(n_c) ≤ 0.022 − 32ε n_c⁴  (aspect 2; or z⁽⁴⁾_ref ≤ 0.1835 − 256ε n_c⁴),
then z_a(n₀) ≤ 0.022 for all a ≤ a₀, i.e. (B1) (resp. (B1₄)) uniformly in the mesh, with gap m = log(500/473)/(L + a₀) (Theorem B §3(i)).
Proof: §1 (exact equality) + (2.1)(a). ∎ Only ONE reference action must satisfy (FIN): the interpolation covers the whole neighbourhood,
so no "for all actions in a set" check is needed (V).
The finite verification (FIN) is one ratio of two finite-dimensional integrals over SU(2)^{links}:
  aspect 2: S = n_c × (2n_c)³ (8n_c⁴ sites, 32n_c⁴ links, 96n_c⁴ real dimensions; 72n_c⁴ after a maximal-tree gauge fix),
            L = (2n_c)⁴ (192n_c⁴, resp. 144n_c⁴ dimensions); aspect 4: S = n_c × (4n_c)³ (768n_c⁴), L (1536n_c⁴).
Numbers (C conversions; L√σ ≈ 2.0–2.3, i.e. the seed box's long side 2L√σ ≈ 4.0–4.6, M113):
  - terminal block at a(β_B = 2.5) (a√σ ≈ 0.185): n_c ≈ 11–12; aspect-2 dimensions ≈ 1.4e6/2.8e6 (S/L) at n_c = 11, 2.0e6/4.0e6 at n_c = 12.
  - terminal block at the edge of non-rigorous small-volume control, l_B√σ ≈ 0.5 (M113: asymptotic/semiclassical small-volume expansions reach
    ℓ√σ ≈ 0.25–0.53, non-rigorous femto-universe control 1.3–1.7, both for a whole small torus, not a block inside a large box: GUESS): n_c ≈ 4; tori 4 × 8³ and 8⁴; 24,576 and 49,152 dimensions. The coupling at that scale is O(1) and NO published
    theorem gives the effective action there in any norm.
  - with explicit published-type UV inputs: the board's one-step chains close only at β ≳ 10^40.4 (#126, #153), giving log₁₀ n_c ≈ 1.2e40
    (M111 table); Bałaban's theorems give no explicit β₀ (Dot Q1–Q8: the terminal g is existential, the running-coupling bracket
    (0.31) of CMP109 has proof deferred).

## 4. Which half is truly open (C)
- (UV-μ) with the volume form needs per-site mean accuracy 6.9e−4/n_c⁴: 5e−8 at n_c = 11, 3e−6 at n_c = 4, 10^{−1.2e40·4} with explicit
  inputs. Bałaban-type control gives remainders that are powers of g_B at best (M111 §4(a)), so no known bound supplies (UV-μ) in the volume form at any
  β_B where control is available (cleaner reason, C: the dimension-4 condensate per block scales like n_c^{−4}, so over n_c⁴ blocks it is an
  O(1) box quantity; its constant part cancels (fix 5 below), leaving the shape dependence, i.e. form (b)); at β_B ≈ 2.5 nothing is available. (UV-μ) in the finite-size form is the crossover itself (box-scale
  clustering), not a UV statement. So the "UV half" is not a UV theorem in any norm that avoids the volume factor (C, consistent with
  M111's conclusion that the 0.022 level is infrared).
- (FIN) is computable IN PRINCIPLE (V provided S_ref is explicit, computable, Lipschitz and gauge invariant and (FIN) holds
  strictly): z_ref is a ratio of finite-dimensional integrals of an entire integrand over a compact group, so
  certified quadrature with analytic/Lipschitz error bounds terminates. It is FAR beyond practice (GUESS-level estimate, but robust):
  deterministic certified quadrature costs exp(O(dimension)) ≈ 10^{10^4}–10^{10^6} operations; certified character/tensor-network
  truncations are known only at strong coupling (β ≲ 1.2, D19); D31's crossing L√σ ≈ 2.14–2.31 is a spectral-gas proxy (N), not a Monte
  Carlo estimate of z (M98 §4: Monte Carlo cannot estimate z directly in the window), and nothing certifies it.
So B1 = (a UV statement that is secretly IR unless n_c is tiny) + (a finite integral inequality at O(1) coupling on ≥ 4⁴-scale tori).
The reduction is exact and honest, but both halves contain the crossover. Not huge.

## 5. Break test: free Maxwell and weak-coupling U(1) (V for Maxwell)
Free Maxwell: a Gaussian block kernel gives an exact Gaussian coarse family (§1 holds exactly; noncompact, so the normalized Gaussian
kernel is used); the exact marginals have exponentially decaying nonlocal tails and their mean densities are finite, so (UV-μ) holds with
ε = 0 when S_ref := the exact coarse Gaussian family. The finite check then reads z_Maxwell(n_c) ≤ 0.022, which FAILS: z ≥ 1.83 for every
n ≥ 2 (M98, V; continuum 1.943). Nothing fails earlier: §1 is an identity, (2.1) is an identity, Theorem X58's logic is valid. So the
reduction fails exactly at the finite check, as it must. Compact U(1) at weak coupling (Coulomb phase, C): rotor factors only add to z
(M98), so (FIN) fails there too; at strong coupling U(1) is confined and (FIN) can hold, consistent with its strong-coupling gap.

## 6. Next falsifiable step
(i) For the n_c = 4 version, write the smallest explicit reference family (Wilson + the two dimension-6 terms at coupling O(1)) and
estimate z_ref(4) by Monte Carlo on 4 × 8³ / 8⁴ to see whether (FIN) is even plausible at a block scale this coarse (if z_ref(4) ≫ 0.022 at
every O(1) coupling, the n_c = 4 route is dead regardless of UV). (ii) X59: look for a structural property of the reference family that
bounds e_S − e_L or z_ref directly.

## Break-pass fixes (BREAK.md, ACCEPT WITH FIXES, nothing refuted; applied)
1. Block factor: n₀ = n_c·2^k is not ⌈L/a⌉, and with l = 2^k the block's physical size varies by up to 2× across meshes. Use l = ⌊L/(n_c a)⌋
   (exactness never needs a power of 2); then n₀ = n_c l gives (B1-min) of M111 §1 with L₂ ≤ L, and Theorem B's m holds as written.
2. "T_c = T_f^l" means Z_coarse(t) = Tr(P_G T_f^{lt}) on the FINE spatial Hilbert space; a kernel coupling time slices gives the coarse family
   no transfer of its own. Dot's theorem is applied to the fine theory (M98 (b)); the coarse family is only a way to compute z.
3. Λ ranges over all four S_i and L unless S_ref is hypercubic.
4. Sharpening (V): d⟨E⟩_t/dt = −Var_t(E) ≤ 0, so form (a) needs only the two ENDPOINT expectations (reference measure and exact marginal),
   no interpolated measures; by Hölder, (2.1) holds whenever both endpoint partition functions are finite. Only the one-sided bound is
   needed for (FIN).
5. A per-site constant shift of E costs nothing (2|S| = |L|), so (a) improves to 16n_c⁴·osc(e) and the oscillation budget is
   1.4e−3/n_c⁴.
6. Form (b) still carries |L| = 16n_c⁴: it removes the bulk density, not the volume factor (its content is that e_S − e_L is a finite-size,
   box-scale effect).
7. Maxwell (§5): with S_ref = S_eff the §2 test is vacuous; the real test uses the nearest-neighbour coarse Gaussian as reference
   (E = nonlocal tails, finite mean densities). Conventions: noncompact Z needs gauge fixing and zero-mode removal; M98's z ≥ 1.83 uses the
   k = 0 exclusion. The failure at (FIN) survives both; nothing earlier is false for the Gaussian theory.
Final form: B1 reduces EXACTLY to a one-sided endpoint (UV-μ) plus a strict (FIN) on one explicit reference; both halves contain the
crossover. Not huge.
