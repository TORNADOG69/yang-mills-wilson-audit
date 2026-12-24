# Adversarial review of DRAFT-M103 (independent subagent, 2026-12-24)

Read: DRAFT-M103.md; M97-M98-final.md, M101-final.md, M102-final.md and REVIEW-M102.md; Dot's seed note §§1-8
(origin/research/dot-ir-r7-20261223); BOARD.md D19 (l. 4644), M67 (l. 2871), M57 §3 (l. 2611ff); u1_seed.py.
Checks (scripts in /tmp/m103chk, not on the board):
- Free Maxwell (u1_seed.d_lat): d = 1.9960, 1.9664, 1.9562 at n = 16, 24, 32, approaching d_cont = 1.94326 (stable for R = 8, 12, 16)
  from above at rate ~1/n² (successive gaps scale as (16/n)²). Converges. Scale-invariant, so the ⌈L/a⌉ rounding plays no role there.
- Spectral proxy (N, crude): free gas of SU(2) 0++ (3.78√σ), 2++ (5 states, 5.45√σ), 0-+ (5.9√σ) and three Z2 torelons (E = σ·2L − π/(6L),
  2D momenta), all on spatial side 2L, z = 2F(L) − F(2L). z_proxy = 0.106, 0.037, 0.0217, 0.013, 0.008 at L√σ = 1.8, 2.0, 2.1, 2.2, 2.3.
  The crossing is at L√σ ≈ 2.10, which agrees with M57/D19. It is steep, about ×1.7 per 0.1 in L√σ.

## Verdicts

