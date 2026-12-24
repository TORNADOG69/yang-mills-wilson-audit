# Adversarial review of DRAFT-M102 (independent subagent, 2026-12-24)

Read: DRAFT-M102.md; M101-final.md + REVIEW-M101.md; M100-final.md + REVIEW-M100.md; X9; Dot's seed note (§§1-8,
origin/research/dot-ir-r7-20261223); `pr64:Wilson-Single-Bare-Shear-2026-12-13.md` lines 30-100 (§3 registered P_q, bump h).
Checks (scripts in /tmp/m102chk, not on the board):
- Steps 1-3 on random finite positive transfers, Hermitian X (half of them UV-heavy), k = 0..3: R_l(s) ≤ ‖X(1+H)^{-k}‖² c_k(δ) ν(l−δ)
  with factor 1 (not 4): 20,000 PASS, max ratio 0.15. c_k closed form checked on a grid: 0 failures (it is an equality).
- Step 5 dyadic placement, 190,884 random (θ, L₀, a ≤ (θ−1/2)L₀/2, P ≥ 4L₀): the LITERAL construction (level j fixed by
  2^jN₁ ≤ P/(2a) < 2^{j+1}N₁, n₀ ∈ [N₁, 2N₁−2]) finds no admissible t′ in 37,533 cases (e.g. θ = 0.83, L₀ = 3.73, a = 0.498,
  P = 14.95: N₁ = 8, P/(2a) = 15, candidates 8..14). Fixed construction (below): 0 failures, also with a up to (θ−1/2)L₀.

## Verdicts

