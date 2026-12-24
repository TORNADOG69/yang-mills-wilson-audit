# M102 DRAFT: given the seed, (RTC) splits into an energy bound for the smeared insertion and a nontriviality bound

Setting and notation as in M101 (X the thick Hermitian slab operator of the smeared P_q insertion on the transfer Hilbert space of the spatial
cubic torus of side P; H ≥ 0 the vacuum-subtracted transfer Hamiltonian in PHYSICAL units; D = [T^b, X]; V_s, R_l(s) as in M101;
ν(t) = Σ_{n≥1} e^{−tE_n} = Tr e^{−tH} − 1).

Inputs (both ultraviolet-type, neither gap-strength):
(EB) Energy bound for the smeared insertion: for some k ≥ 0, C_X := sup_{a ≤ a₀, P ≥ P₀} ‖X(1 + H)^{−k}‖ / ‖e^{−s₀H/2}(1 − T^b)XΩ‖ < ∞ for
     one fixed physical s₀ (the denominator only fixes the normalization; the ratio is independent of how P_q is normalized).
(VF) Nontriviality at the arm: for each fixed physical s, c(s) := inf_{a ≤ a₀, P ≥ P₀} V_s / V_{s₀} > 0.
Both are true for a free massive field and a smeared Wick square (polynomial energy bounds of smeared local fields; a nonzero two-point
function), and neither says anything about a gap. (EB) is a uniform-in-a UV regularity statement of the kind Bałaban's UV stability is
expected to give for smeared observables (C, not in the papers as stated); (VF) is M97's Σ1′ in a quantitative form (OPEN).

(B1′) The seed (B1) for every L in an interval [L₀, 2L₀] (with a₀ < L₀): z_a(⌈L/a⌉) ≤ 0.022 for all registered a ≤ a₀ and all such L.
     (Needed only to place a dyadic seed time in [P/2, (θ + 1/2)P/2] for every P; with one L, Dot's ν bound covers only some P in each dyadic window.)

Lemma M102 (V given (B1′), (EB), (VF), DOT). Fix θ ∈ (1/2, 1) and physical s. Put l₀ = θP. For every registered a ≤ a₀ ≤ (θ − 1/2)L₀/2 and every cubic
spatial side P ≥ max(P₀, 4L₀), there is δ ∈ [(θ − 1/2)P/2, θP − P/2] with
    R_{l₀}(s)/V_s ≤ 4 C_X² c(s)^{−1} c_k(δ) ν(l₀ − δ),   c_k(δ) = sup_{E≥0} e^{−δE}(1 + E)^{2k} ≤ e^{δ}(2k/(eδ))^{2k} for δ ≤ 2k (= 1 for δ ≥ 2k),
and ν(l₀ − δ) < 1 by Dot. Hence sup_{a ≤ a₀, P} R_{θP}(s)/V_s < ∞: M101's (B2) in its convenient form, so
Theorem B holds with (B2) replaced by (EB) + (VF) and (B1) by (B1′), with m = log(500/473)/(2L₀ + a₀).
Proof.
1. X_n(s) := ‖e^{−sH/2}D*|n⟩‖² ≤ ‖D*|n⟩‖². Since D* = XT^b − T^bX and ‖T^b‖ ≤ 1, ‖D*|n⟩‖ ≤ (1 + e^{−bE_n})‖X|n⟩‖ ≤ 2‖X|n⟩‖.
2. ‖X|n⟩‖ = ‖X(1 + H)^{−k}(1 + H)^k|n⟩‖ ≤ ‖X(1 + H)^{−k}‖(1 + E_n)^k.
3. R_l(s) = Σ_{n≥1} e^{−lE_n} Σ_{j≥1} e^{−sE_j}|⟨j|D*|n⟩|² ≤ Σ_{n≥1} e^{−lE_n} X_n(s) (drop nothing negative: X_n(s) also contains the j = 0 term).
   So R_{l₀}(s) ≤ 4‖X(1 + H)^{−k}‖² Σ_{n≥1} e^{−δE_n}(1 + E_n)^{2k} e^{−(l₀−δ)E_n} ≤ 4‖X(1+H)^{−k}‖² c_k(δ) ν(l₀ − δ).
4. V_{s₀} = ‖e^{−s₀H/2}D*Ω‖² with D*Ω = (1 − T^b)XΩ (X Hermitian), so (EB) reads ‖X(1 + H)^{−k}‖² ≤ C_X² V_{s₀}, and (VF) gives
   V_s ≥ c(s)V_{s₀}. Divide.
5. Thermal factor (DOT). Let N₁ = ⌈L₀/a⌉; by (B1′) every n₀ ∈ [N₁, 2N₁ − 2] is a valid seed size (L = n₀a ∈ [L₀, 2L₀) up to rounding).
   Choose j with 2^j N₁ ≤ P/(2a) < 2^{j+1}N₁. The lattice times 2^j n₀ (n₀ in that range) have spacing 2^j ≤ P/(2aN₁) ≤ P/(2L₀), so if
   a ≤ a₀ ≤ (θ − 1/2)L₀/2 one of them, t′, satisfies P/2 ≤ t′a ≤ (θ + 1/2)P/2. Then the spatial side P/a lies in [t′, 2t′] (as t′a ≥ P/2 and
   t′a ≤ P since θ < 1), so Dot §3/§7 gives ν(t′a) ≤ e^{d} − 1 ≤ 2Δ(2^j n₀) < 1 (doubly exponentially small for j ≥ 1). Take δ := l₀ − t′a
   ≥ (θ − 1/2)P/2 in step 3 (so l₀ − δ = t′a). ∎
Remarks. (i) This is X9 §3's split with E* = ∞, with the state-dependent ρ replaced by a uniform energy bound (EB): the price is the factor
c_k(δ), harmless because δ ∝ P. (ii) Given the gap, (RTC) is therefore not a new IR input: it is (EB), a uniform UV regularity statement for the
smeared insertion, plus (VF), nontriviality. Both are U(1)-true (the free Maxwell smeared Wick square satisfies them), as UV inputs should be.
(iii) Whether (EB) holds uniformly in a for the bare-polynomial P_q smeared over a physical bump is OPEN: it is the statement that the smeared
composite has a finite, H-bounded continuum limit after its multiplicative normalization (X15: multiplicative renormalization of the clover
T₁₂; the smeared P_q's renormalization is not on the board). (iv) Combined with M101: Theorem G for the registered source ⇐ (B1′) + (EB) + (VF).
(B1′) is the only gap-strength input.