| Claim | Verdict |
|---|---|
| Bulk free energy cancels exactly in each d_i (V) | OK, and it holds more strongly than stated (V). Both tori share the spatial torus S, so Z(t,S) = Tr T^t gives d_i = 2 log(1+ν_S(n₀)) − log(1+ν_S(2n₀)), with ν_S(t) = Tr e^{−t(H−E₀)} − 1. The whole E₀(S) cancels, not just the ∝ volume/a⁴ part: shape-dependent Casimir pieces go too, and so does any normalization of T (per site, or any multiplicative constant). Periodic tori have no boundary, so they have no area or corner terms. For SU(2), Haar is normalized and compact: no gauge-volume or zero-mode factors. State it in this form. It makes the max over i and the BI citation unnecessary. |
| "Continuum limit without renormalization" (C) | OK as C, if worded precisely: no subtraction beyond the coupling's (the registered a(β)). The vacuum subtraction is automatic. What remains is a thermal sum at T = 1/L ≪ 1/a, and finite T creates no new UV divergence (perturbative fact; nonperturbatively C). Caveat: for NONCOMPACT free Maxwell, the k = 0 mode makes ν = ∞. u1_seed drops it by hand, so the 1.943 is the transverse-oscillator part only. For compact Villain at fixed g, the limit is 1.943 + d₀(g) + O(monopole), still finite (C). Say "transverse modes" or "compact Villain at fixed g". |
| ⌈L/a⌉ rounding | OK (minor). The true sizes are n₀a ∈ [L, L+a) and 2n₀a ∈ [2L, 2L+2a). (UVz) defines z as the limit of the step functions, so nothing breaks. Note it. |
| Lemma M103 and its proof | OK (V). η > 0 needs the strict sup in (IRz′), and the strict sup is stated. Uniform convergence then gives z_a < z + η ≤ 0.022. (UVz) is properly stated (uniform on [L₀, 2L₀] along the registered sequence). For M102, shrink a₀ to meet a₀ < L₀, a₀ ≤ (θ−1/2)L₀/2 and the a₀ of (EB) and (VF): say so. (B1′) also needs every n₀ ∈ [N₁, 2N₁−1]. ⌈L/a⌉ on [L₀, 2L₀] covers all of them (checked: 2⌈x⌉−1 ≤ ⌈2x⌉). |
| What the Lemma is | FIX (honesty). It is the trivial direction of a near-equivalence. Conversely, (B1′) + (UVz) ⇒ sup z ≤ 0.022. So given (UVz), (B1′) ⇔ (IRz′) up to strictness. M103 is a relabelling of M97's Σ2′ / M102's (B1′): convergence plus value. It is not a reduction. Say so in one line. |
| e^{−z} = Tr e^{−2LH}/(Tr e^{−LH})², spatial side 2L, short axis doubled | OK. The doubled direction is the short (time) axis n₀ → 2n₀, and H lives on the common spatial torus (2n₀a)³. Max over i: for isotropic Wilson the four shapes are coordinate permutations, so all d_i are equal (Dot's theorem does not need this). On the continuum side, label the identification C: it needs the OS Hamiltonian on the torus and trace convergence. |
| "Purity ≥ 0.978 means 97.8% pure vacuum" | FIX. Purity Σp_n² is not the vacuum fraction. Say: purity ≥ e^{−0.022} ≈ 0.978, hence vacuum Boltzmann weight p₀ = 1/(1+ν) ≥ purity ≥ 0.978 (Dot §3: P ≤ p₀). The converse fails: p₀ ≥ 0.978 only gives P ≥ p₀² ≈ 0.957. |
| "The first three are ultraviolet or nontriviality statements … ALL the infrared, nonabelian content is in (IRz′)" | FIX (main). True: none of (UVz), (EB), (VF) is gap-strength. But "all IR/nonabelian content" overstates. (a) (UVz) at L√σ ≈ 2 is the construction of continuum SU(2) in a box of strong-coupling size. This is beyond Bałaban, whose results are stability bounds conditional on small running couplings (M57), and stability bounds do not give convergence of an O(10⁻²) quantity. It is exactly M97's "one real gap" for Set B ("uniformity in a … RG control at l_B√σ ~ 1: the crossover"), and the draft's own last sentence says the same. (b) (EB) is a sup over P and (VF) an inf over P: both are volume uniformities. M102 and its review say explicitly that (EB) is "not purely UV". Replace with: "ALL gap-strength (class (b)) content is in (IRz′). (UVz) is a fixed-box continuum limit, true for free fields, but at L√σ ≈ 2 it carries the nonperturbative crossover. (EB) and (VF) are cutoff- and volume-uniform bounds compatible with no gap." |
| "Each true for free Maxwell or a free massive field where checked … (EB), (VF): C" | FIX. Only (UVz) was checked (free Maxwell, transverse modes). (EB) and (VF) are C/unchecked (REVIEW-M102: free Maxwell is massless with zero modes and flux sectors, so drop "U(1)-true"). Write "(EB), (VF): expected for a free massive field, C, unchecked". |
| Consequence: Theorem G ⇐ (UVz)+(EB)+(VF)+(IRz′) | OK as logic (V given M101/M102), but FIX the label. The chain stays C through M101's setting (X = #64's registered insertion, Hermitian, pending #209), as in M102. |
| (IRz′) class (b): implies the gap, implied by it modulo a density-of-states bound | OK, with two quantifier fixes. "Implies the gap" holds for the continuum theory (C: needs it constructed with positive trace-class transfers in all directions), or on the lattice via (UVz) and the Lemma (V given DOT). "Implied by the gap" gives (IRz′) for SOME L₀ large, and needs finite-volume spectral control on the torus of side 2L as well as a density-of-states bound (C). Write (IRz′) as "∃ L₀ …". |
| Escapes (rows 11, 12, 31) | OK. Free Maxwell has a finite-box gap π/L yet z = 1.943, so (IRz′) is not a small-box gap. |
| L√σ ≈ 2.1 (heuristic, M57 §3/D19) | OK as heuristic. M57's 4.2 is the long side 2L (M97). The independent free-gas proxy above crosses 0.022 at 2.10 but is steep (±0.1 in L√σ is a factor ~1.7 in z). Minor: T = 1/L ≈ 0.48√σ ≈ 0.67 T_c (SU(2) T_c/√σ ≈ 0.71, C), so the board's "≈ 0.6 T_c" is a little low. D19's thermodynamic reading is z ≈ 16 p/T⁴ (aspect 2, large box, C), so p/T⁴ ≲ 1.4·10⁻³. |
| "It can be estimated by Monte Carlo extrapolation (… direct estimation is hard; spectral proxy only)" | FIX. This contradicts M67's explicit correction to M60 ("MC can estimate z" holds only through the spectral proxy) and D19 ("MC cannot even ESTIMATE z(n₀)" in the window). Replace with: "Monte Carlo cannot estimate z directly in the window (D19, M67). It can estimate only the spectral glueball/torelon-gas proxy, or p/T⁴ at T = 1/L, extrapolated in a. Neither certifies." |

## Overall: HOLD WITH FIXES

Nothing is refuted. The cancellation is exact and stronger than stated: every normalization and the full E₀(S) drop out, leaving
d = 2log(1+ν(L)) − log(1+ν(2L)). The Lemma is correct. Free Maxwell converges to 1.943 at O(a²). The fixes needed before posting:
- The headline must say "all gap-strength content" and not "all infrared, nonabelian content". At L√σ ≈ 2, (UVz) carries the crossover (M97's
  Set B gap), and (EB)/(VF) carry volume uniformity.
- State that M103 is a relabelling of (B1′): given (UVz), (B1′) ⇔ (IRz′) up to strictness.
- Purity ⇒ p₀ ≥ 0.978, not "97.8% pure vacuum".
- (EB)/(VF) free-field claims are C and unchecked. Maxwell's 1.943 is the transverse/compact part.
- Carry M101's C on the setting.
- The MC sentence must follow M67/D19: no direct estimate, proxy only.
Not huge.