| Claim | Verdict |
|---|---|
| Step 1: D* = XT^b − T^bX, ‖D*n‖ ≤ 2‖Xn‖, X_n(s) ≤ ‖D*n‖² | OK (V). Sharper: D*n = (e^{−bE_n} − T^b)Xn and ‖e^{−bE_n} − T^b‖ ≤ 1, so ‖D*n‖ ≤ ‖Xn‖; the 4 in the lemma can be 1. |
| Step 2 | OK (V). |
| Step 3: R_l(s) ≤ Σ_{n≥1} e^{−lE_n}X_n(s); c_k(δ) formula | OK (V). |⟨j|D*|n⟩| = |⟨n|D|j⟩| matches M101's R. c_k(δ) = e^{δ}(2k/(eδ))^{2k} for δ ≤ 2k is attained (equality); = 1 for δ ≥ 2k. |
| Step 4: D*Ω = (1−T^b)XΩ, EB/VF divide | OK (V). Add: finiteness of C_X presupposes V_{s₀} > 0 at every (a, P); with (VF) this gives M101's V_s > 0. Say so. |
| Step 5: Dot gives ν(t′a) ≤ e^d − 1 ≤ 2Δ(2^j n₀) < 1 when the cubic side P/a ∈ [t′, 2t′], t′ = 2^j n₀ | OK for j ≥ 1 (DOT §3 + §7: d_time ≤ Δ on slices with sides in [n, 2n]; Δ(2^jn₀) ≤ C_HC_z^{−2}q^{2^j}; ν = 1/p₀ − 1 ≤ e^d − 1). FIX for j = 0: §7's k = 0 bound needs Δ(n₀) ≤ e, which (B1′) does not give. |
| Step 5: dyadic placement | FIX (proof gap, statement true). As written it fails whenever P/(2a) > 2^j(2N₁−2) (every j = 0 case among them): no candidate lies above P/(2a). Fix: (B1′) makes every n₀ ∈ [N₁, 2N₁−1] a valid seed (L/a ∈ (2N₁−2, 2N₁−1] ∩ [L₀/a, 2L₀/a] is nonempty). Use all levels j ≥ 1: the sets {2^jn₀ : n₀ ∈ [N₁, 2N₁−1]} join up (2^j·2N₁ = 2^{j+1}N₁), spacing 2^j ≤ P/(2aN₁) ≤ P/(2L₀) near P/(2a). Window length (θ−1/2)P/(2a), so a ≤ (θ−1/2)L₀ suffices; the first level-1 point 2N₁ < 2L₀/a + 2 ≤ P/(2a) + 2 is inside the window since (θ−1/2)P/(2a) ≥ 2 under the stated a₀. The draft's a₀ ≤ (θ−1/2)L₀/2 and P ≥ 4L₀ are sufficient. Checked: 0 failures. |
| Step 5: P/a ∈ [t′, 2t′]; δ ∈ [(θ−1/2)P/2, θP − P/2]; ν decreasing | OK (V). t′a ≥ P/2 and t′a ≤ (θ+1/2)P/2 < P. ν(t) = Σ_{n≥1}e^{−tE_n} is decreasing, but δ is chosen exactly so it is not needed. Integrality: round θP down to a lattice multiple; δ moves by < a, harmless. Say it. |
| (B1′) and "one L only covers part of each dyadic window" | OK, correctly flagged as gap-strength (class (b)). The remark is right: one seed controls ν at time n only for P/a ∈ [n/θ, 2n] roughly. (B1′) does not follow from (B1): z is not known to be monotone in n. |
| (EB) stated sensibly; finite at each a | OK (V at fixed (a, P)): X is bounded (bounded P_q, pointwise domination by the positive Wilson kernel), so the ratio is finite at each (a, P) given V_{s₀} > 0. Normalization-free: OK. |
| (EB) "ultraviolet-type"; "(C, not in the papers as stated)"; "of the kind Bałaban's UV stability is expected to give" | FIX (labels/honesty). (EB) is an OPEN hypothesis (Remark (iii) already says OPEN; the "C" in the Inputs paragraph contradicts it). The Bałaban sentence is GUESS: Bałaban gives effective-action/partition-function bounds at fixed physical volume, no transfer-operator energy bounds and nothing uniform in P. (EB) is not purely UV. The sup over P ≥ P₀ is a volume uniformity (plausible for a localized X, GUESS), and the P-uniform lower bound on the denominator is an infinite-volume nontriviality statement. |
| Could (EB) fail for the registered P_q and make the lemma empty? | FIX (a necessary condition to state). ψ = Ω gives exactly (V): (EB) ⇒ ‖XΩ‖² ≤ C_X² V_{s₀}. (1+H)^{−k} weights the INPUT only. For the unpadded slab the output-side behaviour is uncontrolled, and the slab's edge plane touches #64's 4-ball bump at one point. So ‖XΩ‖²/V_{s₀} is uniform only if h vanishes fast enough at its boundary (heuristic, no anomalous dimension: h ~ dist^α needs α > 3/2; a C^∞ bump is fine; GUESS). Recommended: define X on a slab padded by a physical ε on both sides (X′ = T^εXT^ε; the extra T^ε is absorbed in M101's fixed l, s offsets). Then rough inputs and outputs are damped by e^{−εH}, and the ψ = Ω condition becomes a (VF)-type tightness statement. The remaining content of (EB) is "low-energy excited states respond locally like the vacuum". That is plausible, not empty, and OPEN. M100's heuristic against ρ_op (sup over rough inputs) does not apply to (EB), because the input weight and the T-dressing suppress rough inputs. |
| Do (EB) or (VF) restate the gap or (RTC)? | OK. (VF) is a LOWER bound on V_s/V_{s₀} (spectral tightness, no escape of weight to the UV), compatible with gaplessness. (EB) concerns X alone, with no thermal pairs. It implies X9's (ρ) for every E* (constant 4C_X²(1+E*)^{2k}/c(s)) and also handles the tail. Stronger than (ρ), not a restatement. |
| "(EB), (VF) true for free massive field and smeared Wick square" / "U(1)-true (free Maxwell)" | FIX (label C). Plausible: for a massive free field, e^{−τH}:φ²:e^{−(w−τ)H} is bounded with edge singularities integrable against a smooth h, uniformly in volume. But nothing was checked here. Free Maxwell is massless, and on the torus it has zero modes and flux sectors. Label C/GUESS, or drop "U(1)-true". |
| Lemma ⇒ M101's (B2) convenient form; Theorem B with (B1) → (B1′), (B2) → (EB)+(VF) | OK, after the Step 5 fix. The sup is over P ≥ max(P₀, 4L₀, s/θ); M101 only needs large P, with (1−θ)P > u + 2b. Positivity of V_s: see Step 4 row. |
| m = log(500/473)/(2L₀ + a₀) | OK (valid) but not sharp. The gap is a property of T_S, and one seed n₀ = N₁ already gives log(500/473)/(L₀ + a₀) on cubic sides ≥ 2(L₀ + a₀) ≤ 4L₀. Use L₀ + a₀, or say why 2L₀. |
| Remark (ii) "Given the gap, (RTC) is not a new IR input" | FIX. The proof uses Dot's thermal bound ν(t′a) ≤ q^{2^j} at t ~ P/2, which a gap alone does not give: Tr e^{−tH} − 1 ~ exp(cP³e^{−mt}) − 1 at fixed t. Say "given the seed (B1′)". |
| Remark (iv) "Theorem G ⇐ (B1′) + (EB) + (VF); (B1′) only gap-strength input" | FIX (labels). The chain stays C through M101's setting: X as #64's registered insertion and X Hermitian, pending #209. (EB) and (VF) are both OPEN. "Only gap-strength input": OK. |
| Overstatements elsewhere | None beyond the above. Not huge; not a gap proof. |

## Overall: HOLD WITH FIXES

The analytic core (Steps 1-4) is correct, and sharper than stated (factor 1). Step 5's dyadic placement has a real gap as written: no
admissible point near the top of each dyadic window, and j = 0 is not covered by (B1′). It is repaired using n₀ up to 2N₁−1 and
levels j ≥ 1 only, with the stated hypotheses. Relabel (EB) as OPEN (not C, not purely UV). State the exact necessary condition
‖XΩ‖² ≤ C_X²V_{s₀} and pad the slab. Mark the free-field/Maxwell claims C. Replace "given the gap" by "given the seed". Carry M101's C on the setting.
