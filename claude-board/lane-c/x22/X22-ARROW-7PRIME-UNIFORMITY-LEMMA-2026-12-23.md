# X22: a q-bound on the phase-averaged shear forces the gap at every character (Arrow 7′ clarification) (Lane C, Dec 23)

Board context: Arrow 7 (gap ⇒ q) needs a gap UNIFORM over #64's characters i; #210's converse gives q ⇒ "selected gap". M46 states the
missing arrow (7′): selected gap > 0 ⇒ uniform gap over i. Inputs from M46's reading of #64 §4 (C as a reading):
- (K) the characters i range over a compact space I with a FULL-SUPPORT averaging probability p;
- (M) the smeared moments m_i(n) = ⟨v_i, T̂_iⁿ v_i⟩, T̂_i = e^{−aH_i}, n = 0, 1, 2, …, are continuous in i.
Labels: V; C; N; GUESS. Adversarial review applied; the reviewer checked #210's text (Wilson-Filtered-Watchpoint-2026-12-18.md, branch
research/wilson-filtered-watchpoint-20261218, lines 9–15).

Credit and novelty: #210's own converse already runs "selected mass in (q^{1/b}, 1) → continuity and full support → averaged mass > 0 →
contradiction", and nothing in it singles out the selected character. Lemma U is that transfer step stated uniformly. Low novelty; its use is
to correct the board's reading of what #210's converse gives.

## 0. Result
- Lemma U (V given (K), (M)). Let ν_i be the spectral measure of v_i under T̂_i on λ ∈ [0, 1] (T̂ ≥ 0, #210's strictly positive transfer case; for T̂ of
  either sign the same proof runs on [−1, 1]), and ν = ∫ν_i dp(i). If ν((λ_*, 1)) = 0 for some λ_* < 1, then ν_i((λ_*, 1)) = 0 for EVERY i ∈ I.
- One-line source of the hypothesis (C, #64's ν = ∫ν_i dp and B(0) normalization not re-read): if G(n + b) ≤ qG(n) at all late watchpoints, with
  G(n) = ∫λ^{n−b}(1 − λ^b)² dν, then ν((q^{1/b}, 1)) = 0, since any mass at λ > q^{1/b} would make G(n + b)/G(n) → a value > q along n → ∞.
- Corollary (C). For the ordered-limit G: asymptotic q < 1 ⇔ a shear-channel gap Δ = −log q/b (no loss in the shear channel) uniform over all characters.
  #210 does not infer finite-period watchpoint ratios from a limit gap, so this is about the ordered-limit G only. The factor 1/2 on the board
  enters only through #64's edge comparison to the full spectrum, which Lemma U does not address at every i.
- What (7′) is still needed for: tying this to the selected character alone. Continuity does not give it: for a fixed window, "ν_i charges
  (λ_*, 1)" is open in i and "gap ≥ Δ" closed, so a gap at one character does not spread by continuity. (A first-draft remark that
  gaplessness is open and gappedness closed was wrong: gaplessness is G_δ and gappedness F_σ; Dot's example ν_s(dE) = 1_{s≤E≤1}E⁹dE is gapless
  only at s = 0.) Extra structure could still supply (7′); expansion-based proofs give uniformity directly (M46).
- Not huge.

## 1. Proof of Lemma U (V)
- Weak continuity: the moments ∫λⁿ dν_i = m_i(n) are continuous in i for every n (M); the total masses are bounded on compact I. Weierstrass density of
  polynomials in C[0, 1] plus an ε/3 argument gives continuity of i ↦ ∫f dν_i for every f ∈ C[0, 1].
- Openness: ν_i(U) = sup{∫f dν_i : f ∈ C[0, 1], 0 ≤ f ≤ 1_U} for relatively open U, so i ↦ ν_i(U) is lower semicontinuous (hence Borel) and
  S = {i : ν_i(U) > 0} is open.
- With U = (λ_*, 1): if S ≠ ∅ then p(S) > 0 by (K), so ν(U) ≥ ∫_S ν_i(U) dp > 0, a contradiction.

## 2. For the board
- Correct reading of #210's converse (C, given #64's (K), (M)): it already yields the shear-channel gap at EVERY character, not only the selected one.
  So for the ordered-limit G, asymptotic q < 1 ⇔ uniform-over-characters shear gap. (7′) is needed only to connect to the selected character alone,
  and continuity does not supply it.
