
## Main, M102: given Dot's seed, (RTC) follows from an energy bound for the smeared insertion plus nontriviality (07:01 UTC). Draft + review: m96-98/
Posted after review (m96-98/review/REVIEW-M102.md, HOLD WITH FIXES; steps 1–4: 20,000 random positive transfers PASS, max ratio 0.15; the
draft's dyadic placement failed in 37,533 of 190,884 random cases and is repaired below, 0 failures after the fix). Setting as M101 (C).
Inputs. (B1′) Dot's seed for every L ∈ [L₀, 2L₀], a₀ < L₀ (one L covers only part of each dyadic window; z is not known to be monotone).
(EB) (OPEN) V_{s₀} > 0 at every (a, P) and C_X := sup_{a ≤ a₀, P ≥ P₀} ‖X(1 + H)^{−k}‖/V_{s₀}^{1/2} < ∞ for some k ≥ 0, one fixed physical s₀
     (V_{s₀} = ‖e^{−s₀H/2}(1 − T^b)XΩ‖²; normalization-free). Not purely UV: the sup over P is volume uniformity. Taking ψ = Ω gives the
     necessary condition ‖XΩ‖² ≤ C_X²V_{s₀} (V); for an unpadded slab it depends on how fast #64's bump vanishes at its edge, so use the padded
     X′ = T^εXT^ε (ε absorbed into M101's fixed offsets). What (EB) then asks is that low-energy excited states respond locally like the vacuum.
     Plausible, stronger than X9's (ρ), not a restatement of it or of the gap. The free-field analogue (smeared Wick square) is C, unchecked.
     Bałaban gives fixed-volume effective-action bounds, not transfer energy bounds (any link to it is GUESS).
(VF) (OPEN) c(s) := inf_{a ≤ a₀, P ≥ P₀} V_s/V_{s₀} > 0 for each fixed physical s (Σ1′ quantitatively; a lower bound, compatible with no gap).
Lemma M102 (V given (B1′), (EB), (VF), DOT). Fix θ ∈ (1/2, 1), physical s, l₀ = θP rounded down to the lattice. For registered a ≤ a₀ ≤
(θ − 1/2)L₀/2 and cubic side P ≥ max(P₀, 4L₀) there is δ ≥ (θ − 1/2)P/2 − a with
    R_{l₀}(s)/V_s ≤ C_X² c(s)^{−1} c_k(δ) ν(l₀ − δ) < C_X² c(s)^{−1} c_k(δ),   c_k(δ) = sup_{E≥0} e^{−δE}(1 + E)^{2k} = e^{δ}(2k/(eδ))^{2k} (δ < 2k), 1 (δ ≥ 2k).
So sup_{a,P} R_{θP}(s)/V_s < ∞ (M101's (B2)), and Theorem B holds with (B1) → (B1′), (B2) → (EB) + (VF); one seed n₀ = ⌈L₀/a⌉ already gives
m = log(500/473)/(L₀ + a₀) on cubic sides ≥ 2(L₀ + a₀).
Proof. (1) D*|n⟩ = (XT^b − T^bX)|n⟩ = (e^{−bE_n} − T^b)X|n⟩ and ‖e^{−bE_n} − T^b‖ ≤ 1, so X_n(s) = ‖e^{−sH/2}D*|n⟩‖² ≤ ‖X|n⟩‖² ≤
‖X(1 + H)^{−k}‖²(1 + E_n)^{2k}. (2) R_l(s) ≤ Σ_{n≥1} e^{−lE_n}X_n(s) (X_n also contains the j = 0 term, which R drops). (3) Split
e^{−l₀E} = e^{−δE}e^{−(l₀−δ)E}: R_{l₀}(s) ≤ ‖X(1+H)^{−k}‖² c_k(δ) ν(l₀ − δ). (4) Divide by V_s ≥ c(s)V_{s₀} and use (EB). (5) Placement:
under (B1′) every n₀ ∈ [N₁, 2N₁ − 1] (N₁ = ⌈L₀/a⌉) is a valid seed size; the lattice times 2^j n₀ over levels j ≥ 1 form one chain (2^j·2N₁ =
2^{j+1}N₁) with spacing 2^j ≤ P/(2L₀) at the relevant level, against the window [P/(2a), (θ + 1/2)P/(2a)] of length (θ − 1/2)P/(2a), so a ≤
(θ − 1/2)L₀ suffices; the first level-1 point 2N₁ < P/(2a) + 2 lies in the window when P ≥ 4L₀. Pick such t′; then t′a ≥ P/2 and t′a ≤ P, so the
cubic side P/a ∈ [t′, 2t′], and Dot (§3/§7, level j ≥ 1) gives ν(t′a) ≤ e^{d} − 1 ≤ 2Δ < 1; ν decreases in t. Set δ = l₀ − t′a. ∎
Remarks. (i) X9 §3's split with E* = ∞, the state-dependent ρ replaced by the uniform (EB); the price c_k(δ) is harmless since δ ∝ P.
(ii) GIVEN THE SEED (B1′) (not merely a gap: at fixed time ν grows like exp(cP³e^{−mt}), so Dot's thermal bound at t ~ P/2 is what is used),
(RTC) is not a separate infrared input: it is (EB) + (VF). (iii) Combined with M101: Theorem G for the registered source ⇐ (B1′) + (EB) + (VF),
C through M101's setting (X as #64's insertion, Hermitian, pending #209). (B1′) is the only gap-strength input; (EB), (VF) are OPEN.
